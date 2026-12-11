import hashlib, json, os, sys, time, urllib.error, urllib.parse, urllib.request
sys.path.insert(0,"/opt/muse/skills/custom-connector-setup/bin")
from dynamic_credentials import add_surrogate_to_request
HOST="api.netlify.com"; CONNECTOR="custom.netlify"; ACCOUNT_SLUG="vikash99921"
SITE_NAMES=["rackfix","rackfix-2026","rackfix-deploy"]
PUBLIC=os.path.join(os.path.dirname(__file__),"..","public")
class NoRedirect(urllib.request.HTTPRedirectHandler):
    def redirect_request(self,*a): raise RuntimeError("redirect refused")
def api(path,method="GET",body=None,ct="application/json",timeout=60):
    data=json.dumps(body).encode() if (body is not None and ct=="application/json") else body
    req=urllib.request.Request(f"https://{HOST}{path}",data=data,method=method)
    if data is not None: req.add_header("Content-Type",ct)
    add_surrogate_to_request(req,CONNECTOR,allowed_hosts=[HOST])
    try:
        with urllib.request.build_opener(NoRedirect()).open(req,timeout=timeout) as r:
            raw=r.read()
            try: return r.status,json.loads(raw.decode())
            except ValueError: return r.status,raw
    except urllib.error.HTTPError as e:
        raise RuntimeError(f"{method} {path} -> {e.code}: {e.read().decode()[:500]}")
files={};by={}
for root,_,names in os.walk(PUBLIC):
    for n in names:
        local=os.path.join(root,n);rel=os.path.relpath(local,PUBLIC).replace(os.sep,"/")
        d=hashlib.sha1(open(local,'rb').read()).hexdigest();files["/"+rel]=d;by.setdefault(d,("/"+rel,local))
_,sites=api("/api/v1/sites");site=next((s for s in sites if s.get("name") in SITE_NAMES),None)
if not site:
    for name in SITE_NAMES:
        try: _,site=api("/api/v1/sites",method="POST",body={"name":name,"account_slug":ACCOUNT_SLUG});break
        except RuntimeError as e: print(name,e,file=sys.stderr)
print("site",site["name"],site["id"],file=sys.stderr)
_,deploy=api(f"/api/v1/sites/{site['id']}/deploys",method="POST",body={"files":files})
did=deploy["id"];print("deploy",did,deploy.get("state"),file=sys.stderr)
for d in deploy.get("required") or []:
    key,local=by[d]
    api(f"/api/v1/deploys/{did}/files/{urllib.parse.quote(key.lstrip('/'),safe='/')}",method="PUT",body=open(local,'rb').read(),ct="application/octet-stream",timeout=120)
    print("uploaded",key,file=sys.stderr)
state=deploy.get("state");deadline=time.time()+360
while state not in ("ready","error"):
    if time.time()>deadline: raise RuntimeError(f"stuck {state}")
    time.sleep(8);_,deploy=api(f"/api/v1/deploys/{did}");state=deploy.get("state");print(state,file=sys.stderr)
print(json.dumps({"site_name":site["name"],"site_url":site.get("ssl_url") or site.get("url"),"deploy_id":did,"state":state},indent=2))
