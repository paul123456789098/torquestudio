// one html with everything inside: node tools/build.mjs out.html
import fs from 'fs'; import {build} from 'esbuild'; const out=process.argv[2]||'../out/umbra.html'; const R=f=>fs.readFileSync(f);
const js=(await build({entryPoints:['src/prod.js'],bundle:true,format:'esm',minify:true,write:false,loader:{'.json':'json'},target:'chrome120',legalComments:'none'})).outputFiles[0].text;
let css=R('src/style.css').toString(); css=css.replace(/url\((\/web\/[^)]+)\)/g,(m,p)=>`url(data:font/woff2;base64,${R('..'+p).toString('base64')})`); css=(await build({stdin:{contents:css,loader:'css'},minify:true,write:false})).outputFiles[0].text;
let html=R('src/index.html').toString(); const names=[...new Set([...js.matchAll(/"([\w-]+\.(?:avif|webp|bin))"/g)].map(m=>m[1]))]; let tot=0; const assets=names.map(n=>{ const f=n.endsWith('.bin')?'../out/'+n:'../tex/'+n; const b=R(f); tot+=b.length; return `<script type="text/plain" id="a:${n}">${b.toString('base64')}</script>`; }).join('\n');
html=html.replace(/<link rel="stylesheet"[^>]*>/,()=>`<style>${css}</style>`).replace(/<!--FONTS-->/,'').replace(/<script type="module"[^>]*><\/script>/,()=>assets+`\n<script type="module">${js.replace(/<\/script/g,'<\\/script')}</script>`);
fs.writeFileSync(out,html); console.log('assets',names.length,(tot/1e6).toFixed(2),'MB  html',(html.length/1e6).toFixed(2),'MB', 'js',(js.length/1e3|0),'KB');
