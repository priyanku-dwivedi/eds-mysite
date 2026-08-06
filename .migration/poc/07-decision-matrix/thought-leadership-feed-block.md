# Custom Block Analysis — Thought-Leadership Feed

The one requirement where a custom block is justified. Analyzed against every governance dimension.

## Why an out-of-the-box block is insufficient
- The existing `cards` block renders **author-provided** cards typed into a table. It has **no content-selection logic** — an author would have to manually copy every article's title, image, and link into the table and re-edit it whenever an article is added, changed, or retired.
- The feed requirement is **dynamic**: "show the latest N articles in category X, newest first, excluding the current page." That is *query + render*, which no OOTB block provides.
- Rebuilding this by hand in `cards` would be error-prone, always stale, and violate DRY. This is a *material* functional gap, not a cosmetic one — so a custom block is warranted.

## The custom block: `feed` (renders like cards, sourced from the index)
Implemented as a lightweight block that fetches `/query-index.json`, filters/sorts, and renders card markup (reusing card styles).

| Dimension | Detail |
|-----------|--------|
| **Authoring experience** | Author inserts a `Feed` table and sets simple config rows: `Category`, `Count`, `Sort`, `Featured`. No copying of article data. 📄 |
| **Expected document structure** | Table named `Feed`; rows are key/value config (see below). |
| **Content model** | Reads the site **query index** (`/query-index.json` — a 📊 sheet-defined index of published pages with `path`, `title`, `image`, `description`, `category`, `publicationDate`). |
| **Responsive behavior** | Reuses `cards` responsive grid: 1 col mobile, 2 col tablet, 3–4 col desktop. |
| **Accessibility** | Cards are a `<ul>` of links; each card is a single focusable link with descriptive text; images have `alt`; heading hierarchy preserved; empty state announced. |
| **Performance** | One cached JSON fetch; images lazy-loaded + auto-optimized (`createOptimizedPicture`); no per-item requests; renders in the lazy phase so it never blocks LCP. |
| **Governance / ownership** | Block behavior 💻 owned by engineering; feed **config** 📄 owned by authors; the index definition 📊/💻 owned jointly (query-index config in repo, content in sheets). |
| **Reusable across pages?** | **Yes** — any page can drop a `Feed` table with different config. |
| **External API / data source?** | **No** — reads the internal EDS query index only. No external API, no AEM Forms, no third-party dependency. |

## Expected document structure
```
┌─────────────────────────────┐
│ Feed                        │
├───────────┬─────────────────┤
│ Category  │ Newsroom        │
├───────────┼─────────────────┤
│ Count     │ 6               │
├───────────┼─────────────────┤
│ Sort      │ date-desc       │
├───────────┼─────────────────┤
│ Featured  │ /newsroom/latest-quarterly-update │
└───────────┴─────────────────┘
```

## Verdict
**Custom block justified** — it fills a genuine selection+rendering gap that no standard convention or existing block covers, it is reusable, and it introduces no external dependency. Full behavioral spec and index config are in Deliverable 4 (`04-thought-leadership-feed/`).
