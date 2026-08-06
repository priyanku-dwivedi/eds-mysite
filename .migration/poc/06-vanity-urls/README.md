# Deliverable 6 — Vanity URLs & Redirects

**Use case 4.** Approach for vanity URLs, redirects, and aliases. `redirects-sheet.csv` represents the Google Sheet named **`redirects`** at the site root, which EDS applies as edge redirects on publish.

## Concept distinctions (required)

| Concept | Definition | Example |
|---------|-----------|---------|
| **Page path** | The real address of a doc-authored page (mirrors the Drive folder tree) | `/newsroom/latest-quarterly-update` |
| **Vanity URL** | A short, memorable, marketing-friendly alias that redirects to a real page | `/insights`, `/newsroom/latest` |
| **Redirect** | The mapping rule (301 permanent / 302 temporary) from one URL to another | `/insights → /thought-leadership` |
| **Canonical URL** | The single authoritative URL for a page (in metadata / `<link rel="canonical">`) — used by search engines | `https://www.example.com/thought-leadership` |
| **External URL** | A URL on a different domain (e.g. an external form or partner site) | `https://forms.example.com/subscribe` |

## Sample set
| Vanity / source | Destination | Type | Meaning |
|-----------------|-------------|------|---------|
| `/insights` | `/thought-leadership` | 301 | Permanent vanity for the hub |
| `/resources` | `/thought-leadership/resources` | 301 | Permanent vanity for resources |
| `/newsroom/latest` | `/newsroom/latest-quarterly-update` | 302 | **Temporary** — repoints each quarter |
| `/thought-leadership` | (self) | 200 | The canonical hub page — no redirect |
| `/old-blog/2024-recap` | `/newsroom/2024-recap` | 301 | Preserved legacy URL after migration |

## Where mappings are maintained
📊 The `redirects` sheet in Google Sheets. On **Publish**, EDS reads it and applies the rules at the edge (CDN), so redirects are fast and do not require code deploys.

## Ownership
| Redirect kind | Owner |
|---------------|-------|
| Editorial/marketing vanities (`/insights`, `/resources`) | editorial-team |
| Newsroom operational (`/newsroom/latest`) | news-team |
| Legacy/migration preservation | news-team + SEO reviewer |

## Duplicate prevention
- **One row per `Source`.** The sheet is the single source of truth; a duplicate `Source` is a review-blocking error.
- Governance: before adding a row, Find (Ctrl/Cmd+F) the `Source` to confirm it does not already exist.
- A vanity URL must not collide with a real **page path** — if a page exists at that path, the page wins and the redirect is dead weight. Check the site tree first.

## How redirects are tested
1. Add/edit the row → **Sidekick → Preview** the `redirects` sheet.
2. On the **preview** host, visit the source URL and confirm it lands on the destination with the expected status (301 vs 302) — check the network tab / `curl -I`.
3. Only then **Publish** the sheet.

## How old URLs are preserved
- Retired/migrated pages keep a **301** from the old path to the new path (e.g. `/old-blog/2024-recap`). This preserves inbound links and SEO equity.
- Never delete a legacy source row while inbound links or campaigns may still use it.

## How a vanity URL is retired
1. Confirm no active campaign, nav item, or inbound link depends on it (impact check — see Deliverable 8).
2. If traffic must be preserved, **repoint** rather than delete (change `Destination`).
3. If truly obsolete, remove the row and Publish; consider a temporary 301 to a relevant page instead of a hard 404.

## Post-publish validation
- After publishing, re-test each changed source URL on the **live** host for correct status + destination.
- Run a link/redirect check across the site (SEO tool or crawler) to catch chains/loops.

## SEO implications reviewed
- **301 vs 302:** use 301 for permanent moves (passes ranking signals), 302 only for genuinely temporary pointers (`/newsroom/latest`).
- Avoid **redirect chains** (A→B→C) and **loops**; point directly to the final destination.
- Ensure the destination's **canonical** matches the destination URL, not the vanity.
- Coordinate vanity retirement with SEO to avoid orphaning ranked URLs.

## Authoring responsibility
| Item | Where |
|------|-------|
| Redirect rules | 📊 `redirects` sheet |
| Canonical URL | 📊 `metadata` sheet / 📄 Doc `Metadata` |
| Edge application of rules | 💻 EDS platform (on publish) |
| Preview / publish | 🔧 Sidekick |
| External destinations | 🔌 External |
