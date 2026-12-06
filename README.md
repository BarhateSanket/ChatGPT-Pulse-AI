# SignalLedger — Groww Review Intelligence

Independent NextLeap Product Management Fellowship project for Milestone 5, continuing the Groww product selected in Milestone 4. Not affiliated with Groww.

**Prototype:** https://chatgpt-pulse-ai.onrender.com (existing hosting URL retained)

## How to run
Open the hosted prototype. Click **Analyze Reviews** for Groq classification or explicitly select the local rule-based fallback if quota is exhausted. The supplied dataset has 244 user-provided Groww Play Store reviews dated 8 Sep–30 Nov 2026, with the 12-week analysis snapshot ending 1 Dec. Upload your own public Groww CSV with date and review_text; ratings optional. Locally run `npm start` with Node.js 20+, then open http://localhost:8080. Set GROQ_API_KEY server-side for live classification. Visitors require no API key. Current batching: 15 reviews, 1,536-token completion cap, bounded 64-batch daily public budget and in-memory cache. Provider quota may still prevent AI inference.

## Review intelligence and fee signal
Local baseline theme counts: Features & experience: 94; Trading & reliability: 54; Payments & withdrawals: 34; Support & resolution: 33; Pricing & charges: 29. Three excerpts are selected verbatim from the supplied data. The recurring fee issue is **Equity brokerage per executed order**, supported by R025, R173, R228; these are a limited recurring signal, not proof of erroneous charges. The workflow compares brokerage and DP-fee confusion, abstains if fewer than two matching records, and uses a source-backed fee catalog. Groww pricing and report help pages checked 6 December 2026. No investment advice. Weekly pulse: 165 words. All 244 supplied star ratings are missing; the dashboard does not invent ratings. Keyword sentiment: 65 positive, 83 negative, 19 mixed, 77 neutral/unclear. Counts are descriptive of the convenience sample, not representative. Groq classifies themes; fee detection and reports are deterministic.

## Approval and tool execution
At Step 4 enter a name and choose Approve & save or Reject. Approval appends to a browser-local Notes document and creates an unsent local draft. Rejection records a decision but creates neither output; run ID, reviewer and timestamp are persisted. The separate n8n handoff requires a second explicit approval before external writes. Function-based orchestration, not a standards-compliant MCP server. No auto-send.

### Private external workflow
Import [n8n workflow](n8n/signalledger-groww-handoff.json) into n8n. In **Append Google Doc** enter a dedicated document URL and connect Docs OAuth; connect Gmail OAuth on **Create Gmail draft**. Keep the form private; use test form. Export reviewed JSON from the prototype, paste into n8n, inspect both payloads, reject to test no writes, then start a fresh execution and explicitly approve by name. Verify actual Doc append and Gmail draft in your account. No send node. Check both accounts before retrying a partial failure. The workflow is inactive and credential-free; code and branch validated, real import and account writes unverified. No new LLM key needed for the handoff.

## Deliverables
| Item | Link |
|---|---|
| Weekly pulse | [Markdown](deliverables/weekly-product-pulse.md) |
| Fee explainer | [Markdown](deliverables/fee-explainer.md) |
| Approved local Notes entry | [Local test](deliverables/approved-local-notes.md) |
| Unsent email draft | [Local test](deliverables/approved-local-email-draft.txt) |
| Public review sample | [CSV](data/reviews.csv) |
| Source list | [Sources](deliverables/sources.md) |
| Review evidence | [Themes](deliverables/theme-assignments.csv), [fee](deliverables/fee-evidence.csv) |
| n8n handoff | [JSON](n8n/signalledger-groww-handoff.json) |
| Validation | [Source checks](deliverables/test-results.txt), [evidence](deliverables/workspace-v11-test-evidence.json), [audit](deliverables/compliance-audit.md) |
| Screenshots | [Capture guide](screenshots/README.md) — new Groww evidence pending |

## Verification status
18 executed source-level checks passed for the Groww dataset, UI references, local approval storage, exact n8n handoff and branching. New live Groq inference, browser execution and real external tool calls not yet verified. Run `npm test` for the updated automated suite. Previous ChatGPT implementation is preserved on the archive-chatgpt-version branch; its evidence is not part of this submission. Repository and Render URL names are retained for continuity.
