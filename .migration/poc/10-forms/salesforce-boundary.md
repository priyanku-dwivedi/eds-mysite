# Use Case 10 — Salesforce-Integrated Form Scenario (External Boundary)

> **Explicit statement:** Native AEM Forms-to-Salesforce submission is **out of scope** because the customer does **not** have an AEM Forms license. AEM Sites / Edge Delivery does **not** provide a Salesforce form connector without AEM Forms, and this POC does not claim otherwise.

## What the POC shows
One (or more) of the following non-functional representations:

1. **CTA to a customer-approved Salesforce-hosted form** (if one already exists):
   ```
   [Talk to sales](https://example.my.salesforce-sites.com/contact)
   ```
   Authored as a standard 📄 CTA link. AEM only links out.

2. **A placeholder integration boundary** labeled **"External Salesforce form"** — see the diagram at `../diagrams/salesforce-integration-boundary.md`. It marks where an external form would sit on the page without embedding or processing anything in AEM.

3. **A static diagram of the future integration path** — same diagram file, showing what a *future* licensed integration could look like, clearly marked as future/not-implemented.

## External validation checklist (must be validated separately, outside AEM)
Any external Salesforce form must be independently validated for:

- [ ] **Authentication** — how the form/endpoint authenticates (e.g. Web-to-Lead, authenticated community, etc.)
- [ ] **CORS & embedding restrictions** — whether it can be linked vs iframed; framing/CSP limits
- [ ] **Data privacy** — lawful basis, privacy notice, data-processing agreement
- [ ] **Consent management** — opt-in capture and storage on the Salesforce side
- [ ] **CAPTCHA / bot protection** — provided by Salesforce/the external platform (**not** AEM Forms)
- [ ] **Lead ownership** — routing, assignment, and ownership rules in Salesforce
- [ ] **Error handling** — validation and failure UX on the external form
- [ ] **Analytics** — conversion tracking on the external/Salesforce side
- [ ] **Accessibility** — WCAG compliance of the external form fields
- [ ] **Salesforce field mapping** — form fields → Salesforce object/fields

## Hard boundary
- 🚫 Do **not** implement an AEM backend or a custom submission endpoint as a workaround to bridge to Salesforce. That path requires a **separate licensing, security, and architecture review** and is explicitly excluded from this POC.
- AEM's role is limited to a **link/CTA** to the external Salesforce-hosted form, or a **labeled placeholder** where such a form would live.
