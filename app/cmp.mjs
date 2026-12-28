// desktop before/after with the same random numbers: node cmp.mjs
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';import fs from 'fs';
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--no-sandbox','--disable-background-networking']});
const spots=[['hero',0],['hero',420],['speed','p.02'],['speed','p.5'],['speed','p.95'],['stack',40],['stack',400],['scores',60],['soccer',40],['history',20],['racing','p0'],['racing','p.5'],['racing','p.99'],['line',10],['years','p0'],['years','p.4'],['years','p.97'],['trusted',30],['build',40],['faq',10],['contact',10],['foot',0]];
for(const f of ['dev_old.html','dev.html']){const p=await b.newPage({viewport:{width:1512,height:827}});await p.addInitScript(()=>{let a=12345;Math.random=()=>{a=(a*16807)%2147483647;return a/2147483647;};});p.on('pageerror',e=>console.log(f,'PE',(e.stack||e.message).slice(0,400)));p.on('console',m=>{if(m.type()==='error'&&!/404/.test(m.text()))console.log(f,m.text().slice(0,300));});
 await p.goto('http://localhost:8130/'+f+'?manual=1',{waitUntil:'load'});await p.waitForFunction(()=>document.title==='ready',null,{timeout:200000});let i=0;
 for(const [id,d] of spots){await p.evaluate(async([id,d])=>{const T=__tx,S=T.by[id];if(typeof d==='string'){T.setHold(T.scrollOf(T.V.pins.find(k=>k.s===S).at)+parseFloat(d.slice(1))*S.pin);}else T.setHold(T.scrollOf(S.y+d));for(let i=0;i<60;i++)T.step(1/60,false);T.sim(1);await T.loaded();T.draw();},[id,d]);await p.screenshot({path:`../shots/cmp_${f==='dev.html'?'n':'o'}_${String(i++).padStart(2,'0')}.png`});}
 await p.close();}
await b.close();
