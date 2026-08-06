# Document-Based Authoring POC — Adobe Edge Delivery Services (No AEM Forms)

## Objective
Demonstrate how business authors create and maintain a newsroom / thought-leadership site using **Google Docs and Google Sheets** with the **AEM Sidekick**, minimizing dependency on a traditional AEM authoring UI while preserving reusable blocks, governance, performance, and publishing controls. Every use case will clearly label what is authored in a **document**, a **spreadsheet**, the **code repository**, controlled through **AEM/Sidekick**, requires an **external integration**, or is **unavailable without AEM Forms**.

## Ground Truth (verified in this environment)
- Repo is a clean AEM boilerplate (doc-based). Available blocks: `hero`, `cards`, `columns`, `header`, `footer`, `fragment`, `modal-content`.
- `content/` is empty — no `fstab.yaml` present yet; source will be Google Workspace.
- No form block exists, consistent with the no-AEM-Forms constraint.
- HTML content must be generated only via the bundled import script + `run-bulk-import.js`, never hand-authored into `content/`.

## Hard Constraint — No AEM Forms License
The POC must NOT configure, publish, or imply: Adaptive Forms, the Adaptive Forms Block, AEM Forms submit actions, AEM Forms Salesforce connectors, AEM Forms submission storage / Form Submission Service, AEM Forms workflows or server-side processing, Document of Record, AEM Forms CAPTCHA/bot protection, or AEM Forms analytics/experimentation/personalization. Forms are presented **only** as a non-functional authoring concept, an external CTA link, a static labeled mockup, or a licensing decision point.

## Guiding Principle
Prefer standard document conventions (text, headings, lists, images, links, CTAs) over custom blocks. A custom block is proposed only when a standard pattern materially fails the requirement — never to reproduce an existing standard component.

---

## Deliverables Map (13 required artifacts → plan sections)
| # | Deliverable | Section |
|---|---|---|
| 1 | Sample Google Doc page | 1 |
| 2 | Metadata spreadsheet | 5 |
| 3 | Sample newsroom article | 2 |
| 4 | Thought-leadership feed example | 9 |
| 5 | Global header & footer example | 10 |
| 6 | Vanity URL & redirect example | 6 |
| 7 | Custom-block decision matrix | 4 |
| 8 | Versioning & revert walkthrough | 7 |
| 9 | Publishing & unpublishing walkthrough | 8 |
| 10 | Non-functional / external-form example | 11 |
| 11 | Search architecture diagram | 12 |
| 12 | One-hour demo script | 13 |
| 13 | Capabilities requiring AEM Forms / licensed platform | 14 |

---

## Checklist

### Phase 0 — Foundation & Source Mount
- [ ] Confirm Google Workspace as content source; document the `fstab.yaml` mount pattern (Drive folder → `/content`) and Sidekick config
- [ ] Verify available blocks in repo (`hero`, `cards`, `columns`, `header`, `footer`, `fragment`, `modal-content`) via block inventory skill
- [ ] Establish the agreed document structure conventions (headings→sections, tables→blocks, section breaks `---`)
- [ ] Create a POC deliverables folder structure under `.migration/poc/` for all written artifacts and diagrams

### Phase 1 — Document-Based Page Authoring (Use Case 1 → Deliverable 1)
- [ ] Draft the sample Google Doc structure spec: title, eyebrow/category, intro, headings, rich text, links, images, quote/callout, related-content, author + publication date, reusable CTA, configurable-spacing section
- [ ] Map each document element → website component (headings/tables → blocks; standard text → default content)
- [ ] Generate the sample page HTML via the bundled import script (NOT hand-authored) and preview it
- [ ] Document the full cycle: create → structure → preview → publish → small edit → re-preview → republish

### Phase 2 — Newsroom Article Sample (Use Case 1 → Deliverable 3)
- [ ] Produce a realistic newsroom / thought-leadership article as a second sample doc + imported page
- [ ] Include eyebrow, author, publication date, quote/callout, related content, and a reusable CTA
- [ ] Preview and verify rendering against the structure spec

### Phase 3 — Custom Block vs OOTB Decision Matrix (Use Case 2 → Deliverable 7)
- [ ] Build the full decision matrix (text/headings, image+caption, CTA, thought-leadership feed, global header/footer, adjustable spacing, external form link, native form submission)
- [ ] For each proposed custom block document: why OOTB insufficient, authoring experience, document structure, content model, responsive behavior, accessibility, performance, governance/ownership, reusability, external API/data-source need
- [ ] Explicitly mark "native form submission" as out of scope (requires AEM Forms) and "external form link" as standard link/CTA

### Phase 4 — Metadata Authoring (Use Case 3 → Deliverable 2)
- [ ] Produce a metadata spreadsheet (`metadata` sheet) with rows: title, description, keywords, OG title, OG description, social image, canonical URL, robots, nav title, breadcrumb title, category, author, publication date, expiration date, content owner
- [ ] Document: how an author finds a page's row, how to update, how it maps to rendered `<head>`, missing-metadata fallbacks, global vs page-specific (path globbing), preview/publish of metadata
- [ ] Note: no PII / sensitive customer data stored in the sheet

### Phase 5 — Vanity URLs & Redirects (Use Case 4 → Deliverable 6)
- [ ] Produce a `redirects` spreadsheet with sample set: `/insights`, `/resources`, `/newsroom/latest`, `/thought-leadership`
- [ ] Document ownership, duplicate prevention, testing, preservation of old URLs, retirement, post-publish validation, SEO review
- [ ] Clearly distinguish: page path vs vanity URL vs redirect vs canonical URL vs external URL

### Phase 6 — Publishing & Workflow (Use Cases 5, 6, 7, 8 → Deliverables 8, 9)
- [ ] Preview→publish walkthrough with reviewer validation gate (layout, links, metadata, a11y, responsive)
- [ ] Explain differences: document vs spreadsheet vs code vs config changes vs content publication
- [ ] Unpublishing & deletion walkthrough incl. impact check (internal links, nav, related-content feeds, search, external campaigns, SEO redirects) and public-inaccessibility verification
- [ ] Versioning & revert walkthrough: current-version identification, review, recovery of prior version, revert of bad update, authoritative history (Google Docs version history vs code history), recording revert reason
- [ ] Scheduled/time-based publishing operating model for newsroom: future-dating, publish/expiry date-time, time zones, editorial approval, manual vs automated, rollback, preview behavior, feed entry — and identify which option is actually supported in the target environment (document the operational alternative rather than implying native scheduling)

### Phase 7 — Forms Without AEM Forms (Use Cases 9, 10 → Deliverable 10)
- [ ] Non-Salesforce scenario: **external CTA link** as primary approach — document form name, business purpose, required fields, privacy-notice location, success/error-state requirements, destination system, data ownership, spam-protection responsibility, accessibility responsibility, analytics responsibility, security & data-retention considerations
- [ ] Salesforce scenario: CTA to a customer-approved Salesforce-hosted form OR a labeled "External Salesforce form" integration boundary + future integration diagram
- [ ] State explicitly: native AEM Forms-to-Salesforce submission is out of scope (no AEM Forms license); list external validation items (auth, CORS/embedding, privacy, consent, CAPTCHA, lead ownership, error handling, analytics, a11y, field mapping)
- [ ] Do NOT implement any AEM backend / custom submission endpoint workaround

### Phase 8 — Dynamic Content Reuse (Use Cases 11, 12, 13 → Deliverables 4, 5)
- [ ] Thought-leadership feed: build using an index/query approach over article metadata (prefer simplest model). Document source content type, required metadata, category/taxonomy, selection rules, manual vs automatic, item count, sort order, featured behavior, empty state, duplicate prevention, pagination/load-more, ownership — and classify the feed (curated list / metadata query / fragment / code listing / external API)
- [ ] Global header & footer example using `header`/`footer` blocks sourced from a `nav` + `footer` document/fragment: header nav, logo, utility nav, search entry, footer nav, legal, social, cookie/privacy links, regional/language variations, mobile behavior, change governance, preview/publish — proving one edit updates all pages
- [ ] Spacing & presentation variants: demonstrate controlled section/spacing variants (no arbitrary CSS exposed to authors) across desktop/tablet/mobile, component combinations, empty sections, long content

### Phase 9 — Search Architecture (Use Case 14 → Deliverable 11)
- [ ] Produce a high-level search architecture diagram + narrative: content indexing (JSON index via query-index.json), searchable fields, relevance metadata, title/description weighting, filters, taxonomy, autocomplete, result cards, pagination, no-results behavior, handling deleted/unpublished pages, content freshness, analytics, index ownership
- [ ] State clearly that this is a simplified example, not an automatically-delivered production Adobe.com search

### Phase 10 — Demo Script & Licensing Summary (Deliverables 12, 13)
- [ ] Write a one-hour demo script (timed agenda mapping each use case to a live/preview moment)
- [ ] Produce the list of capabilities that would require AEM Forms or another licensed platform (native submission, submit actions, submission storage, Document of Record, AEM Forms CAPTCHA, AEM Forms analytics/experimentation, server-side workflows, native Salesforce connector)

### Phase 11 — Verification & Packaging
- [ ] Preview every generated sample page and verify rendering (snapshot/evaluate, screenshots only if pixel-level QA needed)
- [ ] Cross-check the "authored where" labeling (document / spreadsheet / code / AEM-Sidekick / external / not-available) is present in every use case
- [ ] Assemble all 13 deliverables into the POC package folder with an index README
- [ ] Final review pass: confirm no AEM Forms capability is configured, published, or implied anywhere

---

## Authoring Responsibility Legend (applied to every use case)
- 📄 **Document** (Google Docs) — page body content
- 📊 **Spreadsheet** (Google Sheets) — metadata, redirects, feed config
- 💻 **Code repo** — blocks, styles, variants, index config
- 🔧 **AEM / Sidekick** — preview, publish, unpublish
- 🔌 **External integration** — hosted forms, Salesforce, 3rd-party search
- 🚫 **Not available (no AEM Forms)** — native submission & related capabilities

## Key Risks & Notes
- **Scheduled publishing**: EDS doc-based authoring has no native scheduler; the POC will present the supported operational alternative (editorial release checklist + controlled/approved automation) rather than implying native scheduling.
- **Forms**: strictly non-functional/external; no backend workaround.
- **Content generation**: all sample pages produced via the bundled import script — never hand-written into `content/`.

> **Execution requires Execute mode.** This plan is ready; approving it will switch out of plan mode so the sample docs, spreadsheets, imported pages, matrices, walkthroughs, diagram, and demo script can be produced and previewed.
