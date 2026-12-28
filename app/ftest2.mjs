import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
const X='/opt/npm-tools/node_modules/playwright/index.mjs';
// no webgl
let b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--disable-gpu','--disable-3d-apis','--no-sandbox']});
let p=await b.newPage({viewport:{width:1512,height:827}});p.on('pageerror',e=>console.log('PE',(e.stack||e.message).slice(0,600)));p.on('console',m=>{const t=m.text();if(!/404/.test(t))console.log(m.type(),t.slice(0,200))});
await p.goto('http://localhost:8130/dev.html',{waitUntil:'load'});await p.waitForTimeout(1500);console.log('nogl',await p.evaluate(()=>[document.documentElement.className,document.documentElement.scrollHeight,!!document.querySelector('#still')]));
const H=await p.evaluate(()=>document.documentElement.scrollHeight);let i=0;for(const y of [0,900,2600,4300,6200,8800,H-900]){await p.evaluate(y=>scrollTo(0,y),y);await p.waitForTimeout(150);await p.screenshot({path:`/home/claude/work/shots/ng_${i++}.jpg`,type:'jpeg',quality:75});}
await b.close();
// phone
b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--no-sandbox']});
const c=await b.newContext({viewport:{width:390,height:760},deviceScaleFactor:2,isMobile:true,hasTouch:true});p=await c.newPage();p.on('pageerror',e=>console.log('PE',(e.stack||e.message).slice(0,600)));p.on('console',m=>{const t=m.text();if(!/404|GPU/.test(t))console.log(m.type(),t.slice(0,200))});
await p.goto('http://localhost:8130/dev.html?manual=1',{waitUntil:'load'});await p.waitForFunction(()=>document.title==='ready',null,{timeout:60000});console.log('phone',await p.evaluate(()=>JSON.stringify([innerWidth,innerHeight,__tx.V.W,__tx.V.H,__tx.V.u,__tx.V.vw,__tx.V.vh,visualViewport.scale])));
i=0;for(const k of ['hero','speed','stack','scores','racing','years','trusted','build','contact','foot']){await p.evaluate(async k=>{const T=__tx;const s=T.by[k];T.setHold(Math.min(T.V.max,T.scrollOf(s.y)+(s.pin?s.pin*.45:0)));T.sim(1.6);await T.loaded();T.draw();},k);await p.screenshot({path:`/home/claude/work/shots/ph_${i++}.jpg`,type:'jpeg',quality:80});}
await b.close();
