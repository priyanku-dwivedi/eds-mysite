# Diagram — External Salesforce Form Integration Boundary

Shows where an external Salesforce (or other) form sits relative to AEM, and the hard boundary. **Native AEM Forms → Salesforce is out of scope (no AEM Forms license).**

## Current POC scope (what is built)

```
┌─────────────────────────────────────────────────────────┐
│  AEM Edge Delivery page (doc-authored)                   │
│                                                          │
│   …article content…                                      │
│                                                          │
│   ┌───────────────────────────────┐                      │
│   │  CTA / link  (standard button)│  ── click ──►        │
│   │  "Talk to sales"              │                      │
│   └───────────────────────────────┘                      │
│                                                          │
│   AEM role: RENDER PAGE + LINK OUT only.                 │
│   AEM never receives, stores, or processes submissions.  │
└──────────────────────────────┬───────────────────────────┘
                               │  (user navigates to external URL)
                               ▼
        ═══════════════ INTEGRATION BOUNDARY ═══════════════
                               │
                               ▼
┌─────────────────────────────────────────────────────────┐
│  🔌 EXTERNAL — Salesforce-hosted form                    │
│  (customer-approved, owned & operated outside AEM)       │
│                                                          │
│   • Form fields + validation                             │
│   • CAPTCHA / bot protection                             │
│   • Submission handling & storage                        │
│   • Lead routing & ownership                             │
│   • Consent capture, analytics, retention                │
└─────────────────────────────────────────────────────────┘
```

## Out of scope (NOT built — would require AEM Forms license + separate review)

```
        ┌─────────────────────────────────────────────┐
        │ 🚫 NOT IN THIS POC                           │
        │                                             │
        │  AEM Adaptive Form ──► AEM Forms submit      │
        │       action ──► AEM Forms Salesforce        │
        │       connector ──► Salesforce               │
        │                                             │
        │  Requires: AEM Forms license.                │
        │  Also excluded: any AEM backend / custom     │
        │  submission endpoint as a workaround         │
        │  (needs separate licensing, security &       │
        │   architecture review).                      │
        └─────────────────────────────────────────────┘
```

## Legend
- Solid box = built / in scope.
- `═══ INTEGRATION BOUNDARY ═══` = the line AEM does not cross in this POC.
- 🔌 = external platform responsibility.
- 🚫 = out of scope, requires AEM Forms licensing + separate review.
