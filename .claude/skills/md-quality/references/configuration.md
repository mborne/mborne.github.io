# Configuration

Conventions expected by `scripts/metrics.py` and project configuration
(`.md-quality.yml`). The quality rules themselves apply to any Markdown page
(see `objectives.md`).

## Expected conventions

The metrics script targets a folder of Markdown pages and uses an MkDocs / Zensical configuration when there is one:

| Item              | Expected                                                                                                                                                        | If missing                                                        |
| ----------------- | --------------------------------------------------------------------------------------------------------------------------------------------------------------- | ----------------------------------------------------------------- |
| Source folder     | Markdown pages under `docs/` (otherwise `--docs` option)                                                                                                        | —                                                                 |
| `mkdocs.yml`      | Read for `nav` (pages outside the menu), `site_url` (absolute links), the `exclude` plugin (ignored pages) and `listings_map` of the `tags` plugin (vocabulary) | Related checks skipped                                            |
| YAML front matter | `---` block at the top of the page                                                                                                                              | Page measured without metadata                                    |
| `type`            | Page type (e.g. `Concept`, `How-to guide`), ideally documented in a typology page                                                                               | Default word limit; reported only if required (`required_fields`) |
| `description`     | Summary of the page                                                                                                                                             | Length checked if present; reported only if required              |
| `tags`            | List of tags                                                                                                                                                    | Tag checks skipped for the page                                   |
| Internal links    | Relative to the `.md` file (or to a folder containing `index.md` / `README.md`)                                                                                 | Absolute links to `site_url` are reported                         |
| Code blocks       | Fenced with `` ``` `` or `~~~`                                                                                                                                  | Indented code is counted as text                                  |

Front matter example:

```yaml
---
type: Concept
description: Principle of abuser stories and how they bring security into the backlog.
tags:
    - Concept
    - Security
---
```

## Metrics

The [scripts/metrics.py](../scripts/metrics.py) script (standalone
[uv](https://docs.astral.sh/uv/) script, `pyyaml` dependency declared in the
file header) measures the pages: length per type (words excluding code
blocks), inbound and outbound links, absolute links to the published site,
fallback types, metadata, single-page or out-of-vocabulary tags.

```bash
uv run .claude/skills/md-quality/scripts/metrics.py --docs docs --scope docs/devops
```

## Project configuration

Project conventions are read from `.md-quality.yml` at the repository root
(all keys are optional):

```yaml
max_words:              # maximum words (excluding code) per type; 0 = no limit
    Concept: 600
    Section: 200
default_max_words: 800  # types without an explicit limit
required_fields:        # required front matter fields (none by default)
    - type
    - description
description:            # description length (characters)
    min: 80
    max: 160
fallback_types:         # fallback types to report (page to reclassify)
    - Document
vocabulary:             # allowed tags (check disabled when empty)
    - Security
vocabulary_listings:    # adds the include lists of named listings in mkdocs.yml
    - tags
exclude:                # globs relative to docs/, in addition to the exclude plugin
    - drafts/*
site_url: https://example.org/  # overrides site_url from mkdocs.yml
```
