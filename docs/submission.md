# RackFix — Unstop submission pack (submit by 13 Dec 16:00 IST, buffer 2h)

- Event: Rack It Up 2026, Developer Tools & Infra, solo Tech Bro
- Live: https://pintu544.github.io/rackfix/
- Repo: https://github.com/pintu544/rackfix
- Video: docs/rackfix-demo.mp4 (86s, slide demo; upload YouTube/Drive before filing, paste link)
- PDF: docs/RackFix.pdf

## Description (paste)
RackFix: paste a failed deploy log, get the root cause, the evidence line, and the exact fix — in your browser. No account, no token, no repo connection; the log never leaves the device. Secrets are redacted client-side first. Six core classes deep (missing env var, Node version, lockfile mismatch, module not found, wrong build command, port binding) plus six secondary; verdict supported / needs-a-check / outside-scope with abstention instead of fake confidence. Env checklist from .env.example names only, and a fix-verification loop (resolved/new/same/inconclusive; truncated log never passes).

Data, honestly: 60 hand-written reproduced gold incidents uploaded to Adaption first at kickoff (dataset b50c4f49-fd95-45ba-a6e3-dee0163108cd), adapt+expand toward ~1,000 rows; validator dropped-count and seed-vs-adapted ablation in repo docs. Untouched blind-2: 12/16, 0 wrong-confident, 4 abstain. Post-fix blind-3: 18/18. Ablation: signatures 34/34, TF-IDF alone 28/34. No trained-model claim unless a checkpoint serves live diagnosis.

Adaption data insights: Adaption analysed the deployment_failure_diagnosis dataset and generated 6 charts in Visualize. Resource-related log signals align most clearly with their diagnosed cause — memory, storage, and time-limit signals usually lead to diagnoses in the same family, while build and application errors point to a broader mix. Deployment failures differ most between Render and Vercel in startup and application issues — port, startup, and health-check failures are more common on Render, app-code and runtime failures are more common on Vercel, and dependency problems lead on both platforms. These are dataset-level insights, not live-diagnosis accuracy claims.

## Pre-submission checklist
- [ ] Adaption download + validator + ablation updated in README/results.json
- [ ] AutoScientist attempt recorded (or honest unused)
- [ ] Video uploaded, link works logged-out
- [ ] Live link + repo verified logged-out, mobile check
- [ ] PDF attached if form asks
- [ ] Submit, screenshot confirmation
