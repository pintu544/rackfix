import csv, json, re, collections, pathlib
CLASSES={"missing-env-var","node-version","lockfile-mismatch","module-not-found","build-command-wrong","start-port-binding"}
rows=list(csv.DictReader(open("data/adaption_adapted.csv")))
print("cols",rows[0].keys() if rows else None,"rows",len(rows))
kept=[];dropped=collections.Counter()
for r in rows:
    prompt=(r.get("enhanced_prompt") or r.get("prompt") or "").strip()
    comp=(r.get("enhanced_completion") or r.get("completion") or "").strip()
    m=re.search(r"Class:\s*([a-z-]+)",comp)
    if not prompt or not comp: dropped["empty"]+=1;continue
    if not m or m.group(1) not in CLASSES: dropped["bad_class"]+=1;continue
    ev=re.search(r"Evidence:\s*(.+)",comp)
    if not ev: dropped["no_evidence"]+=1;continue
    # evidence should appear in prompt (allow truncation)
    ev_txt=ev.group(1).strip()[:60]
    if ev_txt and ev_txt not in prompt: dropped["evidence_not_in_prompt"]+=1;continue
    if re.search(r"(sk-[A-Za-z0-9]{12,}|ghp_[A-Za-z0-9]{20,})",prompt+comp): dropped["secret_like"]+=1;continue
    kept.append({"prompt":prompt,"completion":comp,"class":m.group(1)})
# dedupe prompts
seen=set();uniq=[]
for k in kept:
    if k["prompt"] in seen: dropped["duplicate_prompt"]+=1;continue
    seen.add(k["prompt"]);uniq.append(k)
out={"total":len(rows),"kept":len(uniq),"dropped":dict(dropped),"per_class":dict(collections.Counter(k["class"] for k in uniq))}
pathlib.Path("docs/adaption-validation.json").write_text(json.dumps(out,indent=2))
pathlib.Path("data/adapted_validated.json").write_text(json.dumps(uniq,indent=2))
print(json.dumps(out,indent=2))
