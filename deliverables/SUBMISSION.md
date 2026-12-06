# Submission guide

## Prototype
https://chatgpt-pulse-ai.onrender.com

## Evaluator walkthrough
1. Open the prototype and use the supplied 455-record ChatGPT review sample (12-week snapshot ending 1 December 2026). Click Analyze Reviews; no private key is needed. The server uses Groq for fresh classification or a recent cache of identical AI batches. If unavailable, the separately labeled local analysis is an explicit alternative.
2. Step 1: inspect at most five themes, the top three, three quotes and the recurring Plus fee evidence (C268, C319, C373).
3. Step 2: review and download the weekly product pulse (maximum 250 words).
4. Step 3: review six or fewer explanation bullets, two official sources and the last checked date.
5. Step 4: click Reject on a reviewed run and confirm no writes; analyze again and click Approve & save. The built-in Notes document and unsent email draft are persisted locally in the browser. No OAuth or visitor key is required.
6. Step 5: export the saved Notes document (.md), email draft (.eml), receipts (.json), current pulse, CSV and source list. Capture the saved document and draft. No email is sent.

## Files
- Weekly pulse: weekly-product-pulse.md (included baseline; replace with current live export).
- Fee explanation: fee-explainer.md (included baseline; current export available).
- Reviews: ../data/reviews.csv.
- Sources: sources.md (six URLs).
- Notes and draft: notes-entry-preview.json and email-draft-preview.txt are previews only. Actual approved external evidence is still pending.
- Setup: ../README.md.
- Tests: test-results.txt.
- Compliance: compliance-audit.md.

## Scope and limitations
ChatGPT is the owner-selected product; verify that it satisfies the latest Milestone 4 wording. User-supplied reviews are a November-heavy convenience sample, not independently authenticated individually. Three matched fee reviews are a recurring signal within the sample, not population prevalence. Function-based orchestration is not a standards-compliant MCP server. Live Groq analysis was demonstrated on 1 December 2026. The redesigned deployment is live. The public interface demonstrates local tool actions only; confirm the institute accepts this alternative if it expects external integrations.

## Public evaluator mode
The hosted UI exposes a single **Analyze Reviews** action. `PUBLIC_AI_DEMO=1` permits keyless `/api/classify` calls only; server-owned Google write endpoints still require the existing owner authorization and are not exposed in the evaluator UI. Groq credentials remain on the server. Public requests accept up to 30 distinct review records per batch; a per-process daily budget (`PUBLIC_AI_DAILY_BATCHES`, default 64), single in-flight batch and bounded in-memory cache reduce quota abuse. The cache stores successful classification labels keyed by a hash of the exact model input, not the review text; cached results are explicitly labeled. The budget/cache reset on process restart or UTC day change; this is a demo safeguard, not durable production rate limiting. Live Google actions require the user's browser consent and approval, and no email is automatically sent. Public analysis can be disabled via `PUBLIC_AI_DEMO=0` if needed. If AI is unavailable, the user may explicitly choose labeled local analysis; there is no silent AI substitution.


## Direct approval workspace (6 December 2026)
Current public interface supersedes earlier Google setup instructions: Analyze Reviews → review outputs → Approve & save or Reject → export evidence. The built-in browser-local Notes document and unsent draft are persisted together only after explicit approval. Seven targeted source checks passed, including no writes on rejection, append rather than overwrite, draft persistence, export and removal of OAuth fields. These are local document/draft actions, not live Google Docs/Gmail writes. The external integration code remains optional for developers, not a public workflow requirement. Acceptance of local tools under the institute's minimum requirement and the Milestone 4 product selection remain to be confirmed.
