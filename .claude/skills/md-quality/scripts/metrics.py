# /// script
# requires-python = ">=3.10"
# dependencies = ["pyyaml>=6"]
# ///
"""Quality metrics for a folder of Markdown documentation pages.

Computes for each page: type, description, tags, word count (excluding YAML
front matter, fenced code blocks and HTML comments), outbound and inbound
internal links, absolute links to the published site. Inbound links are
computed over the whole folder; the report is limited to the requested scope.
The MkDocs / Zensical configuration (nav, site_url, plugins) is optional.

Usage (from the repository root):

    uv run .claude/skills/md-quality/scripts/metrics.py [--scope docs/devops] [--format json]

Optional configuration `.md-quality.yml` at the repository root: see
`references/configuration.md`.
"""

from __future__ import annotations

import argparse
import fnmatch
import json
import re
import sys
from collections import Counter, defaultdict
from pathlib import Path

import yaml


class _TolerantLoader(yaml.SafeLoader):
    """YAML loader ignoring custom tags (e.g. !!python/name in mkdocs.yml)."""


def _ignore_tag(loader, tag_suffix, node):
    return None


_TolerantLoader.add_multi_constructor("!", _ignore_tag)
_TolerantLoader.add_multi_constructor("tag:yaml.org,2002:python/", _ignore_tag)

FRONT_MATTER = re.compile(r"\A---\n(.*?)\n---\n", re.DOTALL)
FENCED_CODE = re.compile(r"^(\s*)(```|~~~).*?^\1\2\s*$", re.DOTALL | re.MULTILINE)
HTML_COMMENT = re.compile(r"<!--.*?-->", re.DOTALL)
INLINE_LINK = re.compile(r"\]\(\s*<?([^)\s>]+)>?(?:\s+\"[^\"]*\")?\s*\)")
REF_LINK = re.compile(r"^\s*\[[^\]]+\]:\s*<?(\S+?)>?(?:\s+\"[^\"]*\")?\s*$", re.MULTILINE)


def load_yaml(path: Path) -> dict:
    if not path.exists():
        return {}
    return yaml.load(path.read_text(encoding="utf-8"), Loader=_TolerantLoader) or {}


def nav_pages(nav) -> set[str]:
    """Paths (relative to docs) of the pages referenced in nav."""
    found: set[str] = set()

    def walk(item):
        if isinstance(item, str):
            found.add(item)
        elif isinstance(item, list):
            for sub in item:
                walk(sub)
        elif isinstance(item, dict):
            for value in item.values():
                walk(value)

    walk(nav or [])
    return {p for p in found if p.endswith(".md")}


def mkdocs_excludes(mkdocs: dict) -> list[str]:
    globs: list[str] = []
    for plugin in mkdocs.get("plugins") or []:
        if isinstance(plugin, dict) and "exclude" in plugin:
            globs += (plugin["exclude"] or {}).get("glob") or []
    return globs


def listings_vocabulary(mkdocs: dict, names: list[str]) -> set[str]:
    """Tags declared in the include lists of named listings of the tags plugin."""
    tags: set[str] = set()
    for plugin in mkdocs.get("plugins") or []:
        if isinstance(plugin, dict) and "tags" in plugin:
            listings = (plugin["tags"] or {}).get("listings_map") or {}
            for name in names:
                tags.update((listings.get(name) or {}).get("include") or [])
    return tags


def split_front_matter(text: str) -> tuple[dict, str]:
    meta: dict = {}
    match = FRONT_MATTER.match(text)
    if match:
        try:
            meta = yaml.safe_load(match.group(1)) or {}
        except yaml.YAMLError:
            meta = {}
        text = text[match.end():]
    return meta, text


def resolve_link(source: Path, target: str) -> Path | None:
    """Markdown page targeted by a relative link, or None (external, anchor, asset)."""
    if re.match(r"^[a-z][a-z0-9+.-]*:", target, re.IGNORECASE) or target.startswith(("#", "/")):
        return None
    target = target.split("#", 1)[0].split("?", 1)[0]
    if not target:
        return None
    path = (source.parent / target).resolve()
    if path.is_dir():
        for name in ("index.md", "README.md"):
            if (path / name).exists():
                return path / name
        return None
    if path.suffix == ".md" and path.exists():
        return path
    return None


def analyse(docs: Path, config: dict, mkdocs: dict) -> dict:
    excludes = list(config.get("exclude") or []) + mkdocs_excludes(mkdocs)
    site_url = (config.get("site_url") or mkdocs.get("site_url") or "").rstrip("/")
    in_nav = nav_pages(mkdocs.get("nav"))

    pages: dict[Path, dict] = {}
    for path in sorted(docs.rglob("*.md")):
        rel = path.relative_to(docs).as_posix()
        if any(fnmatch.fnmatch(rel, g) or fnmatch.fnmatch(rel, g.rstrip("*") + "**") for g in excludes):
            continue
        meta, body = split_front_matter(path.read_text(encoding="utf-8"))
        prose = HTML_COMMENT.sub("", FENCED_CODE.sub("", body))
        pages[path.resolve()] = {
            "path": rel,
            "type": meta.get("type"),
            "description": meta.get("description"),
            "tags": meta.get("tags") or [],
            "words": len(re.findall(r"\w+", prose)),
            "links": INLINE_LINK.findall(prose) + REF_LINK.findall(prose),
            "in_nav": (rel in in_nav) if in_nav else None,
        }

    def site_page(link: str) -> Path | None:
        """Docs page targeted by an absolute URL of the published site (other sites of the domain excluded)."""
        if not site_url or not link.startswith(site_url + "/"):
            return None
        rel = link[len(site_url) + 1:].split("#", 1)[0].split("?", 1)[0].strip("/")
        stem = rel.removesuffix(".html").removesuffix("/index")
        for candidate in (f"{stem}/index.md", f"{stem}/README.md", f"{stem}.md", rel):
            path = (docs / candidate).resolve()
            if path in pages:
                return path
        return None

    inbound: Counter = Counter()
    for path, page in pages.items():
        absolute = [t for t in (site_page(link) for link in page["links"]) if t]
        targets = {resolve_link(path, link) for link in page["links"]} | set(absolute)
        targets = {t for t in targets if t and t.resolve() != path and t.resolve() in pages}
        page["outbound"] = len(targets)
        page["absolute_links"] = len(absolute)
        for target in targets:
            inbound[target.resolve()] += 1
    for path, page in pages.items():
        page["inbound"] = inbound[path]
        del page["links"]

    tag_usage: dict[str, list[str]] = defaultdict(list)
    for page in pages.values():
        for tag in page["tags"]:
            tag_usage[tag].append(page["path"])
    return {"pages": list(pages.values()), "tags": tag_usage}


def report(data: dict, config: dict, scope_prefix: str) -> dict:
    max_words = config.get("max_words") or {}
    default_max_words = config.get("default_max_words", 800)
    desc = config.get("description") or {"min": 80, "max": 160}
    vocabulary = set(config.get("vocabulary") or [])
    fallback_types = set(config.get("fallback_types") or [])
    required = list(config.get("required_fields") or [])

    scope = [p for p in data["pages"] if p["path"].startswith(scope_prefix)]
    limit = lambda p: max_words.get(p["type"], default_max_words)
    scope_paths = {p["path"] for p in scope}
    return {
        "scope": scope_prefix or "(whole folder)",
        "pages": len(scope),
        "too_long": [
            {"path": p["path"], "type": p["type"], "words": p["words"], "max_words": limit(p)}
            for p in sorted(scope, key=lambda p: -p["words"]) if limit(p) and p["words"] > limit(p)
        ],
        "no_outbound_link": [p["path"] for p in scope if p["outbound"] == 0],
        "no_inbound_link": [{"path": p["path"], "in_nav": p["in_nav"]} for p in scope if p["inbound"] == 0],
        "absolute_links": [
            {"path": p["path"], "links": p["absolute_links"]} for p in scope if p["absolute_links"]
        ],
        "fallback_types": [{"path": p["path"], "type": p["type"]} for p in scope if p["type"] in fallback_types],
        "metadata": [
            {"path": p["path"], "issue": issue}
            for p in scope
            for issue in [f"missing {field}" for field in required if not p.get(field)] + (
                [f"description of {len(p['description'])} characters"]
                if p["description"] and not desc["min"] <= len(p["description"]) <= desc["max"] else []
            )
        ],
        "single_page_tags": sorted(
            tag for tag, paths in data["tags"].items() if len(paths) == 1 and paths[0] in scope_paths
        ),
        "tags_outside_vocabulary": sorted(
            {t for p in scope for t in p["tags"] if vocabulary and t not in vocabulary}
        ),
        "details": [{k: p[k] for k in ("path", "type", "words", "inbound", "outbound")} for p in scope],
    }


NAV_LABEL = {True: "yes", False: "no", None: "— (no nav)"}


def to_markdown(r: dict) -> str:
    out = [f"# Metrics: {r['scope']}", "", f"Pages analysed: {r['pages']}", ""]

    def section(title, rows, header, fmt):
        out.append(f"## {title} ({len(rows)})")
        out.append("")
        if rows:
            out.append(header)
            out.append("| " + " | ".join("---" for _ in header.strip("|").split("|")) + " |")
            out.extend(fmt(row) for row in rows)
        else:
            out.append("None.")
        out.append("")

    section("Pages above the word limit", r["too_long"], "| Page | Type | Words | Max words |",
            lambda x: f"| {x['path']} | {x['type']} | {x['words']} | {x['max_words']} |")
    section("Pages without outbound link to the site", r["no_outbound_link"], "| Page |", lambda x: f"| {x} |")
    section("Pages without inbound link in the text", r["no_inbound_link"], "| Page | In nav |",
            lambda x: f"| {x['path']} | {NAV_LABEL[x['in_nav']]} |")
    section("Absolute links to the published site", r["absolute_links"], "| Page | Links |",
            lambda x: f"| {x['path']} | {x['links']} |")
    section("Pages with a fallback type", r["fallback_types"], "| Page | Type |",
            lambda x: f"| {x['path']} | {x['type']} |")
    section("Metadata", r["metadata"], "| Page | Issue |", lambda x: f"| {x['path']} | {x['issue']} |")
    section("Tags used by a single page", r["single_page_tags"], "| Tag |", lambda x: f"| {x} |")
    section("Tags outside the vocabulary", r["tags_outside_vocabulary"], "| Tag |", lambda x: f"| {x} |")
    return "\n".join(out)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__.split("\n\n")[0])
    parser.add_argument("--docs", default="docs", help="documentation source folder")
    parser.add_argument("--scope", default="", help="subfolder or file to analyse (e.g. docs/devops)")
    parser.add_argument("--config", default=".md-quality.yml", help="configuration file")
    parser.add_argument("--mkdocs", default="mkdocs.yml", help="MkDocs / Zensical configuration (optional)")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown")
    args = parser.parse_args()

    docs = Path(args.docs)
    if not docs.is_dir():
        print(f"folder not found: {docs}", file=sys.stderr)
        return 1
    scope_prefix = args.scope
    if scope_prefix:
        scope_prefix = Path(scope_prefix).resolve().relative_to(docs.resolve()).as_posix()
        scope_prefix = "" if scope_prefix == "." else scope_prefix

    config = load_yaml(Path(args.config))
    mkdocs = load_yaml(Path(args.mkdocs))
    if config.get("vocabulary_listings"):
        config["vocabulary"] = sorted(
            set(config.get("vocabulary") or []) | listings_vocabulary(mkdocs, config["vocabulary_listings"])
        )
    data = analyse(docs.resolve(), config, mkdocs)
    result = report(data, config, scope_prefix)
    if args.format == "json":
        print(json.dumps(result, ensure_ascii=False, indent=2))
    else:
        print(to_markdown(result))
    return 0


if __name__ == "__main__":
    sys.exit(main())
