# Sample Google Doc — Structure Specification

This is what an author literally types/places in a **Google Doc** named `latest-quarterly-update` inside the `newsroom/` Drive folder (→ URL `/newsroom/latest-quarterly-update`).

Legend: `[H1]` = Heading 1 style, `[H2]` = Heading 2, `[Normal]` = body text, `———` = horizontal line (section break), tables shown as ASCII.

---

```
[Normal]  Newsroom · Q3 2026            ← Eyebrow / category (small, styled by hero variant)

[H1]      Our Q3 2026 Quarterly Update: Momentum in Sustainable Design

┌───────────────────────────────────────────────┐
│ (Hero image: hero-quarterly.jpg)               │   ← standalone image in first section = hero visual
└───────────────────────────────────────────────┘

[Normal]  By Jordan Rivera · Published August 6, 2026   ← author + publication date (rich text)

[Normal]  This quarter we accelerated our commitment to sustainable design,
          shipping three major initiatives and growing our practitioner
          community by 40%. Here is what changed and why it matters.   ← intro paragraph

———  (section break)

[H2]      The three initiatives that defined the quarter

[Normal]  Body copy with **bold emphasis**, a link to our
          [sustainability report](/resources/sustainability-2026), and inline
          rich text. Standard paragraph — no block needed.

[Normal]  Bulleted list (standard Docs bullets):
            • Circular materials pilot
            • Carbon-aware delivery
            • Open design tokens

———

[H2]      What our team is saying

┌─────────────────────────────────────────────────────────────┐
│ “Sustainability stopped being a project and became the way    │   ← Quote / callout
│  we work.”                                                    │      (styled blockquote —
│  — Alex Chen, Head of Design                                  │       standard block-quote text)
└─────────────────────────────────────────────────────────────┘

———

[H2]      Related insights

┌───────────────────────────────────────────────────────────────────────┐
│ Cards                                                                   │  ← block name row
├──────────────────────────────┬──────────────────────────────────────────┤
│ (image: circular.jpg)        │ [Circular materials, explained](/insights/circular-materials) │
├──────────────────────────────┼──────────────────────────────────────────┤
│ (image: carbon.jpg)          │ [Carbon-aware delivery](/insights/carbon-aware) │
├──────────────────────────────┼──────────────────────────────────────────┤
│ (image: tokens.jpg)          │ [Open design tokens](/insights/design-tokens) │
└──────────────────────────────┴──────────────────────────────────────────┘

———

┌────────────────────────────────────┐
│ Fragment                           │   ← reusable CTA, included from a shared doc
├────────────────────────────────────┤
│ /fragments/cta-subscribe           │
└────────────────────────────────────┘

┌───────────────────────┐
│ Section Metadata      │   ← controlled spacing/background for the CTA section
├───────────┬───────────┤
│ Style     │ spacious  │
├───────────┼───────────┤
│ Style     │ light-bg  │
└───────────┴───────────┘

———

┌───────────────────────────────────────────────────────┐
│ Metadata                                              │   ← page metadata table
├──────────────────┬────────────────────────────────────┤
│ Title            │ Our Q3 2026 Quarterly Update       │
├──────────────────┼────────────────────────────────────┤
│ Description      │ Three initiatives that defined our  │
│                  │ quarter in sustainable design.      │
├──────────────────┼────────────────────────────────────┤
│ Category         │ Newsroom                           │
├──────────────────┼────────────────────────────────────┤
│ Author           │ Jordan Rivera                      │
├──────────────────┼────────────────────────────────────┤
│ Publication Date │ 2026-08-06                         │
├──────────────────┼────────────────────────────────────┤
│ Image            │ /newsroom/media/hero-quarterly.jpg │
└──────────────────┴────────────────────────────────────┘
```

---

## Element inventory (requirement coverage)

| Required element | Present as | Authoring technique |
|------------------|-----------|---------------------|
| Page title | `[H1]` | Heading 1 |
| Eyebrow / category | First `[Normal]` line + `Category` metadata | Styled by hero/section variant |
| Introductory paragraph | `[Normal]` after byline | Standard text |
| Headings | `[H2]` × 3 | Heading 2 |
| Rich text | bold, link, inline | Standard Docs formatting |
| Links | `[text](url)` | Docs link tool |
| Images | hero image + card images | Insert → Image |
| Quote / callout | Block-quote text | Docs quote style / indented text |
| Related-content section | `Cards` block | Table named `Cards` |
| Author & publication date (optional) | byline + `Metadata` rows | Text + metadata |
| Reusable CTA | `Fragment` block → `/fragments/cta-subscribe` | Shared doc include |
| Section with configurable spacing | `Section Metadata` → `spacious`, `light-bg` | Controlled variant |

Every element above uses a **standard document convention or an existing block** — no custom block is introduced for this page.
