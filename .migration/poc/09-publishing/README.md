# Deliverable 9 — Publishing & Unpublishing Walkthrough

Covers **use case 5 (preview→publish)** and **use case 6 (unpublishing & deletion)**.

---

## Part A — Preview to Publish (use case 5)

### The flow
1. **Author creates or updates a document** 📄 — edits the Google Doc (or Sheet).
2. **Author previews** 🔧 — Sidekick → **Preview** renders to `…aem.page/<path>`.
3. **Reviewer validates** ✅ on preview:
   - **Layout** — sections/blocks render as intended.
   - **Links** — internal + external links resolve; no 404s.
   - **Metadata** — `<title>`, description, `og:*`, canonical present (View Source / `<head>` check).
   - **Accessibility** — heading order, image `alt`, link text, color contrast, focus order.
   - **Responsive** — desktop / tablet / mobile via resize.
4. **Author publishes** 🔧 — Sidekick → **Publish** promotes to `…aem.live`.
5. **Published URL validated** — load the live URL, re-check links + metadata.
6. **Follow-up change** 📄 — edit the Doc, **Preview**, re-review, **Publish** again.

### Reviewer validation gate (checklist)
- [ ] Layout matches intent on preview
- [ ] All links resolve (internal + external)
- [ ] Metadata present and correct
- [ ] Accessibility checks pass
- [ ] Responsive at 3 breakpoints
- [ ] Only then: Publish

### Change-type clarity (required distinction)
| Change type | Where made | Deploy? | Publish action | Who |
|-------------|-----------|---------|----------------|-----|
| **Document change** | 📄 Google Doc | No | Sidekick Publish the page | Author |
| **Spreadsheet change** | 📊 Google Sheet | No | Sidekick Publish the sheet (+ re-publish affected pages) | Author |
| **Code change** | 💻 GitHub (blocks/CSS/JS) | **Yes** (PR + CI deploy) | Re-publish affected pages if needed | Engineering |
| **Configuration change** | 💻 `fstab.yaml`, variants, index def | **Yes** (PR + deploy) | May require re-publish | Engineering |
| **Content publication** | 🔧 Sidekick | No | The Publish action itself | Author |

Key point: **content changes never require an engineering deploy**; only code/config changes do.

---

## Part B — Unpublishing & Deletion (use case 6)

### Approved process
| Action | How |
|--------|-----|
| **Unpublish a page** | Sidekick → **Unpublish** (removes from `…aem.live`); the Doc still exists in Drive. Reversible by re-publishing. |
| **Delete a page** | Unpublish first, then move/delete the Google Doc from Drive. The URL now 404s unless a redirect is added. |
| **Replace a deleted page with a redirect** | Add a **301** row in the `redirects` sheet from the old path to a relevant destination (Deliverable 6), then publish the sheet. |
| **Prevent broken navigation** | Remove/repoint the item in the `nav` doc (Deliverable 5) and re-publish the nav. |
| **Remove from indexes & feeds** | Page drops from `query-index.json` on unpublish → disappears from the thought-leadership feed and search automatically. Confirm it is gone. |
| **Verify no longer public** | Load the live URL: expect 404 (or the 301 if replaced). Check it is removed from the sitemap and search index. |

### Deletion impact check (run BEFORE deleting)
| Impact area | Check |
|-------------|-------|
| **Internal links** | Search content for links to the page path; update or they will 404. |
| **Navigation** | Is it in the `nav`/`footer` doc? Remove/repoint. |
| **Related-content feeds** | It will drop from the feed on unpublish — confirm no manual `Featured` reference points at it. |
| **Search results** | Confirm removal from the index after unpublish. |
| **External campaigns** | Ads/emails/social pointing here? Add a 301 so paid/earned traffic still lands somewhere useful. |
| **SEO redirects** | Add a 301 to preserve ranking equity; avoid a bare 404 for a ranked URL. |

### Verification that the page is no longer publicly accessible
1. Load the live URL → 404 (or intended 301).
2. Confirm it is absent from `query-index.json`, the feed, and search.
3. Confirm it is dropped from the sitemap.
4. Optionally request re-crawl so search engines de-index it.

## Authoring responsibility
| Item | Where |
|------|-------|
| Content edits | 📄 Doc / 📊 Sheet |
| Preview / publish / unpublish | 🔧 Sidekick |
| Redirects for deleted pages | 📊 `redirects` sheet |
| Nav updates | 📄 `nav` doc |
| Block/CSS behavior | 💻 Code repo |
