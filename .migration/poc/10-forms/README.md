# Deliverable 10 — Forms Without AEM Forms (Non-Functional / External)

Covers **use case 9 (non-Salesforce form scenario)** and **use case 10 (Salesforce-integrated scenario)**.

> **Hard constraint.** The customer has AEM Sites / Edge Delivery Services but **no AEM Forms license**. This POC does **not** build a live AEM form and does **not** configure, publish, or imply: Adaptive Forms, the Adaptive Forms Block, AEM Forms submit actions, AEM Forms submission storage / Form Submission Service, AEM Forms Salesforce connectors, server-side workflows, Document of Record, AEM Forms CAPTCHA/bot protection, or AEM Forms analytics/experimentation/personalization. **No AEM backend or custom submission endpoint is implemented as a workaround.**

The chosen primary approach (per stakeholder decision) is an **external CTA link** to a customer-approved externally hosted form. A labeled static mockup and an integration-boundary diagram are provided as supporting artifacts.

Files:
- `non-salesforce-external-cta.md` — use case 9 (primary: external CTA link).
- `salesforce-boundary.md` — use case 10 (external boundary + future path).
- `static-mockup.html` — a clearly-labeled **DEMO ONLY** static form layout (non-functional).

---

## What is / isn't provided

| Item | Status |
|------|--------|
| CTA/link to an externally hosted form | ✅ Provided (primary) |
| Static, clearly-labeled non-functional form mockup | ✅ Provided (`static-mockup.html`) |
| Integration-boundary diagram for a future Salesforce form | ✅ Provided (`../diagrams/salesforce-integration-boundary.md`) |
| Live AEM form / Adaptive Form | 🚫 Not built — no AEM Forms license |
| Native submission processing / storage | 🚫 Out of scope |
| Native AEM Forms → Salesforce connector | 🚫 Out of scope |
| Any AEM backend / custom submission endpoint | 🚫 Not implemented (would require separate licensing, security & architecture review) |

## Authoring responsibility
| Item | Where |
|------|-------|
| CTA link to external form | 📄 Document (standard link/CTA) |
| The form itself + submission handling | 🔌 External platform (Marketo/Salesforce/other) |
| Native AEM submission | 🚫 Not available (no AEM Forms) |
