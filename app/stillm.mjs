// first paint of the phone: the canvas of the hero without page text. node stillm.mjs
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';import fs from 'fs';
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--no-sandbox','--disable-background-networking']});
const c=await b.newContext({viewport:{width:390,height:752},deviceScaleFactor:2,isMobile:true,hasTouch:true});const p=await c.newPage();p.on('pageerror',e=>console.log('PE',e.message));
await p.goto('http://localhost:8130/dev.html?manual=1',{waitUntil:'load'});await p.waitForFunction(()=>document.title==='ready',null,{timeout:200000});
await p.evaluate(async()=>{const T=__tx;T.setHold(0);await T.loaded();T.step(0,true);T.still(24);document.querySelectorAll('#still,#stillm').forEach(e=>e.style.display='none');document.querySelector('#view').style.visibility='hidden';document.querySelectorAll('#bar>*').forEach(e=>e.style.visibility='hidden');});
await p.screenshot({path:'../shots/stillm.png'});await b.close();
