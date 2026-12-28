import {Renderer,KIND,lockedCam,buildSection,dropSection,jobOf,setH} from './render.js';import {loadRoom,powder,loadTex} from './env.js';import {SECTIONS,clamp,C,ease} from './sections.js';import {R0,rotQ,World,quat} from './phys.js';import {MOB,mode} from './mob.js';
const $=(q,e=document)=>e.querySelector(q);const view=$('#view');const root=document.documentElement;const cv=$('#gl'),page=$('#page'),track=$('#track');
const V={R:null,vw:0,vh:0,u:1,W:1512,H:827,dpr:1,off:0,cx:0,idle:0,ex:0,ey:60,mx:0,my:0,time:0,vel:0,acc:0,D:1500,barH:58,px:0,py:-999,pvx:0,pvy:0};
const A=window.__A||{};const Q=new URLSearchParams(location.search);const manual=!!Q.get('manual');
const S=SECTIONS.map(d=>({def:d,id:d.id,x:0,y:0,h:0,geo:[],shapes:[],pins:[],keys:[],pin:0,stat:[]}));const by=Object.fromEntries(S.map(s=>[s.id,s]));V.by=by;V.S=S;
let R=null;
// ------------------------------------------------------------------ layout and the scroll map
const probe=$('#lvh');const KEEP=new Set('def id x y h geo shapes pins keys pin stat el _t _h'.split(' '));
function measure(){V.vw=root.clientWidth||innerWidth;const up=innerHeight>V.vw*1.12&&V.vw<1100;V.ih=innerHeight;V.vh=up?Math.max(innerHeight,probe?probe.offsetHeight:0):innerHeight;V.m=up?1:0;if(V.md!==V.m){const first=V.md===undefined;V.md=V.m;mode(V.m);S.forEach((s,i)=>{if(!first)for(const k of Object.keys(s))if(!KEEP.has(k))delete s[k];Object.assign(s,{geo:[],shapes:[],pins:[],keys:[],stat:[]});s.def=V.m?MOB[s.id]:SECTIONS[i];});root.classList.toggle('m',!!V.m);V.barH=V.m?62:58;V.shy=V.barH-4;V.shv=V.shT=0;V.then=null;mw=null;th=null;view.style.clipPath=nav.style.transform='';view.inert=false;menu.classList.remove('on');mb.setAttribute('aria-expanded','false');}
 V.u=V.m?V.vw/Math.max(420,700*V.vw/V.vh):Math.min(V.vw/1512,V.vh/760);V.W=V.vw/V.u;V.H=V.vh/V.u;V.sH=innerHeight/V.u;V.S=Math.min(V.H,1000);V.T=V.H>1300?V.H:V.S;V.D=V.m?900:1500;V.dpr=Math.min(devicePixelRatio||1,V.m?2.5:2,Math.sqrt((V.m?V.vw>600?3.9e6:2.5e6:6.6e6)/(V.vw*V.vh)));root.style.setProperty('--u',V.u+'px');root.style.setProperty('--ih',V.ih+'px');}
function place(){let y=0,x=0;S.forEach((s,i)=>s.above=S[i-1]);for(const s of S){const d=s.def;s.x=x;x+=d.exitX||0;s.y=y;y+=s.h;if(s.el){const t=(s.y*V.u).toFixed(2)+'px',h=(s.h*V.u).toFixed(2)+'px';if(s._t!==t){s.el.style.top=t;s._t=t;}if(s._h!==h){s.el.style.height=h;s._h=h;}}}V.total=y;
 V.pins=S.filter(s=>s.pin>0).map(s=>({s,at:s.y,len:s.pin}));V.long=V.total+V.pins.reduce((a,p)=>a+p.len,0);reach();const th=Math.round(V.long*V.u)+'px';if(V._th!==th){track.style.height=th;V._th=th;}}
function layout(){for(const s of S){const d=s.def;s.h=d.h(V,s);s.pin=(d.pin?d.pin(V):0)*V.H;if(d.metrics){d.metrics(s,V);const h=d.h(V,s);if(h!==s.h){s.h=h;d.metrics(s,V);}}}place();}
V.relayout=place;
// the end of the page follows the visible height: the bars of a phone browser come and go
function reach(){V.max=V.long-V.ih/V.u;}
function map(sc){let rem=sc;for(const p of V.pins)p.s.p=0;for(const p of V.pins){if(rem<p.at)break;const inside=rem-p.at;if(inside<p.len){p.s.p=inside/p.len;V.pinned=p.s;return p.at;}rem-=p.len;p.s.p=1;}V.pinned=null;return rem;}
export function scrollOf(yy){let o=yy;for(const p of V.pins)if(yy>p.at+1)o+=p.len;return o;}
// ------------------------------------------------------------------ dom
function mountDom(){for(const s of S){const e=document.createElement('section');e.id=s.id;e.className='sec '+(s.def.cls||'');e.innerHTML=s.def.dom?s.def.dom(s,V):'';page.appendChild(e);s.el=e;s._t=s._h=null;s.slide=e.querySelector('.slide');s.lifts=[...e.querySelectorAll('[data-z]')].map(el=>({el,z:+el.dataset.z}));}}
function keysOf(s){s.keys=[...s.el.querySelectorAll('[data-key]')].slice(0,8).map(el=>{const a=el.getBoundingClientRect(),b=(el.closest('.slide')||s.el).getBoundingClientRect(),b2=s.el.getBoundingClientRect();const slab=el.hasAttribute('data-slab');const k=el.__k||{el,slab,base:+(el.dataset.base||0),h:slab?+el.dataset.h:12+(+(el.dataset.base||0)),ox:0,oy:0,v:0,over:0,down:0};el.__k=k;k.lab=el.firstElementChild||el;const mx=a.left-(k.ox||0)*V.u,my=a.top-(k.oy||0)*V.u;k.cx=(mx+a.width/2-b.left)/V.u-V.W/2;k.cy=(my+a.height/2-b2.top)/V.u;k.hw=a.width/2/V.u;k.hh=a.height/2/V.u;k.r=Math.min(k.hh,+(el.dataset.r||14));
  if(!el.__b&&!slab){el.__b=1;el.addEventListener('pointerenter',()=>{k.over=1;wake();});el.addEventListener('pointerleave',()=>{k.over=0;k.down=0;wake();});el.addEventListener('pointerdown',()=>{k.down=1;wake();});addEventListener('pointerup',()=>{if(k.down){k.down=0;wake();}});addEventListener('pointercancel',()=>{if(k.down||k.over){k.down=k.over=0;wake();}});el.addEventListener('focus',()=>{if(el.matches(':focus-visible')){k.over=1;wake();}});el.addEventListener('blur',()=>{k.over=0;wake();});}
  const c=el.dataset.key==='navy'?C.navyP:el.dataset.key==='white'?C.white:C.coral;k.col=c;return k;});}
// ------------------------------------------------------------------ sections are cut out of metal in a worker, long before they are reached
const asked={};V.loading=0;function need(s){const l=s.def.need;if(!l||s.needed)return;s.needed=1;const a=l.filter(n=>!asked[n]);a.forEach(n=>asked[n]=1);if(a.length){V.loading++;loadTex(R,A,a,V.m).then(()=>{V.loading--;wake();},e=>{V.loading--;console.warn(e);});}}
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
const ballA=new Float32Array(64*40*4),big=new Float32Array(56),bigC=new Float32Array(56);let bigs=[];const over=(a,b)=>a.p[2]+a.p[3]-b.p[2]-b.p[3]; // the taller ball leans over the smaller one
let last=0,sm=0,restN=0,running=true,hold=null;
function wake(){V.idle=0;restN=0;}V.wake=wake;
function keysTick(s,dt,eye){s.keyN=s.keys.length;let mv=false;s.keys.forEach((k,i)=>{if(!k.slab){const t=k.base+(k.down?3:k.over?19:12);const v=(k.v||0);const a=(t-k.h)*520-v*30;k.v=v+a*dt;k.h+=k.v*dt;if(Math.abs(k.v)>.4||Math.abs(t-k.h)>.05)mv=true;}
  const X=s.x+k.cx+k.ox-V.org[0],Y=-(s.y+k.cy+k.oy)-V.org[1];if(k.X!==X||k.Y!==Y){k.X=X;k.Y=Y;}s.keyR.set([X,Y,k.hw,k.hh],i*4);s.keyP.set([k.r,k.h,0,0],i*4);s.shA.set([k.h,k.slab?3.4:2.6,.30,0],(32+i)*4);s.shC.set([...k.col,1],(32+i)*4);
  const q=k.h/(eye[2]-k.h);if(k.slab)k.el.style.transform=`translate3d(${k.ox*V.u}px,${k.oy*V.u}px,0)`;k.lab.style.transform=`translate(${((X-eye[0])*q)*V.u}px,${-((Y-eye[1])*q)*V.u}px)${k.slab?` scale(${(1+q).toFixed(4)})`:''}`;});
 for(const l of s.lifts){const q=l.z/(eye[2]-l.z);const X=eye[0]+V.org[0]-s.x+V.W/2,Y=-(eye[1]+V.org[1])-s.y;l.el.style.transformOrigin=`${X*V.u}px ${Y*V.u}px`;l.el.style.transform=`scale(${(1+q).toFixed(5)})`;}return mv;}
const mid0=s=>V.off+V.H/2<s.y+s.h;
// the plate that slides out from under the bar: carries the menu, hides long jumps
const menu=$('#menu'),nav=$('#nav'),mb=$('#mb');
function shutter(dt){const to=V.shT?V.H+44:V.barH-4;if(V.shy===to&&!V.shv)return false;const k=V.shT?120:92,c=2*Math.sqrt(k);for(let i=0;i<2;i++){V.shv+=((to-V.shy)*k-V.shv*c)*dt/2;V.shy+=V.shv*dt/2;}if(Math.abs(to-V.shy)<.7&&Math.abs(V.shv)<9){V.shy=to;V.shv=0;if(!V.shT)menu.classList.remove('on');}nav.style.transform=`translate3d(0,${(V.shy-V.H-44)*V.u}px,0)`;view.style.clipPath=V.shy>V.barH?`inset(${(V.shy*V.u).toFixed(1)}px 0 0 0)`:'';if(V.shT&&V.shy>V.H+22&&V.then){const f=V.then;V.then=null;f();}return true;}
// a few real balls drop on the open plate: throw them about
const MB=[['soccer',60,44],['basket',140,48],['tennis',104,20],['race',168,25,0],['race',44,25,4]];let mw=null;const mR={hi:new Float32Array(56),lo:new Float32Array(56),c:new Float32Array(56),list:[],n:0};
function menuBalls(){const w=mw=new World({W:0,H:0,lx0:0,dsn:1},2);w.floor=()=>V.H/2+(V.ih/V.u-V.H/2-9)/1.09;w.bigL=4;w.bigR=184;MB.forEach(([type,x,r,k],i)=>w.big.push({type,k:k||0,x:x+Math.random()*8-4,y:-70-i*92,vx:0,vy:260,r,q:quat(),e:.5}));}
function menuTick(dt){mR.n=0;mR.list=[];if(!mw)return false;if(V.shy<V.barH+2&&!V.shT){mw=null;return false;}const dy=Math.min(0,V.shy-V.H-44);if(V.shT||V.shy>V.H*.7)mw.step(dt);let mv=false;for(const b of mw.big){if(b.drag||Math.abs(b.vx)+Math.abs(b.vy)>7)mv=true;const i=mR.n++,P=[b.x,V.H/2-b.y-dy];mR.lo.set([...P,b.r,b.r],i*4);mR.hi.set([...P,b.r+26,b.r],i*4);mR.c.set([...KIND[b.type].c,1],i*4);mR.list.push({p:[...P,b.r,b.r],q:b.q,type:b.type,k:b.k,i});}mR.list.sort(over);return mv;}
const menuAt=(cx,cy)=>{const e=V.ey*.3,q=26/(V.D-26);return [(cx/V.u-V.W/2)/(1+q),V.H/2-((V.H/2-cy/V.u)+e*q)/(1+q)];};
function openMenu(on,then){if(on&&on!==2)menuBalls();if(on===2){V.shT=1;}else{V.shT=on?1:0;mb.setAttribute('aria-expanded',on?'true':'false');if(on)menu.classList.add('on');}view.inert=!!V.shT;V.then=then||null;wake();}
// arrive behind the closed plate, then lift it
function arrive(y){const Y=clamp(y,0,V.max);scrollTo(0,Math.round(Y*V.u));sm=Y;V.off=map(sm);V.hop=1;for(const s of S)if(s.y<V.off+V.H+90&&s.y+s.h>V.off-90)ensure(s);const t0=performance.now();const up=()=>{if(V.loading&&performance.now()-t0<1500){setTimeout(up,40);return;}V.hop=0;openMenu(0);};setTimeout(up,60);}
function step(dt,draw){V.time+=dt;V.idle+=dt;let sb=V.m?shutter(dt):false;if(mw&&menuTick(dt))sb=true;const shut=V.m&&V.shy>V.barH;const hid=shut&&V.shy>=V.H+20;const t=hold??clamp(scrollY/V.u,0,V.max);const p0=sm;sm+=(t-sm)*(1-Math.exp(-dt*15));if(Math.abs(t-sm)<.15)sm=t;const v1=(sm-p0)/Math.max(dt,.001);V.acc+=((v1-V.vel)/Math.max(dt,.001)-V.acc)*Math.min(1,dt*18);V.vel=v1;let busy=Math.abs(sm-p0)>.02||sb;
 V.off=map(sm);const px=V.ex,py=V.ey;V.ex+=(V.mx*330-V.ex)*(1-Math.exp(-dt*5));V.ey+=((V.m?60+clamp(-V.vel*.05,-170,170):V.my*230+60)-V.ey)*(1-Math.exp(-dt*5));if(Math.abs(V.ex-px)+Math.abs(V.ey-py)>.15)busy=true;V.pvx*=Math.exp(-dt*9);V.pvy*=Math.exp(-dt*9);
 let cx=0;const mid=V.off+V.H/2;for(const s of S)if(mid>=s.y)cx=s.x;
 for(const s of S)if(s.def.exitX&&(s.p||0)>=1&&V.off>=s.y-1&&mid0(s))cx=s.x+s.def.exitX;V.cx=cx;V.org=[cx,-(V.off+V.H/2)];
 let cam=lockedCam(0,0,V.W,V.H,V.D,V.ex,V.ey),ext=0,steps=4,margin=140;
 for(const s of S)if(s.def.prog)s.p=clamp((V.off-s.y)/(s.h-V.H));
 const vis=hid?[]:S.filter(s=>s.y<V.off+V.H+90&&s.y+s.h>V.off-90);for(const s of vis)ensure(s);V.vis=vis;
 let ov=null;for(const s of vis)if(s.def.cam){const c=s.def.cam(s,V);if(c)ov=c;}if(ov){cam=ov.cam;ext=ov.ext||0;steps=ov.steps||18;margin=ov.margin||140;if(ov.org){V.org=ov.org;}}V.cxNow=V.org[0];const flat=ov&&ov.flat;V.cam=cam;V.orbit=ov&&!flat;const solo=V.orbit?ov.solo||V.pinned:null;
 finger(vis);
 for(const s of vis){if(s.w)s.w.hush=V.idle>20;const up=V.idle>24&&s.y<V.off&&s.y+s.h-V.off<V.barH+14;if(up)continue;if(s.def.tick){const b=s.def.tick(s,dt,V);if(b!==false&&(!s.w||s.w.live!==0)&&!(V.idle>23&&(!s.w||s.w.quiet(V.idle>27?34:14))))busy=true;}if(keysTick(s,dt,cam.eye))busy=true;}
 // hand balls over the seams
 for(let i=0;i<S.length-1;i++){const a=S[i],b=S[i+1];if(a.w&&b.w&&a.def.pass!==false){const w=a.w;for(let k=w.n-1;k>=0;k--)if(w.y[k]>a.h+2){const xx=w.x[k]+a.x+(a.def.exitX||0)-b.x;if(b.def.take?b.def.take(b,xx):true)b.w.add(xx,w.y[k]-a.h,w.vx[k],w.vy[k],w.tag[k]);w.del(k);}}}
 for(const s of vis)if(s.slide)s.slide.style.transform=`translate3d(${(s.x-V.cxNow)*V.u}px,0,0)`;
 // dom follows in the same frame
 page.style.transform=`translate3d(0,${-V.off*V.u}px,0)`;
 if(!draw)return busy;
 // at rest the picture is refined by many samples; a phone waits a moment first so the next swipe starts at once
 restN=busy?0:restN+1;const r0=V.m?14:1,r1=V.m?30:22;if(restN>r1||restN>1&&restN<=r0)return busy;
 bigs=[];let n=0,bn=0;const cap=64*40-1;for(const s of (solo?[solo]:vis)){const w=s.w;s.b0=n;const ox=s.x-V.org[0],oy=-s.y-V.org[1];if(w){const y0=ov||s.def.pass!==false?V.off-s.y-(ov&&!flat?500:60):Math.max(V.off-s.y-60,8),y1=y0+V.H+(ov&&!flat?1000:120);for(let i=0;i<w.n&&n<cap;i++){if(w.y[i]<y0||w.y[i]>y1)continue;const o=n*4;ballA[o]=w.x[i]+ox;ballA[o+1]=-w.y[i]+oy;ballA[o+2]=w.z[i];ballA[o+3]=R0+w.k[i]*64;n++;}
   for(const b of w.big){if(b.y+b.r<y0||b.y-b.r>y1||b.hide)continue;if(bn<14){const P=[b.x+ox,-b.y+oy,b.z??b.r,b.r];big.set(P,bn*4);bigC.set([...(b.c||KIND[b.type].c),1],bn*4);bigs.push({p:P,q:b.q,type:b.type,k:b.k,i:bn,sec:s});bn++;}}}
  for(const b of s.stat){if(b.hide||n>=cap)continue;const o=n*4;ballA[o]=b.x+ox;ballA[o+1]=-b.y+oy;ballA[o+2]=b.z;ballA[o+3]=(b.r||R0)+(b.k||0)*64;n++;}s.bN=n-s.b0;}
 bigs.sort(over);const acc=restN>r0;if(acc){const j=restN-r0+1;const hx=(j*.754877)%1-.5,hy=(j*.569840)%1-.5;const k={...cam,eye:cam.eye.slice(),c:cam.c.slice()};const a=j*2.39996,rr=Math.sqrt((j%22)/22)*(ov?ov.lens||16:7);k.eye[0]+=Math.cos(a)*rr;k.eye[1]+=Math.sin(a)*rr;for(let q=0;q<3;q++)k.c[q]+=cam.du[q]/R.w*hx+cam.dv[q]/R.h*hy;cam=k;}
 R.frame({cam,view:[V.org[0],V.org[1],V.W,V.H],org:V.org,sections:(solo?[solo]:vis).filter(s=>s.ready),ballA,nBalls:n,big,bigC,bigs,bigN:bn,steps,ext,extV:V.orbit?2600:0,margin,acc,time:V.time,shut:shut?[V.H/2-V.shy,26,0,0]:null,menu:mR,barK:V.m?.25:undefined,bar:[V.H/2-V.barH,40,ov&&!flat?1:0,0],barPlate:shut?[.9,.885,.855,0]:(vis.find(s=>V.off+60>=s.y&&V.off+60<s.y+s.h)||vis[0]).plate,barCam:lockedCam(0,0,V.W,V.H,V.D,V.ex*.3,V.ey*.3)});return busy;}
let iv=16.7,avg=16.7,heavy=0,top=2,topT=0,fell=0,was=1;
// without a gpu timer the resolution follows the length of moving frames; rest frames are long on purpose and do not count
function pace(raw,now){if(restN>1||raw>120)return;avg+=(raw-avg)*.12;heavy+=raw>iv*1.5?1:-.2;if(heavy>6){heavy=0;if(fell>1&&Math.abs(avg-33.4)<2.4){iv=avg;R.s=was;top=2;fell=0;return;}if(!fell)was=R.s;fell++;R.s=Math.max(R.min||.5,R.s-.1);top=R.s+.01;topT=now;}else if(heavy<-24){heavy=0;fell=0;if(R.s+.05<top||now-topT>25000)R.s=Math.min(1,R.s+.05);}}
function loop(now){const raw=now-last;const dt=Math.min(raw/1000||0,.05);last=now;if(raw>2&&raw<40){iv+=(raw-iv)*(raw<iv?.2:.004);if(R)R.budget=Math.max(4.6,iv*.66);}if(R&&!R.tq&&!R.lock&&raw>2)pace(raw,now);if(running&&R)step(dt,true);requestAnimationFrame(loop);}
// ------------------------------------------------------------------ hands
// a point of the page under the pointer at height z
function under(cx,cy,z=0){const X=cx/V.u-V.W/2,Y=V.H/2-cy/V.u;const e=V.cam?V.cam.eye:[0,0,V.D];const q=z/(V.D-z);return [(X+e[0]*q)/(1+q)+V.cxNow,-(((Y+e[1]*q)/(1+q))+V.org[1])];}
const secAt=y=>S.find(s=>y>=s.y&&y<s.y+s.h);
function finger(vis){for(const s of vis)if(s.w)s.w.fin=null;if(V.orbit||V.py<0||drag||V.shT)return;if(V.touch){if(!th||th.side)return;}else if(Math.hypot(V.pvx,V.pvy)<60)return;const [x,y]=under(V.px,V.py,10);const s=secAt(y);if(s&&s.w&&s.def.finger!==false)s.w.fin={x:x-s.x,y:y-s.y,r:V.finR||26,vx:V.pvx/V.u,vy:V.pvy/V.u+(V.touch?V.vel:0)};}
let drag=null,th=null;
function haul(cx,cy,dx,dy,dt){const p=drag;const [x,y]=under(cx,cy,p.z||10);const X=x-p.s.x,Y=y-p.s.y;if(p.mag)p.s.w.mag&&(p.s.w.mag.x=X,p.s.w.mag.y=Y);else if(p.b){if(p.b.spin)p.s.def.spin(p.s,dx/V.u,dy/V.u,dt);else{p.b.drag.x=X+p.ox;p.b.drag.y=Y+p.oy;}}else p.s.def.grab(p.s,X,Y,V,false);}
function pick(cx,cy){if(V.orbit)return null;const [x0,y0]=under(cx,cy,0);const s=secAt(y0);if(!s||!s.ready)return null;if(s.w){let best=null;for(const b of s.w.big){if(b.noGrab)continue;const [x,y]=under(cx,cy,b.z??b.r);const d=Math.hypot(x-s.x-b.x,y-s.y-b.y);if(d<b.r*1.06)best={s,b,ox:b.x-(x-s.x),oy:b.y-(y-s.y),z:b.z??b.r};}if(best)return best;}
 if(s.def.grab){const z=s.def.grabZ||0;const [x,y]=under(cx,cy,z);const g=s.def.grab(s,x-s.x,y-s.y,V,true);if(g)return {s,own:1,z};}return null;}
const isUi=t=>t.closest&&t.closest('a,button,input,textarea,label,summary,select');
addEventListener('pointerdown',e=>{if(e.pointerType==='touch'||e.button||isUi(e.target)||!R)return;const p=pick(e.clientX,e.clientY);V.px=e.clientX;V.py=e.clientY;const [x,y]=under(e.clientX,e.clientY,10);const s=secAt(y);wake();
 if(p){drag=p;if(p.b){if(p.b.spin)p.b.held=1;else p.b.drag={x:p.b.x,y:p.b.y};}else{const [gx,gy]=under(e.clientX,e.clientY,p.z);p.s.def.grab(p.s,gx-p.s.x,gy-p.s.y,V,false);}e.preventDefault();}
 else if(s&&s.w&&!V.orbit){drag={s,mag:1};s.w.mag={x:x-s.x,y:y-s.y,r:230,f:15000};s.w.wake&&s.w.wake();}
 if(drag)root.classList.add(p?'grabbing':'mag');},{passive:false});
addEventListener('pointermove',e=>{if(e.pointerType==='touch')return;const dx=e.clientX-V.px,dy=e.clientY-V.py;const dt=Math.max((e.timeStamp-(V.pt||0))/1000,.004);V.pt=e.timeStamp;if(dt<.2){V.pvx+=(dx/dt-V.pvx)*.4;V.pvy+=(dy/dt-V.pvy)*.4;}V.touch=false;V.px=e.clientX;V.py=e.clientY;V.mx=(e.clientX/V.vw-.5)*2;V.my=-(e.clientY/V.vh-.5)*2;wake();
 if(drag)haul(e.clientX,e.clientY,dx,dy,dt);
 else if(R){const ui=isUi(e.target);const p=ui?null:pick(e.clientX,e.clientY);root.classList.toggle('grab',!!p);}},{passive:true});
function drop(){if(!drag)return;const p=drag;drag=null;root.classList.remove('grabbing','mag');if(p.mag){if(p.s.w)p.s.w.mag=null;}else if(p.b){if(p.b.spin)p.b.held=0;p.b.drag=null;}else if(p.s.def.release)p.s.def.release(p.s,V);wake();}
addEventListener('pointerup',e=>{if(e.pointerType!=='touch')drop();});addEventListener('pointercancel',e=>{if(e.pointerType!=='touch')drop();else if(th&&!th.own){th.side=null;drop();}});
// fingers: a loose ball is taken at once, hanging and spinning things answer to a sideways swipe, everything else scrolls while the finger stands in the stream
const press=(x,y)=>{const [px,py]=under(x,y,0),s=secAt(py);if(s&&s.def.touch==='free'&&s.ready&&!V.orbit){s.def.grab(s,px-s.x,py-s.y,V,false);th.free=s;}};
let mt=null;addEventListener('touchstart',e=>{if(!R)return;if(V.shT){mt=null;if(mw&&!isUi(e.target)){const [x,y]=menuAt(e.touches[0].clientX,e.touches[0].clientY);for(const b of mw.big)if(Math.hypot(x-b.x,y-b.y)<b.r*1.2)mt={b,ox:b.x-x,oy:b.y-y};if(mt){mt.b.drag={x:mt.b.x,y:mt.b.y};wake();}else{mw.burst(x,y,190,1500);wake();}}return;}const t=e.touches[0];if(e.touches.length>1){drop();th=null;return;}V.touch=true;V.mx=V.my=0;V.px=t.clientX;V.py=t.clientY;V.pvx=V.pvy=0;V.pt=e.timeStamp;wake();th=null;if(isUi(e.target)||t.clientY<V.barH*V.u)return;th={x:t.clientX,y:t.clientY,t:e.timeStamp,far:0,side:null,own:0};press(V.px,V.py);if(th.free)return;const p=pick(V.px,V.py);if(!p)return;
 if(p.b&&!p.b.spin){drag=p;th.own=1;p.b.drag={x:p.b.x,y:p.b.y};if(e.cancelable)e.preventDefault();}else{th.side=p;if(p.b)p.b.held=1;}},{passive:false});
addEventListener('touchmove',e=>{if(mt){const [x,y]=menuAt(e.touches[0].clientX,e.touches[0].clientY);mt.b.drag.x=x+mt.ox;mt.b.drag.y=y+mt.oy;wake();return;}if(!th)return;const t=e.touches[0],x=t.clientX,y=t.clientY,dx=x-V.px,dy=y-V.py,dt=Math.max((e.timeStamp-(V.pt||0))/1000,.004);V.pt=e.timeStamp;if(dt<.2){V.pvx+=(dx/dt-V.pvx)*.4;V.pvy+=(dy/dt-V.pvy)*.4;}V.px=x;V.py=y;const ax=Math.abs(x-th.x),ay=Math.abs(y-th.y);th.far=Math.max(th.far,ax,ay);wake();
 if(th.free)press(x,y);if(th.side&&!drag){if(ax>7&&ax>ay*1.15){drag=th.side;if(!drag.b){const [gx,gy]=under(th.x,th.y,drag.z);drag.s.def.grab(drag.s,gx-drag.s.x,gy-drag.s.y,V,false);}}else if(ay>10){if(th.side.b)th.side.b.held=0;th.side=null;}}
 if(drag)haul(x,y,dx,dy,dt);},{passive:true});
const lift=e=>{if(mt){mt.b.drag=null;mt=null;wake();}if(!th)return;const q=th;th=null;if(q.side&&q.side.b)q.side.b.held=0;if(q.free&&q.free.def.release)q.free.def.release(q.free,V);drop();if(e.type==='touchend'&&q.far<9&&e.timeStamp-q.t<350)tap(V.px,V.py);};addEventListener('touchend',lift);addEventListener('touchcancel',lift);
function tap(cx,cy){if(V.orbit||V.shT)return;const [x,y]=under(cx,cy,10),s=secAt(y);if(!s||!s.ready)return;const X=x-s.x,Y=y-s.y;if(!(s.def.tap&&s.def.tap(s,X,Y,V))&&s.w)s.w.burst(X,Y,150,1150);wake();}
addEventListener('blur',drop);document.addEventListener('pointerleave',e=>{if(e.pointerType!=='touch')V.py=-999;});
addEventListener('scroll',wake,{passive:true});document.addEventListener('visibilitychange',()=>{last=performance.now();wake();});
// ------------------------------------------------------------------ links inside the page
let go=null;function flyTo(y){const to=clamp(Math.round(y*V.u),0,V.max*V.u),from=scrollY;if(matchMedia('(prefers-reduced-motion: reduce)').matches||manual){scrollTo(0,to);return;}const d=Math.abs(to-from);const T=clamp(520+d*.075,520,1500);const t0=performance.now();const id=go={};const f=n=>{if(go!==id)return;const k=clamp((n-t0)/T);const q=k<.5?4*k*k*k:1-Math.pow(-2*k+2,3)/2;scrollTo(0,from+(to-from)*q);if(k<1)requestAnimationFrame(f);else go=null;};requestAnimationFrame(f);}
for(const ev of ['wheel','touchstart','keydown','mousedown'])addEventListener(ev,()=>{go=null;},{passive:true});
document.addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href^="#"]');if(!a)return;const s=by[a.getAttribute('href').slice(1)];if(!s)return;e.preventDefault();s.el.tabIndex=-1;const y=scrollOf(s.def.anchor?s.def.anchor(s,V):s.y);if(V.m&&!manual){const land=()=>{arrive(y);view.inert=false;s.el.focus({preventScroll:true});};if(Math.abs(y-sm)<V.H*1.4&&!V.shT)flyTo(y);else if(V.shT&&V.shy>V.H+20)land();else openMenu(2,land);}else{s.el.focus({preventScroll:true});flyTo(y);}try{history.replaceState(null,'',a.getAttribute('href'));}catch(e){}});
mb.addEventListener('click',()=>openMenu(!V.shT));addEventListener('keydown',e=>{if(e.key==='Escape'&&V.shT&&!V.hop){openMenu(0);mb.focus();}});menu.addEventListener('touchmove',e=>{if(e.cancelable)e.preventDefault();},{passive:false});
// keyboard focus brings its place into view
let kb=0;
// the browser may scroll the clipped layer by itself (tab key, find in page): hand that move to the page
view.addEventListener('scroll',()=>{const st=view.scrollTop;if(!st&&!view.scrollLeft)return;view.scrollTop=view.scrollLeft=0;if(Math.abs(st)>30&&performance.now()-kb>400)flyTo(scrollOf(V.off+st/V.u));});
document.addEventListener('focusin',e=>{if(view.scrollTop||view.scrollLeft)view.scrollTop=view.scrollLeft=0;const s=e.target.closest&&e.target.closest('.sec');if(!s||s===e.target||!e.target.matches(':focus-visible'))return;const sec=by[s.id];const b=e.target.getBoundingClientRect();if(b.top<V.barH*V.u||b.bottom>V.vh){const y=sec.y+(b.top-s.getBoundingClientRect().top)/V.u-V.H*.4;kb=performance.now();flyTo(scrollOf(y));}});
let rz;addEventListener('resize',()=>{clearTimeout(rz);rz=setTimeout(()=>{const w=root.clientWidth,h=innerHeight;if(!R||(w===V.vw&&h===V.ih))return;if(w===V.vw&&matchMedia('(pointer:coarse)').matches){V.ih=h;reach();root.style.setProperty('--ih',h+'px');wake();return;}const f=V.off/V.total,pp=V.pinned;const k=pp?pp.p:0;rebuild();measure();page.innerHTML='';layout();mountDom();layout();size();const y=pp?scrollOf(pp.y)+k*pp.pin:scrollOf(f*V.total);scrollTo(0,y*V.u);sm=y;wake();},140);});
function size(){R.size(Math.round(V.vw*V.dpr),Math.round(V.vh*V.dpr));cv.style.width=V.vw+'px';cv.style.height=V.vh+'px';}
async function main(){measure();layout();mountDom();layout();$('#logo').src=A.logo||'assets/logo.webp';
 R=new Renderer(cv);if(!R.gl){R=null;root.classList.add('nogl');page.style.transform='none';return;}V.R=R;size();cv.addEventListener('webglcontextlost',e=>{e.preventDefault();running=false;});cv.addEventListener('webglcontextrestored',()=>location.reload());V.fast=Q.get('fast')?+Q.get('fast'):0;const room=await loadRoom(A.room||'assets/room.webp');R.setEnv(room);R.setMat(powder());ensure(S[0]);if(!manual)for(let i=0;i<400&&!R.compiled();i++)await new Promise(r=>setTimeout(r,16));
 window.__tx={loaded:async()=>{while(V.loading)await new Promise(r=>setTimeout(r,60));},V,S,by,R,step,setHold:x=>hold=x,scrollOf,stop(){running=false;},sim(t){for(let i=0;i<t*60;i++)step(1/60,false);},draw(){restN=0;step(1/60,true);R.gl.finish();},moving(){restN=0;step(0,true);R.gl.finish();},still(n){restN=V.m?15:2;for(let i=0;i<n;i++){const k=restN;step(0,true);restN=k+1;}R.gl.finish();}};
 if(manual){running=false;R.lock=1;R.s=1;}V.started=1;sm=clamp(scrollY/V.u,0,V.max);for(let i=0;i<120&&V.loading;i++)await new Promise(r=>setTimeout(r,25));if(V.m){R.s=.6;R.min=.4;}requestAnimationFrame(n=>{last=n;loop(n);requestAnimationFrame(()=>document.querySelectorAll('#still,#stillm').forEach(e=>e.remove()));});if(manual)document.title='ready';if(location.hash&&by[location.hash.slice(1)])scrollTo(0,scrollOf(by[location.hash.slice(1)].y)*V.u);}
main().catch(e=>{console.error(e.stack||e);if(manual)document.title='ready';});
