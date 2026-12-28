import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--no-sandbox','--js-flags=--max-old-space-size=900']});
const p=await b.newPage({viewport:{width:1512,height:827}});p.on('console',m=>{const t=m.text();if(!/GPU stall|404/.test(t))console.log(m.type(),t.slice(0,600))});p.on('pageerror',e=>console.log('PE',(e.stack||e.message).slice(0,900)));p.on('crash',()=>console.log('CRASH'));
await p.goto('http://localhost:8130/dev.html?manual=1',{waitUntil:'load'});await p.waitForFunction(()=>document.title==='ready',null,{timeout:60000});
for(const code of process.argv.slice(2)){try{console.log(code.slice(0,80),'=>',await Promise.race([p.evaluate(code),new Promise((_,r)=>setTimeout(()=>r(new Error('timeout 25s')),25000))]));}catch(e){console.log('ERR',code.slice(0,60),String(e.message).slice(0,200));break;}}
await b.close();
