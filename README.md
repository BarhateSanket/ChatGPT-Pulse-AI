# ChatGPT Pulse AI — Product Intelligence Workspace

Independent NextLeap Product Management Fellowship project. Not affiliated with OpenAI.

**Working prototype:** https://chatgpt-pulse-ai.onrender.com

## 1. Problem and scope
Turn ChatGPT Play Store feedback into a concise internal weekly pulse and a reusable, facts-only fee explanation; require human approval before saving either a document entry or an unsent draft. ChatGPT is the owner's selected product; confirm it satisfies the current Milestone 4 product requirement.

## 2. Evaluator walkthrough (no keys or login)
1. Open the prototype and click **Analyze Reviews**. The supplied CSV contains 455 records in the 12-week assignment window ending 1 December 2026. An alternative public-review CSV can be uploaded.
2. Review the at-most-five themes, ranked top three, three verbatim excerpts, evidence-linked fee issue, rating coverage, text sentiment and weekly review volume.
3. Review the weekly pulse (≤250 words) and support explainer (≤6 bullets, two official links, checked date).
4. At Step 4 enter your name and click **Approve & save** or **Reject**. The public UI requires no OAuth. Approval appends to the browser-local Notes document and saves an unsent draft. Rejection logs the decision but writes neither output. Run ID, name, timestamp, analysis mode and receipts persist in this browser; one decision per run ID. This is not a verified identity or shared server audit.
5. At Step 5 download the current report, Notes document (.md), draft (.eml), action receipts (.json), reviewed handoff (.json), CSV and source list.

If Groq is unavailable, choose the explicitly labeled **Use local analysis instead**. The public interface never silently claims rule-based analysis is AI.

## 3. Data and findings
- 455 user-supplied copied public reviews, observed 18 September–30 November 2026; analysis window 8 September–1 December. 448 records in November, four September, three October. A convenience sample, not representative; listing links do not individually authenticate each review.
- No supplied star ratings: 455 missing, zero rated. The dashboard reports missing values and never estimates stars from text.
- Text sentiment uses a transparent English keyword heuristic (positive, negative, mixed, neutral/unclear); not LLM sentiment or ground truth. Weekly volume is collection coverage, not a population trend. Source-level audit on the sample: positive 120, negative 150, mixed 117, neutral/unclear 68.
- Five fixed, mutually exclusive primary themes. Groq `openai/gpt-oss-20b` classifies eligible reviews in batches; exact IDs and valid theme labels required. Fee ranking, quote selection and report assembly use deterministic rules and a reviewed source catalog.
- **Fee issue:** ChatGPT Plus subscription fee — included usage versus unlimited access. Explicit matching evidence: C268, C319, C373. Three reports are a recurring signal within this sample, not a population prevalence estimate or proof of a billing error. Four candidate fee issues are compared; abstains without at least two matching records.
- Selected explanation uses two OpenAI Help Center links and the catalog check date 1 December 2026. See [source list](deliverables/sources.md).
- A 1 December owner screenshot showed a live Groq run on 455 reviews: 184 response quality/features, 84 app reliability/support, 79 limits/continuity, 71 subscription/billing, 37 voice/conversation; 222-word report. New live runs can differ.

## 4. Approval and actual external execution
The public app performs real browser-local persistence, not Google API writes. It uses function-based orchestration and a simulated human approval gate; it is not a standards-compliant MCP server.

An optional [n8n workflow](n8n/chatgpt-pulse-handoff.json) imports the reviewed handoff exported by the app. It validates the fee catalog and exact payload, pauses for an explicit named approval, and routes only approval to actual Google Docs append and Gmail draft nodes. It uses the existing Groq-generated report, so no additional LLM credential is needed in n8n. The import file is inactive, credential-free and source-checked; actual n8n import and external execution remain unverified.

**Private n8n setup** (owner only):
1. Import `n8n/chatgpt-pulse-handoff.json` in n8n.
2. Set a dedicated Google Doc URL on **Append Google Doc** and connect Google Docs and Gmail OAuth credentials to the respective nodes. No secrets belong in GitHub.
3. Keep the form private; use the test form URL rather than publishing an unauthenticated write endpoint. Paste the contents of the exported reviewed-handoff.json. Read both exact outputs.
4. Reject first and verify neither Google node ran. Start a fresh execution, approve by name, inspect Google Docs entry and Gmail draft. The draft has no recipients by default; no send node exists. Capture actual receipts and screenshots. If an append succeeds but draft fails, inspect before retrying; there is no global exactly-once guarantee across n8n executions.
5. Do not claim external success until real account authorization and tool responses are verified.

## 5. Deliverables
| Requirement | File / evidence |
|---|---|
| Working prototype | [Render](https://chatgpt-pulse-ai.onrender.com) |
| Weekly pulse | [Baseline report](deliverables/weekly-product-pulse.md); current live export in app |
| Fee explanation | [Baseline explainer](deliverables/fee-explainer.md) |
| Appended Notes entry | [Executed local test](deliverables/approved-local-notes.md) |
| Unsent draft text | [Executed local test](deliverables/approved-local-email-draft.txt) |
| Reviews sample | [CSV](data/reviews.csv) |
| Official source list | [6 URLs](deliverables/sources.md) |
| Named decisions and analytics | [Latest source-test evidence](deliverables/workspace-v11-test-evidence.json) |
| Separate external workflow | [n8n JSON](n8n/chatgpt-pulse-handoff.json) |
| Browser screenshots | [Capture guide](screenshots/README.md); ten owner-supplied screenshots reviewed and packaged for manual upload |
| Submission guide | [SUBMISSION.md](deliverables/SUBMISSION.md) |
| Verification | [Historical tests](deliverables/test-results.txt), [current compliance audit](deliverables/compliance-audit.md) |

## 6. Run locally / deploy
Node.js 20+:
```sh
npm start
npm test
```
Open http://localhost:8080. For live classification set `GROQ_API_KEY` privately in your environment. Use public data only. The Render service uses `PUBLIC_AI_DEMO=1`; 15-record batches, 64 fresh public batches/day by default, a single in-flight public batch, bounded in-memory result cache. Budget/cache reset at restart or UTC-day change. This is a prototype quota safeguard, not production rate limiting. Owner-only legacy Google endpoints retain their separate access control and are not used by the public approval interface.

CSV required columns: date (YYYY-MM-DD), review_text. Optional: review_id, rating, source_url, context_summary and provenance fields. The default assignment snapshot stays fixed, so new uploads should select an appropriate end date and window. No visitor API key or Google authorization required for the local workspace.

## 7. Verification and limitations
Source-level checks validate the supplied CSV, exact quotes, report constraints, fee catalog, no writes to document/draft on rejection, named decisions, duplicate-run blocking and rating/sentiment counts. n8n branching and payload code were checked with test input, not executed in n8n. Earlier Groq run was evidenced by owner screenshots; the newest hosted inference and actual Google writes require verification. Full GitHub Actions browser capture is separate from these source tests. Test output and local evidence are explicitly labeled; no mocked API output is presented as external success. Confirm the Milestone 4 product selection and whether the institute requires actual external tools before claiming full compliance.


## Owner-supplied hosted walkthrough — 6 December 2026
Ten screenshots were reviewed: the current hosted local-rule-based run displays 455 reviews, five themes, three fee evidence records, 222 words, six fee bullets, and a named successful local approval with an unsent draft. Earlier local entries remain in the history. This verifies the public UI walkthrough from owner-supplied images, not fresh Groq inference, n8n execution, actual Google writes, a rejection screenshot or refresh persistence. The image binaries are packaged for manual upload; the connector cannot transfer the attachment bytes. See [screenshots evidence index](screenshots/README.md).


### Groq quota handling (6 December 2026)
The provider returned HTTP 429 on the hosted demo. The classification batch size is now 15, with a 1,536-token completion budget and explicit provider retry timing. The daily public allowance remains 64 batches per process. These changes reduce per-request token pressure but do not restore exhausted Groq quotas. The UI labels configuration separately from live availability; local rule-based analysis remains an explicit alternative, not an AI result. Source-level consistency checks passed; successful live inference after this change has not yet been verified.
