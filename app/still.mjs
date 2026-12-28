// the picture shown while the shaders compile: frame zero of the first screen, without the text layer
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--no-sandbox']});
const p=await b.newPage({viewport:{width:1512,height:827},deviceScaleFactor:2});p.on('pageerror',e=>console.log('PE',e.message));
await p.goto('http://localhost:8130/dev.html?manual=1',{waitUntil:'load'});await p.waitForFunction(()=>document.title==='ready',null,{timeout:200000});
await p.evaluate(async()=>{await __tx.loaded();__tx.setHold(0);for(const e of document.querySelectorAll('#view,#bar,#still'))e.style.display='none';__tx.step(0,true);__tx.still(24);});
await p.screenshot({path:'/home/claude/work/shots/still.png',timeout:180000});await b.close();
