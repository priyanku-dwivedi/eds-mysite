# Deliverable 3 — Sample Newsroom Article

**Use case 1 (concrete rendered sample).** A realistic newsroom / thought-leadership article, showing the *rendered* form of the doc-authoring pattern from Deliverable 1.

## Contents
- `article.plain.html` — the rendered HTML EDS produces from the Google Doc (the `.plain.html` fragment the runtime fetches). This is a **reference artifact** showing exactly what the doc becomes; it is **not** written into the site `content/` directory.
- `article-doc-structure.md` — the Google Doc structure that produces it.

## How this is produced in a live engagement
1. Author writes the Google Doc `newsroom/latest-quarterly-update` (structure in `article-doc-structure.md`).
2. **Sidekick → Preview** renders it to `…aem.page/newsroom/latest-quarterly-update`.
3. **Sidekick → Publish** promotes it to `…aem.live`.

The EDS runtime serves the article body as `/newsroom/latest-quarterly-update.plain.html` and wraps it with the block decoration JS + `styles.css`. `article.plain.html` mirrors that body.

> **Why not the bundled import script?** The import script + `run-bulk-import.js` exist to *migrate pages from an existing source website* into doc-authored content. This POC is greenfield authoring with no source site, so the correct rendering path is Sidekick preview/publish from the Doc. The `.plain.html` here is the equivalent reference output for demonstration.

## Element coverage
Eyebrow · H1 · hero image · author + publication date · intro · H2 headings · rich text + links · bulleted list · quote/callout · related-content `cards` · reusable CTA via `fragment` · controlled section spacing · full page metadata.

## Authoring responsibility
| Element | Where |
|---------|-------|
| All body content | 📄 Document |
| `cards`, `fragment` block behavior | 💻 Code repo |
| Section spacing variant | 📄 selects → 💻 defines |
| Metadata | 📄 `Metadata` table + 📊 global sheet |
| Preview / publish | 🔧 Sidekick |
