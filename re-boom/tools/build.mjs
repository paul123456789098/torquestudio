// one self-contained html
import fs from 'fs';import {build} from 'esbuild';
const D='web/dist/',b64=f=>fs.readFileSync(D+f).toString('base64');
const r=await build({entryPoints:['web/src/main.js'],bundle:true,format:'iife',minify:true,write:false,target:'es2022',legalComments:'none',define:{'process.env.NODE_ENV':'"production"'}});
let js=r.outputFiles[0].text.replace(/<\/script/gi,'<\\/script');
let css=fs.readFileSync('web/src/style.css','utf8').replace(/url\(\.\.\/dist\/(lato\d+\.woff2)\)/g,(_,f)=>`url(data:font/woff2;base64,${b64(f)})`).replace(/\/\*.*?\*\//gs,'').replace(/\n+/g,'\n').replace(/\s*([{};:,>])\s*/g,(m,c)=>c===':'||c===','||c==='>'?m.trim()===c?c:m:c);
let h=fs.readFileSync('web/index.html','utf8');
h=h.replace('<link rel="stylesheet" href="src/style.css">',()=>`<style>${css}</style>`).replace(/src="dist\/([\w.]+\.webp)"/g,(_,f)=>`src="data:image/webp;base64,${b64(f)}"`);
const assets=['mesh.bin','micro.webp','dust.webp','boom.webp','ring.avif','field.avif'];
const poster=fs.existsSync(D+'poster.avif')?`<img id="poster" alt="" src="data:image/avif;base64,${b64('poster.avif')}"><script>(function(){var d=document.documentElement,p=document.getElementById('poster');d.classList.add('boot');setTimeout(function(){d.classList.remove('boot')},5000);var f=function(){var W=innerWidth,H=innerHeight,s=H/2/Math.max(.21256,.3886*H/W);p.style.width=1.04*s+'px';p.style.height=.6*s+'px';p.style.left=W/2-.52*s+'px';p.style.top=H/2-.3*s+'px'};f();addEventListener('resize',f)})()</script>`:'';h=h.replace('<!--POSTER-->',()=>poster);
h=h.replace('<script src="site.js"></script>',()=>assets.map(f=>`<script type="text/plain" id="d-${f}">${b64(f)}</script>`).join('\n')+`\n<script>${js}</script>`);
const out=process.argv[2]||'web/booming-games.html';fs.writeFileSync(out,h);console.log(out,(h.length/1048576).toFixed(2)+' MB','js',(js.length/1048576).toFixed(2));
