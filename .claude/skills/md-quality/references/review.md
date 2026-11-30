# Reviewing a set of pages

## Principle

- The review applies an **explicit reference** (`objectives.md`,
  `review-checklist.md`), not gut feeling.
- It **produces a report**; fixes are only applied after approval, in
  consistent batches (one PR per theme or section).
- It targets structure, conciseness, links and consistency, not the author's
  style.
- The report is written in the language of the documentation and of the user.

## Steps

1. **Read the project conventions** (see SKILL.md, "Project conventions").
2. **Define the scope** with the user: a theme, a section, a folder or a list
   of pages. Avoid reviewing a whole site at once; start with a small scope to
   tune the checklist and word limits.
3. **Measure** the scope with `scripts/metrics.py`.
4. **Read each page** and apply the page items of the checklist.
5. **Search for duplicates**: for each notion explained and each tool or
   external resource mentioned in the scope, search (`grep` on the name or
   domain) whether it also appears elsewhere. This is the step that reveals
   most missing links between pages.
6. **Assess the whole** (corpus items of the checklist): splitting or merging
   pages (very short pages under the same section, pages with a fallback
   type), missing pages, links between pages in scope and with the rest of the
   corpus (including home pages of other themes), consistency of types.
7. **Write the report** (format below) and submit it to the user.
8. **Only after approval**, apply the selected batches, then rerun the
   metrics and the project's checks (Markdown linter, link checker, strict
   build if any).

## Report format

```markdown
# Quality review: <scope>

## Summary
<3 to 5 lines: overall state, main issues, estimated effort>

## Metrics
<table from the script, limited to the gaps>

## Findings per page
### <title> (`path`, type)
- [Major] <finding> → <proposal>
- [Minor] <finding> → <proposal>

## Cross-cutting findings
<duplicates between pages, missing links, splitting or merging pages, types to revisit>

## Proposed batches
<ordered batches of fixes, each deliverable in one PR>
```

Levels:

- **Major**: page role not respected, duplicated content, wrong or outdated
  information, page unreachable without the navigation.
- **Minor**: length, missing link, wording, imprecise metadata.

## Points of attention

- Merging or deleting a page breaks published URLs: include the redirects
  (e.g. `redirects` plugin of MkDocs) in the batch.
- Propose to **move** rather than delete: content outside the page's role
  often belongs in another page (existing or to be created).
- Report a missing AI mention on a page written with AI assistance, according
  to the project rule.
- Generated pages and code examples are reviewed with lighter criteria (see
  the checklist).
- If word limits or the checklist prove unsuitable, say so in the report and
  propose adjusting `.md-quality.yml` or the project conventions.
