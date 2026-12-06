# GrowthLens — Groww Review Intelligence

**NextLeap Product Management Fellowship | Milestone 5**

GrowthLens transforms public Groww customer feedback into a structured internal product update and a source-backed customer clarification, with human approval before document and email actions.

**[Launch the working prototype](https://chatgpt-pulse-ai.onrender.com)**

## Problem and approach

Product and Support teams need a repeatable way to identify recurring customer friction, distinguish fee confusion from general dissatisfaction, and create consistent communications. GrowthLens combines review classification, traceable evidence, report generation and approval-gated actions in one workspace.

## Demonstration

1. Open the prototype and use the included dataset or upload a CSV containing `date` and `review_text`.
2. Select **Analyze Reviews** for Groq-assisted classification. If the provider quota is unavailable, select **Use local analysis instead**.
3. Review the five themes, top three, customer excerpts and recurring fee evidence.
4. Review the Weekly Product Pulse and customer clarification.
5. Enter an approver name and approve or reject the proposed actions. Approval appends a structured entry to the workspace Notes document and saves an unsent email draft. Rejection prevents both actions.
6. Export the Notes document, email draft and action receipts from Submission evidence.

## Dataset and findings

The dataset contains 659 distinct review texts collected from user-provided public Groww Google Play feedback, dated 8 September–1 December 2026. The snapshot covers 12 weeks. Normalized-text deduplication removes repeated text; identical comments by different reviewers may therefore be excluded. This is a convenience sample, not a representative estimate. Star ratings were not supplied and are not inferred.

### Local baseline theme distribution

| Theme | Reviews | Share |
|---|---:|---:|
| Features & experience | 462 | 70.1% |
| Trading & reliability | 68 | 10.3% |
| Pricing & charges | 49 | 7.4% |
| Payments & withdrawals | 40 | 6.1% |
| Support & resolution | 40 | 6.1% |

The keyword-based sentiment analysis identifies 239 positive, 109 negative, 23 mixed and 288 neutral or unclear texts. These are heuristic labels, not measured star ratings.

### Selected customer clarification

**Equity brokerage per executed order** is the recurring fee issue selected by the evidence rules, supported by review IDs R025, R173 and R228. The clarification distinguishes brokerage from other trade deductions and cites Groww's official pricing schedule and brokerage calculator. Customer allegations are treated as reported experiences rather than verified billing errors.

The baseline Weekly Product Pulse contains 167 words, three customer excerpts and three product action ideas. The fee explanation contains six bullets and two official sources, checked 6 December 2026.

## Workflow architecture

```mermaid
flowchart TD
 A[Public reviews CSV] --> B[Date filtering and deduplication]
 B --> C[Theme classification]
 C --> D[Evidence selection and fee detection]
 D --> E[Weekly pulse and fee explanation]
 E --> F{Human approval}
 F -->|Approve| G[Append Notes entry]
 F -->|Approve| H[Save unsent email draft]
 F -->|Reject| I[Record decision only]
 G --> J[Export evidence]
 H --> J
```

Groq-assisted theme classification processes up to 750 eligible reviews in batches of 15. The local analysis option uses deterministic rules. Evidence selection and report assembly remain traceable in either mode. The current public demo stores approved actions in the browser and never sends email.

## Submission artifacts

| Artifact | File |
|---|---|
| Dataset | [659 Groww reviews](data/reviews.csv) |
| Internal update | [Weekly Product Pulse](deliverables/weekly-product-pulse.md) |
| Customer communication | [Fee explainer](deliverables/fee-explainer.md) |
| Structured Notes entry | [JSON preview](deliverables/notes-entry-preview.json) |
| Appended Notes example | [Local test output](deliverables/approved-local-notes.md) |
| Unsent email draft | [Draft text](deliverables/approved-local-email-draft.txt) |
| Review evidence | [Fee evidence CSV](deliverables/fee-evidence.csv) |
| Source references | [Source list](deliverables/sources.md) |
| Validation | [Test evidence](deliverables/workspace-v11-test-evidence.json) |
| External integration | [n8n workflow](n8n/chatgpt-pulse-handoff.json) |
| Demonstration evidence | [Screenshot index](screenshots/README.md) |
| Submission guide | [Deliverables checklist](deliverables/SUBMISSION.md) |

## Setup and execution scope

The hosted prototype requires no visitor API key. For local development, use Node.js 20+, run `npm start` and open `http://localhost:8080`. Configure `GROQ_API_KEY` privately for live AI classification. Use `npm test` for regression checks.

The included n8n handoff workflow supports approval-gated Google Docs append and Gmail draft creation. Import the JSON into a private n8n workspace, configure your own dedicated document and Google OAuth credentials, and provide the exported reviewed payload. Approve within n8n to execute the external actions; no email-send node is included.

**Verification scope:** The hosted local workflow has been demonstrated with 659 reviews, named approval and saved Notes/draft status. Eleven targeted source-level checks passed for the expanded dataset. The n8n workflow is source-validated; live Google execution and fresh Groq classification of the expanded sample are not established by the recorded demonstration. The local orchestration is not a standalone MCP server.

Independent educational project; not affiliated with Groww.
