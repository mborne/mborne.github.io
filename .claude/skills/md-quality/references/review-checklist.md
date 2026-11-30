# Review checklist

Items marked (metric) are provided by `scripts/metrics.py`. For a single page,
apply the page items; for a set of pages, apply both.

## Page

### Role

- [ ] The `type` matches the content (see the roles table in
      `objectives.md`), or the role can be inferred when there is no `type`.
- [ ] The page contains no content belonging to another role (procedure in a
      concept, lecture in a guide, tutorial in a tool page, substance in a
      section home).
- [ ] The type is not a fallback type (metric); otherwise propose an existing
      type, a merge with a neighbouring page or a new type.

### Metadata

- [ ] Front matter present with the fields required by the project (metric),
      or no front matter by project convention.
- [ ] `description` summarises what the page brings, within the project's
      length limits (metric).
- [ ] Tags follow the vocabulary (metric).
- [ ] Metadata up to date with the content.

### Conciseness

- [ ] Length within the type's word limit (metric) or justified overrun.
- [ ] The beginning of the page says what it brings.
- [ ] Target reader and prerequisites clear (guides, tutorials).
- [ ] No repetition or empty introduction.
- [ ] Enumerations and comparisons as lists or tables.
- [ ] No paraphrase of the official documentation beyond what is useful.

### Structure and links

- [ ] The title (H1) describes the subject of the page.
- [ ] Heading hierarchy without skipped levels, images with alternative text.
- [ ] Relative internal links, no absolute link to the published site
      (metric).
- [ ] Explicit link texts.
- [ ] "Resources" section in the project format.

### Freshness

- [ ] Commands and versions up to date or dated.
- [ ] Code examples tested or sourced.
- [ ] No dead or redirected external link.
- [ ] AI mention present if the page was written with AI assistance.

## Corpus

### Defined metadata

- [ ] The typology is documented (types, role, word limit, fallback type)
      and the types used are in it.
- [ ] Required fields, description format and tag vocabulary are documented.
- [ ] `.md-quality.yml` matches the documented conventions.

### Duplication

- [ ] The notions explained are not also explained elsewhere (keyword
      search).
- [ ] The tools and resources mentioned are not also mentioned in other pages
      without links between them (search for the name or domain of each
      external link).

### Links and navigation

- [ ] At least one inbound link from the text of another page (metric),
      except for the home page and generated pages.
- [ ] At least one outbound link to another page (metric).
- [ ] Tools and notions that have a page are linked to it.
- [ ] Internal links and anchors resolve (link checker).
- [ ] Page in the navigation, or deliberately left out (metric, when a
      navigation is configured).

### Consistency

- [ ] Title consistent with the navigation entry and the links pointing to
      the page.
- [ ] Comparable pages have the same type.
- [ ] No unjustified single-page tag (metric).
- [ ] Terminology consistent with the rest of the corpus.

## Pages with lighter criteria

- Generated pages (tag indexes, listings): metadata and introduction only.
- Home pages (site, section, theme): role (short introduction + links), links,
  and **the text of cards and links matches the content of the target pages**
  (announced subjects actually covered, no subject forgotten).
- Code examples (`README.md` of an example folder): role, links to the page
  using them.
