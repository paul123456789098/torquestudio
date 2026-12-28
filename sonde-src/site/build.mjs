import { build } from 'esbuild'; import fs from 'fs';
const r=await build({entryPoints:['src/main.js'],bundle:true,minify:true,write:false,format:'iife',target:'es2022',legalComments:'none',nodePaths:['../node_modules']});
let h=fs.readFileSync('src/index.html','utf8'),css=fs.readFileSync('src/style.css','utf8'); const f=fs.readFileSync('assets/sg.woff2').toString('base64');
css=css.replace('/*FONT*/',f); const man=fs.existsSync('assets/list.json')?JSON.parse(fs.readFileSync('assets/list.json')):['s1.glb','s2.glb'];
const as=man.map(n=>`<script type="text/plain" id="a-${n.replace(/\..*$/,'')}">${fs.readFileSync('assets/'+n).toString('base64')}</script>`).join('\n');
h=h.replace('/*PRE*/',()=>fs.existsSync('assets/pre.webp')?fs.readFileSync('assets/pre.webp').toString('base64'):'').replace('/*CSS*/',()=>css).replace('/*ASSETS*/',()=>as).replace('/*JS*/',()=>r.outputFiles[0].text.replace(/<\/script/g,'<\\/script'));
fs.writeFileSync('dist/shell.html',h.replace(as,()=>'@@ASSETS@@')); fs.writeFileSync('dist/sonde.html',h); console.log('sonde.html',(h.length/1048576).toFixed(2)+' MB','js',(r.outputFiles[0].text.length/1024|0)+' KB');
