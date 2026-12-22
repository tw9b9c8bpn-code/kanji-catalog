import fs from 'fs';
const P='/home/claude/print2/';const src=['scenes','scenes2','scenes3','scenes4','scenes5','scenes6','scenes7','scenes8','scenes9','scenes10','fix','pattern','art'].map(f=>fs.readFileSync(P+f+'.js','utf8')).join('\n');
const {art,SCENES}=new Function(src+';return {art,SCENES}')();
const round=d=>d.replace(/-?\d+\.\d+/g,v=>String(Math.round(v*10)/10)).replace(/([A-Z]) /g,'$1');
const D='/home/claude/kanji-catalog/names/art';fs.mkdirSync(D,{recursive:true});
const used=new Set(JSON.parse(fs.readFileSync('out.json','utf8')).map(x=>x.sc));let bad=[],t=0;
for(const n of used){if(!SCENES[n]){bad.push(n);continue}const A=art(n);const j=JSON.stringify({s:A.s.map(([c,d,k])=>k?[c,round(d),Math.round(k*100)/100]:[c,round(d)]),...(A.b?{b:A.b}:{})});t+=j.length;fs.writeFileSync(`${D}/${n}.json`,j)}
console.log(used.size,'pictures',t,'bad',bad);
