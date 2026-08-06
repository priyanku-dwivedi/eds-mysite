# Spacing & Presentation Variants (Use Case 13)

How an author adds controlled space between components — **without** exposing unrestricted CSS or arbitrary values.

## The controlled vocabulary (💻 defined in `styles/styles.css`)
Authors choose a `Style` value in a `Section Metadata` table. Only these named variants exist:

| `Style` value | Effect | Defined in |
|---------------|--------|------------|
| `spacious` | Large section margin (80px, 120px ≥900px) | `styles.css` |
| `compact` | Small section margin (16px) | `styles.css` |
| `light-bg` | Light background + padding + rounded corners | `styles.css` |
| `highlight` | Emphasis background | `styles.css` (shipped) |
| `light` | Light background | `styles.css` (shipped) |

Authors combine them by comma: `Style = spacious, light-bg`.

## How an author applies it (📄)
```
┌───────────────────────┐
│ Section Metadata      │
├───────────┬───────────┤
│ Style     │ spacious  │
├───────────┼───────────┤
│ Style     │ light-bg  │
└───────────┴───────────┘
```

## Why this approach (governance)
- **No arbitrary CSS / pixel values** reach authors — only the fixed set above.
- Adding a new spacing behavior = a reviewed 💻 code change (new named variant), never an author free-for-all.
- This is the "adjustable spacing → through style variants" decision from Deliverable 7.

## Behavior across contexts (required coverage)
| Context | Behavior |
|---------|----------|
| **Desktop** | `spacious` = 120px margins; `compact` = 16px; `light-bg` = padded card |
| **Tablet** | `spacious` = 80px (responsive step); layout unchanged |
| **Mobile** | Margins scale down via base responsive rules; no horizontal overflow |
| **Different component combinations** | Applies at the section level, so it works regardless of which blocks the section contains |
| **Empty sections** | An empty section with only `Section Metadata` collapses gracefully (no stray padding beyond the variant) |
| **Long content** | Variants set margin/background only; long content flows normally within the section's max-width |

## Verification
Rendered checks (breakpoints + empty/long content) are performed in Deliverable 11 packaging via the preview server. The variants are defined at `styles/styles.css` under "Controlled spacing variants".
