# Document-Based Authoring POC — Adobe Edge Delivery Services (No AEM Forms)

A complete proof-of-concept demonstrating how business authors create and maintain a newsroom / thought-leadership site using **Google Docs & Google Sheets** with the **AEM Sidekick**, minimizing dependency on a traditional AEM authoring UI while preserving reusable blocks, governance, performance, and publishing controls.

> **Constraint honored throughout:** the customer has AEM Sites / Edge Delivery Services but **no AEM Forms license**. Nothing here configures, publishes, or implies any AEM Forms capability. All form content is non-functional / external. See Deliverables 10 & 13.

## Start here
- **`00-foundation.md`** — content source (Google Workspace), `fstab` mount, Sidekick config, environments, block set, and the document-structure conventions every deliverable relies on. Contains the **Authoring Responsibility Legend**.

## The 13 deliverables
| # | Deliverable | Folder | Use case(s) |
|---|-------------|--------|-------------|
| 1 | Sample Google Doc page | [`01-sample-page/`](01-sample-page/) | 1 |
| 2 | Metadata spreadsheet | [`02-metadata/`](02-metadata/) | 3 |
| 3 | Sample newsroom article | [`03-newsroom-article/`](03-newsroom-article/) | 1 |
| 4 | Thought-leadership feed | [`04-thought-leadership-feed/`](04-thought-leadership-feed/) | 11 |
| 5 | Global header & footer (+ spacing variants) | [`05-global-header-footer/`](05-global-header-footer/) | 12, 13 |
| 6 | Vanity URLs & redirects | [`06-vanity-urls/`](06-vanity-urls/) | 4 |
| 7 | Custom-block decision matrix | [`07-decision-matrix/`](07-decision-matrix/) | 2 |
| 8 | Versioning, revert & scheduling | [`08-versioning/`](08-versioning/) | 7, 8 |
| 9 | Publishing & unpublishing | [`09-publishing/`](09-publishing/) | 5, 6 |
| 10 | Non-functional / external form | [`10-forms/`](10-forms/) | 9, 10 |
| 11 | Search architecture | [`11-search/`](11-search/) | 14 |
| 12 | One-hour demo script | [`12-demo-script/`](12-demo-script/) | all |
| 13 | Capabilities requiring AEM Forms | [`13-licensing/`](13-licensing/) | — |

Diagrams live in [`diagrams/`](diagrams/).

## Code delivered in the repository (💻)
| Path | Purpose |
|------|---------|
| `blocks/feed/feed.js`, `feed.css` | The **one** custom block justified in the decision matrix — a metadata-driven thought-leadership feed reading `/query-index.json`. No external API, no AEM Forms. |
| `styles/styles.css` (spacing variants) | Controlled `spacious` / `compact` / `light-bg` section variants — authors select by name, never raw CSS. |

## Authoring Responsibility Legend
📄 Document · 📊 Spreadsheet · 💻 Code repo · 🔧 AEM/Sidekick · 🔌 External integration · 🚫 Not available (no AEM Forms). Applied in every deliverable.

## Verification status
- `blocks/feed/feed.js` — passes ESLint; behavior verified in-browser (category filter, featured pin, current-page exclusion, de-dup, image optimization, empty state).
- `blocks/feed/feed.css` — passes stylelint.
- `styles/styles.css` spacing-variant additions — introduce no new lint errors (pre-existing boilerplate gradient warnings are unchanged).
- Preview server reachable; site renders. `content/` is intentionally left empty (greenfield authoring — pages come from the connected Google Drive, not hand-authored files).

## How to run the demo
Follow `12-demo-script/README.md`. In a live engagement, connect the Google Drive folder in `fstab.yaml`, install the Sidekick, and the sample docs/sheets (represented here) drive the walkthrough end to end.
