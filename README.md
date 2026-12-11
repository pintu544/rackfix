# RackFix

Paste a failed deploy log, get the root cause, the evidence line, and the exact fix — **in your browser**. No account, no token, no repo connection; the log never leaves the device. Built solo during Rack It Up 2026 (11–13 Dec, Developer Tools & Infra).

## Why
Autofix tools open PRs, but they cannot fix platform causes: a missing env var, the wrong scope/prefix, a lockfile that was never committed, a port binding. Chatbots require pasting secrets into a chat and give no verification. RackFix redacts secrets client-side first, diagnoses against a fixed taxonomy, abstains when it does not know, and verifies the next deploy.

## Features
- Client-side secret redaction (one path feeds evidence view + exported report), highlighted masks
- 6 core classes deep (missing-env-var, node-version, lockfile-mismatch, module-not-found, build-command-wrong, start-port-binding) + 6 secondary signature-only classes; verdict supported / needs-a-check / outside-scope — no fake confidence %
- Signature scorer primary; TF-IDF nearest-neighbour over gold examples breaks ties
- Environment checklist from `.env.example` (values stripped, names only; scope/prefix/redeploy checks)
- Fix-verification loop: resolved / new / same / inconclusive (truncated log is never a pass)
- Copyable redacted Markdown report with an agent fix-prompt section

## Data & Adaption (honest labels)
- Gold: 60 hand-written reproduced incidents (6 core × 10) from documented Vercel/Render/Node error formats, sanitised, provenance per row in `data/gold.json`. Not real user logs.
- Uploaded to Adaption first at kickoff; adapt + expand succeeded with 997 rows. Validator kept 103/997 and dropped 894 (703 off-taxonomy invented classes, 188 evidence not verbatim in prompt, 3 no evidence) - see docs/adaption-validation.json. Ablation (34 cases): signatures 34/34, +seed TF-IDF 34/34, +adapted TF-IDF 34/34, adapted TF-IDF alone 23/34 vs seed alone 28/34: adapted rows did not improve the tie-break, reported as a negative result. AutoScientist attempted and blocked (997 < 1,000-row minimum, then rate limit); no checkpoint serves live diagnosis - labelled unused.
- Blind eval: blind-1 frozen before tuning (30 cases): first pass 22/30, 1 wrong-confident, 7 abstain; after general pattern fixes 30/30 (no longer blind, reported as such). Blind-2 untouched (16 cases): 12/16, 0 wrong-confident, 4 abstain. Gold regression is not a headline number.

### Adaption data insights
Adaption analysed the `deployment_failure_diagnosis` dataset and generated **6 charts in Visualize**. Its reported patterns:
- **Resource-related log signals align most clearly with their diagnosed cause.** Memory, storage, and time-limit signals usually lead to diagnoses in the same family, while build and application errors point to a broader mix of causes.
- **Deployment failures differ most between Render and Vercel in startup and application issues.** Port, startup, and health-check failures are more common on Render, while app-code and runtime failures are more common on Vercel; dependency problems lead on both platforms.

These are dataset-level insights from Adaption, not live-diagnosis accuracy claims; the shipped diagnosis remains the deterministic signature scorer described above.

## Run
Static site: open `public/index.html` via any static server. `node scripts/eval.mjs` runs the blind eval. `python3 scripts/generate_gold.py` regenerates gold data.

## Architecture
Single static page, zero backend, zero diagnosis API — the privacy promise has no exception. Deploy: Netlify static.
