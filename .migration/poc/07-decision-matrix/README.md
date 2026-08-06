# Deliverable 7 — Custom Block vs Out-of-the-Box Decision Matrix

**Use case 2.** A governance tool that decides, per requirement, whether to use a standard document convention / existing block or to invest in a custom block.

**Guiding principle:** Prefer standard document conventions (text, headings, lists, images, links, CTAs) and existing blocks. Build a custom block *only* when a standard pattern materially fails the requirement — **never** to reproduce an existing standard component.

---

## Decision matrix

| Requirement | Use OOTB component? | Custom block required? | Reason |
|-------------|--------------------|-----------------------|--------|
| Text and headings | **Yes** | No | Standard document structure (H1–H6, paragraphs) is sufficient |
| Image with caption | **Usually** | Only if layout differs materially | Standalone image + caption text; use `columns` if a specific layout is needed |
| CTA | **Usually** | Only for unique behavior | Reuse the standard button/CTA pattern or the `fragment` CTA |
| Thought-leadership feed | Possibly | **Likely** | Requires content selection + rendering logic over an index (see below) |
| Global header/footer | **Shared config** | Possibly | Uses the `header`/`footer` blocks + shared `nav`/`footer` docs — not repeated per page |
| Adjustable spacing | **Usually (style variants)** | Only if authors need new behavior | Prefer controlled `Section Metadata` variants |
| External form link | **Yes** | No | A standard link/CTA to the externally hosted form — no block needed |
| Native form submission | **No** | **Not in this POC** | 🚫 Requires AEM Forms *or* an approved external form platform |

---

## Per-candidate analysis

Full analyses for the two candidates where a custom block may be justified are in:
- `thought-leadership-feed-block.md` — the one clear custom-block candidate.
- `spacing-variant-decision.md` — why spacing is a **variant**, not a custom block.

And for the requirements that must **not** become custom blocks:
- `external-form-link-decision.md` — external form is a link/CTA; native submission is out of scope.

## Summary of outcomes

| Candidate | Verdict |
|-----------|---------|
| Text / headings / lists / rich text | Default content — **no block** |
| Image + caption | Default content (or `columns` for layout) — **no new block** |
| CTA | Standard button or `fragment` — **no new block** |
| Related content | Existing `cards` block — **no new block** |
| **Thought-leadership feed** | **Custom block justified** (`cards`-based feed reading an index) |
| Global header / footer | Existing `header`/`footer` + shared docs — **no new block** |
| Adjustable spacing | `Section Metadata` variant — **no block** |
| External form link | Standard link/CTA — **no block** |
| Native form submission | 🚫 Out of scope (no AEM Forms) — **no block** |

**Net:** across all requested requirements, exactly **one** custom block is justified (the feed). Everything else is standard content, an existing block, or a controlled variant.
