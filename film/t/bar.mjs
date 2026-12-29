// the scroll bar: the page is moved without a wheel and has to come to rest on a real frame, once
import { createRequire } from 'module';const require=createRequire('/opt/npm-tools/node_modules/');const { chromium } = require('playwright');
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const c=await b.newContext({viewport:{width:960,height:540},deviceScaleFactor:.5});const p=await c.newPage();p.on('pageerror',e=>console.log('ERR',e.message));
await p.goto('file://'+(process.env.FILE||'/tmp/wq.html'));await p.waitForFunction(()=>window.__v&&document.fonts.status==='loaded');
console.log(await p.evaluate(async()=>{const v=__v,F=v.film,W=ms=>new Promise(r=>setTimeout(r,ms)),o=[],top=F.by.council.top+900;await W(1500);o.push('start '+scrollY);
  for(const y of[top+37,top+300,1200,F.by.cabinet.top+800]){window.scrollTo(0,y);await W(120);const a=scrollY;await W(3200);const b1=scrollY;await W(900);o.push(`${a|0} -> ${b1|0} -> ${scrollY|0} (frame ${F.frameAt(scrollY)|0})`)}return o.join('\n')}));await b.close();
