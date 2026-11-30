# Quality objectives

Generic objectives for Markdown documentation pages; project conventions
(types, word limits, vocabulary) refine or replace them.

- **Page rules** (sections 1 to 5) apply to a single Markdown file, whatever
  the tool rendering it (GitHub, MkDocs, Zensical, Docusaurus, mdBook...).
- **Corpus rules** (sections 6 to 9) apply to a set of pages: a `docs/`
  folder, a section, a site.

Tool-specific mechanisms (navigation file, link checker, tag plugin) are only
examples.

## Page rules

### 1. One page, one role (separation of concerns)

Each page has **one type** that defines what it contains and what it delegates
to other pages. The roles below are inspired by
[Diátaxis](https://diataxis.fr/) (Concept = Explanation); their names are
indicative and the project maps its own `type` values to them.

| Role                 | Contains                                          | Links to                           |
| -------------------- | ------------------------------------------------- | ---------------------------------- |
| Concept              | Definition, stakes, how it works, short examples  | How-to guides, tool pages          |
| Tutorial             | Guided learning path with a working end result    | Concepts met along the way         |
| How-to guide         | Prerequisites, steps, verification                | Concept (for the "why"), tool page |
| Reference            | Exhaustive, factual description (options, API...) | Concepts, guides using it          |
| Tool page            | Overview, installation, common usages, resources  | Concepts and guides using the tool |
| Overview (panorama)  | Commented selection, selection criteria           | Detailed tool and concept pages    |
| Best practices       | Justified recommendations                         | Concepts, implementation guides    |
| Section / theme home | Short introduction, links to pages                | The pages of the section           |

Signs of a role not respected:

- a concept that walks through a step-by-step procedure;
- a guide that lengthily re-explains a notion covered elsewhere;
- a tutorial without a verifiable end result, or a reference that explains
  instead of describing;
- a tool page that turns into a tutorial or copies the official
  documentation;
- an overview listing items without selection criteria;
- a best practice stated without justification;
- a section home page carrying substantive content;
- a page mixing lasting principles and dated commands.

### 2. Metadata

Each page declares its metadata according to the schema defined by the
project (see section 6), usually in a YAML front matter:

- `type`: role of the page (see section 1); a fallback type (e.g. `Document`)
  calls for reclassification;
- `description`: one or two sentences summarising what the page brings,
  usable as a search result or link preview (length set by the project);
- `tags`: from the controlled vocabulary;
- other fields required by the project (e.g. author, date of last review,
  status, AI mention).

The metadata match the actual content of the page and are updated with it.

When the project uses no front matter (e.g. a repository of READMEs), the
role is inferred from the file and its place (a README presents its folder)
and the first sentence acts as the description; the other page rules still
apply.

### 3. Conciseness

- Length depends on the role: the project sets a word limit per type.
  Beyond that, consider splitting the page.
- The page starts with what it brings: first sentence or summary consistent
  with the `description`.
- The target reader and the prerequisites are clear (stated or linked),
  especially for guides and tutorials.
- Remove repetitions, empty introductions and generalities with no value for
  the reader.
- Prefer lists and tables to paragraphs for enumerations and comparisons.
- Do not paraphrase a tool's official documentation: keep what is useful to
  the readers and link to the source.

### 4. Structure and links

- The title (H1) describes the subject of the page.
- Headings follow a hierarchy without skipped levels; images have an
  alternative text.
- Links to other pages are **relative** (to the `.md` file), not absolute to
  a published URL, so they work in the repository and on the site.
- Link texts are explicit (no "here", "this link").
- "Resources" sections follow the project format.

### 5. Freshness and reliability

- Commands and code examples are tested, or sourced with a link to the
  official documentation.
- Time-sensitive information (versions, project status) is dated or links to
  an authoritative source.
- Dead or redirected external links are fixed.
- Content written with AI assistance carries the mention required by the
  project.

## Corpus rules

### 6. Defined metadata

The project defines its metadata schema in one documented place (e.g.
`CONTRIBUTING.md`, a typology page, `.md-quality.yml` for the checkable
part):

- the **typology**: list of types, role of each (mapped to section 1),
  word limit, fallback type;
- the **fields**: required and optional fields, format and length of the
  `description`;
- the **tag vocabulary**: allowed tags and their meaning, rule for adding a
  new tag;
- how metadata are used (navigation, tag indexes, search, previews), which
  explains why they must be filled.

### 7. No duplication

- A notion is **explained in a single place**: its Concept page, or failing
  that the page whose role matches the notion. Other pages summarise it in
  one sentence and link to it.
- A tool or resource mentioned on several pages is linked between them (or
  to the tool page) rather than described again on each.

### 8. Links between pages and navigation

- Each page has **at least one inbound link in the text** of another page
  (navigation and tag indexes are not enough). Exceptions: the home page and
  generated pages.
- Each page has **at least one outbound link** to a related page (parent
  notion, page of a mentioned tool, sibling page).
- A tool or notion that has its own page is linked to that page rather than
  to an external site.
- Internal links resolve to an existing page and anchor (link checker, e.g.
  `lychee`, `markdown-link-check`, `mkdocs build --strict`).
- When the site has an explicit navigation (e.g. `nav` in `mkdocs.yml`,
  `SUMMARY.md`, `sidebars.js`), each page is in it unless deliberately left
  out.

### 9. Consistency

- The title of a page is consistent with its navigation entry and the links
  pointing to it.
- Types are used consistently: comparable pages have the same type.
- A tag used by a single page is justified (e.g. growing section) or removed
  or generalised.
- The same term designates the same notion throughout the corpus (glossary if
  any).
