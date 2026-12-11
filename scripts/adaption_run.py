import os, subprocess, json, pathlib, time, sys
os.environ.update(http_proxy="http://127.0.0.1:8888", https_proxy="http://127.0.0.1:8888")
for k in ["HTTP_PROXY","HTTPS_PROXY","ALL_PROXY","all_proxy","NO_PROXY","no_proxy"]: os.environ.pop(k,None)
raw = subprocess.check_output(["python3", os.path.expanduser("~/workspace/custom-connectors/custom.doppler/bin/doppler.py"),
 "get","--project","muse","--config","dev","ADAPTION_API_KEY"], text=True).strip()
d=json.loads(raw); key=d["value"]["computed"] if isinstance(d.get("value"),dict) and d["value"].get("computed") else d["value"].get("raw") if isinstance(d.get("value"),dict) else d["value"]
from adaption import Adaption
import httpx
client = Adaption(api_key=key, http_client=httpx.Client(proxy="http://127.0.0.1:8888", verify=False, timeout=180))
out={"gold_rows":60,"target_total":1000}
def dump(x): return x.model_dump() if hasattr(x,"model_dump") else str(x)
try:
    up = client.datasets.upload_file("data/gold.csv", name="rackfix-gold-60-deploy-log-diagnosis")
    out["upload"]=dump(up); ds_id=out["upload"].get("dataset_id") or out["upload"].get("id"); out["dataset_id"]=ds_id
    print("dataset_id",ds_id,flush=True)
    for i in range(30):
        st=dump(client.datasets.get_status(ds_id)); print("status",i,st,flush=True); out["import_status"]=st
        if st.get("row_count") or st.get("status") in ("awaiting_input","succeeded","failed"): break
        time.sleep(10)
    mapping={"prompt":"prompt","completion":"completion"}
    expand={"similar_rows":940}
    try:
        est=client.datasets.adapt(ds_id, column_mapping=mapping, expand=expand, estimate=True)
        out["estimate"]=dump(est); print("estimate",out["estimate"],flush=True)
        run=client.datasets.adapt(ds_id, column_mapping=mapping, expand=expand)
    except Exception as e:
        out["expand_error"]=f"{type(e).__name__}: {e}"[:800]; print("expand failed, plain adapt",out["expand_error"],flush=True)
        est=client.datasets.adapt(ds_id, column_mapping=mapping, estimate=True); out["estimate_plain"]=dump(est); print("estimate_plain",out["estimate_plain"],flush=True)
        run=client.datasets.adapt(ds_id, column_mapping=mapping)
    out["adapt"]=dump(run); print("adapt",out["adapt"],flush=True)
    pathlib.Path("docs/adaption-run.json").write_text(json.dumps(out,indent=2,default=str))
    # poll up to ~25 min
    for i in range(75):
        st=dump(client.datasets.get_status(ds_id)); print("poll",i,st,flush=True); out["status"]=st
        pathlib.Path("docs/adaption-run.json").write_text(json.dumps(out,indent=2,default=str))
        if st.get("status") in ("succeeded","failed"): break
        time.sleep(20)
    if out.get("status",{}).get("status")=="succeeded":
        dl=client.datasets.download(ds_id, file_format="csv")
        data=dl.read(); pathlib.Path("data/adaption_adapted.csv").write_bytes(data); out["downloaded_bytes"]=len(data)
        print("downloaded",len(data),flush=True)
except Exception as e:
    import traceback; traceback.print_exc(); out["error"]=f"{type(e).__name__}: {e}"[:1000]
pathlib.Path("docs/adaption-run.json").write_text(json.dumps(out,indent=2,default=str))
print(json.dumps(out,default=str)[:2000])
