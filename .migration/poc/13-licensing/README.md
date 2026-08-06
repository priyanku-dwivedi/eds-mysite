# Deliverable 13 — Capabilities Requiring AEM Forms or Another Licensed Platform

The explicit list of capabilities that are **out of scope** for this POC because the customer has AEM Sites / Edge Delivery Services but **no AEM Forms license**. If the customer later needs these, this is the licensing/integration decision point.

---

## Requires an AEM Forms license (not available today)

| Capability | Why it needs AEM Forms |
|------------|------------------------|
| **AEM Adaptive Forms** | The Adaptive Forms authoring model is an AEM Forms feature. |
| **Adaptive Forms Block** | The EDS Adaptive Forms Block requires AEM Forms backing services. |
| **AEM Forms submit actions** | Server-side submit actions are part of AEM Forms. |
| **AEM Forms submission storage / Form Submission Service** | Native storage/processing of submissions is an AEM Forms service. |
| **Native AEM Forms → Salesforce connector** | The Salesforce connector is delivered through AEM Forms. |
| **AEM Forms server-side workflows / processing** | Workflow-based processing of submitted data is AEM Forms. |
| **Document of Record generation** | DoR is an AEM Forms capability. |
| **AEM Forms CAPTCHA / bot protection** | Native form CAPTCHA/bot protection is provided by AEM Forms. |
| **AEM Forms analytics, experimentation, personalization** | Form-specific analytics/experimentation/personalization are AEM Forms features. |
| **Custom backend processing of submitted form data via AEM Forms** | Requires AEM Forms; a custom AEM backend as a workaround needs a separate licensing, security & architecture review. |

## Available today (what the POC uses instead)
| Need | POC approach | Where |
|------|--------------|-------|
| Collect leads / subscriptions | CTA link to an **externally hosted form** | 🔌 External platform (Deliverable 10) |
| Show a form's look/placement | **Static, labeled DEMO-ONLY mockup** | `10-forms/static-mockup.html` |
| Salesforce lead capture | Link to a **customer-approved Salesforce-hosted form** or a labeled boundary | 🔌 External (Deliverable 10) |
| Spam/bot protection | Handled by the **external form platform** | 🔌 External |
| Submission analytics | Handled by the **external platform / web analytics** | 🔌 External |

## Decision point (if native submission is needed later)
If the customer decides they need **native** form submission, storage, workflows, DoR, native CAPTCHA, or the native Salesforce connector, the path is:
1. **License AEM Forms** (adds the Adaptive Forms Block, submit actions, submission service, connectors, DoR, form analytics), **or**
2. **Standardize on an approved external form platform** (Marketo/Salesforce/other) and integrate via links/embeds validated per the Deliverable 10 checklist.

Either path requires a **separate licensing, security, and architecture review**. Do **not** build an AEM backend / custom submission endpoint as an unreviewed workaround.

## Also worth noting (not AEM Forms, but licensed/independent decisions)
| Item | Note |
|------|------|
| Production Adobe.com-scale search | The POC uses a simplified index-based search (Deliverable 11); a large-scale dedicated search service is a separate build/integration, not auto-delivered. |
| Native content scheduler | Doc-based EDS has no built-in scheduler; scheduling is an operating model (Deliverable 8), optionally with approved publish-API automation. |
| Consent / cookie management | Provided by the customer's consent platform, not by AEM Forms. |
