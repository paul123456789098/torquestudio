// one self-contained html
import fs from 'fs';import {bundle} from './bundle.mjs';
const D='web/dist/',b64=f=>fs.readFileSync(D+f).toString('base64');
const r=await bundle({minify:true,write:false});
let js=r.outputFiles[0].text.replace(/<\/script/gi,'<\\/script');
let css=fs.readFileSync('web/src/style.css','utf8').replace(/url\(\.\.\/dist\/(lato\d+\.woff2)\)/g,(_,f)=>`url(data:font/woff2;base64,${b64(f)})`).replace(/\/\*.*?\*\//gs,'').replace(/\n+/g,'\n').replace(/\s*([{};:,>])\s*/g,(m,c)=>c===':'||c===','||c==='>'?m.trim()===c?c:m:c);
let h=fs.readFileSync('web/index.html','utf8');
h=h.replace('<link rel="stylesheet" href="src/style.css">',()=>`<style>${css}</style>`).replace(/src="dist\/([\w.]+\.webp)"/g,(_,f)=>`src="data:image/webp;base64,${b64(f)}"`);
const assets=['mesh.bin','micro.webp','dust.webp','boom.webp','ring.avif','field.avif','physics.bin'];
const {heroFit}=await import('../web/src/fit.js');
// the still picture of the first screen: a wide one and a tall one, placed exactly over the live scene
const poster=`<script type="text/plain" id="pw">${b64('poster.avif')}</script><script type="text/plain" id="pt">${b64('poster-pt.avif')}</script><img id="poster" alt=""><script>(function(){${heroFit.toString().replace(/\s*\n\s*/g,'')}var d=document.documentElement,g=function(i){return document.getElementById(i)},p=g('poster'),was;d.classList.add('boot');setTimeout(function(){d.classList.remove('boot')},5000);var f=function(){if(d.classList.contains('live'))return;var W=innerWidth,H=g('vh').offsetHeight||innerHeight,t=W/H<1.05,s,x,y,o=0;d.classList.toggle('pt',t);if(was!==t){was=t;p.src='data:image/avif;base64,'+g(t?'pt':'pw').textContent}if(t){var q=heroFit(W,H,g('vb').offsetHeight);s=H/2/q.t;x=.23;y=.4;o=q.sh*H}else{s=H/2/Math.max(.195,.3886*H/W);x=.52;y=.3}p.style.width=2*x*s+'px';p.style.height=2*y*s+'px';p.style.left=W/2-x*s+'px';p.style.top=H/2+o-y*s+'px'};f();addEventListener('resize',f)})()</script>`;h=h.replace('<!--POSTER-->',()=>poster);
h=h.replace('<script src="site.js"></script>',()=>assets.map(f=>`<script type="text/plain" id="d-${f}">${b64(f)}</script>`).join('\n')+`\n<script>${js}</script>`);
const out=process.argv[2]||'web/booming-games.html';fs.writeFileSync(out,h);console.log(out,(h.length/1048576).toFixed(2)+' MB','js',(js.length/1048576).toFixed(2));
