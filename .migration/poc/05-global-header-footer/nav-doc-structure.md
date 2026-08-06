# Shared `nav` Doc — Structure

The Google Doc at `/nav` that the `header` block loads. Edited once; applies to every page.

```
[Section 1 — Brand]
  (logo image, linked to /)          ← Logo

———

[Section 2 — Primary navigation]
  • [Insights](/thought-leadership)
  • [Newsroom](/newsroom)
  • [Resources](/resources)
  • [About](/about)                  ← Header navigation
  (a nested list under an item becomes a dropdown/megamenu section)

———

[Section 3 — Tools / utility]
  • [Search](/search)                ← Search entry point
  • [Contact](/contact)              ← Utility navigation
  • [Login](https://portal.example.com)  ← Utility (external)
```

## How the header block interprets it
- **Section 1** → brand/logo (home link).
- **Section 2** → `.nav-sections` — the primary nav; nested lists become expandable sections.
- **Section 3** → `.nav-tools` — utility/search entry.
- On mobile, the block's JS collapses sections behind a hamburger (already implemented in `blocks/header/header.js`).

## Notes
- Links use standard Docs link syntax; internal links are root-relative paths.
- External utility links (e.g. Login portal) are full URLs — clearly external.
- To add/remove a nav item, edit this one doc and publish it (Deliverable 9 flow).
