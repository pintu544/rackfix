from PIL import Image, ImageDraw, ImageFont
import pathlib, subprocess, textwrap
F="/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf"; FR="/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"; FM="/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf"
slides=[
 ("RackFix","Paste a failed deploy log.\nGet root cause, evidence, exact fix.\nIn your browser - log never leaves device.",8),
 ("1. Paste the log","Vercel build\nError: Missing required environment\nvariable: DATABASE_URL\nOPENAI_API_KEY=[REDACTED-KEY]\n\nSecret masked client-side first.",10),
 ("2. Diagnosis","supported\nMissing environment variable\nmissing-env-var\n\nEvidence line shown.\nNo fake confidence %.",10),
 ("3. Exact fix","Add variable in platform settings\nCorrect scope: Preview vs Production\nNEXT_PUBLIC_ / VITE_ prefix if browser\nRedeploy - env changes need it",10),
 ("4. Env checklist",".env.example names only, values stripped\nDATABASE_URL - named in log, check first\nNEXT_PUBLIC_API_URL - browser-exposed",10),
 ("5. Verify","Paste follow-up log:\nDeployment Ready. Production live.\n\nVerdict: resolved\n(truncated log = inconclusive, never pass)",10),
 ("Evidence, honestly","Blind-2 untouched: 12/16, 0 wrong-confident\nPost-fix blind-3: 18/18\nSignatures 34/34, TF-IDF alone 28/34\nAdaption expand ~1,000 rows in progress",10),
 ("Try it","pintu544.github.io/rackfix\ngithub.com/pintu544/rackfix\n\nStatic. Zero backend. Zero diagnosis API.",8),
]
pathlib.Path("/tmp/rackfix-slides").mkdir(exist_ok=True)
for i,(t,body,dur) in enumerate(slides):
    im=Image.new("RGB",(1280,720),(11,15,20));d=ImageDraw.Draw(im)
    d.text((70,60),t,font=ImageFont.truetype(F,54),fill=(34,197,94))
    y=170
    for ln in body.split("\n"):
        d.text((70,y),ln,font=ImageFont.truetype(FM if i in (1,) else FR,30),fill=(229,231,235));y+=44
    d.text((70,660),"RackFix - Rack It Up 2026",font=ImageFont.truetype(FR,20),fill=(148,163,184))
    im.save(f"/tmp/rackfix-slides/{i:02d}.png")
    pathlib.Path(f"/tmp/rackfix-slides/{i:02d}.txt").write_text(str(dur))
# concat
with open("/tmp/rackfix-slides/list.txt","w") as f:
    for i,(t,b,dur) in enumerate(slides):
        f.write(f"file '/tmp/rackfix-slides/{i:02d}.png'\nduration {dur}\n")
    f.write(f"file '/tmp/rackfix-slides/{len(slides)-1:02d}.png'\n")
subprocess.check_call(["ffmpeg","-y","-f","concat","-safe","0","-i","/tmp/rackfix-slides/list.txt","-f","lavfi","-i","anullsrc=r=44100:cl=stereo","-shortest","-c:v","libx264","-pix_fmt","yuv420p","-r","30","-c:a","aac","docs/rackfix-demo.mp4"],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
print("video done")
