import * as esbuild from 'esbuild';import fs from 'fs';
const b64=(p,m)=>`data:${m};base64,${fs.readFileSync(p).toString('base64')}`;const dev=!process.argv.includes('--full');
const r=await esbuild.build({entryPoints:['src/main.js'],bundle:true,format:'iife',write:false,minify:!dev,target:'es2022',logLevel:'warning'});
const F=(fam,w,f)=>`@font-face{font-family:'${fam}';font-weight:${w};font-display:swap;src:url(${b64('node_modules/@fontsource/'+f,'font/woff2')}) format('woff2')}`;
const wk=(await esbuild.build({entryPoints:['src/worker.js'],bundle:true,format:'iife',write:false,minify:true,target:'es2022',logLevel:'warning'})).outputFiles[0].text;
let css=[F('Barlow',500,'barlow/files/barlow-latin-500-normal.woff2'),F('Barlow',600,'barlow/files/barlow-latin-600-normal.woff2'),F('Barlow Condensed',600,'barlow-condensed/files/barlow-condensed-latin-600-normal.woff2')].join('')+fs.readFileSync('src/style.css','utf8');
let html=fs.readFileSync('src/index.html','utf8');const assets={};for(const f of fs.readdirSync('assets')){if(/_view|^still/.test(f))continue;const m={webp:'image/webp',png:'image/png',jpg:'image/jpeg',avif:'image/avif',bin:'application/octet-stream'}[f.split('.').pop()];if(m)assets[f.split('.')[0]]=dev?'assets/'+f:b64('assets/'+f,m);}
const st=fs.existsSync('assets/still.webp')?`<img id="still" alt="" src="${dev?'assets/still.webp':b64('assets/still.webp','image/webp')}"><img id="stillm" alt="" src="${dev?'assets/still_m.webp':b64('assets/still_m.webp','image/webp')}">`:'';
html=html.replace('/*CSS*/',()=>css).replace('<!--STILL-->',()=>st).replace('/*ASSETS*/',()=>'window.__A='+JSON.stringify(assets)+';window.__WK='+JSON.stringify(wk).replace(/<\//g,'<\\/')).replace('/*JS*/',()=>r.outputFiles[0].text.replace(/<\/script/g,'<\\/script'));
fs.writeFileSync(dev?'dev.html':'dist.html',html);console.log((html.length/1e6).toFixed(2)+' MB');
