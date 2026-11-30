---
name: md-quality
description: Quality of Markdown documentation pages (docs-as-code — a README, a docs/ folder, an MkDocs / Zensical / Docusaurus site...) — one page = one role according to its type (separation of concerns), metadata defined by the project and filled on each page, conciseness adapted to the type, structure, freshness, and across pages no duplication, links between pages, consistency — with a checklist, a metrics script (length per type, inbound/outbound links, orphan pages, absolute links, metadata, tags) and a review workflow producing a report of ranked findings and batches of fixes, with no change before approval. Use it to write or edit a page according to these objectives, to check a page, to measure or review a section, theme or site, to reduce duplicates or improve links between pages (e.g. « rédige une page sur X », « cette page respecte-t-elle son type ? », « revois la rubrique DevSecOps », « audite le thème IA »), even without naming this skill.
---

# Markdown documentation quality

## Contents

- `references/objectives.md`: quality objectives, split into page rules (role,
  metadata, conciseness, structure, freshness) and corpus rules (defined
  metadata, duplication, links, navigation, consistency).
- `references/review-checklist.md`: checklist (page items, corpus items).
- `references/review.md`: review workflow and report format for a set of
  pages.
- `references/configuration.md`: conventions expected by the metrics script
  and `.md-quality.yml` keys.
- `scripts/metrics.py`: objective metrics for a set of pages.

## Project conventions

Project conventions **take precedence** over the skill defaults. Read those
that exist before applying the reference:

- `AGENT.md` / `CLAUDE.md`, `CONTRIBUTING.md`: writing rules, metadata;
- the typology page if any (e.g. `docs/types/index.md`);
- the site configuration if any (e.g. `mkdocs.yml`: nav, plugins, extensions);
- `.md-quality.yml` at the root: word limits per type, description length,
  required fields, fallback types, tag vocabulary, exclusions (see
  `references/configuration.md`).

Write in the language of the documentation (e.g. French pages stay in
French), whatever the language of this skill.

## Usage

- **Writing a page**: choose the page type from the roles table, fill the
  metadata required by the project (`type`, `description`, `tags`...), check that
  no page already covers the subject (otherwise complete or link it), add at
  least one inbound link from an existing page and outbound links to related
  pages, stay within the type's word limit.
- **Checking a page**: apply the page items of
  `references/review-checklist.md` (and the corpus items if the page belongs
  to a set) and report each gap with a proposed fix.
- **Reviewing a set of pages** (folder, section, theme, site): follow
  `references/review.md`; no change before the user approves the report.

## Metrics

From the repository root:

```bash
uv run .claude/skills/md-quality/scripts/metrics.py --docs docs --scope docs/devsecops
```

- Inbound links are computed over the whole `--docs` folder; the report is
  limited to the scope (`--scope`, whole folder by default).
- Options: `--docs` (source folder, default `docs`), `--config` (default
  `.md-quality.yml`), `--mkdocs` (default `mkdocs.yml`, optional), `--format
  json`.
- Without `mkdocs.yml`, navigation, published-URL and tag-listing checks are
  skipped.
- If the skill is installed elsewhere (e.g. `~/.claude/skills/`), adapt the
  script path.

Metrics guide the review but do not replace reading: a long page may be
justified, a useful link may be missing without the script noticing.
