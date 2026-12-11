import fs from 'fs';
const html=fs.readFileSync('public/index.html','utf8');
const CLASSES=eval('('+html.match(/const CLASSES=(\{[\s\S]*?\n\});/)[1]+')');
const diag=t=>{const sc=Object.entries(CLASSES).map(([cls,d])=>{let s=0;for(const p of d.patterns)if(p.test(t))s+=2;return{cls,s}}).filter(x=>x.s>0).sort((a,b)=>b.s-a.s);return sc.length?sc[0].cls:'outside-scope'};
const out={};
for(const name of ['blind','blind2','blind3']){
 const cases=JSON.parse(fs.readFileSync(`data/${name}.json`,'utf8'));let c=0,w=0,a=0;const miss=[];
 for(const x of cases){const g=diag(x.log);if(g===x.expected)c++;else if(g==='outside-scope'){a++;miss.push([x.expected,g,x.log.slice(0,70)])}else{w++;miss.push([x.expected,g,x.log.slice(0,70)])}}
 out[name]={total:cases.length,correct:c,wrong_confident:w,abstained_wrong:a,miss};console.log(name,out[name]);
}
const gold=JSON.parse(fs.readFileSync('data/gold.json','utf8'));let g=0;for(const r of gold)if(diag(r.prompt)===r.class)g++;
out.gold_regression=`${g}/${gold.length}`;console.log('gold',out.gold_regression);
fs.writeFileSync('docs/eval-all.json',JSON.stringify(out,null,2));
