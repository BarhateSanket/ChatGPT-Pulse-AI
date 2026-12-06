# GrowthLens — Groww Review Intelligence

Independent NextLeap Product Management Fellowship project (Milestone 5). Product: **Groww**, continuing the product selected in Milestone 4. Not affiliated with Groww.

**Working prototype:** https://chatgpt-pulse-ai.onrender.com  
The original Render hostname and GitHub repository are retained to preserve existing deployment configuration and links; the application and submission are now GrowthLens, not ChatGPT review analysis.

## Run the prototype
1. Open the prototype. Use the included 659 Groww Play Store reviews or upload a CSV with date and review_text columns.
2. Click **Analyze Reviews** (Groq classification; no visitor key). If the provider quota is exhausted, explicitly choose the labeled local rule-based analysis.
3. Inspect the five themes, top three, three real excerpts, sentiment, and recurring brokerage evidence.
4. Review the weekly pulse and source-backed fee explanation. Enter an approver name and choose Approve & save or Reject.
5. After approval, the workspace appends a structured entry to its local Notes document and saves an unsent email draft. Rejection records the decision without either output. Export the document, draft, receipts and optional n8n handoff.

## Data and fee issue
659 owner-supplied public Groww Play Store reviews 244 from the owner's earlier Groww prototype, 30 from the subsequent paste, and 385 from three additional pasted files (1,191 customer reviews inspected; 434 outside the fixed window and 372 duplicate normalized texts excluded). Observed dates: 8 Sep–1 Dec 2026; 12-week snapshot ending 1 Dec. All 659 are eligible, no star ratings were supplied; ratings are not inferred. Source links are listing links, not independently verified individual review permalinks. Sample is not representative.

Baseline counts: Features & experience 462; Trading & reliability 68; Pricing & charges 49; Payments & withdrawals 40; Support & resolution 40. Sentiment is a transparent English keyword heuristic: positive 239, negative 109, mixed 23, neutral/unclear 288. No population trend is inferred.

**Selected fee:** Equity brokerage per executed order. Three distinct reviews (R025, R173, R228) question charge transparency or net proceeds. One DP-charge review (R046) matches the alternative candidate. The workflow does not equate all deductions with brokerage or assume a billing error. The 167-word baseline pulse includes three exact customer excerpts and three actions. Six neutral fee bullets use Groww pricing and its brokerage calculator; checked 6 Dec 2026. The pricing/DP support and calculator pages differ on the displayed DP amount, so no fixed DP total is asserted. See [sources](deliverables/sources.md).

## AI and approval
Groq classifies into five exclusive categories; deterministic fee evidence, quote selection and report assembly remain traceable. Fifteen reviews per provider batch, 1,536 completion-token budget, bounded daily public quota and in-memory cache. New Groww live inference has not yet been independently verified; the provider previously returned 429 on the old version. No silent substitution of local results.

The public interface is approval-gated and browser-local. Named decisions, run IDs, timestamps and history persist locally, with a new Groww-specific storage key to avoid mixing old ChatGPT records. It is not an identity-verified or shared production audit. No auto-send.

## Optional actual external tools
Import [the Groww n8n handoff workflow](n8n/chatgpt-pulse-handoff.json) (legacy filename retained). Set a dedicated Google Doc URL on Append Google Doc and connect your Google Docs and Gmail OAuth credentials in n8n. Keep the form private. Paste the exported reviewed JSON, verify the exact payload and select Approve or Reject with your name. Only approval reaches the append and create-draft nodes; no send node exists. Inspect actual tool results; if an append succeeded before a later failure, inspect before retrying. No global exactly-once guarantee across external executions. The workflow is inactive, credential-free and source-validated, but real n8n import and Google execution remain unverified. The public workflow does not implement a standards-compliant MCP server; it uses function-based local orchestration and an optional n8n integration.

## Deliverables
| Deliverable | Link |
|---|---|
| Live prototype | [Render](https://chatgpt-pulse-ai.onrender.com) |
| Weekly pulse | [Groww baseline](deliverables/weekly-product-pulse.md) |
| Fee explanation | [Groww explainer](deliverables/fee-explainer.md) |
| Reviews CSV | [659 records](data/reviews.csv) |
| Appended entry | [Local source-test evidence](deliverables/approved-local-notes.md) |
| Email draft | [Local source-test text](deliverables/approved-local-email-draft.txt) |
| Fee evidence | [Exact review excerpts](deliverables/fee-evidence.csv) |
| Sources | [Four URLs](deliverables/sources.md) |
| n8n | [Workflow JSON](n8n/chatgpt-pulse-handoff.json) |
| Test evidence | [11 expansion checks](deliverables/workspace-v11-test-evidence.json) |
| Submission checklist | [Guide](deliverables/SUBMISSION.md), [audit](deliverables/compliance-audit.md) |
| Screenshots | [Evidence scope](screenshots/README.md) |

## Local development
Node.js 20+; run npm start and open http://localhost:8080. Set GROQ_API_KEY privately for live inference. Run npm test for Groww regression checks. The hosted Render service retains its existing secrets and public-demo configuration. Use only public data, never secrets or private financial details. Optional review collection script targets com.nextbillion.groww.

## Verification limits
11 targeted source-level checks passed on the expanded Groww dataset; 17 earlier checks passed on the initial migration, including exact data/quote counts, fee and report limits, named approval/rejection, no auto-send and n8n payload/branch validation. Full browser/hosted Groq and external n8n/Google execution remain to be demonstrated for Groww. Historical ChatGPT screenshots and prior execution claims are not Groww evidence. Nine owner-supplied current GrowthLens screenshots are now reviewed; see screenshots/README.md for evidence scope and manual upload status.

The public AI workflow accepts up to 750 eligible reviews in batches of 15. The 659-review sample requires 44 batches on an uncached run; provider quota limits may prevent a fresh live run. The local alternative remains explicitly labeled. The added files are heavily weighted toward recent dates and contain many short generic reviews; normalized-text deduplication can remove distinct customers' identical comments. Treat this as a convenience sample, not a representative estimate.


## Hosted GrowthLens screenshot verification — 6 December 2026
Nine owner-supplied screenshots show the deployed 659-review Groww prototype in local rule-based mode, the 167-word pulse, six fee bullets and two official source links, pending approval, an appended browser-local Notes document and named approval history reporting an unsent local draft. Run ID: `67011aad-3f62-478d-a662-beaba34b124b`. The draft body is visible before approval, but the saved-draft detail and action receipts are collapsed in the evidence. These screenshots do not establish fresh Groq inference, actual Google Docs/Gmail actions, or reload persistence. The nine image files have been prepared as a separate ZIP for manual upload; image binaries are not yet confirmed in the repository.
