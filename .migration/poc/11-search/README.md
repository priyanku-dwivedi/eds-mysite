# Deliverable 11 — Search Architecture

**Use case 14 — Adobe.com-style search example.** A high-level architecture for site search on doc-authored EDS content.

> **Scope statement:** This is a **simplified reference architecture** appropriate for the POC. It does **not** imply that a production Adobe.com-scale search experience is delivered automatically by the document-authoring model. A production search at that scale is a separate build/integration.

See `search-architecture-diagram.md` for the diagram.

## Architecture at a glance
Search is built on the same **query index** mechanism the feed uses: EDS publishes a JSON index of pages; a lightweight client-side (or edge-worker) search reads it, matches queries, and renders result cards.

| Concern | Approach |
|---------|----------|
| **Content indexing** | `helix-query.yaml` generates `/query-index.json` (and optionally a dedicated `/search-index.json`) from published pages on publish. |
| **Searchable fields** | `title`, `description`, `category`, and optionally extracted body text/keywords. |
| **Metadata used for relevance** | `title`, `description`, `category`, `publication-date`, `keywords`. |
| **Title & description weighting** | Title matches weighted highest, then description, then body/keywords. |
| **Filters** | By `category` / taxonomy facets derived from the index. |
| **Taxonomy** | Driven by the `category` metadata field (Deliverable 2). |
| **Autocomplete** | Optional — prefix match over indexed titles; documented as optional, not implied as present by default. |
| **Result cards** | Reuse the card visual language (title, description, category, date, link). |
| **Pagination** | Client-side paging / "load more" over the matched result set. |
| **No-results behavior** | Explicit empty state with suggestions (popular pages / categories). |
| **Deleted or unpublished pages** | Drop out of the index on unpublish → disappear from results automatically (ties to Deliverable 9). |
| **Content freshness** | Results are as fresh as the last publish (index rebuilds on publish). |
| **Search analytics** | Query terms / no-result queries can be logged via the site's web analytics; owned by the analytics team (not AEM Forms analytics). |
| **Ownership of the index** | Index **definition** 💻 engineering; indexed **content/metadata** 📄📊 authors; search UI block 💻 engineering. |

## Why index-based (not a heavy search server) for the POC
- Reuses infrastructure already present (query index) — no new licensed service.
- Fast, cacheable, and self-healing on publish/unpublish.
- Scales to a POC/mid-size site; a very large catalog would warrant a dedicated search service (documented as the upgrade path, not implied here).

## Authoring responsibility
| Item | Where |
|------|-------|
| Index definition | 💻 `helix-query.yaml` |
| Indexed metadata (title/description/category) | 📊 `metadata` sheet / 📄 Doc `Metadata` |
| Search UI (input, results, filters) | 💻 Code repo (search block/page) |
| Analytics of queries | 🔌 Web analytics platform |
| Preview / publish (index refresh) | 🔧 Sidekick |
