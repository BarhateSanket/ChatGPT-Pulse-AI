# ChatGPT Pulse AI — Product Intelligence Workspace
Independent NextLeap Product Management Fellowship project, not affiliated with OpenAI.

**Live prototype:** https://chatgpt-pulse-ai.onrender.com

**Verification (1 December 2026):** Render deployment live; hosted Groq `openai/gpt-oss-20b` classification completed for 455 eligible reviews, as shown in the project owner's screenshots. Live Google Docs append and Gmail draft creation are implemented but not yet authorized or verified.

## Objective
Migrate the feedback workflow to ChatGPT, the product selected in Milestone 1 (mobile voice input adoption in India). The workflow evaluates product-wide feedback rather than presupposing a voice-specific problem. It does not infer adoption metrics from reviews.

## Run
Open `index.html` for offline mode, or use Node.js 20+ and `npm start`, then visit http://localhost:8080. No npm dependencies are required. Click **Analyze Reviews** to classify with Groq through the server. No visitor key is needed in public-demo mode. If unavailable, explicitly choose the labeled local rule-based alternative. Upload a CSV with `date` (YYYY-MM-DD) and `review_text`; optional fields `review_id`, `rating`, `source_url`, `source_type`, `context_summary`, `text_status`. Use only actual user feedback. Date range defaults to the assignment snapshot, 1 Dec 2026, trailing 12 weeks. The included dataset uses the trailing 12-week window.

## Data provenance and limits
`data/reviews.csv` contains **455 eligible user-supplied Play Store records**. Import audit: 474 dated entries; 18 older than the window, one non-feedback image prompt excluded, zero exact normalized text duplicates. Date window: 8 Sep–1 Dec 2026; observed dates 18 Sep–30 Nov. 448 records in November, four in September and three in October. This is a convenience sample, not representative or geographically verified. Reviewer names are omitted, star ratings absent from source remain blank, original copied text preserved (some reviews appear truncated). `source_line` references the one-based text line in the supplied source file. Source URLs point to the listing, not unique review pages. No independent verification of each copied review. The import script reproduces the cleaning when given the original pasted text. No Groww or prior mixed-source excerpts are used.

To collect up to 300 original Google Play reviews on an internet-connected computer:

```sh
python -m pip install google-play-scraper
python scripts/collect_reviews.py --end 2026-12-01 --weeks 12 --max 5000 --target 300
```

Upload `data/chatgpt_full_reviews.csv`. The collector scans newest reviews and samples across the collected date range. Check coverage before submission; very high review volume can require a much higher scan cap. The live model endpoint supports up to 500 reviews per run. Collection was not executed here. Alternatively paste/export the Play Store reviews manually, retaining dates and original wording. Do not invent ratings or reviews. Remove private contact details and user identifiers before sharing externally.

## Intelligence and fee issue
Five bounded categories: Subscription & billing, Voice & conversation, Limits & chat continuity, App reliability & support, Response quality & features. Exclusive rule priority, exact counts, extractive quotes, date filtering and deduplication. Local baseline uses deterministic rules (not an LLM); live mode calls Groq or Ollama in batches and requires a valid label for every record. The fee detector ranks four source-verified candidate issues by the number of distinct reviews matching explicit evidence rules. The strongest in this dataset is **ChatGPT Plus monthly subscription fee — included usage versus unlimited access** (C268, C319, C373); Work credit prompts (C086, C142), duplicate subscriptions (C055), and renewal after cancellation (C217) are compared rather than assumed. Three reports are a recurring signal, not proof of widespread confusion or a billing error. The rule catalog requires explicit paid Plus status, a usage limit, and wording indicating an expectation gap; generic price complaints and technical defects alone are not enough. Candidate counts can overlap and do not estimate population prevalence. The detector abstains if no candidate has two distinct matching records. Live LLM mode classifies themes, while the auditable fee ranking remains deterministic and can be extended with verified rules. Product pulse is capped at 250 words and exactly 3 action ideas; fee explainer has 6 bullets, 2 official links and a checked date. The selected fee explainer Help Center articles were re-opened on 6 Dec 2026; the in-app catalog retains its 1 Dec snapshot date. Voice feedback is a secondary signal, not a measurement of adoption in India.

## Approval and tool execution
Review both outputs, then click Approve & save or Reject. The public workspace has no OAuth fields. Approval appends the required structured entry to a built-in Notes document and persists an unsent email draft in browser storage. Rejection makes no writes. Download the actual local document (.md), draft (.eml) and receipts (.json). These are local tool actions, not external Google writes. The project uses function-based orchestration with a simulated approval step, not a standards-compliant MCP server. The separate Google integration code is retained but not exposed in the public interface.

## Live configuration
See `LIVE-SETUP.md`. The local setup uses Desktop OAuth with PKCE and short-lived credentials stored in process memory. For hosted mode use the separate private refresh-token export described in DEPLOYMENT.md. It checks document access without writing. The AI uses Ollama or Groq; no API keys included. Actual Google actions remain unverified; hosted LLM classification has been demonstrated. Google connectors in ChatGPT do not authorize the standalone application. No secrets should be pasted into chat or committed.

## Verified hosted analysis snapshot
On 1 December 2026, the live Groq run classified all 455 records: Response quality & features 184; App reliability & support 84; Limits & chat continuity 79; Subscription & billing 71; Voice & conversation 37. The UI showed a 222-word pulse and three fee signals. Counts are model classifications of this sample, not population estimates. JSON schema output and bounded browser-batch rate-limit retries are implemented. The original deliverable files below remain baseline examples until replaced by the exported live outputs.

## Deliverables
- `data/reviews.csv`: 455 eligible user-supplied Play Store records.
- `deliverables/weekly-product-pulse.md`, `fee-explainer.md`: baseline reports.
- `deliverables/theme-assignments.csv`, `fee-evidence.csv`, `fee-candidate-comparison.csv`: traceable analysis.
- `deliverables/notes-entry-preview.json`, `email-draft-preview.txt`, `.eml`: previews only, not actual external receipts.
- `deliverables/sources.md`: six source URLs.
- `deliverables/test-results.txt`, `compliance-audit.md`: validation and outstanding requirements.

## Tests and submission
Run `npm test`. Tests cover CSV, review count, exact quotes, fee threshold, report limits, invalid fee rejection, approval and OAuth, plus mocked LLM and Google requests. Tests are not actual live inference or external writes. The prototype is deployed on Render; a video is optional under the provided assignment. To finish submission: load supplied CSV → run live model → show top themes and evidence → review outputs → reject → rerun → approve live actions → verify actual Doc and Gmail draft. Download the live Markdown and export the actual action receipts; replace baseline previews with live evidence. A 6 Dec targeted audit passed 16 source, analysis, mocked Google and interface checks; see deliverables/test-results.txt. Full browser and actual Google execution remain to be verified.

## Google-only integration test (v8)

If AI configuration is deferred, run `npm run setup:google` with your Desktop OAuth JSON and document URL. Use baseline analysis, preview the output, select live Google mode, and explicitly approve before any append/draft. This does not count as live LLM verification. Actual account authorization is still required. See LIVE-SETUP.md. The Desktop OAuth flow is local-only; never expose personal Google credentials to public prototype visitors.

## Simplified browser-only Google authorization
For live tool actions without PowerShell or refresh tokens, create/use a Web OAuth client in your Google Cloud project, enable Docs and Gmail APIs, and add `https://chatgpt-pulse-ai.onrender.com` under Authorized JavaScript origins. Use an external testing app with a dedicated demo account as test user. Open the hosted prototype, analyze, choose **Live Google Docs & Gmail — connect in browser**, enter the public Web OAuth client ID and your blank Google Doc URL, then click Connect Google and grant both scopes. No client secret or refresh token is required. The short-lived access token stays in browser memory and is sent only to Google's API endpoints. Review the report before pressing Approve & execute. This appends the structured entry and creates an unsent Gmail draft through Google APIs. Rejection does not write anything. If consent expires, reconnect. If a request fails after append, inspect both accounts before retrying. Actual browser consent and live writes still require user verification. Server-configured Google mode remains available as an alternative.

## Hosted deployment
See `DEPLOYMENT.md` for the GitHub + Render web service configuration. The public evaluator flow uses bounded keyless AI classification (`PUBLIC_AI_DEMO=1`); owner-only server-side actions remain protected. The server binds to `0.0.0.0` on the assigned port in hosted mode and rejects requests from foreign browser origins. Google offline authorization uses the optional `npm run setup:hosted-google` export, and the server exchanges the refresh token only when approved live execution requires it. Host with a dedicated demo Google account; do not expose a personal mailbox. Hosting and live AI inference are verified by deployment status and the project owner's screenshots. Google authorization and live writes remain pending.

## Submission checklist
See [submission guide](deliverables/SUBMISSION.md) and [updated requirement audit](deliverables/compliance-audit.md). The redesigned interface follows the three assignment steps, followed by approval and submission evidence exports. The evaluator does not enter a demo key. Latest redesign verified live on Render on 6 December 2026. The assignment wording refers to Milestone 4; ChatGPT remains the product selected by the project owner, and instructor acceptance of this selection must be confirmed if required. No actual Google action receipts are claimed until the owner completes browser consent and approves a reviewed run.

## Public evaluator mode
The hosted UI exposes a single **Analyze Reviews** action. `PUBLIC_AI_DEMO=1` permits keyless `/api/classify` calls only; server-owned Google write endpoints still require the existing owner authorization and are not exposed in the evaluator UI. Groq credentials remain on the server. Public requests accept up to 30 distinct review records per batch; a per-process daily budget (`PUBLIC_AI_DAILY_BATCHES`, default 64), single in-flight batch and bounded in-memory cache reduce quota abuse. The cache stores successful classification labels keyed by a hash of the exact model input, not the review text; cached results are explicitly labeled. The budget/cache reset on process restart or UTC day change; this is a demo safeguard, not durable production rate limiting. Live Google actions require the user's browser consent and approval, and no email is automatically sent. Public analysis can be disabled via `PUBLIC_AI_DEMO=0` if needed. If AI is unavailable, the user may explicitly choose labeled local analysis; there is no silent AI substitution.


## Direct approval workspace (6 December 2026)
Current public interface supersedes earlier Google setup instructions: Analyze Reviews → review outputs → Approve & save or Reject → export evidence. The built-in browser-local Notes document and unsent draft are persisted together only after explicit approval. Seven targeted source checks passed, including no writes on rejection, append rather than overwrite, draft persistence, export and removal of OAuth fields. These are local document/draft actions, not live Google Docs/Gmail writes. The external integration code remains optional for developers, not a public workflow requirement. Acceptance of local tools under the institute's minimum requirement and the Milestone 4 product selection remain to be confirmed.
