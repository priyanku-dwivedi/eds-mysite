# Deliverable 8 — Versioning, Revert & Scheduled Publishing

Covers **use case 7 (versioning & revert)** and **use case 8 (scheduled / time-based publishing)**.

---

## Part A — Versioning & Revert (use case 7)

### The versioning model for document-based content
In doc-based EDS there are **three distinct histories**, and it matters which one is authoritative for what:

| History | Scope | Authoritative for |
|---------|-------|-------------------|
| **Google Docs / Sheets version history** | The source document/sheet | **Content** — the words, tables, metadata. This is the authoritative content history. |
| **AEM publish status** | What is live vs preview | *Which version is currently published*, not the edit history |
| **Code repository (git) history** | Blocks, CSS, JS, config | **Code/config** — block behavior, styles, variants, `fstab` |

Key distinction: **source-document history (Google) is the authoritative record of content changes.** AEM does not keep an independent content edit log the way a traditional AEM author node would — the Doc/Sheet *is* the content system of record. Code history lives in git and is separate.

### How authors identify the current version
- The **live** page (`…aem.live/<path>`) reflects the **last published** version of the Doc.
- The **Doc** shows the latest edited (possibly unpublished) version.
- Google Docs **File → Version history → See version history** lists every named/auto-saved version with author + timestamp.

### How changes are reviewed
- Compare **preview** (`…aem.page`) against **live** (`…aem.live`) to see pending changes.
- Use Google Docs version history to diff what changed and who changed it.

### How a previous version is recovered
1. In the Doc: **File → Version history → See version history**.
2. Select the good prior version → **Restore this version** (or name it first).
3. **Sidekick → Preview** to confirm, then **Publish** to make the restored version live.

### How a bad update is reverted
1. Identify the last-good version in Docs version history.
2. **Restore** it (content revert) — the Doc returns to that state.
3. Preview → Publish. The live page is now the good version again.
4. If the bad change was **code** (a block/CSS regression), revert the git commit / redeploy instead — content revert won't fix a code bug.

### Recording the reason for a revert
- Name the restored version in Docs version history with a reason (e.g. `Revert: wrong Q3 stat — restored 2026-08-06 draft`).
- Log the revert in the team's editorial change log / ticket with: what, why, who, when, and whether content or code.

### Which changes require code repository history
- Block behavior, CSS/spacing variants, JS decoration, `fstab.yaml`, index definitions → **git**. These are reverted via git (PR revert / redeploy), not Docs version history.

---

## Part B — Scheduled / Time-Based Publishing (use case 8)

### The honest capability statement
> **Doc-based AEM Edge Delivery does not provide a built-in, self-executing content scheduler** that flips a page live at a future timestamp purely from the authoring model. This POC does **not** imply that a schedule exists automatically. Below is the **operating model actually supported in the target environment**, plus the alternatives considered.

### Operating model recommended for the newsroom (supported today)
**Controlled manual publication governed by an editorial release checklist**, optionally augmented by **approved automation** via the publish API.

| Requirement | How it is handled |
|-------------|-------------------|
| **Future-dated content** | Author prepares the Doc and sets `publication-date` in metadata. The Doc is drafted/previewed but **not published** until release time. |
| **Publication date & time** | Recorded in the `metadata` sheet (`publication-date`) for display/sort; the *actual* go-live is the Publish action. |
| **Expiration date & time** | `expiration-date` in metadata drives an operational unpublish task (checklist item or scheduled job); the platform does not auto-hide expired content by itself. |
| **Time zone handling** | Store dates as explicit ISO with an agreed editorial time zone (e.g. all times in `UTC` or a named TZ). Document the convention so "9:00" is unambiguous. |
| **Editorial approval before release** | Reviewer sign-off on **preview** is a required checklist gate before anyone publishes. |
| **Manual vs automated publication** | *Manual:* a scheduled editor clicks Publish at release time. *Automated:* an approved job calls the AEM publish/preview **admin API** (`admin.hlx.page`) at the target time to publish the prepared page. |
| **Rollback if scheduled content is incorrect** | Unpublish immediately (Deliverable 9) and/or restore the prior Doc version (Part A). |
| **How scheduled content appears in preview** | Prepared content is fully visible on the **preview** host before release; it is simply not published to live. |
| **How scheduled content enters feeds** | It enters `query-index.json` and the thought-leadership feed **only when published** — so it will not leak into the live feed early. |

### Alternatives considered (and the verdict)
| Option | Fit for this environment |
|--------|--------------------------|
| Editorial release checklist | ✅ **Supported now** — recommended baseline. |
| Controlled manual publication | ✅ **Supported now** — pair with the checklist. |
| Approved automation (publish API job) | ✅ Supported with engineering setup — for true unattended timed release. |
| AEM-managed release workflow | ⚠️ Belongs to author-based AEM, not this doc-based model. |
| External orchestration (CI/cron calling the publish API) | ✅ Supported — a form of approved automation. |

**Identified supported approach for the POC:** editorial release checklist + controlled manual publication, with approved publish-API automation as the upgrade path for unattended timed releases. This is presented as an *operating model*, not an implied native scheduler.

## Authoring responsibility
| Item | Where |
|------|-------|
| Content version history | 📄 Google Docs/Sheets version history (authoritative for content) |
| Code/config version history | 💻 git |
| Publish / unpublish / restore-and-publish | 🔧 Sidekick (+ 💻 publish API for automation) |
| Publication/expiration dates | 📊 `metadata` sheet |
| Scheduling execution | 🔧 manual or 💻 approved automation (no native scheduler) |
