# Deliverable 4 — Thought-Leadership Feed

**Use case 11.** How one page displays content authored on other pages. This is the customer's primary reuse example.

## Classification
| Model | Applies? |
|-------|----------|
| Manually curated list | Partially — the `Featured` config lets an author pin one item |
| **Query based on metadata** | ✅ **Primary model** — reads `/query-index.json` filtered by `category`, sorted by `publicationDate` |
| Reusable content fragment | No (fragments are for shared static content like the CTA) |
| Code-defined listing | No (config is author-driven, not hardcoded) |
| External API-driven | ❌ **No** — internal index only; no external API, no AEM Forms |

**Simplest model that meets the requirement:** a metadata-driven query with an optional pinned feature. Implemented as the `feed` custom block (`blocks/feed/`), the one custom block justified in Deliverable 7.

## How it works
1. Articles are published; each carries `category` + `publication-date` metadata (Deliverable 2).
2. EDS builds `/query-index.json` from `helix-query.yaml` (see `query-index-config.md`).
3. An author drops a `Feed` table on any page with simple config.
4. The `feed` block fetches the index, filters/sorts/dedupes, and renders cards.

## Author configuration (📄 in a Google Doc)
```
┌─────────────────────────────────────────────┐
│ Feed                                        │
├───────────┬─────────────────────────────────┤
│ Category  │ Newsroom                        │
├───────────┼─────────────────────────────────┤
│ Count     │ 6                               │
├───────────┼─────────────────────────────────┤
│ Sort      │ date-desc                       │
├───────────┼─────────────────────────────────┤
│ Featured  │ /newsroom/latest-quarterly-update │
└───────────┴─────────────────────────────────┘
```

## Behavior specification (required coverage)
| Aspect | Behavior |
|--------|----------|
| **Source content type** | Published pages under `/newsroom/**`, `/insights/**` |
| **Required metadata** | `title`, `description`, `image`, `category`, `publication-date` |
| **Category / taxonomy** | `category` metadata field drives filtering |
| **Selection rules** | Match `Category`; exclude the current page; de-duplicate by path |
| **Manual vs automatic** | Automatic query, with **optional** manual `Featured` pin |
| **Number of items** | `Count` config (default 6) |
| **Sort order** | `date-desc` (default), `date-asc`, or `title` |
| **Featured item behavior** | If set and present, floats to the top and renders full-width |
| **Empty-state behavior** | Shows "No articles to show yet. Check back soon." (`feed-empty`) |
| **Duplicate-content prevention** | De-dupe by `path`; current page always excluded |
| **Pagination / load more** | Capped at `Count` in this POC; "load more" is a documented future enhancement (not implied as present) |
| **Authoring & maintenance** | 📄 author sets config + maintains article metadata; 💻 engineering owns block behavior + index def |

## Responsive & accessibility & performance
- **Responsive:** 1 col mobile → 2 col ≥600px → 3 col ≥900px; featured item full-width ≥600px.
- **Accessibility:** each card is a single focusable link with an `<h3>` title; images carry `alt`; empty state is real text.
- **Performance:** one cached JSON fetch; images lazy-loaded + auto-optimized; renders in the lazy phase (never blocks LCP).

## Empty / freshness notes
- Unpublished/deleted pages drop out of `/query-index.json` automatically, so the feed self-heals (ties to Deliverable 9 impact check).
- Feed freshness = index freshness, which updates on publish.

## Authoring responsibility
| Item | Where |
|------|-------|
| Feed placement + config | 📄 Document (`Feed` table) |
| Article metadata (category/date/image) | 📊 `metadata` sheet / 📄 Doc `Metadata` |
| Index definition (`helix-query.yaml`) | 💻 Code repo |
| `feed` block behavior + styles | 💻 Code repo (`blocks/feed/`) |
| Preview / publish | 🔧 Sidekick |
