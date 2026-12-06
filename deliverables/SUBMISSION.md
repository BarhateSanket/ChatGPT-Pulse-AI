# Submission guide — ChatGPT Pulse AI

**Prototype:** https://chatgpt-pulse-ai.onrender.com  
**GitHub:** https://github.com/BarhateSanket/ChatGPT-Pulse-AI

1. Click Analyze Reviews (no visitor key); inspect the five bounded themes, top three, three exact quotes, sentiment and fee evidence.
2. Review and download the ≤250-word weekly pulse and ≤6-bullet fee explainer with two official links.
3. Enter a reviewer name; Reject records a decision but no document or draft. Analyze again, then Approve & save. The browser persists the local Notes document, unsent draft and named audit history.
4. Export the current evidence, including reviewed-handoff.json if using the external workflow.
5. For actual Google writes, follow [private n8n instructions](../README.md#4-approval-and-actual-external-execution). Do not expose an unauthenticated form that can write to your account.

## Deliverable index
- [Weekly pulse](weekly-product-pulse.md) and [fee explainer](fee-explainer.md) — reproducible baseline outputs; export latest live run in the app.
- [Reviews CSV](../data/reviews.csv) and [six official/source URLs](sources.md).
- [Local appended entry](approved-local-notes.md), [local draft](approved-local-email-draft.txt), [latest named approval and analytics test evidence](workspace-v11-test-evidence.json).
- [n8n import file](../n8n/chatgpt-pulse-handoff.json), [README](../README.md), [screenshots guide](../screenshots/README.md), [audit](compliance-audit.md).

## Verification limits
Actual local storage logic and n8n source-level validation/branching were tested; n8n has not been imported or run in a real instance. Google append/draft still need owner consent and live verification. The current hosted UI is direct, with no Google credential fields. A 1 Dec owner screenshot evidenced earlier live Groq classification; fresh keyless inference remains independently unverified. Current automated browser screenshot job failed before reporting steps; see screenshots guide. Confirm ChatGPT satisfies Milestone 4 and whether local document/draft actions meet the minimum requirement.


## Owner-supplied hosted walkthrough — 6 December 2026
Ten screenshots were reviewed: the current hosted local-rule-based run displays 455 reviews, five themes, three fee evidence records, 222 words, six fee bullets, and a named successful local approval with an unsent draft. Earlier local entries remain in the history. This verifies the public UI walkthrough from owner-supplied images, not fresh Groq inference, n8n execution, actual Google writes, a rejection screenshot or refresh persistence. The image binaries are packaged for manual upload; the connector cannot transfer the attachment bytes. See [screenshots evidence index](../screenshots/README.md).
