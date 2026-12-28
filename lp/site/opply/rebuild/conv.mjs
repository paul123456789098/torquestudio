import {createRequire} from 'module'; import fs from 'fs'; const sharp=createRequire('/opt/npm-tools/')('sharp');
// node conv.mjs lo|hi [bgA bgB goods bgG goodsG]
const [,,q='lo',...w]=process.argv; const lo=q=='lo',M='mac/'+(lo?'lo_':''),D='dev/assets/'; const all=w.length?w:['bgA','bgB','goods','bgG','goodsG']; const o=(v,e=5)=>({quality:v,chromaSubsampling:'4:4:4',effort:lo?2:e});
for(const n of all){ const f=M+n+'.png'; if(!fs.existsSync(f)){ console.log('no',f); continue; } let s=sharp(f); const m=await s.metadata();
  if(n=='bgA')await s.removeAlpha().avif(o(90)).toFile(D+'bgA.avif');
  if(n=='bgB'){ const W=m.width,H=m.height,k=W/3728; const r={left:Math.round(1640*k),top:Math.round(1560*k)}; r.width=Math.round(1480*k); r.height=Math.round(1130*k); await s.removeAlpha().extract(r).avif(o(84)).toFile(D+'bgB.avif'); fs.writeFileSync(D+'bg.json',JSON.stringify({W,H,b:[r.left,r.top,r.width,r.height]})); }
  if(n=='goods')await s.avif(o(86)).toFile(D+'goods.avif'); if(n=='bgG')await s.removeAlpha().avif(o(80)).toFile(D+'bgG.avif'); if(n=='goodsG')await s.avif(o(76)).toFile(D+'goodsG.avif');
  console.log(n,m.width,m.height,fs.statSync(D+n+'.avif').size/1024|0,'KB'); }
