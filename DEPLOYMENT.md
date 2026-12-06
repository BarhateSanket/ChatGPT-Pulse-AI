# Hosted prototype — GitHub + Render

The app uses a single Node.js web service. Public visitors can analyze the supplied 455 reviews using the labeled deterministic baseline, preview reports and demonstrate simulated approval. Live LLM and Google actions require a private demo key, separate from all provider credentials. This is a small single-owner fellowship demo, not a multi-user production service. Use a dedicated demo Google account and blank document; do not authorize a personal mailbox for a shared demo. Give the access key only to a trusted evaluator via a private channel if they must execute live actions. Never include it in a public report. Rotate it after evaluation.

## Deploy
1. Create a GitHub repository `ChatGPT-Pulse-AI` at https://github.com/new. Upload the extracted project contents, including hidden `.gitignore`, not the ZIP or parent directory. No secrets should be uploaded. You can use Git from the extracted directory (see commands below).
2. In https://dashboard.render.com/ select New > Web Service, connect your GitHub account, and select that repository.
3. Name: `chatgpt-pulse-ai` (or available equivalent). Runtime: Node. Branch: `main`. Root directory: empty if files are at repo root. Build command: `npm install --ignore-scripts`. Start command: `npm start`. Instance: Free if offered and suitable. Health check path: `/healthz`. Alternatively use the supplied render.yaml as a Blueprint; the Blueprint asks for secrets, so use manual Web Service if you are deferring any credentials.
4. Set environment variables in Render's service settings, not in GitHub or front-end JS. Use the table below. Render provides PORT and RENDER_EXTERNAL_URL; if using a custom domain, set PUBLIC_ORIGIN to its exact HTTPS origin, no path.
5. Deploy and open the actual service URL from Render. Verify `/healthz`, baseline analysis, report generation, and simulated rejection/approval. Check the public status message. The free service may sleep and its filesystem is ephemeral; simulated notes live in the browser only. Do not present those as actual Google actions.

```sh
git init
git add .
git commit -m "Build ChatGPT Pulse AI prototype"
git branch -M main
git remote add origin https://github.com/YOUR_USERNAME/ChatGPT-Pulse-AI.git
git push -u origin main
```
Check `git status` and `git diff --cached --name-only` before committing. Never stage a token or API key.

| Environment variable | Value |
|---|---|
| HOSTED_MODE | 1 |
| NODE_VERSION | 22.16.0 |
| AI_PROVIDER | groq |
| GROQ_MODEL | openai/gpt-oss-20b (verify available to your account) |
| DEMO_ACCESS_KEY | Random private string of at least 24 characters |
| GROQ_API_KEY | Your Groq key when available |
| GOOGLE_DOC_ID | From your private setup export |
| GOOGLE_CLIENT_ID | From your private setup export |
| GOOGLE_CLIENT_SECRET | From your private setup export |
| GOOGLE_REFRESH_TOKEN | From your private setup export |

Generate the demo key privately in your local terminal with `node -e "console.log(require('node:crypto').randomBytes(32).toString('hex'))"`. Do not share the provider keys or tokens with evaluators. No need to set GOOGLE_ACCESS_TOKEN on Render when using the refresh configuration.

## Google authorization for hosted mode
Follow the Google Cloud project/API/Desktop OAuth and test-user steps in LIVE-SETUP.md using a dedicated demo account. Create a blank Google Doc. On your own computer, run `npm run setup:hosted-google`. The script opens a Google consent page using PKCE and requests offline access. It validates read access to the document and draft list. It saves a private JSON file in your home folder containing the four Google configuration values; copy only these values to Render's environment settings, then remove the local export. No Google writes occur in setup. External apps in Testing generally receive refresh tokens that expire in seven days for these scopes; renew the export before grading if necessary. Do not publish an unverified app just to bypass consent limits. Render restarts on environment changes, so finish configuration before analysis/approval.

## Verification required before submission
Enter the private demo access key in the hosted UI. Click Analyze with LLM (server). Confirm 455 reviews classified, actual provider/model mode, 3 traceable quotes, fee evidence and report limits. Live LLM classifies themes; fee selection and report assembly remain deterministic. Select live Google Docs & Gmail, review the outputs, reject once (confirm no writes), analyze again, select live mode and approve. Verify the actual appended entry in Docs and actual unsent draft in Gmail; export the audit and capture screenshots. If Google reports partial execution, check the document and draft before retrying. Do not submit until the required actions are proven. Provide the actual public prototype link and required deliverables. If evaluators need live mode, arrange the private access key separately using the dedicated demo account.

Tests are local/mocked, not actual provider or hosted execution. No account credentials or deployment access were supplied. Official hosting guidance: https://render.com/docs/web-services ; https://render.com/docs/configure-environment-variables ; https://render.com/docs/free ; https://developers.google.com/identity/protocols/oauth2 .

## Public evaluator mode
The hosted UI exposes a single **Analyze Reviews** action. `PUBLIC_AI_DEMO=1` permits keyless `/api/classify` calls only; server-owned Google write endpoints still require the existing owner authorization and are not exposed in the evaluator UI. Groq credentials remain on the server. Public requests accept up to 30 distinct review records per batch; a per-process daily budget (`PUBLIC_AI_DAILY_BATCHES`, default 64), single in-flight batch and bounded in-memory cache reduce quota abuse. The cache stores successful classification labels keyed by a hash of the exact model input, not the review text; cached results are explicitly labeled. The budget/cache reset on process restart or UTC day change; this is a demo safeguard, not durable production rate limiting. Live Google actions require the user's browser consent and approval, and no email is automatically sent. Public analysis can be disabled via `PUBLIC_AI_DEMO=0` if needed. If AI is unavailable, the user may explicitly choose labeled local analysis; there is no silent AI substitution.
