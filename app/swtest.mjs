// the window goes from desktop to phone and back: nothing may survive from the other layout
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--no-sandbox','--disable-background-networking']});
const p=await b.newPage({viewport:{width:1280,height:720}});const errs=[];p.on('pageerror',e=>errs.push((e.stack||e.message).slice(0,400)));p.on('console',m=>{if(m.type()==='error'&&!/404/.test(m.text()))errs.push(m.text().slice(0,300));});
await p.goto('http://localhost:8130/dev.html',{waitUntil:'load'});await p.waitForFunction(()=>window.__tx&&__tx.S[0].ready,null,{timeout:90000});await p.evaluate(()=>{__tx.R.lock=1;__tx.R.s=.5;});
const wait=ms=>new Promise(r=>setTimeout(r,ms));const st=()=>p.evaluate(()=>{const T=__tx,V=T.V;return JSON.stringify({m:V.m,W:Math.round(V.W),bar:V.barH,vis:V.vis.map(s=>s.id),y:Math.round(V.off),menu:getComputedStyle(document.querySelector('#mb')).display,clip:document.querySelector('#view').style.clipPath,nav:document.querySelector('#nav').style.transform});});
const go=async id=>{await p.evaluate(id=>{const T=__tx;scrollTo(0,T.scrollOf(T.by[id].y+20)*T.V.u);},id);await wait(2500);};
await go('trusted');console.log('desktop',await st());await p.screenshot({path:'../shots/sw_0.png'});
await p.setViewportSize({width:400,height:760});await wait(6000);console.log('phone',await st());await p.screenshot({path:'../shots/sw_1.png'});await go('scores');await p.screenshot({path:'../shots/sw_2.png'});
await p.click('#mb');await wait(2500);await p.screenshot({path:'../shots/sw_3.png'});
await p.setViewportSize({width:1280,height:720});await wait(6000);console.log('desktop',await st());await p.screenshot({path:'../shots/sw_4.png'});for(const id of ['scores','soccer','racing','years']){await go(id);await p.screenshot({path:`../shots/sw_${id}.png`});}
console.log('errors',JSON.stringify(errs));await b.close();
