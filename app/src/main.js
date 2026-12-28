import {Renderer,KIND,lockedCam,orbitCam,buildSection,setH,lin} from './render.js';import {loadRoom,powder,loadTex} from './env.js';import {SECTIONS} from './sections.js';import {clamp,C} from './sections.js';import {R0} from './phys.js';
const $=(q,e=document)=>e.querySelector(q);const root=document.documentElement;const cv=$('#gl'),page=$('#page'),track=$('#track');
const V={R:null,vw:0,vh:0,u:1,W:1512,H:827,dpr:1,off:0,cx:0,idle:0,ex:0,ey:0,mx:0,my:0,time:0,vel:0,D:1500,barH:58};
const A=window.__A||{};const R=new Renderer(cv);V.R=R;const S=SECTIONS.map(d=>({def:d,id:d.id,x:0,y:0,h:0,geo:[],shapes:[],pins:[],keys:[],pin:0}));const by=Object.fromEntries(S.map(s=>[s.id,s]));V.by=by;
function measure(){V.vw=innerWidth;V.vh=innerHeight;V.u=Math.min(V.vw/1512,V.vh/760);V.W=V.vw/V.u;V.H=V.vh/V.u;V.dpr=Math.min(devicePixelRatio||1,2);root.style.setProperty('--u',V.u+'px');}
function layout(){let y=0,x=0;for(const s of S){const d=s.def;s.x=x;x+=d.exitX||0;s.y=y;s.h=d.h(V,s);s.pin=(d.pin?d.pin(V):0)*V.H;s.dx=d.dx?d.dx(V):0;if(d.metrics)d.metrics(s,V);x+=s.dx;y+=s.h;if(s.el){s.el.style.top=s.y*V.u+'px';s.el.style.height=s.h*V.u+'px';}}V.total=y;
 // scroll map: sections with a pin hold the page while their own progress runs
 V.pins=S.filter(s=>s.pin>0).map(s=>({s,at:s.y+(s.def.pinAt?s.def.pinAt(V,s):0),len:s.pin}));let k=V.H;V.max=V.total-V.H+V.pins.reduce((a,p)=>a+p.len,0);track.style.height=(V.max*V.u+V.vh)+'px';}
function map(sc){let rem=sc,base=0;for(const p of V.pins){p.s.p=0;}for(const p of V.pins){if(rem<p.at-base){break;}const inside=rem-(p.at-base);if(inside<p.len){p.s.p=inside/p.len;for(const q of V.pins)if(q.at<p.at)q.s.p=1;V.pinned=p.s;return p.at;}rem-=p.len;p.s.p=1;}V.pinned=null;return base+rem;}
export function scrollOf(yy){let o=yy;for(const p of V.pins)if(yy>p.at+1)o+=p.len;return o;}
function mountDom(){for(const s of S){const e=document.createElement('section');e.id=s.id;e.className='sec '+(s.def.cls||'');e.innerHTML=s.def.dom?s.def.dom(s,V):'';page.appendChild(e);s.el=e;}}
function keysOf(s){s.keys=[...s.el.querySelectorAll('[data-key]')].slice(0,8).map(el=>{const a=el.getBoundingClientRect(),b=s.el.getBoundingClientRect();const k=el.__k||{el,h:9,t:13,over:0,down:0};el.__k=k;k.lab=el.firstElementChild||el;k.cx=(a.left+a.width/2-(el.closest('.slide')||s.el).getBoundingClientRect().left)/V.u-V.W/2;k.cy=(a.top+a.height/2-b.top)/V.u;k.hw=a.width/2/V.u;k.hh=a.height/2/V.u;k.r=Math.min(k.hh,+(el.dataset.r||14));
  if(!el.__b){el.__b=1;el.addEventListener('pointerenter',()=>{k.over=1;wake();});el.addEventListener('pointerleave',()=>{k.over=0;k.down=0;wake();});el.addEventListener('pointerdown',()=>{k.down=1;wake();});addEventListener('pointerup',()=>{k.down=0;});}
  const c=el.dataset.key==='navy'?C.navyP:el.dataset.key==='white'?C.white:C.coral;k.col=c;return k;});}
const asked={};function need(s){const l=s.def.need;if(!l||s.needed)return;s.needed=1;const a=l.filter(n=>!asked[n]);a.forEach(n=>asked[n]=1);if(a.length)V.loading=(V.loading||0)+1,loadTex(R,A,a).then(()=>{V.loading--;wake();});}
function ensure(s){need(s);if(s.ready)return;s.geo.length=0;s.pins.length=0;s.def.build(s,V);buildSection(R,s);s.keyN=0;keysOf(s);if(s.def.setup)s.def.setup(s,V);}
function rebuild(){for(const s of S){if(s.ready){for(const t of ['sdfT','idT','pinsT'])if(s[t])R.gl.deleteTexture(s[t]);}s.ready=false;s.geo=[];s.shapes=[];s.pins=[];s.pinsT=null;s.pinsN=0;s.w=null;}}
const ballA=new Float32Array(64*40*4),big=new Float32Array(56),bigC=new Float32Array(56);let bigs=[];let last=0,sm=0,restN=0,running=true,hold=null;
function wake(){V.idle=0;restN=0;}
function keysTick(s,dt,eye){s.keyN=s.keys.length;let mv=false;s.keys.forEach((k,i)=>{const t=k.down?3:k.over?19:12;const v=(k.v||0);const a=(t-k.h)*520-v*30;k.v=v+a*dt;k.h+=k.v*dt;if(Math.abs(k.v)>.4||Math.abs(t-k.h)>.05)mv=true;const X=s.x+k.cx-V.org[0],Y=-(s.y+k.cy)-V.org[1];s.keyR.set([X,Y,k.hw,k.hh],i*4);s.keyP.set([k.r,k.h,0,0],i*4);s.shA.set([k.h,2.6,.30,0],(32+i)*4);s.shC.set([...k.col,1],(32+i)*4);
  const q=k.h/(eye[2]-k.h);k.lab.style.transform=`translate(${((X-eye[0])*q)*V.u}px,${-((Y-eye[1])*q)*V.u}px)`;});return mv;}
const mid0=s=>V.off+V.H/2<s.y+s.h;
function step(dt,draw){V.time+=dt;V.idle+=dt;const t=hold??clamp(scrollY/V.u,0,V.max);const p0=sm;sm+=(t-sm)*(1-Math.exp(-dt*15));if(Math.abs(t-sm)<.15)sm=t;V.vel=(sm-p0)/Math.max(dt,.001);let busy=Math.abs(sm-p0)>.02;
 V.off=map(sm);const px=V.ex,py=V.ey;V.ex+=(V.mx*330-V.ex)*(1-Math.exp(-dt*5));V.ey+=(V.my*230+60-V.ey)*(1-Math.exp(-dt*5));if(Math.abs(V.ex-px)+Math.abs(V.ey-py)>.15)busy=true;
 let cx=0;{ // horizontal place of the machine under the viewport
  const mid=V.off+V.H/2;for(const s of S){if(mid>=s.y)cx=s.x;}}
 for(const s of S)if(s.def.exitX&&(s.p||0)>=1&&V.off>=s.y-1&&mid0(s))cx=s.x+s.def.exitX;V.cx=cx;V.org=[cx,-(V.off+V.H/2)];
 let cam=lockedCam(0,0,V.W,V.H,V.D,V.ex,V.ey),ext=0,steps=4,margin=140;const P=V.pinned;
 const vis=S.filter(s=>s.y<V.off+V.H+90&&s.y+s.h>V.off-90);for(const s of vis)ensure(s);
 for(const s of S)if(s.camera){const c=s.def.cam&&s.def.cam(s,V);}
 let ov=null;for(const s of vis)if(s.def.cam){const c=s.def.cam(s,V);if(c)ov=c;}if(ov){cam=ov.cam;ext=ov.ext||0;steps=ov.steps||18;margin=ov.margin||140;if(ov.org){V.org=ov.org;}}V.cxNow=V.org[0];const flat=ov&&ov.flat;
 for(const s of vis){if(s.def.tick){const b=s.def.tick(s,dt,V);if(b!==false&&(!s.w||s.w.live!==0))busy=true;}if(keysTick(s,dt,cam.eye))busy=true;}
 // hand balls over the seams
 for(let i=0;i<S.length-1;i++){const a=S[i],b=S[i+1];if(a.w&&b.w&&a.def.pass!==false){const w=a.w;for(let k=w.n-1;k>=0;k--)if(w.y[k]>a.h+2){const xx=w.x[k]+a.x-b.x;if(b.def.take?b.def.take(b,xx):true)b.w.add(xx,w.y[k]-a.h,w.vx[k],w.vy[k],w.tag[k]);w.del(k);}}}
 for(const s of vis){const sl=s.slide??(s.slide=s.el.querySelector('.slide')||0);if(sl)sl.style.transform=`translate3d(${(s.x+(s.p>=1?s.def.exitX||0:0)*0-V.cxNow)*V.u}px,0,0)`;}
 // dom follows in the same frame
 page.style.transform=`translate3d(0,${-V.off*V.u}px,0)`;
 if(!draw)return busy;
 restN=busy?0:restN+1;if(restN>22)return busy;
 bigs=[];let n=0,bn=0;const cap=64*40-1;for(const s of vis){const w=s.w;s.b0=n;const ox=s.x-V.org[0],oy=-s.y-V.org[1];if(w){const y0=ov||s.def.pass!==false?V.off-s.y-(ov&&!flat?500:60):Math.max(V.off-s.y-60,8),y1=y0+V.H+(ov&&!flat?1000:120);for(let i=0;i<w.n&&n<cap;i++){if(w.y[i]<y0||w.y[i]>y1)continue;const o=n*4;ballA[o]=w.x[i]+ox;ballA[o+1]=-w.y[i]+oy;ballA[o+2]=w.z[i];ballA[o+3]=R0+w.k[i]*64;n++;}for(const b of w.big){if(b.y+b.r<y0||b.y-b.r>y1||b.hide)continue;if(bn<14){const P=[b.x+ox,-b.y+oy,b.z??b.r,b.r];big.set(P,bn*4);bigC.set([...(b.c||KIND[b.type].c),1],bn*4);bigs.push({p:P,q:b.q,type:b.type,k:b.k,i:bn,sec:s});bn++;}}}s.bN=n-s.b0;}
 const acc=restN>1;if(acc){const j=restN;const hx=(j*.754877)%1-.5,hy=(j*.569840)%1-.5;const pxw=V.W/R.w;const k={...cam,eye:cam.eye.slice(),c:cam.c.slice()};const a=j*2.39996,rr=Math.sqrt((j%22)/22)*(ov?ov.lens||16:7);k.eye[0]+=Math.cos(a)*rr;k.eye[1]+=Math.sin(a)*rr;for(let q=0;q<3;q++)k.c[q]+=cam.du[q]/R.w*hx+cam.dv[q]/R.h*hy;cam=k;}
 R.frame({cam,view:[V.org[0],V.org[1],V.W,V.H],org:V.org,sections:vis.filter(s=>s.ready),ballA,nBalls:n,big,bigC,bigs,bigN:bn,steps,ext,margin,acc,time:V.time,bar:[V.H/2-V.barH,40,ov&&!flat?1:0,0],barCam:lockedCam(0,0,V.W,V.H,V.D,V.ex*.3,V.ey*.3)});return busy;}
function loop(now){const dt=Math.min((now-last)/1000||0,.05);last=now;if(running)step(dt,true);requestAnimationFrame(loop);}
addEventListener('scroll',wake,{passive:true});addEventListener('pointermove',e=>{V.mx=(e.clientX/V.vw-.5)*2;V.my=-(e.clientY/V.vh-.5)*2;V.px=e.clientX/V.u-V.W/2;V.py=e.clientY/V.u;wake();},{passive:true});
let rz;addEventListener('resize',()=>{clearTimeout(rz);rz=setTimeout(()=>{measure();rebuild();page.innerHTML='';layout();mountDom();layout();size();wake();},120);});
function size(){R.size(Math.round(V.vw*V.dpr),Math.round(V.vh*V.dpr));cv.style.width=V.vw+'px';cv.style.height=V.vh+'px';}
async function main(){measure();layout();mountDom();layout();size();const q=new URLSearchParams(location.search);if(q.get('fast'))V.fast=+q.get('fast');const room=await loadRoom(A.room||'assets/room.webp');R.setEnv(room);R.setMat(powder());
 $('#logo').src=A.logo||'assets/logo.webp';ensure(S[0]);window.__tx={loaded:async()=>{while(V.loading)await new Promise(r=>setTimeout(r,60));},V,S,by,R,step,setHold:x=>hold=x,scrollOf,stop(){running=false;},sim(t){for(let i=0;i<t*60;i++)step(1/60,false);},draw(){restN=0;step(1/60,true);R.gl.finish();},still(n){restN=2;for(let i=0;i<n;i++){const k=restN;step(0,true);restN=k+1;}R.gl.finish();}};
 if(q.get('manual')){running=false;}requestAnimationFrame(loop);document.title=q.get('manual')?'ready':document.title;}
main().catch(e=>{console.error(e.stack||e);document.title='ready';});
