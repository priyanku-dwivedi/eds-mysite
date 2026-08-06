# Google Docs Upload Pack

Ready-to-upload **Word (.docx)** documents for the document-based authoring POC. Upload these to your Google Drive and open each with Google Docs — they convert cleanly into the block-table structure the AEM Sidekick expects.

## Files & where they go in Drive

| File | Drive location → resulting URL | Purpose |
|------|-------------------------------|---------|
| `newsroom-latest-quarterly-update.docx` | `newsroom/latest-quarterly-update` → `/newsroom/latest-quarterly-update` | Sample newsroom article (Deliverables 1 & 3) |
| `insights-circular-materials.docx` | `insights/circular-materials` → `/insights/circular-materials` | Second article — gives the feed something to list |
| `thought-leadership.docx` | `thought-leadership` → `/thought-leadership` | Feed hub page (Deliverable 4) |
| `nav.docx` | `nav` → powers the global header | Global navigation (Deliverable 5) |
| `footer.docx` | `footer` → powers the global footer | Global footer (Deliverable 5) |
| `fragments-cta-subscribe.docx` | `fragments/cta-subscribe` → reusable include | Shared CTA with external form link (Deliverables 1, 10) |

> Keep the Drive **file name** (and folder path) matching the target URL slug — lowercase, hyphenated, no spaces. The file name becomes the page's URL.

## Spreadsheets (already provided as CSV — no conversion needed)
| File | Import as Google Sheet named | Purpose |
|------|------------------------------|---------|
| `../02-metadata/metadata-sheet.csv` | `metadata` | Page metadata (Deliverable 2) |
| `../06-vanity-urls/redirects-sheet.csv` | `redirects` | Vanity URLs & redirects (Deliverable 6) |

In Google Sheets: **File → Import → Upload → Replace current sheet**, or just open the CSV in Drive and save as a Sheet. Name the sheet exactly `metadata` / `redirects`.

## How to upload & convert (Google Docs)
1. In Google Drive, open the target folder (create `newsroom/`, `insights/`, `fragments/` as needed).
2. **New → File upload**, choose the `.docx`.
3. Right-click the uploaded file → **Open with → Google Docs** (this converts it to a native Google Doc).
4. Optional: delete the intermediate `.docx` once converted, keeping the Google Doc.
5. Open the AEM **Sidekick** → **Preview**, then **Publish**.

## Before you preview — two manual touches
These `.docx` files use **text placeholders** for images because images can't be reliably embedded via this offline generator:
- Wherever you see *`[Insert image here: <name>]`* (italic), replace it with a real image: **Insert → Image** in Google Docs.
- In `nav.docx`, replace *`[Insert logo image here, linked to /]`* with your logo image and link it to `/`.

Everything else — headings, body text, links, bullet lists, block tables (Cards, Feed, Fragment, Columns, Section Metadata, Metadata), and section-break rules — is already in place.

## How the block tables read
Each block is a table whose **first row's first cell** is the block name (shaded grey). For example the newsroom article's related-content block:

```
| Cards |                                    |
| [img] | Circular materials, explained (link)|
| [img] | Carbon-aware delivery (link)        |
```

When converted to a Google Doc and previewed via Sidekick, `Cards` → the cards block, `Feed` → the thought-leadership feed, `Fragment` → an include, `Section Metadata` → section spacing/background, `Metadata` → page `<head>` metadata.

## Regenerating
The documents are built by a small, dependency-free generator (Python standard library only):

```bash
python3 tools/build_docs.py
```

Edit `tools/build_docs.py` to change content; `tools/docxgen.py` is the reusable .docx writer. Both are validated to produce well-formed Office Open XML.
