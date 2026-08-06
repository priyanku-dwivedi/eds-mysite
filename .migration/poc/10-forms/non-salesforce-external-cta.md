# Use Case 9 — Non-Salesforce Form Scenario (External CTA Link)

**Primary approach:** a CTA linking to an externally hosted form. No live AEM form; no submission handled by AEM.

## How it is authored 📄
In the Google Doc, a standard CTA link:

```
[Subscribe to our insights newsletter](https://forms.example-marketing.com/insights-subscribe)
```

Rendered as a `<a class="button">` CTA. Optionally placed via the shared `fragment` CTA so it is reusable across articles. The destination is a **customer-approved external form platform** (e.g. Marketo/HubSpot/other), owned and operated outside AEM.

## Form specification (design artifact — the external form is built on the external platform)

| Attribute | Value |
|-----------|-------|
| **Form name** | Insights Newsletter Subscription |
| **Business purpose** | Grow the opt-in subscriber list for thought-leadership content |
| **Required fields** | First name, Email address, Consent checkbox |
| **Optional fields** | Company, Role, Topics of interest |
| **Privacy notice location** | Inline above the submit button on the external form + link to the privacy policy; the AEM page also links to the privacy policy near the CTA |
| **Success state** | External platform shows a confirmation screen / thank-you; optional redirect back to an AEM `/newsroom/thank-you` page |
| **Error state** | External platform handles inline field validation + submission errors |
| **Destination system** | The external marketing platform's database/CRM |
| **Ownership of submitted data** | 🔌 The external platform + the customer's marketing team — **not AEM**. AEM never receives or stores the submission. |
| **Spam protection responsibility** | 🔌 External platform (its own CAPTCHA/bot protection) — **not** AEM Forms CAPTCHA |
| **Accessibility responsibility** | The AEM **CTA link** is accessible (descriptive text, focusable, contrast); the **form fields'** accessibility is the external platform's responsibility and must be validated there |
| **Analytics responsibility** | AEM can track the **CTA click**; **submission/conversion analytics** live on the external platform — **not** AEM Forms analytics |
| **Security & data retention** | Governed by the external platform's security posture, data-processing agreement, and retention policy; AEM holds no submission data, so AEM has no retention obligation for it |

## Why this is compliant
- AEM only **links out**; it never renders a submitting form, never receives data, never stores or processes submissions.
- All submission concerns (storage, spam, retention, connectors, analytics) sit with the external platform — none are represented as AEM Forms capabilities.

## Alternative supporting artifacts
- A **static, clearly-labeled non-functional** layout is in `static-mockup.html` (useful when the external form URL isn't ready and you want to show placement/fields).
- A **field-definition** table (above) can also live in a spreadsheet as a proposed design handoff to the external platform team.
