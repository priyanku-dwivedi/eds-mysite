# Deliverable 12 — One-Hour Demo Script

A timed, 60-minute demonstration walking stakeholders through the document-based authoring POC. Each segment maps to a use case and a live/preview moment.

**Audience:** business authors, content ops, marketing, and technical stakeholders.
**Setup before the demo:** connected Google Drive folder, Sidekick installed, preview host reachable, sample docs/sheets in place.

---

## Agenda (60 minutes)

| Time | Segment | Use case | What you show |
|------|---------|----------|---------------|
| 0:00–0:03 | **Intro & scope** | — | The goal: authors maintain content with minimal AEM UI dependency. State up front: **no AEM Forms license** — forms are external/non-functional. |
| 0:03–0:10 | **Document-based page authoring** | 1 | Open the newsroom Google Doc. Show title/eyebrow/headings/image/quote/CTA. **Sidekick → Preview**. Point out doc headings/tables → components. |
| 0:10–0:14 | **Make a live edit** | 1, 5 | Change a stat, add a related card. Preview again — instant. No engineering, no deploy. |
| 0:14–0:19 | **Custom block vs OOTB** | 2 | Walk the decision matrix. Emphasize: only the feed needed a custom block; everything else is standard. |
| 0:19–0:24 | **Thought-leadership feed** | 11 | Show a `Feed` table config on a page → preview → dynamic cards from the index. Add metadata to an article → it appears in the feed. |
| 0:24–0:29 | **Global header & footer** | 12 | Edit the `nav` doc (add "Careers") → preview → appears on every page. One edit, site-wide. |
| 0:29–0:33 | **Metadata authoring** | 3 | Open the `metadata` sheet. Find a page row, change the description, preview → show it in `<head>`. Explain global vs page-specific + no PII. |
| 0:33–0:37 | **Vanity URLs & redirects** | 4 | Open the `redirects` sheet. Show `/insights → /thought-leadership`. Explain path vs vanity vs redirect vs canonical vs external. |
| 0:37–0:41 | **Spacing & presentation variants** | 13 | Add `Style = spacious, light-bg` to a section → preview across desktop/mobile. No raw CSS for authors. |
| 0:41–0:46 | **Publishing, preview→publish, unpublish** | 5, 6 | Reviewer checklist on preview → Publish → validate live URL. Then unpublish + show impact check (nav, feed, redirect). |
| 0:46–0:50 | **Versioning & revert; scheduling** | 7, 8 | Google Docs version history → restore a prior version → publish. Explain the scheduling operating model (checklist + controlled publish; no native scheduler). |
| 0:50–0:55 | **Forms without AEM Forms** | 9, 10 | Show the external-form CTA on a page + the DEMO-ONLY static mockup + the Salesforce boundary diagram. State clearly: native submission out of scope. |
| 0:55–0:58 | **Search architecture** | 14 | Walk the search diagram. Note it's a simplified, index-based approach, not auto Adobe.com search. |
| 0:58–1:00 | **Wrap & licensing note** | 13 | Summarize what's authored where. Hand off the "capabilities requiring AEM Forms" list. Q&A. |

---

## Talking points to reinforce throughout
- **"Authored where?"** — for each feature, name it: 📄 doc / 📊 sheet / 💻 code / 🔧 Sidekick / 🔌 external / 🚫 not available (no AEM Forms).
- **No deploy for content** — document/spreadsheet changes never need engineering.
- **One edit, many pages** — nav/footer/feed/metadata reuse.
- **Forms are external/non-functional** — never presented as an AEM Forms capability.

## Fallback if preview is unavailable
Use the reference artifacts under `.migration/poc/` (e.g. `03-newsroom-article/article.plain.html`, the diagrams, the CSV sheets) to walk the same story statically.
