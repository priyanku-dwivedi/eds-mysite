# Document Element → Website Component Mapping

How the AEM Edge Delivery rendering pipeline turns the Google Doc into a page. This is the key "how document headings and tables map to website components" artifact.

## The mapping rule set

| In the Google Doc | Becomes in HTML | Component type | Owner |
|-------------------|-----------------|----------------|-------|
| Heading 1 | `<h1>` | Default content — page title | 📄 Author |
| Heading 2–6 | `<h2>`–`<h6>` | Default content — section headings | 📄 Author |
| Normal paragraph | `<p>` | Default content | 📄 Author |
| Bold / italic / link | `<strong>` / `<em>` / `<a>` | Default content (rich text) | 📄 Author |
| Bulleted / numbered list | `<ul>` / `<ol>` | Default content | 📄 Author |
| Standalone image | `<picture><img>` (auto-optimized) | Default content | 📄 Author |
| Link styled as button (last para of a group) | `<a class="button">` | Default CTA | 📄 Author + 💻 button styles |
| Horizontal line (`———`) | new `<div>` section | Section boundary | 📄 Author |
| **Table with block name in first cell** | `<div class="<block>">` | **Block** | 📄 content + 💻 behavior |
| Table named `Section Metadata` | section CSS classes | Section variant | 📄 selects + 💻 defines |
| Table named `Metadata` | `<head>` `<meta>` tags | Page metadata | 📄 + 📊 |

## Applied to the sample doc

```
Google Doc                          Rendered page
──────────────────────────────     ─────────────────────────────────────────
Eyebrow "Newsroom · Q3 2026"   ┐
[H1] title                     ├──► SECTION 1  →  hero visual + <h1> + eyebrow
hero image                     ┘                  (first section auto-treated as hero)

byline + intro paragraph       ───► SECTION 2  →  <p> byline, <p> intro (default content)

[H2] + body + bullet list      ───► SECTION 3  →  <h2>, <p> (rich text), <ul>

[H2] + blockquote              ───► SECTION 4  →  <h2>, <blockquote> (callout)

[H2] + Cards table             ───► SECTION 5  →  <h2> + <div class="cards"> → <ul><li>…
                                                   (3 related-content cards)

Fragment table                 ┐
Section Metadata (spacious,    ├──► SECTION 6  →  <div class="fragment"> pulling
   light-bg)                   ┘                  /fragments/cta-subscribe.plain.html
                                                   wrapped in .section.spacious.light-bg

Metadata table                 ───► <head>: <title>, <meta name="description">,
                                             og:*, article category/author/date
```

## Why these choices (guiding principle applied)

- **Title, headings, intro, body, lists, quote, byline** → all **default content**. No block. A blockquote/callout is standard styled text, not a custom component.
- **Related insights** → `cards` block. It's a repeating, image+link card layout — the existing `cards` block matches exactly, so no new block.
- **Reusable CTA** → `fragment` block pointing at `/fragments/cta-subscribe`. Authored once, reused on every article. No per-page duplication.
- **Spacing** → `Section Metadata` with code-defined `spacious` + `light-bg` variants. No arbitrary CSS exposed.

Result: a complete, realistic article using **zero custom blocks** — exactly the outcome the guiding principle wants.
