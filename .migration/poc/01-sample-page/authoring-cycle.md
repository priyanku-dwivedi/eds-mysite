# Complete Authoring Cycle — Create → Preview → Publish → Edit → Republish

The full lifecycle for the sample page, step by step, with the responsibility icon for each action.

## Step 1 — Create the document 📄
1. In the connected Google Drive, open the `newsroom/` folder.
2. **New → Google Docs**, name it `latest-quarterly-update`.
   - The file name becomes the URL slug: `/newsroom/latest-quarterly-update`.
   - Use lowercase, hyphenated names (no spaces, no special characters).

## Step 2 — Apply the agreed document structure 📄
1. Type the **eyebrow** line, then set the title line to **Heading 1**.
2. Insert the **hero image** (Insert → Image → Upload/Drive).
3. Add the **byline** and **intro** paragraph.
4. Add **Heading 2** sections, body copy, a **bulleted list**, and a **blockquote**.
5. Insert a **table** with `Cards` in the top-left cell for related content; fill image + link cells.
6. Insert a **`Fragment`** table pointing at `/fragments/cta-subscribe`.
7. Add a **`Section Metadata`** table (`spacious`, `light-bg`) for the CTA section.
8. Add a **`Metadata`** table at the end (Title, Description, Category, Author, Publication Date, Image).
9. Use **horizontal lines** (`———`) between sections.

> Convention reference: `.migration/poc/00-foundation.md` §4.

## Step 3 — Preview the page 🔧
1. With the Doc open, click the **Sidekick → Preview**.
2. Sidekick renders the page at the preview host:
   `https://main--eds-mysite--priyanku-dwivedi.aem.page/newsroom/latest-quarterly-update`
3. Verify:
   - `[H1]` is the page title; hero image displays in the first section.
   - The `Cards` table rendered as three related-content cards.
   - The `Fragment` pulled in the subscribe CTA.
   - The CTA section shows the `spacious` + `light-bg` spacing/background.
   - `<head>` has the correct `<title>` and description (View Source or the metadata check in Deliverable 2).

## Step 4 — Identify heading/table → component mapping ✅
Confirm against `element-to-component-map.md`:
- Headings → `<h1>`/`<h2>` default content.
- `Cards` table → `cards` block.
- `Fragment` table → included fragment.
- `Section Metadata` → section variant classes.
This is the reviewer's checklist that the doc structure produced the intended components.

## Step 5 — Publish the page 🔧
1. After preview approval, click **Sidekick → Publish**.
2. The page goes live at:
   `https://main--eds-mysite--priyanku-dwivedi.aem.live/newsroom/latest-quarterly-update`
3. Validate the **published URL** loads, links work, and metadata is present.

## Step 6 — Make a small content change 📄
Example: fix a stat in the intro ("40%" → "42%") and add one related card.
1. Edit the Google Doc directly.
2. Add a 4th row to the `Cards` table.

## Step 7 — Preview & publish the revision 🔧
1. **Sidekick → Preview** — confirm the corrected stat and the new 4th card.
2. Reviewer re-validates (layout, the new link, metadata unchanged).
3. **Sidekick → Publish** — the revision is live.
4. Google Docs keeps the **version history** of the change (see Deliverable 8 for revert).

---

## What changed vs what didn't (change-type clarity)

| The edit in Step 6 was a… | Requires code deploy? | Requires publish? |
|---------------------------|-----------------------|-------------------|
| **Document change** (stat, extra card) | No | Yes (Sidekick Publish) |
| Spreadsheet change (e.g. metadata) | No | Yes (publish the sheet) |
| Code change (block behavior/CSS) | Yes (PR + deploy) | Re-publish affected pages |
| Config change (`fstab`, variants) | Yes (PR + deploy) | May require re-publish |

The Step 6 edit is a **pure document change** — no engineering involvement, author-owned end to end.
