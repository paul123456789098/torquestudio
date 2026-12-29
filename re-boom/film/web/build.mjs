// one self-contained html: page, the first shot, the program, then the rest of the film (the page wakes up before everything has come)
import fs from 'fs';import {buildSync} from './node_modules/esbuild/lib/main.js';
const D='dist/',b64=f=>fs.readFileSync(D+f).toString('base64');
const r=buildSync({entryPoints:['src/main.js'],bundle:true,format:'iife',minify:true,write:false,target:['chrome111','safari16.4','firefox115']});
const js=r.outputFiles[0].text.replace(/<\/script/gi,'<\\/script');
const css=fs.readFileSync('src/style.css','utf8').replace(/url\(\.\.\/dist\/(lato\d+\.woff2)\)/g,(_,f)=>`url(data:font/woff2;base64,${b64(f)})`).replace(/\/\*.*?\*\//gs,'').replace(/\n+/g,'\n').replace(/\s*([{};:,>])\s*/g,(m,c)=>c===':'||c===','||c==='>'?m.trim()===c?c:m:c);
let h=fs.readFileSync('index.html','utf8');
h=h.replace('<link rel="stylesheet" href="src/style.css">',()=>`<style>${css}</style>`).replace(/src="dist\/([\w.]+\.webp)"/g,(_,f)=>`src="data:image/webp;base64,${b64(f)}"`);
const all=fs.readdirSync(D),has=f=>all.includes(f),shot=n=>{if(!has(n+'.json')){console.log('no',n);return []}const j=JSON.parse(fs.readFileSync(D+n+'.json'));return [n+'.json',n+'_aux.avif',...j.layers.map(k=>`${n}_${k}.avif`)]};
const opt=f=>f.filter(has),PH=has('p_hero.json')&&!process.argv.includes('wide');
const head=p=>[...shot(p+'hero'),p+'hero.msh',p+'hero_rope.avif',p+'hero_bg.avif'],wall=p=>has(p+'wall.json')?[p+'wall.json',...['env','boxes','bulbs','alb','nor'].map(k=>`${p}wall_${k}.avif`),p+'wall_rope.webp']:[];
const clip=k=>has(k+'.json')?[k+'.json',k+'_flow.avif',...[...Array(JSON.parse(fs.readFileSync(D+k+'.json')).n)].map((_,i)=>`${k}_${String(i).padStart(2,'0')}.avif`)]:[];
const tail=p=>[...shot(p+'games'),...shot(p+'coins'),...wall(p),...shot(p+'sky'),...shot(p+'hall0'),...shot(p+'hall1'),...shot(p+'after')];
const first=[...(PH?head('p_'):[]),...head(''),'smoke.avif'];
const rest=['ring.avif','coin.avif',...(PH?clip('p_boom'):[]),...clip('boom'),'field.avif','hall.msh',...(PH?tail('p_'):[]),...tail('')];
const tag=f=>`<script type="text/plain" id="d-${f}">${b64(f)}</script>`;
h=h.replace('<script type="module" src="out/main.js"></script>',()=>opt(first).map(tag).join('\n')+`\n<script>${js}</script>\n`+opt(rest).map(tag).join('\n'));
const out=process.argv[2]||'booming-games.html';fs.writeFileSync(out,h);const S=l=>opt(l).reduce((a,f)=>a+fs.statSync(D+f).size,0)/1048576;console.log(out,(h.length/1048576).toFixed(2)+' MB','js',(js.length/1024).toFixed(0)+' KB','first',S(first).toFixed(2),'rest',S(rest).toFixed(2),'left out:',all.filter(f=>!first.includes(f)&&!rest.includes(f)&&!/^lato|^feat/.test(f)).join(' '));
