# Deliverable 1 — Sample Google Doc Page

**Use case 1 — Document-based page authoring.** A single thought-leadership / newsroom article authored entirely in a Google Doc, using standard document conventions, and showing the complete create → preview → publish → edit → republish cycle.

Files in this folder:
- `sample-doc-structure.md` — the exact structure an author types into Google Docs (the "source of truth" for the doc).
- `element-to-component-map.md` — how each document element maps to a website component/block.
- `authoring-cycle.md` — the full lifecycle walkthrough.

The rendered page equivalent is delivered as importable HTML at `03-newsroom-article/` (the newsroom article is the concrete rendered sample; this deliverable focuses on the *doc authoring* view of the same pattern).

---

## Authoring-responsibility summary

| Element | Authored where |
|---------|----------------|
| Page body (title, text, images, links, quote, CTA) | 📄 Document |
| Page metadata (description, og:*, canonical) | 📄 Document `Metadata` table + 📊 global `metadata` sheet |
| Blocks used (`hero`, `cards`, `fragment`) | 💻 Code repo (behavior) + 📄 Document (content) |
| Spacing/background variant | 📄 `Section Metadata` table → 💻 code-defined variant |
| Preview / Publish | 🔧 AEM / Sidekick |
| Reusable CTA source | 📄 `fragment` doc, included via `fragment` block |
