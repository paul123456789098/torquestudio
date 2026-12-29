// node run.mjs name w h dpr y0 y1 seconds fps every : what the eye gets while the page is really moving; every n-th picture is kept
import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs';
const [,,name,w,h,dpr,y0,y1,sec,fps,ev]=process.argv; const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--no-sandbox','--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:+dpr}); p.on('pageerror',e=>console.log('PAGEERR',e.message.slice(0,500))); await p.addInitScript(()=>{window.KEEP=1}); await p.goto(process.env.U||'http://localhost:8130/dev2/index.html',{waitUntil:'load',timeout:120000}); await p.waitForFunction('window.READY',null,{timeout:90000}); await p.evaluate(()=>{document.querySelector('#film').style.visibility='visible'});
await p.evaluate(q=>OP.set(+q),y0); const N=Math.round(sec*fps); let k=0;
for(let i=1;i<=N;i++){ const u=i/N,e=u*u*(3-2*u),y=+y0+(y1-y0)*e;
  // all frames near are decoded first: a real card is fast enough, this one is not
  const inf=await p.evaluate(async([y,dt])=>{ const T=OP.T; const vy=(y-T.y)/dt; let ok=false; T.dt=dt; T.t+=dt; T.vy=vy; T.y=y; scrollTo(0,y*OP.G.h); for(let j=0;j<60;j++){ const s=Object.values(OP.R).map(r=>[r,r.pp,r.dv,r.seen,r.tg,r.st]); T.n=(T.n||0); const n0=T.n; try{ ok=OP.frame(); }catch(e){} if(ok&&!OP.F.pending())break; await new Promise(r=>setTimeout(r,15)); for(const [r,a,d,c,g,z] of s){ r.pp=a;r.dv=d;r.seen=c;r.tg=g;r.st=z; } T.n=n0; } const a=Object.entries(OP.R).filter(([k,r])=>r.seen===T.n||r.seen===T.n-1).map(([k,r])=>k+' '+(r.pp||0).toFixed(2)+' v'+(r.dv||0).toFixed(0)); return a.join(','); },[y,1/fps]);
  if(i%ev===0){ await p.screenshot({path:`shots/${name}_${k}.jpg`,type:'jpeg',quality:88}); console.log(k++,y.toFixed(3),inf); } }
await b.close();
