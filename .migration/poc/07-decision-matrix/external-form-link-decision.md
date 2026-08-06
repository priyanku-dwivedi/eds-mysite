# Decision — Forms: External Link (Yes) vs Native Submission (Out of Scope)

## External form link — use a standard link/CTA (no block)
| Dimension | Detail |
|-----------|--------|
| Requirement | Point users to an externally hosted form (e.g. Marketo/Salesforce/other approved platform). |
| OOTB sufficient? | **Yes.** A standard button/CTA link (`[Register now](https://forms.example.com/…)`) or a `fragment`-based promo does the job. |
| Custom block? | **No.** Nothing about a link to an external URL requires custom code. |
| Authoring | 📄 Author types a CTA link in the Doc. |
| External? | 🔌 The destination form is hosted and owned externally; AEM only links to it. |

## Native form submission — NOT in this POC
| Dimension | Detail |
|-----------|--------|
| Requirement | Capture and process form submissions natively in AEM. |
| OOTB sufficient? | **No.** |
| Custom block? | **No — and not attempted.** |
| Reason | 🚫 Native submission processing and the Adaptive Forms Block require an **AEM Forms license**, which the customer does not have. |
| Workaround? | **Do not** implement an AEM backend or custom submission endpoint as a workaround. That would need a separate licensing, security, and architecture review. |

See Deliverable 10 (`10-forms/`) for the full external-form treatment and Deliverable 13 (`13-licensing/`) for the capability list.

## Verdict
- External form link → **standard link/CTA, no block.**
- Native submission → **out of scope (no AEM Forms), no block, no backend workaround.**
