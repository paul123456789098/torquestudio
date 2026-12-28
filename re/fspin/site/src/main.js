import Lenis from 'lenis'; import * as THREE from 'three'; import {boot,load} from './gl/engine.js'; import {View} from './gl/view.js'; import {PitStage} from './stages/pit.js'; import {U} from './gl/mat.js'; import {GroundStage} from './stages/ground.js'; import {HubStage} from './stages/hub.js';
const D=document,$=(s,r=D)=>r.querySelector(s),q=new URLSearchParams(location.search),still=q.has('still');
const reduce=matchMedia('(prefers-reduced-motion:reduce)').matches; let W=innerWidth,H=innerHeight;
const lenis=still?null:new Lenis({autoRaf:false,lerp:.115,wheelMultiplier:1,anchors:true,smoothWheel:!reduce});
const word=[...D.querySelectorAll('#word path')].map(p=>p.getAttribute('d'));
// header: away on the way down, back on black on the way up
const hdr=$('#hdr');let hy=0;function header(y){const up=y>hy+1,dn=y<hy-1;if(up&&y>H*.12)hdr.classList.add('up');else if(dn||y<8)hdr.classList.remove('up');hdr.classList.toggle('solid',y>H*.3);hy=y}
const R=boot($('#gl')),view=new View(R),stages=view.stages;window.__v={view,stages,U,R,lenis};
let raf=0,last=0,ly=-1,slept=true;const wake=()=>{if(!raf){raf=requestAnimationFrame(loop)}};view.wake=wake;
function measure(){W=innerWidth;H=innerHeight;D.documentElement.style.setProperty('--vh',H+'px');const pr=q.has('pr')?+q.get('pr'):Math.min(devicePixelRatio||1,2);view.size(W,H,pr);for(const s of stages)s.layout(W,H);view.dirtyAll=true;view.still=0;ly=-1;wake()}
function step(t,dt){const y=still?(+q.get('still')||0)*(q.has('px')?1:H/100):scrollY;let mv=y!==ly;ly=y;for(const s of stages){s.vis=s.top<y+H&&s.top+s.h>y;s.cmv=false;if(s.vis&&s.ready)mv=s.tick(dt,y,t)||mv}
  const keep=!mv||(stages.filter(s=>s.vis).every(s=>s.canKeep&&!s.cmv));return[mv||view.dirtyAll,keep,y]}
function loop(t){raf=0;if(!view.bg)return;const dt=Math.min(.05,(t-last)/1000||.016);last=t;lenis?.raf(t);const[mv,keep,y]=step(t,slept?.016:dt);slept=false;header(y);const drew=view.render(mv,keep);if(drew&&view.first){const f=view.first;view.first=null;requestAnimationFrame(f)}if(mv||drew||lenis?.isScrolling||view.busy)raf=requestAnimationFrame(loop);else slept=true}
for(const e of['wheel','scroll','touchmove','keydown','pointerdown'])addEventListener(e,wake,{passive:true});
let rz=0;addEventListener('resize',()=>{clearTimeout(rz);rz=setTimeout(measure,60);D.documentElement.style.setProperty('--vh',innerHeight+'px')});
(async()=>{await Promise.all([D.fonts.load('640 100px Hub','We are'),D.fonts.load('420 20px Hub','a')]);const A=await load(R,{word});const pit=new PitStage(A,view,$('#top'));const gr=new GroundStage(A,view,$('#games'),$('#promo'));const hb=new HubStage(A,view,$('#partners'),$('#safety'),lenis);stages.push(pit,gr,hb);await pit.loadTiles();if(still){await pit.loadCovers();await gr.load()}measure();
  if(still){for(let i=0;i<(+q.get('it')||90);i++){const y=(+q.get('still')||0)*H/100;for(const s of stages){s.vis=s.top<y+H&&s.top+s.h>y;s.cmv=true;s.ready=true;if(s.vis)s.tick(.033,y,i*33)}}scrollTo(0,(+q.get('still')||0)*H/100);header((+q.get('still')||0)*H/100+1);header((+q.get('still')||0)*H/100);const N=+(q.get('n')||3);view.N=N;for(const s of stages)s.cmv=true;for(let i=0;i<N;i++)view.render(false,false);$('#poster').remove();D.title='ok';return}
  pit.ready=true;view.dirtyAll=true;view.first=()=>$('#poster').remove();wake();await pit.loadCovers();await gr.load();gr.ready=true;hb.ready=true;D.title='Formula Spin'})().catch(e=>{console.error(e.stack||e);D.title='ok'});
