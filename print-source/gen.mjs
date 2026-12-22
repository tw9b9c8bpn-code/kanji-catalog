// Writes 1 file a word: prints/<id>.json = {w: the word's row, g: outlines of its characters, s: shapes of its picture}, and index.json.
import fs from 'fs';import {execSync} from 'child_process';
const old=fs.readFileSync('../print/main.js','utf8').split('// Card colors')[0];
const {SCENES,WORDS,MORE}=new Function(fs.readFileSync('scenes.js','utf8')+fs.readFileSync('scenes2.js','utf8')+old+fs.readFileSync('words2.js','utf8')+';return {SCENES,WORDS,MORE}')();
const all=[];const M=[...MORE];WORDS.forEach(w=>{all.push(w);for(let i=0;i<2&&M.length;i++)all.push(M.shift())});all.push(...M);
const names=all.map(w=>w[0]),ids=names.map((n,i)=>n==='sun'?'sun':String(i+1).padStart(4,'0'));if(new Set(ids).size!==ids.length)throw 'dup';
for(const id of Object.keys(SCENES))if(!names.includes(id))console.log('no word for',id);
fs.writeFileSync('chars.txt',[...new Set(all.flatMap(w=>[...w[1]]))].join(''));
execSync('python3 glyphs2.py');const G=JSON.parse(fs.readFileSync('glyphs.json','utf8'));
const dir='/home/claude/kanji-catalog/prints';fs.mkdirSync(dir,{recursive:true});let max=0,tot=0;
const round=d=>d.replace(/-?\d+\.\d+/g,v=>String(Math.round(v*10)/10)).replace(/([A-Z]) /g,'$1');
fs.rmSync(dir,{recursive:true});fs.mkdirSync(dir);for(const [k,w] of all.entries()){const s=SCENES[w[0]]().map(([c,d,k])=>k?[c,round(d),Math.round(k*100)/100]:[c,round(d)]);const j=JSON.stringify({w:w.slice(1),g:[...w[1]].map(c=>G[c]),s});fs.writeFileSync(`${dir}/${ids[k]}.json`,j);const n=Buffer.byteLength(j);tot+=n;if(n>max){max=n;console.log(w[0],n)}
 if([...w[7]].length!==1||w.length!==12)console.log('row?',w[0]);}
fs.writeFileSync(dir+'/index.json',JSON.stringify(ids));
const base='https://raw.githubusercontent.com/tw9b9c8bpn-code/kanji-catalog/main/prints/';const r={};for(const id of [...ids,'index'])r[base+id+'.json']=JSON.parse(fs.readFileSync(`${dir}/${id}.json`,'utf8'));fs.writeFileSync('replies.json',JSON.stringify(r));
console.log(ids.length,'total',tot);
