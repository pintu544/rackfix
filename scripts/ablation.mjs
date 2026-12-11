import fs from 'fs';
const html=fs.readFileSync('public/index.html','utf8');
const CLASSES=eval('('+html.match(/const CLASSES=(\{[\s\S]*?\n\});/)[1]+')');
function sig(text){return Object.entries(CLASSES).map(([cls,d])=>{let s=0;for(const p of d.patterns)if(p.test(text))s+=2;return{cls,s}}).filter(x=>x.s>0).sort((a,b)=>b.s-a.s)}
const tokens=s=>s.toLowerCase().match(/[a-z0-9_]+/g)||[];
function tfidf(log,docs,tied){
 const toks=docs.map(d=>tokens(d.prompt));const df={};toks.forEach(d=>[...new Set(d)].forEach(t=>df[t]=(df[t]||0)+1));
 const idf=t=>Math.log((docs.length+1)/((df[t]||0)+1))+1;
 const vec=d=>{const v={};d.forEach(t=>v[t]=(v[t]||0)+idf(t));const n=Math.sqrt(Object.values(v).reduce((a,b)=>a+b*b,0))||1;for(const k in v)v[k]/=n;return v};
 const q=vec(tokens(log));let best={};
 docs.forEach((g,i)=>{if(tied&&!tied.includes(g.class))return;const v=vec(toks[i]);let s=0;for(const k in q)if(v[k])s+=q[k]*v[k];if(!best[g.class]||s>best[g.class])best[g.class]=s});
 const r=Object.entries(best).sort((a,b)=>b[1]-a[1]);return r.length?r[0][0]:'outside-scope';
}
function run(cases,docs,mode){
 let c=0,w=0,a=0;
 for(const x of cases){
  let got;
  if(mode==='tfidf-only') got=tfidf(x.log,docs,null);
  else{const sc=sig(x.log);if(!sc.length)got='outside-scope';else{const tied=sc.filter(y=>y.s===sc[0].s);got=(mode!=='sig'&&tied.length>1)?tfidf(x.log,docs,tied.map(y=>y.cls)):sc[0].cls}}
  if(got===x.expected)c++;else if(got==='outside-scope')a++;else w++;
 }
 return{correct:c,total:cases.length,wrong_confident:w,abstained:a};
}
const cases=[...JSON.parse(fs.readFileSync('data/blind2.json')),...JSON.parse(fs.readFileSync('data/blind3.json'))];
const gold=JSON.parse(fs.readFileSync('data/gold.json'));
let adapted=[];try{adapted=JSON.parse(fs.readFileSync('data/adapted_validated.json'))}catch{}
const out={cases:cases.length,
 signatures_only:run(cases,gold,'sig'),
 sig_plus_seed_tfidf:run(cases,gold,'seed'),
 seed_tfidf_only:run(cases,gold,'tfidf-only'),
 adapted_rows:adapted.length,
 sig_plus_adapted_tfidf:adapted.length?run(cases,[...gold,...adapted],'adapted'):null,
 adapted_tfidf_only:adapted.length?run(cases,adapted,'tfidf-only'):null,
 note:'blind2+blind3; blind2 patterns were generalised after its first pass (12/16 untouched), so this is not a pristine blind number. Untouched blind2 = 12/16, 0 wrong-confident.'};
console.log(JSON.stringify(out,null,2));fs.writeFileSync('docs/ablation.json',JSON.stringify(out,null,2));
