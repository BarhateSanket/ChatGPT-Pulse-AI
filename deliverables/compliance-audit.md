# GrowthLens — validation record

**Dataset:** 659 Groww review texts, 8 September–1 December 2026.

| Requirement | Evidence |
|---|---|
| Product continuity | Groww |
| 8–12 week review window | 12-week snapshot |
| Theme classification | Five exclusive themes, top three highlighted |
| Customer excerpts | Three distinct source-grounded excerpts |
| Fee confusion | Equity brokerage, R025/R173/R228 |
| Weekly pulse | 167 words; three actions |
| Fee clarification | Six bullets, two official URLs, checked date |
| Approval gate | Pending and named approved states demonstrated |
| Document append | Browser-local Notes entry demonstrated |
| Unsent draft | Local save status demonstrated; source test confirms no send |
| External integration | n8n payload and approval branch source validation |
| Hosted demonstration | GrowthLens screenshots, 6 December 2026 |

## Verification scope

Eleven targeted source-level checks passed on the 659-review sample. The hosted local demonstration includes the matching approval run `67011aad-3f62-478d-a662-beaba34b124b`. The recorded run does not establish live Groq inference, a real Google Docs append or Gmail draft creation. No actual email was sent by the demonstrated local workflow. The n8n handoff requires configured credentials and execution. Missing star ratings are not inferred, and the sample is not representative.
