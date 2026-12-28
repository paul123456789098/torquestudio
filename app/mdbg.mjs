import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--no-sandbox','--disable-background-networking']});
const [,,code,w='390',h='760',file='dev.html']=process.argv;
const c=await b.newContext({viewport:{width:+w,height:+h},deviceScaleFactor:1,isMobile:true,hasTouch:true});const p=await c.newPage();p.on('console',m=>{const t=m.text();if(!/GPU stall|404|preserve/.test(t))console.log(m.type(),t.slice(0,1200))});p.on('pageerror',e=>console.log('PE',(e.stack||e.message).slice(0,900)));
await p.goto('http://localhost:8130/'+file+'?manual=1',{waitUntil:'load'});await p.waitForFunction(()=>document.title==='ready',null,{timeout:200000});
console.log(await p.evaluate(async code=>{const T=__tx;return JSON.stringify(await eval('(async()=>{'+code+'})()'),null,0);},code));await b.close();
