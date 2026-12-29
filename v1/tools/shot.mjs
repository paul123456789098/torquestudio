import { createRequire } from 'module';
const require=createRequire('/opt/npm-tools/node_modules/');const { chromium } = require('playwright');
// usage: shot.mjs out.png "query" [w h dpr]
const [,,out,qs='',w='1000',h='900',d='1']=process.argv;
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:1});p.on('console',m=>console.log(m.text().slice(0,900)));p.on('pageerror',e=>console.log('PAGEERR',e.message.slice(0,500)));
await p.goto('http://localhost:8124/src/lab/index.html?dpr='+d+'&'+qs);await p.waitForFunction(()=>document.title==='ready',null,{timeout:240000});const u=await p.evaluate(()=>document.querySelector('canvas').toDataURL('image/png'));require('fs').writeFileSync(out,Buffer.from(u.split(',')[1],'base64'));await b.close();
