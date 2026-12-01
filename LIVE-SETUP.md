# Live integration setup (Windows, Node.js 20+)

This is a local-only workflow. Do not put API keys, Google OAuth client files, or tokens on GitHub. The ZIP contains no credentials.

## 1. Pick a real LLM

**Ollama (local, no cloud API key):** install/open Ollama and run `ollama pull llama3.1:8b`. Keep Ollama running. The model sends classifications to the application; fee facts and report constraints remain deterministic. You can use another installed model that follows JSON instructions. Live inference will depend on your hardware and model accuracy.

**Groq (cloud alternative):** create your own key at https://console.groq.com/keys. In PowerShell, read it without echoing it:

```powershell
$secret = Read-Host 'Groq API key' -AsSecureString
$env:GROQ_API_KEY = [System.Net.NetworkCredential]::new('', $secret).Password
$env:GROQ_MODEL = 'openai/gpt-oss-20b'
```

Groq model availability and free usage depend on the account. Do not share keys in chat or commit them.

## 2. Authorize Google Docs and Gmail

1. Open https://console.cloud.google.com/ and create/select a project.
2. Enable Google Docs API and Gmail API (APIs & Services → Library).
3. In Google Auth Platform, configure the consent screen. For an external testing app, add your own Gmail address as a test user. Request the Docs (`https://www.googleapis.com/auth/documents`) and Gmail compose (`https://www.googleapis.com/auth/gmail.compose`) scopes if required. Organization policies may restrict them.
4. Create an OAuth client ID of type **Desktop app** (not Web application). Download the client JSON to a private location outside your repo.
5. Create a blank Google Doc at https://docs.google.com/document/u/0/create. Name it `ChatGPT Pulse AI — Weekly Product Intelligence`. Copy its URL.

## 3. Run the setup

**Google-only mode (no LLM key or Ollama required):** run `npm run setup:google`. Enter the private Desktop OAuth JSON path and the Google Doc URL. Approve Google consent in your own browser. The script checks read access to the document and Gmail drafts without writing or displaying draft content, then starts the local server. Use the baseline **Analyze** button, not the LLM button. This verifies actual Google actions separately from live AI; never label that report LLM-generated.

**Full AI + Google mode:**

Extract the ZIP and open the `chatgpt-pulse-ai` folder in a terminal. Run:

```powershell
npm run setup:live
```

Choose 1 (Ollama) or 2 (Groq). Supply the installed model if requested, the path to the downloaded OAuth JSON, and the Google Doc URL. The script opens Google consent in your browser, validates the OAuth state and PKCE challenge, obtains a temporary token, and checks read access to the Doc. No write is performed during authorization. Return to the terminal and open http://localhost:8080 once the server starts. Tokens are kept in process memory; restart setup after expiry. The Gmail compose scope permits draft management and sending at the API permission level, but this application implements only draft creation and no send endpoint. If consent is blocked, inspect Google Cloud test-user configuration and enabled APIs.

## 4. Run actual workflow and capture evidence

1. For Google-only mode, click the baseline **Analyze** button; otherwise click **Analyze with LLM (server)**. Wait for a completed classification of all eligible uploaded reviews (up to 500). The UI shows provider/model. If classification fails, do not substitute baseline output and label it AI.
2. Review the top three themes, exact quotes, fee evidence and both generated reports. Download the live Markdown and fee snippet. The live model may assign different theme counts from the offline example.
3. Choose **Live Google Docs & Gmail — configured server**. This prepares an exact report and a one-time approval token, without writing anything.
4. For the demo, reject one run and verify no new entry/draft. Analyze again, select live mode, review, and click **Approve & execute**. This performs Docs append and Gmail draft creation. The application has no email-send route.
5. Verify the newly appended entry in your actual Google Doc and open Gmail → Drafts. The draft has no recipient by design. Save screenshots and export the live notes JSON with actual receipts. If a partial failure occurs, inspect both accounts before retrying to avoid duplicate notes.
6. Replace the baseline submission report and simulated previews with the live run evidence before presenting it as real. The included dataset now contains 455 eligible records from the user-supplied Google Play text.

## Evidence status

The 15 automated tests passed, including mocked LLM and Google endpoints. They do **not** establish actual provider inference or Google account writes. This environment has no authorized account credentials or running Ollama model; live execution must be done on your machine. Connecting Google apps to ChatGPT is separate from authorizing the standalone application.

## Official integration documentation
- https://console.groq.com/docs/models
- https://developers.google.com/identity/protocols/oauth2/native-app
- https://developers.google.com/workspace/docs/api/reference/rest/v1/documents/batchUpdate
- https://developers.google.com/workspace/gmail/api/reference/rest/v1/users.drafts/create

## Deployment safety

This Desktop OAuth flow is for localhost. Do not put a personal OAuth access token, refresh token or client JSON in a public repository or an unauthenticated hosted server. A public prototype should use simulation mode or authenticated per-user OAuth with a web client and isolated approval sessions. A local actual-action demo can be recorded separately.

## Version 9 hosting
For hosted setup use `DEPLOYMENT.md` instead of starting the local server with temporary tokens. `npm run setup:hosted-google` uses offline Desktop OAuth consent and exports a private configuration file outside the repository; no writes occur in setup. Hosted live requests require a private demo access key. Use a dedicated demo account. The hosted token-refresh path is implemented but has not been exercised against Google.
