// cursor resting on every button: does it stay pressed-up without flicker; then a keyboard walk
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--no-sandbox']});
const p=await b.newPage({viewport:{width:1100,height:602}});p.on('console',m=>{const t=m.text();if(!/GPU stall|404/.test(t))console.log(m.type(),t.slice(0,300))});p.on('pageerror',e=>console.log('PE',(e.stack||e.message).slice(0,600)));
await p.goto('http://localhost:8130/dev.html',{waitUntil:'load'});await p.waitForFunction(()=>window.__tx&&__tx.S.every(s=>s.ready),null,{timeout:120000});
await p.evaluate(()=>{window.ev=[];for(const e of document.querySelectorAll('.key')){for(const t of ['pointerenter','pointerleave'])e.addEventListener(t,()=>ev.push(t.slice(7)+' '+e.textContent.trim().slice(0,16)));}});
const keys=await p.evaluate(()=>[...document.querySelectorAll('.key')].map((e,i)=>[i,e.closest('.sec').id,e.textContent.trim()]));
for(const [i,id,tx] of keys){const y=await p.evaluate(([i,id])=>{const T=__tx,e=document.querySelectorAll('.key')[i];const s=T.by[id];const r=e.getBoundingClientRect(),q=e.closest('.sec').getBoundingClientRect();let y=T.scrollOf(s.y+(r.top-q.top)/T.V.u-T.V.H*.55);if(id==='racing')y=T.scrollOf(s.y)+s.pin*.985;scrollTo(0,Math.max(0,y*T.V.u));return y;},[i,id]);await p.waitForTimeout(1300);
 const r=await p.evaluate(i=>{const q=document.querySelectorAll('.key')[i].getBoundingClientRect();return [q.left,q.top,q.width,q.height];},i);
 if(r[0]<0||r[0]>1100||r[1]<40||r[1]>590){console.log(id,tx,'OFF SCREEN',r.map(v=>v|0).join());continue;}
 const res=[];for(const [fx,fy] of [[.5,.5],[.5,.04],[.03,.5]]){await p.mouse.move(600,20);await p.waitForTimeout(150);await p.evaluate(()=>{ev.length=0;});await p.mouse.move(r[0]+r[2]*fx,r[1]+r[3]*fy);await p.waitForTimeout(1500);res.push(await p.evaluate(()=>ev.length));}
 const top=await p.evaluate(([x,y])=>{const e=document.elementFromPoint(x,y);return e&&(e.closest('.key')?'key':e.tagName);},[r[0]+r[2]/2,r[1]+r[3]/2]);console.log(id,'|',tx,'| events per rest',res.join(),'|',top);await p.mouse.move(600,20);}
// keyboard
await p.evaluate(()=>scrollTo(0,0));await p.waitForTimeout(600);await p.mouse.click(500,20);const L=[];for(let i=0;i<46;i++){await p.keyboard.press('Tab');await p.waitForTimeout(i<9?60:620);L.push(await p.evaluate(()=>{const e=document.activeElement;if(!e||e===document.body)return 'body';const r=e.getBoundingClientRect();const vis=r.top>=0&&r.bottom<=innerHeight+2&&r.left>=-2&&r.right<=innerWidth+2;return (vis?'':'!! ')+(e.textContent.trim().slice(0,22)||e.name||e.type||e.tagName)+' '+(r.top|0);}));}
console.log(L.join(' > '));await b.close();
