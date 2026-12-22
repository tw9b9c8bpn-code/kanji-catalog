import fs from 'fs';
const P='/home/claude/print2/';const src=['scenes','scenes2','scenes3','scenes4','scenes5','scenes6','scenes7','scenes8','scenes9','scenes10','fix','pattern','art'].map(f=>fs.readFileSync(P+f+'.js','utf8')).join('\n');
const {art}=new Function(src+';return {art}')();
const R=JSON.parse(fs.readFileSync('all.json','utf8')),G=JSON.parse(fs.readFileSync('glyphs.json','utf8'));
const round=d=>d.replace(/-?\d+\.\d+/g,v=>String(Math.round(v*10)/10)).replace(/([A-Z]) /g,'$1');
const FL={a:'kanji choisis pour le son',o:'origine discutée'};
// first the well-known ones by chance order: a fixed shuffle that mixes the kinds; the place of the trip leads
const first=R.findIndex(r=>r.n==='新御徒町');const rest=R.filter((_,i)=>i!==first).map((r,i)=>[(i*137)%306,r]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);const all=[R[first],...rest];
const dir='/home/claude/kanji-catalog/places';fs.rmSync(dir,{recursive:true,force:true});fs.mkdirSync(dir);
const base='https://raw.githubusercontent.com/tw9b9c8bpn-code/kanji-catalog/main/places/';const rep={},ix=[];let tot=0,max=0;
all.forEach((r,i)=>{const id=String(i+1).padStart(4,'0');const A=art(r.sc);const o={n:{w:r.n,k:r.k,r:r.r,h:r.hv},k:r.kind,l:{j:r.lab[0],f:r.lab[1],r:r.reg},f:FL[r.fl]||'',p:r.p,c:r.note,g:[...r.n].map(c=>G[c]),s:A.s.map(([c,d,k])=>k?[c,round(d),Math.round(k*100)/100]:[c,round(d)]),...(A.b?{b:A.b}:{})};
 const j=JSON.stringify(o);const n=Buffer.byteLength(j);tot+=n;max=Math.max(max,n);if(n>10500)console.log(r.n,n);fs.writeFileSync(`${dir}/${id}.json`,j);rep[base+id+'.json']=JSON.parse(j);ix.push([id,r.n,r.kind]);if(i===0)fs.writeFileSync('first.json',j)});
fs.writeFileSync(dir+'/index.json',JSON.stringify(ix));rep[base+'index.json']=ix;fs.writeFileSync('replies.json',JSON.stringify(rep));console.log(all.length,'avg',tot/all.length|0,'max',max);
