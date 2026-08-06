# Search Architecture Diagram

Simplified, index-based site search for doc-authored EDS content. **Not** an auto-delivered Adobe.com-scale search.

```
  AUTHORING                    PUBLISH / INDEX                 SERVE / SEARCH
 ───────────                  ─────────────────               ────────────────

 ┌──────────────┐   publish   ┌───────────────────┐
 │ 📄 Google Doc │ ─────────►  │ EDS render +      │
 │  pages        │  (Sidekick) │ helix-query.yaml  │
 └──────────────┘             │  indexer          │
 ┌──────────────┐             │                   │   builds     ┌────────────────────┐
 │ 📊 metadata   │ ─────────►  │ extract: title,   │ ───────────► │ /query-index.json  │
 │  sheet        │             │ description,      │              │ (or /search-index) │
 └──────────────┘             │ category, date,   │              │  cached at edge    │
                              │ keywords          │              └─────────┬──────────┘
                              └───────────────────┘                        │ fetch (cached)
                                                                           ▼
                                                          ┌──────────────────────────────┐
   user query "sustainable design"                        │ 💻 Search block / page        │
   ───────────────────────────────────────────────────►  │  • match + rank               │
                                                          │    title > description > body │
                                                          │  • filter by category facet   │
                                                          │  • paginate / load more       │
                                                          │  • autocomplete (optional)    │
                                                          └───────────────┬───────────────┘
                                                                          ▼
                                                          ┌──────────────────────────────┐
                                                          │ Result cards                  │
                                                          │  [title]                      │
                                                          │  description · category · date│
                                                          │  → /path                      │
                                                          │                               │
                                                          │ No results → empty state +    │
                                                          │   suggested pages/categories  │
                                                          └──────────────────────────────┘

  FRESHNESS: index rebuilds on publish. Unpublished/deleted pages fall out of the
             index automatically → removed from results (see Deliverable 9).

  ANALYTICS: query terms + no-result queries → 🔌 web analytics (not AEM Forms analytics).

  OWNERSHIP: index definition 💻 engineering · indexed metadata 📄📊 authors ·
             search UI 💻 engineering · index content self-updates on publish.
```

## Relevance weighting (simplified)
```
score(page, query) =  3 × titleMatch(page.title, query)
                    +  2 × descMatch(page.description, query)
                    +  1 × bodyOrKeywordMatch(page, query)
                    +  recencyBoost(page.publicationDate)   // optional
```

## Upgrade path (documented, not implied as present)
For a very large catalog or advanced relevance (synonyms, typo tolerance, vector search), integrate a dedicated search service. That is an explicit future integration, outside this POC's index-based approach.
