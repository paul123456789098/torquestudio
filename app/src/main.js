import {Renderer,KIND,lockedCam,buildSection,dropSection,jobOf,setH} from './render.js';import {loadRoom,powder,loadTex} from './env.js';import {SECTIONS,clamp,C,ease} from './sections.js';import {R0,rotQ} from './phys.js';
const $=(q,e=document)=>e.querySelector(q);const root=document.documentElement;const cv=$('#gl'),page=$('#page'),track=$('#track');
const V={R:null,vw:0,vh:0,u:1,W:1512,H:827,dpr:1,off:0,cx:0,idle:0,ex:0,ey:60,mx:0,my:0,time:0,vel:0,acc:0,D:1500,barH:58,px:0,py:-999,pvx:0,pvy:0};
const A=window.__A||{};const Q=new URLSearchParams(location.search);const manual=!!Q.get('manual');
const S=SECTIONS.map(d=>({def:d,id:d.id,x:0,y:0,h:0,geo:[],shapes:[],pins:[],keys:[],pin:0,stat:[]}));const by=Object.fromEntries(S.map(s=>[s.id,s]));V.by=by;V.S=S;
let R=null;
// ------------------------------------------------------------------ layout and the scroll map
function measure(){V.vw=root.clientWidth||innerWidth;V.vh=innerHeight;V.u=Math.min(V.vw/1512,V.vh/760);V.W=V.vw/V.u;V.H=V.vh/V.u;V.S=Math.min(V.H,1000);V.T=V.H>1300?V.H:V.S;V.dpr=Math.min(devicePixelRatio||1,2,Math.sqrt(6.6e6/(V.vw*V.vh)));root.style.setProperty('--u',V.u+'px');}
function place(){let y=0,x=0;for(const s of S){const d=s.def;s.x=x;x+=d.exitX||0;s.y=y;y+=s.h;if(s.el){const t=(s.y*V.u).toFixed(2)+'px',h=(s.h*V.u).toFixed(2)+'px';if(s._t!==t){s.el.style.top=t;s._t=t;}if(s._h!==h){s.el.style.height=h;s._h=h;}}}V.total=y;
 V.pins=S.filter(s=>s.pin>0).map(s=>({s,at:s.y,len:s.pin}));V.max=V.total-V.H+V.pins.reduce((a,p)=>a+p.len,0);const th=Math.round(V.max*V.u+V.vh)+'px';if(V._th!==th){track.style.height=th;V._th=th;}}
function layout(){for(const s of S){const d=s.def;s.h=d.h(V,s);s.pin=(d.pin?d.pin(V):0)*V.H;if(d.metrics)d.metrics(s,V);}place();}
V.relayout=place;
function map(sc){let rem=sc;for(const p of V.pins)p.s.p=0;for(const p of V.pins){if(rem<p.at)break;const inside=rem-p.at;if(inside<p.len){p.s.p=inside/p.len;V.pinned=p.s;return p.at;}rem-=p.len;p.s.p=1;}V.pinned=null;return rem;}
export function scrollOf(yy){let o=yy;for(const p of V.pins)if(yy>p.at+1)o+=p.len;return o;}
// ------------------------------------------------------------------ dom
function mountDom(){for(const s of S){const e=document.createElement('section');e.id=s.id;e.className='sec '+(s.def.cls||'');e.innerHTML=s.def.dom?s.def.dom(s,V):'';page.appendChild(e);s.el=e;s._t=s._h=null;s.slide=e.querySelector('.slide');s.lifts=[...e.querySelectorAll('[data-z]')].map(el=>({el,z:+el.dataset.z}));}}
function keysOf(s){s.keys=[...s.el.querySelectorAll('[data-key]')].slice(0,8).map(el=>{const a=el.getBoundingClientRect(),b=(el.closest('.slide')||s.el).getBoundingClientRect(),b2=s.el.getBoundingClientRect();const slab=el.hasAttribute('data-slab');const k=el.__k||{el,slab,base:+(el.dataset.base||0),h:slab?+el.dataset.h:12+(+(el.dataset.base||0)),ox:0,oy:0,v:0,over:0,down:0};el.__k=k;k.lab=el.firstElementChild||el;const mx=a.left-(k.ox||0)*V.u,my=a.top-(k.oy||0)*V.u;k.cx=(mx+a.width/2-b.left)/V.u-V.W/2;k.cy=(my+a.height/2-b2.top)/V.u;k.hw=a.width/2/V.u;k.hh=a.height/2/V.u;k.r=Math.min(k.hh,+(el.dataset.r||14));
  if(!el.__b&&!slab){el.__b=1;el.addEventListener('pointerenter',()=>{k.over=1;wake();});el.addEventListener('pointerleave',()=>{k.over=0;k.down=0;wake();});el.addEventListener('pointerdown',()=>{k.down=1;wake();});addEventListener('pointerup',()=>{if(k.down){k.down=0;wake();}});el.addEventListener('focus',()=>{if(el.matches(':focus-visible')){k.over=1;wake();}});el.addEventListener('blur',()=>{k.over=0;wake();});}
  const c=el.dataset.key==='navy'?C.navyP:el.dataset.key==='white'?C.white:C.coral;k.col=c;return k;});}
// ------------------------------------------------------------------ sections are cut out of metal in a worker, long before they are reached
const asked={};V.loading=0;function need(s){const l=s.def.need;if(!l||s.needed)return;s.needed=1;const a=l.filter(n=>!asked[n]);a.forEach(n=>asked[n]=1);if(a.length){V.loading++;loadTex(R,A,a).then(()=>{V.loading--;wake();},e=>{V.loading--;console.warn(e);});}}
let wk=null,gen=0;const jobs=new Map();
function worker(){if(wk!==null)return wk;try{if(!window.__WK)throw 0;wk=new Worker(URL.createObjectURL(new Blob([window.__WK],{type:'text/javascript'})));wk.onmessage=e=>{const j=jobs.get(e.data.k);jobs.delete(e.data.k);if(j)j(e.data);};wk.onerror=()=>{wk=false;jobs.clear();for(const s of S)s.job=0;};}catch(e){wk=false;}return wk;}
function prep(s){s.geo=[];s.pins=[];s.shapes=[];s.stat=[];s.rz=null;s.def.build(s,V);s.prepped=1;}
function finish(s,res){if(s.ready)return;buildSection(R,s,res);s.job=0;keysOf(s);if(s.def.setup)s.def.setup(s,V);}
function ahead(s){if(s.ready||s.job)return;need(s);if(!worker())return;prep(s);const j=jobOf(s);const k=`${gen}:${s.id}`;s.job=1;const g=gen;jobs.set(k,res=>{if(g===gen&&!s.ready){finish(s,res);R.warm(s,V);wake();}});wk.postMessage({...j,k});}
function ensure(s){need(s);if(s.ready)return;if(!s.prepped)prep(s);finish(s);}
function rebuild(){gen++;jobs.clear();for(const s of S){if(s.ready)dropSection(R,s);s.ready=false;s.job=0;s.prepped=0;s.w=null;s.stat=[];}}
function ahead1(){if(manual)return;const o=S.filter(s=>!s.ready).sort((a,b)=>Math.abs(a.y-V.off)-Math.abs(b.y-V.off));if(S.some(s=>s.job)||!o.length)return;ahead(o[0]);}
setInterval(()=>{if(R&&R.env&&V.started)ahead1();},90);
// ------------------------------------------------------------------ one step of the machine
const ballA=new Float32Array(64*40*4),big=new Float32Array(56),bigC=new Float32Array(56);let bigs=[];let last=0,sm=0,restN=0,running=true,hold=null;
function wake(){V.idle=0;restN=0;}V.wake=wake;
function keysTick(s,dt,eye){s.keyN=s.keys.length;let mv=false;s.keys.forEach((k,i)=>{if(!k.slab){const t=k.base+(k.down?3:k.over?19:12);const v=(k.v||0);const a=(t-k.h)*520-v*30;k.v=v+a*dt;k.h+=k.v*dt;if(Math.abs(k.v)>.4||Math.abs(t-k.h)>.05)mv=true;}
  const X=s.x+k.cx+k.ox-V.org[0],Y=-(s.y+k.cy+k.oy)-V.org[1];if(k.X!==X||k.Y!==Y){k.X=X;k.Y=Y;}s.keyR.set([X,Y,k.hw,k.hh],i*4);s.keyP.set([k.r,k.h,0,0],i*4);s.shA.set([k.h,k.slab?3.4:2.6,.30,0],(32+i)*4);s.shC.set([...k.col,1],(32+i)*4);
  const q=k.h/(eye[2]-k.h);if(k.slab)k.el.style.transform=`translate3d(${k.ox*V.u}px,${k.oy*V.u}px,0)`;k.lab.style.transform=`translate(${((X-eye[0])*q)*V.u}px,${-((Y-eye[1])*q)*V.u}px)${k.slab?` scale(${(1+q).toFixed(4)})`:''}`;});
 for(const l of s.lifts){const q=l.z/(eye[2]-l.z);const X=eye[0]+V.org[0]-s.x+V.W/2,Y=-(eye[1]+V.org[1])-s.y;l.el.style.transformOrigin=`${X*V.u}px ${Y*V.u}px`;l.el.style.transform=`scale(${(1+q).toFixed(5)})`;}return mv;}
const mid0=s=>V.off+V.H/2<s.y+s.h;
function step(dt,draw){V.time+=dt;V.idle+=dt;const t=hold??clamp(scrollY/V.u,0,V.max);const p0=sm;sm+=(t-sm)*(1-Math.exp(-dt*15));if(Math.abs(t-sm)<.15)sm=t;const v1=(sm-p0)/Math.max(dt,.001);V.acc+=((v1-V.vel)/Math.max(dt,.001)-V.acc)*Math.min(1,dt*18);V.vel=v1;let busy=Math.abs(sm-p0)>.02;
 V.off=map(sm);const px=V.ex,py=V.ey;V.ex+=(V.mx*330-V.ex)*(1-Math.exp(-dt*5));V.ey+=(V.my*230+60-V.ey)*(1-Math.exp(-dt*5));if(Math.abs(V.ex-px)+Math.abs(V.ey-py)>.15)busy=true;V.pvx*=Math.exp(-dt*9);V.pvy*=Math.exp(-dt*9);
 let cx=0;const mid=V.off+V.H/2;for(const s of S)if(mid>=s.y)cx=s.x;
 for(const s of S)if(s.def.exitX&&(s.p||0)>=1&&V.off>=s.y-1&&mid0(s))cx=s.x+s.def.exitX;V.cx=cx;V.org=[cx,-(V.off+V.H/2)];
 let cam=lockedCam(0,0,V.W,V.H,V.D,V.ex,V.ey),ext=0,steps=4,margin=140;
 const vis=S.filter(s=>s.y<V.off+V.H+90&&s.y+s.h>V.off-90);for(const s of vis)ensure(s);V.vis=vis;
 let ov=null;for(const s of vis)if(s.def.cam){const c=s.def.cam(s,V);if(c)ov=c;}if(ov){cam=ov.cam;ext=ov.ext||0;steps=ov.steps||18;margin=ov.margin||140;if(ov.org){V.org=ov.org;}}V.cxNow=V.org[0];const flat=ov&&ov.flat;V.cam=cam;V.orbit=ov&&!flat;
 finger(vis);
 for(const s of vis){if(s.w)s.w.hush=V.idle>20;const up=V.idle>24&&s.y<V.off&&s.y+s.h-V.off<V.barH+14;if(up)continue;if(s.def.tick){const b=s.def.tick(s,dt,V);if(b!==false&&(!s.w||s.w.live!==0)&&!(V.idle>23&&(!s.w||s.w.quiet(V.idle>27?34:14))))busy=true;}if(keysTick(s,dt,cam.eye))busy=true;}
 // hand balls over the seams
 for(let i=0;i<S.length-1;i++){const a=S[i],b=S[i+1];if(a.w&&b.w&&a.def.pass!==false){const w=a.w;for(let k=w.n-1;k>=0;k--)if(w.y[k]>a.h+2){const xx=w.x[k]+a.x+(a.def.exitX||0)-b.x;if(b.def.take?b.def.take(b,xx):true)b.w.add(xx,w.y[k]-a.h,w.vx[k],w.vy[k],w.tag[k]);w.del(k);}}}
 for(const s of vis)if(s.slide)s.slide.style.transform=`translate3d(${(s.x-V.cxNow)*V.u}px,0,0)`;
 // dom follows in the same frame
 page.style.transform=`translate3d(0,${-V.off*V.u}px,0)`;
 if(!draw)return busy;
 restN=busy?0:restN+1;if(restN>22)return busy;
 bigs=[];let n=0,bn=0;const cap=64*40-1;for(const s of (V.orbit&&V.pinned?[V.pinned]:vis)){const w=s.w;s.b0=n;const ox=s.x-V.org[0],oy=-s.y-V.org[1];if(w){const y0=ov||s.def.pass!==false?V.off-s.y-(ov&&!flat?500:60):Math.max(V.off-s.y-60,8),y1=y0+V.H+(ov&&!flat?1000:120);for(let i=0;i<w.n&&n<cap;i++){if(w.y[i]<y0||w.y[i]>y1)continue;const o=n*4;ballA[o]=w.x[i]+ox;ballA[o+1]=-w.y[i]+oy;ballA[o+2]=w.z[i];ballA[o+3]=R0+w.k[i]*64;n++;}
   for(const b of w.big){if(b.y+b.r<y0||b.y-b.r>y1||b.hide)continue;if(bn<14){const P=[b.x+ox,-b.y+oy,b.z??b.r,b.r];big.set(P,bn*4);bigC.set([...(b.c||KIND[b.type].c),1],bn*4);bigs.push({p:P,q:b.q,type:b.type,k:b.k,i:bn,sec:s});bn++;}}}
  for(const b of s.stat){if(b.hide||n>=cap)continue;const o=n*4;ballA[o]=b.x+ox;ballA[o+1]=-b.y+oy;ballA[o+2]=b.z;ballA[o+3]=(b.r||R0)+(b.k||0)*64;n++;}s.bN=n-s.b0;}
 const acc=restN>1;if(acc){const j=restN;const hx=(j*.754877)%1-.5,hy=(j*.569840)%1-.5;const k={...cam,eye:cam.eye.slice(),c:cam.c.slice()};const a=j*2.39996,rr=Math.sqrt((j%22)/22)*(ov?ov.lens||16:7);k.eye[0]+=Math.cos(a)*rr;k.eye[1]+=Math.sin(a)*rr;for(let q=0;q<3;q++)k.c[q]+=cam.du[q]/R.w*hx+cam.dv[q]/R.h*hy;cam=k;}
 R.frame({cam,view:[V.org[0],V.org[1],V.W,V.H],org:V.org,sections:(V.orbit&&V.pinned?[V.pinned]:vis).filter(s=>s.ready),ballA,nBalls:n,big,bigC,bigs,bigN:bn,steps,ext,extV:V.orbit?2600:0,margin,acc,time:V.time,bar:[V.H/2-V.barH,40,ov&&!flat?1:0,0],barPlate:(vis.find(s=>V.off+60>=s.y&&V.off+60<s.y+s.h)||vis[0]).plate,barCam:lockedCam(0,0,V.W,V.H,V.D,V.ex*.3,V.ey*.3)});return busy;}
let iv=16.7;function loop(now){const raw=now-last;const dt=Math.min(raw/1000||0,.05);last=now;if(raw>2&&raw<40){iv+=(raw-iv)*(raw<iv?.2:.004);R.budget=Math.max(4.6,iv*.66);}if(R&&!R.tq&&!R.lock&&raw>2&&raw<120){heavy+=raw>iv*1.5?1:-.2;if(heavy>6){R.s=Math.max(.5,R.s-.1);heavy=0;}else if(heavy<-40){R.s=Math.min(1,R.s+.05);heavy=0;}}if(running&&R)step(dt,true);requestAnimationFrame(loop);}let heavy=0;
// ------------------------------------------------------------------ hands
// a point of the page under the pointer at height z
function under(cx,cy,z=0){const X=cx/V.u-V.W/2,Y=V.H/2-cy/V.u;const e=V.cam?V.cam.eye:[0,0,V.D];const q=z/(V.D-z);return [(X+e[0]*q)/(1+q)+V.cxNow,-(((Y+e[1]*q)/(1+q))+V.org[1])];}
const secAt=y=>S.find(s=>y>=s.y&&y<s.y+s.h);
function finger(vis){for(const s of vis)if(s.w)s.w.fin=null;if(V.touch||V.orbit||V.py<0||drag)return;const sp=Math.hypot(V.pvx,V.pvy);if(sp<60)return;const [x,y]=under(V.px,V.py,10);const s=secAt(y);if(s&&s.w&&s.def.finger!==false)s.w.fin={x:x-s.x,y:y-s.y,r:V.finR||26,vx:V.pvx/V.u,vy:V.pvy/V.u};}
let drag=null;
function pick(cx,cy){if(V.orbit)return null;const [x0,y0]=under(cx,cy,0);const s=secAt(y0);if(!s||!s.ready)return null;if(s.w){let best=null;for(const b of s.w.big){if(b.noGrab)continue;const [x,y]=under(cx,cy,b.z??b.r);const d=Math.hypot(x-s.x-b.x,y-s.y-b.y);if(d<b.r*1.06)best={s,b,ox:b.x-(x-s.x),oy:b.y-(y-s.y),z:b.z??b.r};}if(best)return best;}
 if(s.def.grab){const z=s.def.grabZ||0;const [x,y]=under(cx,cy,z);const g=s.def.grab(s,x-s.x,y-s.y,V,true);if(g)return {s,own:1,z};}return null;}
const isUi=t=>t.closest&&t.closest('a,button,input,textarea,label,summary,select');
addEventListener('pointerdown',e=>{if(e.button||isUi(e.target)||!R)return;const p=pick(e.clientX,e.clientY);V.px=e.clientX;V.py=e.clientY;const [x,y]=under(e.clientX,e.clientY,10);const s=secAt(y);wake();
 if(p){drag=p;if(p.b){if(p.b.spin)p.b.held=1;else p.b.drag={x:p.b.x,y:p.b.y};}else{const [gx,gy]=under(e.clientX,e.clientY,p.z);p.s.def.grab(p.s,gx-p.s.x,gy-p.s.y,V,false);}e.preventDefault();}
 else if(s&&s.w&&!V.orbit&&e.pointerType!=='touch'){drag={s,mag:1};s.w.mag={x:x-s.x,y:y-s.y,r:230,f:15000};s.w.wake&&s.w.wake();}
 if(drag)root.classList.add(p?'grabbing':'mag');},{passive:false});
addEventListener('pointermove',e=>{const dx=e.clientX-V.px,dy=e.clientY-V.py;const dt=Math.max((e.timeStamp-(V.pt||0))/1000,.004);V.pt=e.timeStamp;if(dt<.2){V.pvx+=(dx/dt-V.pvx)*.4;V.pvy+=(dy/dt-V.pvy)*.4;}V.touch=e.pointerType==='touch';V.px=e.clientX;V.py=e.clientY;if(!V.touch){V.mx=(e.clientX/V.vw-.5)*2;V.my=-(e.clientY/V.vh-.5)*2;}wake();
 if(drag){const p=drag;const [x,y]=under(e.clientX,e.clientY,p.z||10);const X=x-p.s.x,Y=y-p.s.y;if(p.mag)p.s.w.mag&&(p.s.w.mag.x=X,p.s.w.mag.y=Y);else if(p.b){if(p.b.spin)p.s.def.spin(p.s,dx/V.u,dy/V.u,dt);else{p.b.drag.x=X+p.ox;p.b.drag.y=Y+p.oy;}}else p.s.def.grab(p.s,X,Y,V,false);}
 else if(!V.touch&&R){const ui=isUi(e.target);const p=ui?null:pick(e.clientX,e.clientY);root.classList.toggle('grab',!!p);}},{passive:true});
function drop(){if(!drag)return;const p=drag;drag=null;root.classList.remove('grabbing','mag');if(p.mag){if(p.s.w)p.s.w.mag=null;}else if(p.b){if(p.b.spin)p.b.held=0;p.b.drag=null;}else if(p.s.def.release)p.s.def.release(p.s,V);wake();}
addEventListener('pointerup',drop);addEventListener('pointercancel',drop);addEventListener('blur',drop);document.addEventListener('pointerleave',()=>{V.py=-999;});
addEventListener('scroll',wake,{passive:true});document.addEventListener('visibilitychange',()=>{last=performance.now();wake();});
// ------------------------------------------------------------------ links inside the page
let go=null;function flyTo(y){const to=clamp(Math.round(y*V.u),0,V.max*V.u),from=scrollY;if(matchMedia('(prefers-reduced-motion: reduce)').matches||manual){scrollTo(0,to);return;}const d=Math.abs(to-from);const T=clamp(520+d*.075,520,1500);const t0=performance.now();const id=go={};const f=n=>{if(go!==id)return;const k=clamp((n-t0)/T);const q=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;scrollTo(0,from+(to-from)*q);if(k<1)requestAnimationFrame(f);else go=null;};requestAnimationFrame(f);}
for(const ev of ['wheel','touchstart','keydown','mousedown'])addEventListener(ev,()=>{go=null;},{passive:true});
document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href^="#"]');if(!a)return;const s=by[a.getAttribute('href').slice(1)];if(!s)return;e.preventDefault();s.el.tabIndex=-1;s.el.focus({preventScroll:true});const y=s.def.anchor?s.def.anchor(s,V):s.y;flyTo(scrollOf(y));history.replaceState(null,'',a.getAttribute('href'));});
// keyboard focus brings its place into view
const view=$('#view');let kb=0;
// the browser may scroll the clipped layer by itself (tab key, find in page): hand that move to the page
view.addEventListener('scroll',()=>{const st=view.scrollTop;if(!st&&!view.scrollLeft)return;view.scrollTop=view.scrollLeft=0;if(Math.abs(st)>30&&performance.now()-kb>400)flyTo(scrollOf(V.off+st/V.u));});
document.addEventListener('focusin',e=>{if(view.scrollTop||view.scrollLeft)view.scrollTop=view.scrollLeft=0;const s=e.target.closest&&e.target.closest('.sec');if(!s||s===e.target||!e.target.matches(':focus-visible'))return;const sec=by[s.id];const b=e.target.getBoundingClientRect();if(b.top<V.barH*V.u||b.bottom>V.vh){const y=sec.y+(b.top-s.getBoundingClientRect().top)/V.u-V.H*.4;kb=performance.now();flyTo(scrollOf(y));}});
let rz;addEventListener('resize',()=>{clearTimeout(rz);rz=setTimeout(()=>{const w=root.clientWidth,h=innerHeight;if(!R||(w===V.vw&&h===V.vh))return;if(w===V.vw&&Math.abs(h-V.vh)<120&&V.vw<900)return;const f=V.off/V.total,pp=V.pinned;const k=pp?pp.p:0;measure();rebuild();page.innerHTML='';layout();mountDom();layout();size();const y=pp?scrollOf(pp.y)+k*pp.pin:scrollOf(f*V.total);scrollTo(0,y*V.u);sm=y;wake();},140);});
function size(){R.size(Math.round(V.vw*V.dpr),Math.round(V.vh*V.dpr));cv.style.width=V.vw+'px';cv.style.height=V.vh+'px';}
async function main(){measure();layout();mountDom();layout();$('#logo').src=A.logo||'assets/logo.webp';
 R=new Renderer(cv);if(!R.gl){R=null;root.classList.add('nogl');page.style.transform='none';return;}V.R=R;size();cv.addEventListener('webglcontextlost',e=>{e.preventDefault();running=false;});cv.addEventListener('webglcontextrestored',()=>location.reload());V.fast=Q.get('fast')?+Q.get('fast'):0;const room=await loadRoom(A.room||'assets/room.webp');R.setEnv(room);R.setMat(powder());ensure(S[0]);if(!manual)for(let i=0;i<400&&!R.compiled();i++)await new Promise(r=>setTimeout(r,16));
 window.__tx={loaded:async()=>{while(V.loading)await new Promise(r=>setTimeout(r,60));},V,S,by,R,step,setHold:x=>hold=x,scrollOf,stop(){running=false;},sim(t){for(let i=0;i<t*60;i++)step(1/60,false);},draw(){restN=0;step(1/60,true);R.gl.finish();},still(n){restN=2;for(let i=0;i<n;i++){const k=restN;step(0,true);restN=k+1;}R.gl.finish();}};
 if(manual){running=false;R.lock=1;R.s=1;}V.started=1;sm=clamp(scrollY/V.u,0,V.max);for(let i=0;i<120&&V.loading;i++)await new Promise(r=>setTimeout(r,25));requestAnimationFrame(n=>{last=n;loop(n);const p=$('#still');if(p)requestAnimationFrame(()=>p.remove());});if(manual)document.title='ready';if(location.hash&&by[location.hash.slice(1)])scrollTo(0,scrollOf(by[location.hash.slice(1)].y)*V.u);}
main().catch(e=>{console.error(e.stack||e);if(manual)document.title='ready';});
