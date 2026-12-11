import csv,json,re,collections,pathlib
MAP=[("missing-env-var",r"environment variable|env var|missing.*config.*key"),
("node-version",r"runtime version|node.*version|unsupported runtime|engine"),
("lockfile-mismatch",r"lockfile|lock file"),
("module-not-found",r"missing dependency|missing production dependency|module|dependency.*not found|import"),
("build-command-wrong",r"build output|build command|build context|missing configuration file|output directory"),
("start-port-binding",r"port binding|port conflict|port.*hardcoded|health check")]
rows=list(csv.DictReader(open("data/adaption_adapted.csv")))
kept=[];dropped=collections.Counter()
for r in rows:
 prompt=(r.get("prompt") or "").strip(); comp=(r.get("enhanced_completion") or r.get("completion") or "").strip()
 orig=re.search(r"Class:\s*([a-z-]+)",r.get("completion") or "")
 cls=orig.group(1) if orig else None
 if not cls:
  m=re.search(r"Root-cause class\**:\s*\**([^\n]+)",comp)
  name=m.group(1).strip().lower() if m else ""
  for c,pat in MAP:
   if re.search(pat,name):cls=c;break
 if not prompt or not comp:dropped["empty"]+=1;continue
 if not cls:dropped["off_taxonomy_class"]+=1;continue
 ev=re.search(r"Evidence(?: line)?\**:\s*`?([^\n`]+)",comp)
 if not ev:dropped["no_evidence"]+=1;continue
 if ev.group(1).strip()[:50] not in prompt:dropped["evidence_not_in_prompt"]+=1;continue
 if re.search(r"(sk-[A-Za-z0-9]{12,}|ghp_[A-Za-z0-9]{20,})",prompt+comp):dropped["secret_like"]+=1;continue
 kept.append({"prompt":prompt,"completion":comp,"class":cls,"source":r.get("expand_row_source") or "gold"})
seen=set();uniq=[]
for k in kept:
 if k["prompt"] in seen:dropped["duplicate_prompt"]+=1;continue
 seen.add(k["prompt"]);uniq.append(k)
out={"total":len(rows),"kept":len(uniq),"dropped_total":len(rows)-len(uniq),"dropped":dict(dropped),
"per_class":dict(collections.Counter(k["class"] for k in uniq)),
"per_source":dict(collections.Counter(k["source"] for k in uniq)),
"note":"Expand invented many off-taxonomy classes; validator keeps only rows mapping to the 6 core classes with evidence verbatim in prompt. Expanded rows labelled expanded, never real."}
pathlib.Path("docs/adaption-validation.json").write_text(json.dumps(out,indent=2))
pathlib.Path("data/adapted_validated.json").write_text(json.dumps(uniq,indent=2))
print(json.dumps(out,indent=2))
