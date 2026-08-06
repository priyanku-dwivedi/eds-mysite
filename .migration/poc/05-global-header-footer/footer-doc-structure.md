# Shared `footer` Doc — Structure

The Google Doc at `/footer` that the `footer` block loads. Edited once; applies to every page.

```
[Section 1 — Footer navigation columns]
  ┌──────────────┬──────────────┬──────────────┐
  │ Columns                                     │  ← uses columns block for link groups
  ├──────────────┼──────────────┼──────────────┤
  │ Company      │ Content      │ Support      │
  │ • [About]    │ • [Insights] │ • [Contact]  │
  │ • [Careers]  │ • [Newsroom] │ • [Help]     │
  │ • [Press]    │ • [Resources]│ • [Status]   │
  └──────────────┴──────────────┴──────────────┘

———

[Section 2 — Social links]
  • [LinkedIn](https://linkedin.com/company/example)
  • [YouTube](https://youtube.com/@example)
  • [X](https://x.com/example)          ← Social links (external)

———

[Section 3 — Legal & privacy]
  © 2026 Example Co. · [Terms](/legal/terms) · [Privacy](/legal/privacy) ·
  [Cookie preferences](/legal/cookies)   ← Legal + cookie/privacy links
```

## How the footer block interprets it
- The `footer` block loads this doc as a fragment and renders it verbatim within the footer region.
- Link groups use the `columns` block for a clean multi-column layout.
- Social + legal are standard link lists.

## Notes
- Cookie preferences link can point to the consent manager (external or on-page).
- Regional variants live at `/de/footer`, `/fr/footer`, etc., resolved per locale.
- One edit here updates the footer on every page.
