import * as esbuild from 'esbuild'; import fs from 'fs'; import path from 'path';
const prod=process.argv.includes('--prod'),r=f=>fs.readFileSync(f,'utf8'),b64=f=>fs.readFileSync(f).toString('base64'),L=JSON.parse(r('src/logo.json'));
const js=(await esbuild.build({entryPoints:['src/main.js'],bundle:true,format:'iife',minify:prod,write:false,target:'es2022',legalComments:'none'})).outputFiles[0].text;
const F='/home/claude/work/fonts/node_modules/@fontsource-variable/',css=r('src/style.css').replace('{{FONT}}','data:font/woff2;base64,'+b64('assets/hub.woff2')).replace('{{POSTER}}',fs.existsSync('src/poster.webp')?'data:image/webp;base64,'+b64('src/poster.webp'):'data:,').replace('{{LAB}}','data:image/webp;base64,'+b64('src/lab.webp')).replace('{{FONTUK}}',fs.existsSync('assets/uk.woff2')?'data:font/woff2;base64,'+b64('assets/uk.woff2'):'data:,');
const list=fs.readdirSync('assets').filter(f=>/\.(webp|bin|json)$/.test(f)&&!['word.webp'].includes(f));
const assets=prod?list.map(f=>`<script type="x/b" id="a:${f}">${b64('assets/'+f)}</script>`).join('\n'):'<script>window.__DEV=1</script>';
let h=r('src/index.html').replace('{{ICONURI}}',encodeURIComponent(`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 182 183">${L.icon}</svg>`)).replace('{{ICON}}',L.icon).replace('{{WORD}}',L.word).replace('{{CSS}}',()=>css).replace('{{ASSETS}}',()=>assets).replace('{{JS}}',()=>js.replace(/<\/script/g,'<\\/script'));
fs.writeFileSync(prod?'dist.html':'page.html',h);console.log((prod?'dist.html ':'page.html ')+(h.length/1e6).toFixed(2)+' MB');
