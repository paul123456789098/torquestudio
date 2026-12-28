// a phone walk filmed on the page's own clock: node film.mjs outdir dpr fps [t0 t1]
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';import fs from 'fs';
const [,,out='../shots/film',dprS='1',fpsS='30',t1S='999',scS='1']=process.argv;const W=393,H=852,dpr=+dprS,fps=+fpsS;fs.rmSync(out,{recursive:true,force:true});fs.mkdirSync(out,{recursive:true});
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--no-sandbox','--disable-background-networking','--js-flags=--max-old-space-size=2500']});
const c=await b.newContext({viewport:{width:W,height:H},deviceScaleFactor:dpr,isMobile:true,hasTouch:true});const p=await c.newPage();p.on('pageerror',e=>console.log('PE',(e.stack||e.message).slice(0,500)));
await p.goto('http://localhost:8130/dev.html?manual=1',{waitUntil:'load'});await p.waitForFunction(()=>document.title==='ready',null,{timeout:200000});
const s=await c.newCDPSession(p);const T=(type,pts)=>s.send('Input.dispatchTouchEvent',{type,touchPoints:pts.map(([x,y])=>({x,y,radiusX:8,radiusY:8,force:1}))});
await p.evaluate(async([sc,dpr])=>{const T=__tx;T.R.s=sc;if(dpr>2){}window.F={y:0,v:0,mode:0};
 for(const s of T.S){T.setHold(T.scrollOf(s.y));for(let i=0;i<2;i++)T.step(1/60,false);await T.loaded();}
 T.setHold(0);for(let i=0;i<200;i++)T.step(1/60,false);const h=T.by.hero;h.fill=1;h.def.bell.call(h.def,h);T.V.idle=0;for(let i=0;i<100;i++)T.step(1/60,false);
 const d=document.createElement('div');d.id='fg';d.style.cssText='position:fixed;left:0;top:0;width:46px;height:46px;margin:-23px 0 0 -23px;border-radius:50%;background:rgba(255,255,255,.42);border:2px solid rgba(0,30,80,.55);z-index:99;pointer-events:none;opacity:0;will-change:transform';document.body.appendChild(d);
 window.finger=(x,y,o,k=1)=>{d.style.opacity=o;d.style.transform=`translate(${x}px,${y}px) scale(${k})`;};},[+scS,dpr]);
// ---------------------------------------------------------------- the script. y in units, moves in seconds
const yOf=(id,d=0,pin=0)=>p.evaluate(([id,d,pin])=>{const T=__tx,S=T.by[id];return Math.min(T.V.max,pin?T.scrollOf(T.V.pins.find(k=>k.s===S).at)+pin*S.pin:T.scrollOf(S.y+d));},[id,d,pin]);
const scr=(id,x,y,z=0)=>p.evaluate(([id,x,y,z])=>{const T=__tx,V=T.V,S=T.by[id];const X=x+S.x-V.cxNow,Y=-(S.y+y)-V.org[1];const e=V.cam.eye,q=z/(V.D-z);return [(X+(X-e[0])*q+V.W/2)*V.u,(V.H/2-(Y+(Y-e[1])*q))*V.u];},[id,x,y,z]);
let n=0,t=0,cur=0,fin=null,fo=0;const t1=+t1S;const t00=Date.now();
async function frame(y,touch){ // touch: null | [x,y]
 if(t>t1)return;cur=y;fo+=((touch?1:0)-fo)*.45;if(touch)fin=touch;await p.evaluate(([y,dt,f,o])=>{const T=__tx;T.setHold(y);T.step(dt/2,false);T.step(dt/2,false);if(f)finger(f[0],f[1],o,1.25-.25*o);T.R.accN=0;T.drawf();},[y,1/fps,fin,fo]);
 const r=await s.send('Page.captureScreenshot',{format:'jpeg',quality:dpr>1?90:84,optimizeForSpeed:true});fs.writeFileSync(`${out}/${String(n++).padStart(5,'0')}.jpg`,Buffer.from(r.data,'base64'));t+=1/fps;if(n%60===0)console.log(n,t.toFixed(1)+'s',((Date.now()-t00)/n).toFixed(0)+'ms/f');}
const rest=async(sec)=>{for(let i=0;i<sec*fps;i++)await frame(cur,null);};
// a thumb flick: the finger drags, lets go, the page rolls on
async function flick(to,hold=.0,x=265){const from=cur,D=to-from,u=await p.evaluate(()=>__tx.V.u);const g=Math.min(Math.abs(D)*.34,250/u)*Math.sign(D);const T1=.24,N1=Math.round(T1*fps);const y0=D>0?600:330;for(let i=1;i<=N1;i++){const k=i/N1,q=k*k*(1.6-.6*k);await frame(from+g*q,[x+6*k,y0-g*q*u]);}const R=D-g;const v0=g/T1*1.4;const tau=Math.max(.16,Math.abs(R/(v0||1)));let tt=0;const end=tau*3.4;while(tt<end){tt+=1/fps;await frame(from+g+R*(1-Math.exp(-tt/tau))/(1-Math.exp(-3.4)),null);}cur=to;if(hold)await rest(hold);}
async function tap(x,y,after=.4){await frame(cur,[x,y]);await T('touchStart',[[x,y]]);await frame(cur,[x,y]);await frame(cur,[x,y]);await T('touchEnd',[]);await rest(after);}
async function pull(pts,sec,after=.5){const N=Math.round(sec*fps);await frame(cur,pts[0]);await T('touchStart',[pts[0]]);await frame(cur,pts[0]);for(let i=1;i<=N;i++){const k=i/N*(pts.length-1),j=Math.min(pts.length-2,Math.floor(k)),f=k-j,e=f*f*(3-2*f);const q=pts.length>2?f:e;const P=[pts[j][0]+(pts[j+1][0]-pts[j][0])*q,pts[j][1]+(pts[j+1][1]-pts[j][1])*q];await T('touchMove',[P]);await frame(cur,P);}await T('touchEnd',[]);await rest(after);}
await p.evaluate(()=>{const T=__tx;T.drawf=()=>{T.moving();};});
const A={yOf,scr,frame,rest,flick,tap,pull,p,T};
const plan=(await import('./plan.mjs')).default;await plan(A);
console.log('frames',n,'sec',t.toFixed(1));await b.close();
