# Deliverable 5 — Global Header & Footer + Spacing Variants

Covers **use case 12 (global headers & footers)** and **use case 13 (spacing & presentation variants)**.

Files:
- `nav-doc-structure.md` — the shared `nav` Google Doc that powers the `header` block.
- `footer-doc-structure.md` — the shared `footer` Google Doc that powers the `footer` block.
- `spacing-variants.md` — controlled spacing/presentation variants.

---

## Global header & footer — the reuse model

Both the `header` and `footer` blocks load their content from a **single shared document** via the fragment mechanism:
- `header` block → loads the `/nav` doc.
- `footer` block → loads the `/footer` doc.

Because every page's header/footer renders from that **one** doc, **editing the nav/footer doc once updates every page** — authors never edit headers/footers per page. Change governance is centralized.

### Coverage
| Element | Where authored | Notes |
|---------|----------------|-------|
| Header navigation | 📄 `nav` doc | Primary nav links |
| Logo | 📄 `nav` doc (brand section) | Image + home link |
| Utility navigation | 📄 `nav` doc (secondary section) | e.g. Contact, Login |
| Search entry point | 📄 `nav` doc (tools section) | Links to the search page (Deliverable 11) |
| Footer navigation | 📄 `footer` doc | Column link groups |
| Legal links | 📄 `footer` doc | Terms, Privacy |
| Social links | 📄 `footer` doc | Icon links |
| Cookie / privacy links | 📄 `footer` doc | Privacy policy, cookie preferences |
| Regional / language variations | 📄 localized `nav`/`footer` docs per locale folder (`/de/nav`, `/fr/nav`) | header block resolves per-locale via metadata |
| Mobile behavior | 💻 `header` block JS (hamburger, sections toggle) | Already implemented in `blocks/header` |
| Change governance | Owned by a designated content owner; PR-free (doc edit) | Reviewed on preview before publish |
| Preview & publication | 🔧 Sidekick — publish the `nav`/`footer` doc, changes propagate site-wide | |

### One-edit-updates-all — the proof
1. Edit `/nav` doc (e.g. add a "Careers" link).
2. **Sidekick → Preview** the nav doc; check any page — the new link appears.
3. **Sidekick → Publish** the nav doc.
4. Every published page now shows "Careers" without editing a single page.

### Regional / language variations
- Locale folders hold localized docs: `/nav` (default), `/de/nav`, `/fr/nav`, etc.
- The `header`/`footer` blocks resolve the correct doc via a `nav`/`footer` metadata path (settable per locale in the `metadata` sheet using path globbing, e.g. `/de/**`).
- Falls back to the default `/nav` and `/footer` when no localized doc exists.

## Authoring responsibility
| Item | Where |
|------|-------|
| Header/footer content | 📄 `nav` + `footer` docs |
| Per-locale variants | 📄 localized docs + 📊 metadata path mapping |
| Header/footer block behavior (incl. mobile) | 💻 Code repo (`blocks/header`, `blocks/footer`) |
| Spacing/presentation variants | 💻 defined in `styles.css` → 📄 selected in `Section Metadata` |
| Preview / publish | 🔧 Sidekick |
