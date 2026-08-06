# Deliverable 2 — Metadata Spreadsheet

**Use case 3 — Metadata authoring.** Page metadata maintained through a Google Sheet (with per-page overrides available via a Doc `Metadata` table). `metadata-sheet.csv` is the reproducible representation of the Google Sheet named **`metadata`** at the site root (`/metadata.json` when published).

## The sheet at a glance
Each **row = one URL pattern**; each **column = one metadata field**. The first data row `/**` holds **global defaults**; more specific paths override.

| Field | Maps to rendered page |
|-------|----------------------|
| `title` | `<title>` and `og:title` fallback |
| `description` | `<meta name="description">` + `og:description` fallback |
| `keywords` | `<meta name="keywords">` (if used) |
| `og:title` / `og:description` | Open Graph tags for social sharing |
| `image` | `og:image` / social share image |
| `canonical` | `<link rel="canonical">` |
| `robots` | `<meta name="robots">` (e.g. `index follow`, `noindex nofollow`) |
| `nav-title` | Short title used in navigation |
| `breadcrumb-title` | Title used in breadcrumbs |
| `category` | Taxonomy / feed filtering (`article:section`) |
| `author` | `article:author` / byline data |
| `publication-date` | `article:published_time` / feed sort |
| `expiration-date` | Operational expiry signal (see Deliverable 8 scheduling) |
| `content-owner` | Internal governance only — **not rendered** |

## How an author finds a page's metadata row
1. Open the `metadata` Google Sheet.
2. Use **Find** (Ctrl/Cmd+F) on the page's `URL` (e.g. `/newsroom/latest-quarterly-update`).
3. That row is the page's metadata. If no matching row exists, the nearest matching pattern (e.g. `/newsroom/**` or the global `/**`) applies.

## How metadata is updated
- Edit the cell in the `metadata` sheet, **or** override a single field on one page via that Doc's `Metadata` table (page-level wins over sheet).
- **Preview/Publish the sheet** with Sidekick (a sheet publishes just like a doc). Then re-publish affected pages so they pick up changes.

## How metadata maps to the rendered page
On render, EDS resolves metadata in this precedence order:
1. The page's own Doc `Metadata` table (most specific).
2. The most specific matching row in the `metadata` sheet.
3. The global `/**` defaults row.
4. Built-in fallbacks (title from `<h1>`, etc.).

The resolved values are injected into `<head>` as `<title>`, `<meta>`, `og:*`, and `<link rel="canonical">`.

## How missing metadata is handled
- **No description** → falls back to the global `/**` default, else omitted.
- **No title** → falls back to the page `<h1>`.
- **No image** → falls back to `/default-social.jpg` from the `/**` row.
- **No robots** → defaults to `index follow` from `/**`.
This is why the `/**` row exists: it guarantees no page ships with empty critical metadata.

## Global vs page-specific
| Scope | Where | Example |
|-------|-------|---------|
| **Global** | `/**` row + broad patterns (`/newsroom/**`) | default social image, default robots |
| **Page-specific** | exact URL row or Doc `Metadata` table | this article's title, description, author |

Path globbing (`/**`, `/newsroom/**`) lets you set defaults per section without editing every page.

## Preview & publish of metadata changes
1. Edit the `metadata` sheet.
2. **Sidekick → Preview** the sheet; verify on a preview page (`View Source` → check `<head>`, or the Playwright `<head>` check).
3. **Sidekick → Publish** the sheet, then re-publish the affected page(s).

## Data governance
- 🚫 **No PII or sensitive customer data** is stored in the metadata sheet. `content-owner` holds an internal **team** label, never a personal email or personal data.
- `content-owner` is for governance only and is **not** rendered to the page.

## Authoring responsibility
| Item | Where |
|------|-------|
| Global defaults, per-section defaults | 📊 `metadata` sheet |
| Page-specific overrides | 📄 Doc `Metadata` table |
| Field → `<head>` mapping behavior | 💻 Code repo (`scripts.js` / metadata handling) |
| Preview / publish | 🔧 Sidekick |
