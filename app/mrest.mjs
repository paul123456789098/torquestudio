// every section of the phone layout must calm down when nobody touches it
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
const [,,w='390',h='760']=process.argv;const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--no-sandbox','--disable-background-networking']});
const c=await b.newContext({viewport:{width:+w,height:+h},deviceScaleFactor:1,isMobile:true,hasTouch:true});const p=await c.newPage();p.on('pageerror',e=>console.log('PE',(e.stack||e.message).slice(0,400)));
await p.goto('http://localhost:8130/dev.html?manual=1',{waitUntil:'load'});await p.waitForFunction(()=>document.title==='ready',null,{timeout:200000});
const ids=await p.evaluate(()=>__tx.S.map(s=>s.id));for(const id of ids)for(const d of [0,.45]){const r=await p.evaluate(async([id,d])=>{const T=__tx,S=T.by[id];T.setHold(Math.min(T.V.max,T.scrollOf(S.y+d*S.h)+(d&&S.pin?S.pin*.5:0)));for(let i=0;i<30;i++)T.step(1/60,false);await T.loaded();T.V.idle=0;let q=0,t=0;for(;t<60*70;t++){if(T.step(1/60,false))q=0;else if(++q>40)break;}return [t/60,T.V.vis.map(s=>s.id+(s.w?':'+s.w.n:'')).join('+')];},[id,d]);console.log(r[0]<69?'PASS':'FAIL',id,d,r[0].toFixed(1)+'s',r[1]);}
await b.close();
