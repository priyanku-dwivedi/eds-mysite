# Decision — Adjustable Spacing is a Variant, Not a Custom Block

## Requirement
Authors need to add controlled space between components and occasionally change a section's background.

## Why NOT a custom block
- Spacing/background is a **presentation concern**, not new content or behavior. Wrapping it in a block would create an empty structural block whose only job is styling — an anti-pattern.
- A block per spacing value (e.g. `SpacerLarge`) explodes into many near-identical blocks and still exposes raw values to authors.

## Chosen approach — `Section Metadata` style variants (💻 defined, 📄 selected)
Authors set a `Style` in the `Section Metadata` table; the code defines a **fixed, named set** of variants. Authors never type CSS or arbitrary pixel values.

| Variant (author types) | Effect (code-defined) |
|------------------------|-----------------------|
| `spacious` | Larger top/bottom section margin |
| `compact` | Reduced section margin |
| `light-bg` | Light background + padding + rounded corners |
| `highlight` | Emphasis background |

## Why this satisfies the governance goal
- **No unrestricted CSS** reaches authors — only a controlled vocabulary.
- New spacing behavior = a 💻 code change (new named variant), reviewed and versioned — not an author free-for-all.
- Behaves predictably across desktop/tablet/mobile because the values are defined once in `styles.css` with responsive rules (see Deliverable 5 spacing section).

## Verdict
**No custom block.** Use controlled `Section Metadata` variants. This is the "adjustable spacing → usually through style variants" row of the matrix.
