/* scroll is time. this file knows which moment belongs to which line of the page, and where every word stands */
import Lenis from 'lenis';
import {start,prog,tex,put,fbo,drop,FILM} from './gl.js';
import {Reel,Projector} from './film.js';
import {Lights,camAt} from './live.js';
import {Sets} from './sets.js';
import {ui,FL} from './ui.js';
const $=(s,c=document)=>c.querySelector(s), $$=(s,c=document)=>[...c.querySelectorAll(s)], clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x, ss=(a,b,x)=>{ const t=clamp((x-a)/(b-a)); return t*t*(3-2*t); }, lerp=(a,b,t)=>a+(b-a)*t;
history.scrollRestoration='manual';
const D=window.UG, canvas=$('#gl'), gl=start(canvas), calm=matchMedia('(prefers-reduced-motion:reduce)').matches;
/* ── time against scroll ── */
function pchip(k){ const n=k.length,x=k.map(a=>a[0]),y=k.map(a=>a[1]),h=[],d=[],m=Array(n).fill(0); for(let i=0;i<n-1;i++){ h[i]=Math.max(x[i+1]-x[i],1e-6); d[i]=(y[i+1]-y[i])/h[i]; } m[0]=d[0]; m[n-1]=d[n-2]; for(let i=1;i<n-1;i++) if(d[i-1]*d[i]>0){ const a=2*h[i]+h[i-1],b=h[i]+2*h[i-1]; m[i]=(a+b)/(a/d[i-1]+b/d[i]); } return s=>{ if(s<=x[0]) return y[0]; if(s>=x[n-1]) return y[n-1]; let i=0; while(s>x[i+1]) i++; const t=(s-x[i])/h[i],q=t*t,c=q*t; return (2*c-3*q+1)*y[i]+(c-2*q+t)*h[i]*m[i]+(-2*c+3*q)*y[i+1]+(c-q)*h[i]*m[i+1]; }; }
const V={w:1,h:1,FW:1,FH:1,dpr:1}, B={}, T={}; let end=0; /* the first take is played down to here, with the lens at the level of the soil; the rest of the way goes through the ground */ const SINK=60, THROUGH=.74;
const CAM=D.cam;
/* marks on the first take: level with the crown, the first slice, the last */
const K=(()=>{ const c=CAM.t1; let m=0; c.forEach((q,i)=>{ if(q.p[1]>c[m].p[1]) m=i; }); const at=y=>{ for(let i=m;i<c.length-1;i++) if(c[i+1].p[1]<=y) return i+(c[i].p[1]-y)/(c[i].p[1]-c[i+1].p[1]); return c.length-1; }; return {crown:m,f0:at(111),f1:at(13)}; })();
function project(c,X){ const d=[X[0]-c.p[0],X[1]-c.p[1],X[2]-c.p[2]], z=d[0]*c.f[0]+d[1]*c.f[1]+d[2]*c.f[2], k=42/36*V.FW/z; return [V.w/2+(d[0]*c.r[0]+d[1]*c.r[1]+d[2]*c.r[2])*k, V.h/2-(d[0]*c.u[0]+d[1]*c.u[1]+d[2]*c.u[2])*k, z]; }
function unproject(c,x,y,plane){ /* the point behind (x,y) on the plane z=plane of the set */ const k=36/42/V.FW, a=(x-V.w/2)*k, b=-(y-V.h/2)*k, d=[0,1,2].map(i=>c.f[i]+c.r[i]*a+c.u[i]*b), t=(plane-c.p[2])/d[2]; return c.p.map((v,i)=>v+d[i]*t); }
function layout(){
  V.w=document.documentElement.clientWidth; V.h=innerHeight; V.dpr=Math.min(devicePixelRatio||1,2); V.FW=Math.max(V.w,V.h*16/9)*1.024; V.FH=V.FW*9/16; const W=Math.round(V.w*V.dpr),H=Math.round(V.h*V.dpr); if(canvas.width!==W||canvas.height!==H){ canvas.width=W; canvas.height=H; } V.view={s:[V.w/V.FW,V.h/V.FH],o:[0,0]};
  const vh=V.h; let y=0; const add=(n,p)=>{ B[n]=y; y+=p*vh; };
  add('open',1.35); add('plants',1.35);
  /* down the root the picture climbs exactly as fast as the page */
  B.fibre=y; const C=CAM.t1, ky=[], z0=14, yc=t=>camAt(C,t).p[1], f0=K.f0, f1=K.f1; let s=0; for(let t=f0;t<=f1+.01;t+=.5){ if(t>f0){ const a=camAt(C,t-.5),b=camAt(C,t), k=42/36*V.FW/((a.p[2]+b.p[2])/2-z0); s+=Math.max((a.p[1]-b.p[1])*k,2); } ky.push([y+s,t]); } y+=s;
  add('sink',.32); add('cave',1.0); add('water',1.0); add('dip',.60); add('under',.50); add('amber',.50); add('jar',.85); add('days',2.7); add('out',1.30); const st=.42,go=.80; B.five=y; B.st=[]; for(let i=0;i<5;i++){ B.st.push(y); y+=st*vh; if(i<4) y+=go*vh; } add('rise',.95); add('match',.16); add('pull',.85); add('case',1.05); add('dusk',.80); B.end=y;
  T.t1=pchip([[0,0],[B.plants,K.crown-4.5],[B.plants+.42*vh,23.72],[B.plants+.92*vh,24.28],...ky.filter((_,i)=>i%2===0||i===ky.length-1),[B.cave,SINK]]); T.cave=pchip([[B.cave,0],[B.water,10.75],[B.dip,11.3],[B.under,19]]); T.cellar=pchip([[B.under,0],[B.jar,.25],[B.days-.05*vh,12],[B.out,12]]);
  const kr=[[B.out+.16*vh,0],[B.out+.52*vh,.8],[B.out+.92*vh,1.35]]; for(let i=0;i<5;i++){ kr.push([B.st[i],4+i*10-.22]); kr.push([B.st[i]+st*vh,4+i*10+(i<4?.22:0)]); } kr.push([B.match,56]); T.row=pchip(kr); T.tray=pchip([[B.match-.02*vh,0],[B.pull,.35],[B.case,12],[B.dusk,12]]); T.dusk=()=>0; T.under=()=>0;
  { const n=$('#nav .btn')||$('#nav'); NAV.b=Math.round(n.getBoundingClientRect().bottom)+2; } $('#track').style.height=(B.end+vh)+'px'; $('.tq-end').style.marginTop=(-.42*vh)+'px'; end=B.end; place(); for(const id of ['plants','fibre','water','days','five','case']) marks[id].style.top=GO[id]()+'px'; }
const GO={plants:()=>B.plants+.60*V.h,fibre:()=>B.fibre+.22*V.h,water:()=>B.water+.45*V.h,days:()=>B.days+.12*V.h,five:()=>B.out+.80*V.h,case:()=>B.case+.35*V.h}, marks={}; for(const id in GO){ const e=document.createElement('a'); e.id=id; e.style.cssText='position:absolute;left:0;width:1px;height:1px'; $('#track').style.position='relative'; $('#track').append(e); marks[id]=e; }
/* ── words that stand in the set ── */
const W3=[]; /* {el,shot,t0,plane,a:[in0,in1,out0,out1]} */
function word(el,shot,t0,plane,a,o={}){ W3.push({el,shot,t0,plane,a,...o}); }
$$('[data-a=hero]').forEach(e=>word(e,'t1',0,e.classList.contains('hero-c')?20:-60,[-9,-8,e.classList.contains('hero-c')?4.5:6,e.classList.contains('hero-c')?9:12]));
$$('[data-a=plants]').forEach(e=>word(e,'t1',24,6,[K.crown-6.2,K.crown-2.4,K.crown+.7,K.crown+2.6]));
const SY=D.slices, li=$$('#slices li'); 
word($('[data-a=fibre]'),'t1',SY[0].t,12,[SY[0].t-3.4,SY[0].t-.8,SY[2].t+1.5,SY[3].t+1.]);
const side=[1,1,1,1,1,1,1,1,1]; /* which side of the can has room when the slice comes level */
li.forEach((e,i)=>{ e.classList.add(side[i]>0?'r':'l'); });
$$('[data-a=water]').forEach(e=>word(e,'cave',11,0,[7.2,9.8,12.4,14.6]));
const five=()=>$$('#fiveList li'); word($('#fiveH'),'row',1,D.row[0][2]+10,[-1,.35,1.7,3.2]);
function place(){ shown.clear(); for(const w of W3){ const e=w.el; e.style.transform='none'; e.style.visibility='hidden'; const r=e.getBoundingClientRect(); w.x=r.left; w.y=r.top; w.w=r.width; w.h=r.height; w.X=unproject(CAM[w.shot][w.t0]?camAt(CAM[w.shot],w.t0):camAt(CAM[w.shot],w.t0),w.x,w.y,w.plane); w.z=project(camAt(CAM[w.shot],w.t0),w.X)[2]; }
  /* numbers sit beside their slices */
  li.forEach((e,i)=>{ e.style.transform='none'; const t=SY[i].t, c=camAt(CAM.t1,t), R=project(c,[side[i]*28.9,SY[i].y,12]), r=e.getBoundingClientRect(), gap=.024*V.w; const q=W3.find(w=>w.el===e)||(word(e,'t1',t,12,[Math.max(t-9,SY[0].t-1.2),Math.max(t-5.5,SY[0].t+1.2),t+4.5,t+7]),W3[W3.length-1]); const x=side[i]>0?R[0]+gap:R[0]-gap-r.width, y=R[1]-Math.min(r.height*.5,46); q.t0=t; q.x=x; q.y=y; q.w=r.width; q.h=r.height; q.X=unproject(c,x,y,12); q.z=project(c,q.X)[2]; q.base=1; q.lim=side[i]; });
  { const h=W3.find(w=>w.el.dataset.a==='fibre'), one=W3.find(w=>w.el===li[0]); if(h&&one){ const c=camAt(CAM.t1,h.t0); h.x=one.x; h.y=one.y-h.h-.055*V.h; h.X=unproject(c,h.x,h.y,12); h.z=project(c,h.X)[2]; h.base=1; } }
  five().forEach((e,i)=>{ e.style.transform='none'; const r=e.getBoundingClientRect(), t=4+10*i, c=camAt(CAM.row,t), z=c.p[2]-c.s*.93*c.f[2]*-1; let q=W3.find(w=>w.el===e); if(!q){ word(e,'row',t,0,[t-3.2,t-1.4,t+1.2,t+3.4]); q=W3[W3.length-1]; } const pl=D.row[i][2]+20; q.x=r.left; q.y=r.top; q.w=r.width; q.h=r.height; q.X=unproject(c,r.left,r.top,pl); q.z=project(c,q.X)[2]; }); }
let shown=new Set();
/* while the menu is out a line is gone before it reaches it. a line whose place is right below the menu keeps its place */
const NAV={v:1,b:104}; const rim=(w,y)=>{ const b=NAV.b, rest=w.base?1e9:w.y; return ss(34+(b-34)*NAV.v,62+(Math.max(b+8,Math.min(b+46,rest-2))-62)*NAV.v,y); };
/* words come and go with the scroll, but nothing stays half there: when the page rests, each line is either gone or whole */
const STILL={on:false,dt:0,busy:false}; function hold(k,o){ const g=STILL.on?(o>.5?1:0):o; let q=k.hold??o; q+=(g-q)*Math.min(1,STILL.dt*(STILL.on?5:18)); if(Math.abs(g-q)<.006) q=g; else STILL.busy=true; return k.hold=q; }
/* L: which shots are on, each with its moment and how much of it there is */
function words(L){ for(const w of W3){ const c=L.find(x=>x[0]===w.shot&&x[2]>0), t=c?c[1]:0; let o=c?ss(w.a[0],w.a[1],t)*(1-ss(w.a[2],w.a[3],t))*c[2]:0; if(!c||o<.004&&!(w.hold>0)){ w.hold=0; if(shown.has(w)){ w.el.style.visibility='hidden'; shown.delete(w); } continue; } const p=project(camAt(CAM[w.shot],t),w.X), s=w.z/p[2]; if(p[2]<20||p[0]>V.w*1.6||p[0]+w.w*s<-V.w*.6||p[1]>V.h*1.5||p[1]+w.h*s<-V.h*.5){ w.hold=0; if(shown.has(w)){ w.el.style.visibility='hidden'; shown.delete(w); } continue; } /* a line is there whole or not at all: near the rim of the window it fades before it can be cut */ o*=ss(-.004*V.w,.014*V.w,p[0])*ss(V.w*1.002,V.w*.986,p[0]+w.w*s)*rim(w,p[1]); o=hold(w,o); if(o<.004){ if(shown.has(w)){ w.el.style.visibility='hidden'; shown.delete(w); } continue; } const e=w.el; e.style.transform=`translate(${(p[0]-w.x+(w.base?w.x:0)).toFixed(2)}px,${(p[1]-w.y+(w.base?w.y:0)).toFixed(2)}px) scale(${s.toFixed(4)})`; e.style.opacity=o>.996?1:o.toFixed(3); if(!shown.has(w)){ e.style.visibility='visible'; shown.add(w); } } }
/* ── the moment ── */
const S={shot:'t1',t:0,b:null,tb:0,mix:0,mode:0,ex:1,day:0,sun:1,shade:[0,0,0,0]};
/* where one light turns into another: from, to, in windows from the mark */
const LAP={out:[.02,.40],match:[-.10,.10],dusk:[.14,.60]}; const laps=()=>Object.keys(LAP).map(k=>LAP[k].map(x=>B[k]+x*V.h));
function moment(s){ const vh=V.h, lap=k=>ss(B[k]+LAP[k][0]*vh,B[k]+LAP[k][1]*vh,s), o={shot:'t1',t:0,b:null,tb:0,mix:0,mode:0,ex:1,day:0,sun:1,words:1,shade:[0,0,0,0]};
  if(s<B.cave+THROUGH*vh){ o.shot='t1'; o.t=T.t1(s); const h=1-ss(0,.9*vh,s), p=ss(B.open+.8*vh,B.plants+.2*vh,s)*(1-ss(B.fibre+.45*vh,B.fibre+.9*vh,s)); const c=camAt(CAM.t1,o.t).p[0]; o.shade=[.62*h+.72*p*ss(3,-9,c),.58*h,0,0]; const q=ss(B.fibre+.2*vh,B.fibre+.7*vh,s); o.shade[0]=Math.max(o.shade[0],q*.72*ss(2,-6,c)); o.shade[1]=Math.max(o.shade[1],q*.72*ss(-4,5,c)); if(s>=B.cave){ const u=(s-B.cave)/(THROUGH*vh); o.b='cave'; o.tb=T.cave(s); o.mix=u; o.mode=4; const w=ss(.15,.95,u); o.shade=[lerp(o.shade[0],.35,w),lerp(o.shade[1],0,w),.30*w,0]; } }
  else if(s<B.under){ o.shot='cave'; o.t=T.cave(s); o.shade=[.35,0,.30,0]; }
  else if(s<B.amber){ o.shot='cave'; o.t=19; o.b='under'; o.mix=clamp((s-B.under)/(B.amber-B.under)); o.mode=2; }
  else if(s<B.jar){ o.shot='under'; o.b='cellar'; o.tb=T.cellar(s); o.mix=clamp((s-B.amber)/(B.jar-B.amber)); o.mode=3; }
  else if(s<B.out+LAP.out[1]*vh){ o.shot='cellar'; o.t=T.cellar(s); o.day=clamp((s-B.days)/(B.out-B.days))*20+1; o.words=0; const q=ss(B.jar+.45*vh,B.days,s); o.shade=[.35*q,0,.2*q,0]; const u=lap('out'); if(u>0){ /* the lamp goes out and it is morning */ o.b='row'; o.tb=T.row(s); o.mix=u; o.mode=1; o.fa=1-ss(0,.62,u); o.shade=[lerp(.35,.62,u),0,lerp(.2,.25,u),0]; } }
  else if(s<B.match+LAP.match[0]*vh){ o.shot='row'; o.t=T.row(s); const q=1-ss(44.5,49,o.t); o.shade=[.62*q,0,.25*q,0]; }
  else if(s<B.match+LAP.match[1]*vh){ o.shot='row'; o.t=T.row(s); o.b='tray'; o.tb=T.tray(s); o.mix=lap('match'); o.mode=1; }
  else if(s<B.dusk+LAP.dusk[1]*vh){ /* the sun leaves the table, and the field comes up through the last of it */ o.shot='tray'; o.t=T.tray(s); o.sun=1-ss(B.dusk-.1*vh,B.dusk+.30*vh,s); const u=lap('dusk'); o.shade=[lerp(.62*ss(B.pull+.4*vh,B.case,s),.35,u),0,0,0]; if(u>0){ o.b='dusk'; o.mix=u; o.mode=1; o.fa=1-ss(0,.85,u); } }
  else { o.shot='dusk'; o.t=0; o.shade=[.35,0,0,0]; const e=ss(B.end+.35*vh,B.end+1.5*vh,s); o.low=e; }
  return o; }
export {STILL,hold,LAP,NAV,K,V,B,T,W3,moment,laps,layout,words,CAM,project,unproject,camAt,lerp,ss,clamp,$,$$,D,gl,canvas,calm,FL,GO};
