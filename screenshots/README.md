# Execution screenshots

The capture job runs the actual public interface against a local Node server with no Groq credential. It explicitly selects local rule-based analysis, captures the pending approval, rejects one run, approves a second run, checks that the decision history survives refresh, and records the local Notes document and unsent draft. These are browser execution screenshots, **not** live Groq or Google evidence. See the [GitHub Actions run](https://github.com/BarhateSanket/ChatGPT-Pulse-AI/actions/workflows/capture-local-evidence.yml) for status and artifacts. If no PNGs are present, the job has not successfully committed them.

Expected files: 01-local-review-intelligence.png, 02-local-weekly-pulse.png, 03-local-fee-explainer.png, 04-local-pending-approval.png, 05-local-approved.png, 06-local-decision-history.png, 07-local-saved-document.png, 08-local-unsent-draft.png.

To reproduce locally: `npm install --no-save --package-lock=false playwright`, `npx playwright install chromium`, `node scripts/capture-evidence.mjs`.

For external execution evidence, authorize the private n8n workflow, then save the actual appended Google Doc, created Gmail draft, and n8n execution result screenshots here. Do not include access tokens, credentials, personal email addresses, or unrelated browser tabs. No external screenshots are currently claimed.

**Current capture status:** The first GitHub Actions run (47634046400) ended in failure before reporting any job steps. The job log endpoint returned no available log. The cause is not established, and no new browser PNGs have been verified in the repository. Historical screenshots supplied by the project owner on 1 Dec 2026 document the previous live Groq analysis and fee/pulse, not the updated UI or real Google execution.
