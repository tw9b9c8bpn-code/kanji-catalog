// Writes 1 file a word: prints/<id>.json = {w: the word's row, g: outlines of its characters, s: shapes of its picture}, and index.json.
import fs from 'fs';import {execSync} from 'child_process';
const old=fs.readFileSync('../print/main.js','utf8').split('// Card colors')[0];
const {sized,romaji,SCENES,WORDS,MORE,NEW3,NEW4,SHORT}=new Function(fs.readFileSync('scenes.js','utf8')+['scenes2','scenes3','scenes4','scenes5','scenes6','scenes7','scenes8'].map(f=>fs.readFileSync(f+'.js','utf8')).join('\n')+old+fs.readFileSync('words2.js','utf8')+fs.readFileSync('words3.js','utf8')+fs.readFileSync('words4.js','utf8')+';return {sized,romaji,SCENES,WORDS,MORE,NEW3,NEW4,SHORT}')();
const all=[];const M=[...MORE];WORDS.forEach(w=>{all.push(w);for(let i=0;i<2&&M.length;i++)all.push(M.shift())});all.push(...M);/* mix the new ones in a fixed order, so that animals and food do not come in blocks */const N3=NEW3.map((w,i)=>[(i*77)%NEW3.length,w]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);all.push(...N3);const N4=NEW4.map((w,i)=>[(i*77)%NEW4.length,w]).sort((a,b)=>a[0]-b[0]).map(x=>x[1]);all.push(...N4);for(const w of all){w.push(romaji(w[9]));if(SHORT[w[1]])w[5]=SHORT[w[1]];}
const names=all.map(w=>w[0]),ids=names.map((n,i)=>n==='sun'?'sun':String(i+1).padStart(4,'0'));if(new Set(ids).size!==ids.length)throw 'dup';
for(const id of Object.keys(SCENES))if(!names.includes(id))console.log('no word for',id);
fs.writeFileSync('chars.txt',[...new Set(all.flatMap(w=>[...w[1]]))].join(''));
execSync('python3 glyphs2.py');const G=JSON.parse(fs.readFileSync('glyphs.json','utf8'));
const dir='/home/claude/kanji-catalog/prints';fs.mkdirSync(dir,{recursive:true});let max=0,tot=0;
const round=d=>d.replace(/-?\d+\.\d+/g,v=>String(Math.round(v*10)/10)).replace(/([A-Z]) /g,'$1');
fs.rmSync(dir,{recursive:true});fs.mkdirSync(dir);for(const [k,w] of all.entries()){const s=sized(w[0]).map(([c,d,k])=>k?[c,round(d),Math.round(k*100)/100]:[c,round(d)]);const j=JSON.stringify({w:w.slice(1),g:[...w[1]].map(c=>G[c]),s});fs.writeFileSync(`${dir}/${ids[k]}.json`,j);const n=Buffer.byteLength(j);tot+=n;if(n>max)max=n;if(n>9000)console.log(w[0],n)
 if([...w[7]].length!==1||w.length!==13)console.log('row?',w[0]);}
fs.writeFileSync(dir+'/index.json',JSON.stringify(ids));
const base='https://raw.githubusercontent.com/tw9b9c8bpn-code/kanji-catalog/main/prints/';const r={};for(const id of [...ids,'index'])r[base+id+'.json']=JSON.parse(fs.readFileSync(`${dir}/${id}.json`,'utf8'));fs.writeFileSync('replies.json',JSON.stringify(r));
for(const w of all){const wide=[...w[2]].length*13+w[3].length*7+8;if(wide>150)console.log('wide',w[1],Math.round(wide));if(w[12].length>34||w[10].length>42)console.log('long',w[1],w[12],'|',w[10])}const seen={};for(const w of all){if(seen[w[1]])console.log('DUP',w[1]);seen[w[1]]=1}fs.writeFileSync('list.txt',all.map(w=>[w[1],w[3],w[4],w[12]].join(' | ')).join('\n'));console.log(ids.length,'total',tot);
