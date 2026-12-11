from reportlab.lib.pagesizes import A4
from reportlab.lib.units import mm
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
import textwrap, json, pathlib
W,H=A4; c=canvas.Canvas("docs/RackFix.pdf",pagesize=A4)
bg=HexColor("#0b0f14");fg=HexColor("#e5e7eb");mut=HexColor("#94a3b8");acc=HexColor("#22c55e")
def page(title,lines):
    c.setFillColor(bg);c.rect(0,0,W,H,fill=1,stroke=0)
    c.setFillColor(acc);c.setFont("Helvetica-Bold",26);c.drawString(20*mm,H-30*mm,title)
    y=H-45*mm;c.setFillColor(fg);c.setFont("Helvetica",12)
    for ln in lines:
        for w in textwrap.wrap(ln,88) or [""]:
            c.drawString(20*mm,y,w);y-=7*mm
        y-=2*mm
    c.setFillColor(mut);c.setFont("Helvetica",9);c.drawString(20*mm,15*mm,"RackFix - Rack It Up 2026 - Developer Tools & Infra - pintu544.github.io/rackfix")
    c.showPage()
page("RackFix",["Paste a failed deploy log. Get root cause, evidence line, exact fix.","In your browser. No account, no token, no repo connection - the log never leaves the device.","Solo build, Rack It Up 2026 (11-13 Dec), Developer Tools & Infra."])
page("Problem",["Autofix tools open PRs but cannot fix platform causes: missing env var, wrong scope/prefix, uncommitted lockfile, port binding.","Chatbots need secrets pasted into a chat and give no verification.","RackFix redacts secrets client-side first, diagnoses against a fixed taxonomy, abstains when unsure, verifies the next deploy."])
page("How it works",["1. Redaction: keys, tokens, DB URLs, JWTs masked before display or export.","2. Signature scorer: 6 core classes deep + 6 secondary; verdict supported / needs-a-check / outside-scope. No fake confidence %.","3. TF-IDF nearest neighbour over gold examples breaks ties only.","4. Env checklist from .env.example names only (scope, NEXT_PUBLIC_/VITE_ prefix, redeploy).","5. Verify loop: resolved / new / same / inconclusive - truncated log is never a pass."])
page("Evidence, honestly",["Gold: 60 hand-written reproduced incidents (6 core x 10), sanitised, provenance per row. Not real user logs.","Untouched blind-2: 12/16 correct, 0 wrong-confident, 4 abstain.","After generalising patterns: blind-2 16/16, fresh blind-3 18/18 (post-fix, labelled).","Ablation (34 cases): signatures 34/34; +seed TF-IDF 34/34; TF-IDF alone 28/34, 6 wrong-confident.","Adaption: 997 expanded rows, validator kept 103, dropped 894. Adapted TF-IDF alone 23/34 vs seed 28/34 - negative delta, shown honestly. AutoScientist blocked (997<1000), unused."])
page("Demo + links",["Live: https://pintu544.github.io/rackfix/","Repo: https://github.com/pintu544/rackfix","Demo flow: paste missing-env log with fake secret -> masked, diagnosed, exact fix -> env checklist -> follow-up log -> resolved.","Static site, zero backend, zero diagnosis API - the privacy promise has no exception."])
c.save();print("pdf done")
