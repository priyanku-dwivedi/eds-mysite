# Phase 0 — Foundation, Source Mount & Authoring Conventions

> Part of the **Document-Based Authoring POC — Adobe Edge Delivery Services (No AEM Forms)**.
> This document establishes the shared foundation every other deliverable builds on.

---

## Authoring Responsibility Legend
Used consistently across every deliverable in this POC.

| Icon | Where | What lives here |
|------|-------|-----------------|
| 📄 | **Document** (Google Docs) | Page body content — the words, headings, images, links, tables that become blocks |
| 📊 | **Spreadsheet** (Google Sheets) | Structured config — metadata, redirects, feed/query configuration |
| 💻 | **Code repo** (GitHub) | Blocks, styles, section/spacing variants, index definition, `head.html`, `fstab.yaml` |
| 🔧 | **AEM / Sidekick** | Preview, publish, unpublish operations and the version/status they produce |
| 🔌 | **External integration** | Externally hosted forms, Salesforce, third-party search — outside AEM |
| 🚫 | **Not available (no AEM Forms)** | Native form submission and related capabilities requiring an AEM Forms license |

---

## 1. Content Source — Google Workspace

The POC is built on **Google Workspace** as the document-based content source:

- **Pages** are authored as **Google Docs**.
- **Structured configuration** (metadata, redirects) is authored as **Google Sheets**.
- The **AEM Sidekick** browser extension drives **Preview** and **Publish** directly from the doc/sheet.

### How the source is mounted — `fstab.yaml` (💻 code repo)
A single `fstab.yaml` at the repo root maps a Google Drive folder to the site root. Everything inside that Drive folder becomes addressable content.

```yaml
# fstab.yaml  (repository root)
mountpoints:
  /: https://drive.google.com/drive/folders/<DRIVE_FOLDER_ID>
```

- The Drive folder is shared (read access) with the AEM Code Sync / Helix Bot service account.
- Folder tree inside Drive == URL tree on the site.
  - `Drive/newsroom/latest-quarterly-update` → `/newsroom/latest-quarterly-update`
  - `Drive/index` (a doc named `index`) → `/` (site home)
- Google Docs → HTML pages. Google Sheets → JSON (served at `<path>.json`).

> **POC note:** This repository is a clean AEM boilerplate with an empty `content/` directory and no `fstab.yaml` yet. In a live engagement, `fstab.yaml` is committed to the repo and the Drive folder ID is filled in. The authoring artifacts in this POC (the doc/sheet representations under `.migration/poc/`) show *exactly* what an author would type into Google Docs/Sheets so the demonstration is reproducible the moment a Drive folder is connected.

### Sidekick configuration (🔧 AEM / Sidekick + 💻 code repo)
The Sidekick is configured by a small project config so the Preview/Publish buttons target the correct environment:

```json
// tools/sidekick/config.json  (or repo-level config)
{
  "project": "eds-mysite",
  "host": "www.example.com",
  "previewHost": "main--eds-mysite--priyanku-dwivedi.aem.page",
  "liveHost": "main--eds-mysite--priyanku-dwivedi.aem.live"
}
```

Authors install the Sidekick browser extension once and pin the project. From then on, every Doc/Sheet shows **Preview** and **Publish** actions.

---

## 2. Environments & URLs

| Environment | Purpose | Example host |
|-------------|---------|--------------|
| **Author source** | The Google Doc/Sheet itself | `docs.google.com/...` |
| **Preview** (`.aem.page`) | Renders the doc as a page for review; not public | `main--eds-mysite--priyanku-dwivedi.aem.page` |
| **Live** (`.aem.live`) | Published content | `main--eds-mysite--priyanku-dwivedi.aem.live` |
| **Production** | Customer domain via CDN | `www.example.com` |

**Change → visibility flow:** edit Doc → **Preview** (Sidekick) → review on `.aem.page` → **Publish** (Sidekick) → live on `.aem.live` → served on production domain.

---

## 3. Available Blocks (💻 verified in this repo)

| Block | Model | Used in POC for |
|-------|-------|-----------------|
| `hero` | Heading + image (first section) | Article/page hero |
| `cards` | List of cells → `<ul><li>` | Thought-leadership feed cards, related content |
| `columns` | Rows × columns grid | Side-by-side content, image+text |
| `fragment` | Reusable include via path | Shared CTA, promo, disclaimers |
| `header` | Sourced from `nav` doc | Global header/navigation |
| `footer` | Sourced from `footer` doc | Global footer |
| `modal-content` | Content shown in a modal | Optional overlays |

**Default content** (no block) covers: paragraphs, headings (H1–H6), bold/italic/links (rich text), bulleted/numbered lists, standalone images, and button/CTA links. Per the guiding principle, these are used wherever they meet the requirement — a custom block is proposed only when a standard pattern materially fails (see Deliverable 7).

---

## 4. Agreed Document Structure Conventions

These conventions make Google Docs authoring predictable and reviewable.

### Headings & text
- **Title** = Heading 1 (exactly one per page; becomes `<h1>` and default page title).
- **Section headings** = Heading 2/3.
- Body copy = Normal text. **Bold**/*italic*/links are standard rich text.
- Lists use the Docs bullet/number tools (become `<ul>`/`<ol>`).

### Sections
- A **horizontal rule** (`---` / Insert → Horizontal line) marks a **section break**. Each section becomes a `<div>` the code can style independently.
- Section-level styling (background, spacing variant) is set via **Section Metadata** (see below).

### Blocks (tables)
- A **table** whose **first cell (top-left) contains the block name** becomes a block.
  - Row 1, Cell 1 = block name, optionally with a variant in parentheses, e.g. `Cards`, `Columns (center)`, `Hero`.
  - Remaining rows/cells = the block's content per its model.

  ```
  ┌─────────────────────────────┐
  │ Cards                       │   ← block name row
  ├──────────────┬──────────────┤
  │ (image)      │ Card 1 text  │
  ├──────────────┼──────────────┤
  │ (image)      │ Card 2 text  │
  └──────────────┴──────────────┘
  ```

### Section Metadata (spacing / background variants)
A table named **`Section Metadata`** sets properties for the section it sits in:

```
┌────────────────────────────┐
│ Section Metadata           │
├───────────┬────────────────┤
│ Style     │ spacious       │
├───────────┼────────────────┤
│ Style     │ light-bg       │
└───────────┴────────────────┘
```
Only **named, code-defined variants** are offered to authors (see Deliverable 5 / spacing) — never arbitrary CSS.

### Page Metadata
A table named **`Metadata`** at the end of a doc sets page-level metadata (title, description, og:*, etc.). Global defaults live in a shared `metadata` sheet (see Deliverable 2).

---

## 5. Deliverables Index

| # | Deliverable | Folder |
|---|-------------|--------|
| 1 | Sample Google Doc page | `01-sample-page/` |
| 2 | Metadata spreadsheet | `02-metadata/` |
| 3 | Sample newsroom article | `03-newsroom-article/` |
| 4 | Thought-leadership feed example | `04-thought-leadership-feed/` |
| 5 | Global header & footer example | `05-global-header-footer/` |
| 6 | Vanity URL & redirect example | `06-vanity-urls/` |
| 7 | Custom-block decision matrix | `07-decision-matrix/` |
| 8 | Versioning & revert walkthrough | `08-versioning/` |
| 9 | Publishing & unpublishing walkthrough | `09-publishing/` |
| 10 | Non-functional / external-form example | `10-forms/` |
| 11 | Search architecture diagram | `11-search/` |
| 12 | One-hour demo script | `12-demo-script/` |
| 13 | Capabilities requiring AEM Forms / licensed platform | `13-licensing/` |

---

## 6. Hard Constraint Reminder — No AEM Forms License

Nothing in this POC configures, publishes, or implies: Adaptive Forms, the Adaptive Forms Block, AEM Forms submit actions, AEM Forms Salesforce connectors, AEM Forms submission storage / Form Submission Service, server-side workflows, Document of Record, AEM Forms CAPTCHA/bot protection, or AEM Forms analytics/experimentation/personalization. All form content is presented **only** as a non-functional concept, an external CTA link, a labeled static mockup, or a licensing decision point. See Deliverables 10 and 13.
