import fs from 'fs';
const html=fs.readFileSync('public/index.html','utf8');
const m=html.match(/const CLASSES=(\{[\s\S]*?\n\});/);
const CLASSES=eval('('+m[1]+')');
function diagnose(text){
 const scored=Object.entries(CLASSES).map(([cls,def])=>{let s=0;for(const p of def.patterns)if(p.test(text))s+=2;return{cls,s}}).filter(x=>x.s>0).sort((a,b)=>b.s-a.s);
 return scored.length?scored[0].cls:'outside-scope';
}
const blind=JSON.parse(fs.readFileSync('data/blind.json','utf8'));
let correct=0,wrong=0,abstained=0;const rows=[];
for(const c of blind){const got=diagnose(c.log);const ok=got===c.expected;if(ok)correct++;else if(got==='outside-scope')abstained++;else wrong++;rows.push({expected:c.expected,got,ok,log:c.log.slice(0,80)})}
console.log(JSON.stringify({total:blind.length,correct,wrong_confident:wrong,abstained_wrong:abstained},null,2));
rows.filter(r=>!r.ok).forEach(r=>console.log('MISS',r));
// gold self-check (regression only, labelled)
const gold=JSON.parse(fs.readFileSync('data/gold.json','utf8'));
let g=0;for(const r of gold){if(diagnose(r.prompt)===r.class)g++}
console.log(`gold regression (not headline): ${g}/${gold.length}`);
fs.writeFileSync('docs/eval.json',JSON.stringify({blind:{total:blind.length,correct,wrong_confident:wrong,abstained_wrong:abstained,rows},gold_regression:`${g}/${gold.length}`},null,2));
