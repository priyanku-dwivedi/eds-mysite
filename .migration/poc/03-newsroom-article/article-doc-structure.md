# Newsroom Article — Google Doc Structure

The Google Doc `newsroom/latest-quarterly-update` that produces `article.plain.html`. This is the same pattern specified in Deliverable 1 (`01-sample-page/sample-doc-structure.md`), presented here as the concrete newsroom sample. See that file for the full ASCII layout.

## Section-by-section

1. **Hero section** — eyebrow line `Newsroom · Q3 2026`, Heading 1 title, hero image, byline `By Jordan Rivera · Published August 6, 2026`, intro paragraph.
2. **Initiatives section** — Heading 2, rich-text paragraph (bold + internal link), bulleted list.
3. **Quote section** — Heading 2, blockquote with attribution.
4. **Related insights section** — Heading 2, `Cards` table (3 cards, image + link each).
5. **CTA section** — `Fragment` table → `/fragments/cta-subscribe`, with a `Section Metadata` table setting `spacious, light-bg`.
6. **Page `Metadata` table** — Title, Description, Category=Newsroom, Author=Jordan Rivera, Publication Date=2026-08-06, Image.

## Verification against the structure spec
| Required | In article.plain.html |
|----------|----------------------|
| Eyebrow / category | `<p>Newsroom · Q3 2026</p>` |
| Title | `<h1>` |
| Hero image | `<picture>` in first section |
| Author + publication date | byline `<p>` + `Metadata` rows |
| Intro | `<p>` after byline |
| Headings | three `<h2>` |
| Rich text + links | `<strong>`, `<a href>` |
| List | `<ul>` |
| Quote / callout | `<blockquote>` |
| Related content | `<div class="cards">` |
| Reusable CTA | `<div class="fragment">` → `/fragments/cta-subscribe` |
| Configurable spacing | `section-metadata` → `spacious, light-bg` |

Zero custom blocks. Everything is default content + existing `cards`/`fragment` blocks + a section variant.
