// The crossing: one stone disc, INV-001, goes from our shore to theirs.
// Everything here is plain numbers in design px (screen y grows down, z in metres towards the viewer). Drawing happens elsewhere.
import {M} from './view.js';
import {clamp,lerp,seg,smooth,smoother,outCubic,smin,RAD,TAU} from './lib.js';
export const R=130;                                  // disc radius
export const Z1=2.3;                                 // the near file: seat, paper trail
export const sec={};                                 // name -> {top,h,pin,off,p,rel}
export function measureSections(){
  for(const el of document.querySelectorAll('[data-s]')){
    const n=el.dataset.s,r=el.getBoundingClientRect();
    sec[n]=Object.assign(sec[n]||{},{el,top:(r.top+scrollY)/M.k,h:r.height/M.k,pin:+(el.dataset.pin||0),off:0,p:0,rel:0});
  }
  buildPath();
}
export function track(s){ for(const n in sec){const a=sec[n],rel=s-a.top; a.rel=rel; a.p=a.pin?clamp(rel/a.pin):0; a.off=rel<0?-rel:rel>a.pin?a.pin-rel:0; } }
// a stone that rises from the sea, waits at `wait`, then goes up with the page
const stand=(lock,wait,r0,r1,s,deep=560)=>smin(lock,wait,60)+(1-outCubic(seg(r0,r1,s)))*deep;
export const A={};                                   // actors, refreshed every frame
export const PIL=[1296,1026,756,486,216];            // investor stones, right to left
const NP=30; export const COL={n:NP,x0:118,pitch:44};
export const DOM={n:15,x0:356,pitch:60,w:26,h:206,stuck:8};
export const CASH=[.18,.2,.19,.23,.27,.25,.3,.36,.34,.31,.35,.41,.46,.44,.4,.43,.5,.56,.6,.57,.55,.6,.68,.74,.72,.7,.76,.83,.88,.92];
export const ARC={R:430,x:886,r:300};                // the bowl; angle of a discount: 3% left, 2% at the bottom, 0% right
export const phOf=p=>(2-p)*35*RAD, pOf=ph=>clamp(2-ph/RAD/35,0,3);
export const LEV={x:1058,L:330};
export const WALL={x0:84,w:1344,h:784,row:56,rows:14,from:y=>y===0?520:y===1?240:y>8?206:0}; // steps at the top, a gate at the bottom left
export const wallWay=c=>{ if(c<380){const u=c/380;return[lerp(420,1250,smooth(u)),lerp(140,290,u)]} const u=(c-380)/436; return[lerp(1250,227,smooth(u)),lerp(290,WALL.h-R,smooth(seg(0,.8,u)))]}; // the way of the disc behind it
export const FLEET={n:5,pitch:476,x0:1290,v:1.9};
export const STE=[286,756,1226];
                               // top outlines of raw stones, filled at load
export const body={arc:{ph:0,v:0,on:false},lev:{x:0,v:0,on:false},fin:{x:0,v:0,on:false},hop:{y:0,v:0,on:false}}; // things that move on their own clock
// the paper trail is solved, not animated: a slab leans until it touches the next one and then pushes it
const X1=1290;
function trail(u,q){
  const n=DOM.n,h=DOM.h,w=DOM.w,p=DOM.pitch,a=q.a, k=DOM.stuck, lean0=Math.asin((p-w)/h);
  const v=u<.36?k*Math.pow(u/.36,.92):u<.52?k+.26*smooth((u-.36)/.16):u<.72?lerp(k+.26,n-1,(u-.52)/.20):n-1, last=u<.72?0:Math.PI/2*Math.pow(seg(.72,.79,u),1.8);
  const m=Math.min(n-1,Math.floor(v)); for(let i=n-1;i>=0;i--){ if(i>m)a[i]=0; else if(i===m)a[i]=m===n-1?Math.max(last,(v-m)*lean0):(v-m)*lean0; else a[i]=Math.max(0,a[i+1]+Math.asin(clamp((p*Math.cos(a[i+1])-w)/h,-1,1))); }
  // the disc leans on the first slab, then climbs
  const f=(x,y0)=>{let y=y0; for(let i=0;i<n;i++){const s=Math.sin(a[i]),c=Math.cos(a[i]),hx=DOM.x0+i*p+w,ax=hx-w*c,ay=w*s; if(Math.abs(hx-x)>420)continue; if(s>.02){const t=(x+R*c-ax)/s;if(t>=0&&t<=h)y=Math.max(y,ay+t*c+R*s)} const ex=ax+h*s,ey=ay+h*c,d=x-ex; if(Math.abs(d)<R)y=Math.max(y,ey+Math.sqrt(R*R-d*d));} return y};
  const s0=Math.sin(a[0]),c0=Math.cos(a[0]),ct=DOM.x0+w-w*c0+((R-w*s0)*s0-R)/c0; const go=u<.52?0:(t=>smooth(t)*.55+t*.45)((u-.52)/.48);
  q.x=u<.52?Math.min(ct,300)*smooth(clamp(u/.03))+190*(1-smooth(clamp(u/.03))):lerp(q.x0=Math.min(ct,300),X1,go); if(u>=.52)q.x=lerp(q.hold,X1,go); else q.hold=q.x; q.h=f(q.x,R)-R; q.lead=v;
}
export const auto={u:0,x:214,h:0,hold:293,lead:0,a:new Float64Array(DOM.n)};
export function pose(s,c){
  A.s=s;   const T=n=>sec[n].top, hz=M.hz, W1=hz+132;
  // 1 and 13 the balance, first here, at the end on the other side
  const fin=s>T('faq')+200; const u=seg(0,360,c), side=c<=0?0:Math.pow(u,1.55); A.fin=fin;
  if(!fin){ A.beam={x:756,y:sec.hero.off+hz-86,th:0}; A.beam.side=side; A.beam.s=side*592; A.beam.on=c<372; const back=seg(372,760,c);
    A.beam.th=A.beam.on?-smooth(clamp(side*1.05))*8.6:-8.6*Math.exp(-back*4.2)*Math.cos(back*13); }
  else { const f=body.fin; A.beam={x:756,y:sec.final.off+hz-86,th:f.on?-Math.sign(f.x)*smooth(clamp(Math.abs(f.x)/592*1.05))*8.6:0,side:0,s:f.x,on:true}; }
  // 2 investor stones
  const Lb=T('back')+610; A.pil=PIL.map((x,i)=>{const lock=Lb+i*20-s; const r0=i===0?210:T('back')-640+i*150; return {x,top:stand(lock,hz+104+i*7,r0,r0+(i===0?200:300),s)}});
  // 3 platform with the screen that stands up on it
  A.plat={x:905,top:T('plat')+850-s}; {const k=1-smoother(seg(T('plat')-430,T('plat')+60,s)); A.plat.tilt=-k*74;}
  // the seat: a stone near the viewer where the disc waits while there is something to read
  {const P=(r0,r1,lock)=>smin(lock-s,W1,50)+(1-outCubic(seg(r0,r1,s)))*560; let top;
   if(s<T('fore'))top=P(T('back')+190,T('back')+430,T('auto')+sec.auto.pin+W1); else if(s<T('film'))top=P(T('integ')+616,T('integ')+856,T('proof')+W1+560); else top=P(T('press')+900,T('press')+1160,T('final')-400); A.lift={x:190,top,z:Z1};}
  // 4 the paper trail: slabs go down one after another, one of them needs a talk first
  {const a=sec.auto,r0=a.top-310; let y=W1+(1-outCubic(seg(r0,r0+330,s)))*420; if(a.rel>a.pin)y=W1+a.off; A.cause={x:893,top:y,z:Z1}; const q=auto; q.u=clamp((c-a.top-a.pin*.06)/(a.pin*.92)); if(q.u>=.52&&q.hold===293)trail(.5199,q); trail(q.u,q); }
  // 5 the bowl
  {const a=sec.neg,r0=a.top-760; A.arc={x:ARC.x,cy:stand(a.off+350,hz-222,r0+40,r0+310,s,620),R:ARC.R};}
  // 6 forecast
  {const a=sec.fore,r0=a.top-1050; A.col=A.col||Array.from({length:NP},()=>({x:0,top:0,up:0,lead:0})); const rise=seg(a.top+40,a.top+a.pin*.94,c), base=W1+6+(a.rel>a.pin?a.off:0)+64*(1-smoother(seg(a.top-430,a.top-40,s)));
   for(let i=0;i<NP;i++){const q=A.col[i],d=Math.abs(i-11)*9,up=outCubic(seg(r0+d,r0+300+d,s)); q.lead=smoother(clamp(rise*1.5-(i/NP)*.95+.02)); q.x=COL.x0+i*COL.pitch; q.top=base-lerp(i<11?i*3.4:37+(i-11)*2,CASH[i]*244,q.lead)+(1-up)*420;} A.colBase=base; A.rise=rise;}
  // 7 the lever
  {const a=sec.steer,r0=a.top-820,l=body.lev; A.lev={x:LEV.x,y:stand(a.off+910,hz+70,r0,r0+260,s,520),th:l.on?clamp(l.x/LEV.L*1.05,-1,1)*7.2:0,L:LEV.L}; A.lev.th=Math.sign(A.lev.th)*smooth(Math.abs(A.lev.th)/7.2)*7.2;}
  // 8 the wall of systems
  A.wall={x:756,top:T('integ')+470-s,w:WALL.w,h:WALL.h};
  // 9 proof
  {const a=sec.proof,r0=a.top+70; A.proof={x:900,top:stand(a.off+1400,hz+150,r0,r0+270,s,460)}; A.pu=clamp((c-a.top-400)/570);}
  // 10 manifesto, 11 film, 12 founders
  A.mono={x:756,top:T('mani')+200-s}; A.portal={x:756,top:T('film')+230-s}; A.ste=STE.map((x,i)=>({x,top:T('found')+330+[0,14,6][i]-s}));
  // press: stones sail past
  {const a=sec.press,r0=a.top-900; const up=(1-outCubic(seg(r0,r0+260,s)))*420; const q=Math.max(0,s-(a.top-460))*FLEET.v; A.fleet=Array.from({length:FLEET.n},(_,i)=>({x:FLEET.x0+i*FLEET.pitch-q,top:hz-34+[0,9,3,12,5][i]+up})); }
}
// ---- the way of the disc: roll segments follow the page, falls run on their own clock
export let path=[];
const rest=(edges,x)=>{let y=1e9; for(const [l,r,t] of edges){const dx=x<l?l-x:x>r?x-r:0; if(dx<R)y=Math.min(y,t-(Math.sqrt(R*R-dx*dx)-R));} return y}; // height of the disc's lowest point on separate tops
const pilTop=x=>rest(A.pil.map(p=>[p.x-118,p.x+118,p.top]),x), colTop=x=>rest(A.col.map(p=>[p.x-21,p.x+21,p.top]),x), steTop=x=>rest(A.ste.map(p=>[p.x-165,p.x+165,p.top]),x), fleetTop=x=>rest(A.fleet.map(p=>[p.x-210,p.x+210,p.top]),x);
export const levAt=k=>{const l=A.lev,th=l.th*RAD;return{x:l.x+k*Math.cos(th)+(R+44)*Math.sin(th),y:l.y+k*Math.sin(th)-(R+44)*Math.cos(th)}};
const beamAt=()=>{const b=A.beam,a=-b.th*RAD;return{x:756+b.s*Math.cos(a)+(R+44)*Math.sin(a),y:b.y+b.s*Math.sin(a)-(R+44)*Math.cos(a)}};
export const arcAt=ph=>({x:A.arc.x+ARC.r*Math.sin(ph),y:A.arc.cy+ARC.r*Math.cos(ph)});
export function buildPath(){
  const T=n=>sec[n].top; path=[]; const P=o=>path.push(o); const tb=T('back'),a4=sec.auto,a6=sec.fore,tn=T('neg'),ts=T('steer'),w=T('integ'),tp=T('proof'),tm=T('mani'),tf=T('film'),tu=T('found'),tr=T('press'),te=T('final');
  const go=(a,b,x0,x1,surf,ez=t=>t,z=0,ex={})=>P({a,b,f:u=>{const x=lerp(x0,x1,ez(u));return{x,y:surf(x,u)-R,z}},rot:(x1-x0)/R,...ex});
  const drop=(a,b,Tm,rot=.4,ex={})=>P({a,b,T:Tm*1.12,rot,...ex}); const seat=(a,b)=>P({a,b,f:()=>({x:A.lift.x,y:A.lift.top-R,z:Z1}),rot:0}); const soft=t=>lerp(t,smooth(t),.6);
  P({a:0,b:372,f:beamAt,rot:592/R,hx:()=>(A.beam.s-A.beam.side*592)/R}); drop(372,470,.62,1.1);
  P({a:470,b:tb-420,f:u=>({x:lerp(1316,1296,u),y:pilTop(1296)-R}),rot:-.15});
  go(tb-420,tb+400,1296,216,pilTop,soft); drop(tb+400,tb+500,.72,-.2); seat(tb+500,a4.top+a4.pin*.06);
  const o4=a4.top+a4.pin*.06; P({a:o4,b:a4.top+a4.pin*.98,f:()=>({x:auto.x,y:lerp(A.lift.top,A.cause.top,seg(190,300,auto.x))-auto.h-R,z:Z1}),rot:(X1-190)/R,rf:()=>(auto.x-190)/R});
  P({a:a4.top+a4.pin*.98,b:a4.top+a4.pin+360,f:()=>({x:X1,y:A.cause.top-auto.h-R,z:Z1}),rot:0});
  drop(a4.top+a4.pin+360,a4.top+a4.pin+450,.55,.4,{land:()=>{body.arc.ph=1.12;body.arc.v=0}});
  P({a:a4.top+a4.pin+450,b:tn+330,own:'arc',f:()=>arcAt(body.arc.ph),rot:0,rf:()=>(body.arc.ph-1.12)*ARC.r/R});
  P({a:tn+330,b:tn+470,f:u=>arcAt(lerp(body.arc.ph,-.86,smooth(u))),rot:-1.98*ARC.r/R,rf:u=>(lerp(body.arc.ph,-.86,smooth(u))-1.12)*ARC.r/R}); drop(tn+470,tn+600,.86,-1.6,{up:120});
  P({a:tn+600,b:a6.top+30,f:()=>({x:206,y:colTop(206)-R}),rot:0}); go(a6.top+30,a6.top+a6.pin,206,1330,colTop,t=>lerp(t,smooth(t),.5));
  P({a:a6.top+a6.pin,b:a6.top+a6.pin+130,f:()=>({x:1330,y:colTop(1330)-R}),rot:0}); drop(a6.top+a6.pin+130,a6.top+a6.pin+230,.66,-.5,{via:1.4,land:()=>{body.lev.x=60;body.lev.v=0}});
  P({a:a6.top+a6.pin+230,b:w-430,own:'lev',f:()=>levAt(body.lev.x),rot:0,rf:()=>body.lev.x/R});
  P({a:w-430,b:w-265,f:u=>levAt(lerp(body.lev.x,-392,smooth(u))),rot:-392/R,rf:u=>lerp(body.lev.x,-392,smooth(u))/R}); drop(w-265,w-165,.66,-.6);
  // behind the wall, out through the gate
  const wz=-.62, inWall=(x,y)=>({x,y:A.wall.top+y,z:wz});
  P({a:w-165,b:w-50,f:u=>inWall(lerp(560,420,u),lerp(-R+92,140,smooth(u))),rot:-1});
  P({a:w-50,b:w+330,f:u=>inWall(...wallWay(u*380)),rot:830/R}); P({a:w+330,b:w+766+50,f:u=>inWall(...wallWay(380+u*436)),rot:-1023/R});
  drop(w+816,w+906,.72,-.3); seat(w+906,tp+320); drop(tp+320,tp+410,.55,1.6);
  go(tp+410,tp+980,440,1360,()=>A.proof.top,t=>lerp(t,smooth(t),.35),-1.12); P({a:tp+980,b:tm-560,f:()=>({x:1360,y:A.proof.top-R,z:-1.12}),rot:0}); drop(tm-560,tm-460,.7,.4,{via:-2.25});
  go(tm-460,tm+380,1310,240,x=>A.mono.top,soft,-.65); P({a:tm+380,b:tf-470,f:()=>({x:240,y:A.mono.top-R,z:-.65}),rot:0}); drop(tf-470,tf-370,.8,-1,{via:1.5});
  go(tf-370,tf+420,220,1290,x=>A.portal.top,soft,-.95); P({a:tf+420,b:tu-380,f:()=>({x:1290,y:A.portal.top-R,z:-.95}),rot:0}); drop(tu-380,tu-280,.8,1,{via:1.5});
  go(tu-280,tu+420,1250,800,steTop,soft,-.48); P({a:tu+420,b:tr-90,f:()=>({x:800,y:steTop(800)-R,z:-.48}),rot:0}); drop(tr-90,tr+10,.8,1,{via:1.5});
  // the disc keeps its place and the stones run under it
  const e0=tr+1060; P({a:tr+10,b:e0,f:()=>({x:430,y:Math.min(fleetTop(430),A.fleet[4].top+(430>A.fleet[4].x+150?40:0))-R,z:-.5}),rot:(e0-tr-10)*FLEET.v/R});
  drop(e0,e0+90,.6,-.4); seat(e0+90,te-190); drop(te-190,te-80,.72,1.4,{land:()=>{body.fin.x=-250;body.fin.v=120}});
  P({a:te-80,b:1e7,own:'fin',f:beamAt,rot:0,rf:()=>(body.fin.x+250)/R});
  let acc=0; path.forEach((p,i)=>{p.r0=acc; if(i===path.length-2){const q=Math.PI/2; p.rot=Math.round((acc+p.rot+250/R)/q)*q-250/R-acc} acc+=p.rot||0; // it comes to rest exactly as the mark: diamond upright
    if(p.T){const a=path[i-1],b=path[i+1],L=.24; p.f=u=>{const A0=a.f(1),B0=b.f(0),k=clamp(u),z0=A0.z||0,z1=B0.z||0,g=Math.max(0,(k-L)/(1-L)),q=g*g*.88+g*.12; // a small hop first, clear of what it stood on, then the fall
    const z=p.via!==undefined?(k<.28?lerp(z0,p.via,smooth(k/.28)):k<.72?p.via:lerp(p.via,z1,smooth((k-.72)/.28))):lerp(z0,z1,smooth(clamp(k/.42))); return{x:lerp(A0.x,B0.x,p.lx?lerp(k,g,p.lx):k),y:lerp(A0.y,B0.y,q)-(p.up??44)*Math.sin(k*Math.PI),z}}}});
}
export const PORT={c:342};                           // centre of the window below the top
export const coin={c:0,x:0,y:0,z:0,rot:0,seg:0,air:false,own:''};
const segAt=v=>{const i=path.findIndex(p=>v<p.b);return i<0?path.length-1:i};
export function moveCoin(target,dt){
  let c=coin.c,i=segAt(c);
  if(coin.y<-R-30||coin.y>M.Hd+R+30){ // out of sight nothing is replayed: the disc comes in with the last fall before the place we are at
    const t=segAt(target),seen=y=>y>-R-20&&y<M.Hd+R+20;
    if(target>c){ let j=t; while(j>i&&!path[j].T)j--; const p=path[j]; if(p.T){ let u=0; while(u<1&&!seen(p.f(u).y))u+=.02; c=Math.max(c,u<1?p.a+u*(p.b-p.a):p.b-.02) } }
    else if(target<c){ let j=t; while(j<i&&!path[j].T)j++; const p=path[j]; if(p.T&&target<=p.a){ let u=1; while(u>0&&!seen(p.f(u).y))u-=.02; c=Math.min(c,u>0?p.a+u*(p.b-p.a):p.a+.02) } }
    i=segAt(c);
  }
  const p=path[i]; let busy=false;
  if(p.T){ const dir=target<=p.a?-1:1; c+=dir*(p.b-p.a)/p.T*dt; busy=true; if(dir>0&&c>=p.b){c=p.b+.01;p.land&&p.land()} if(dir<0&&c<=p.a)c=p.a-.01; }
  else { const q=path[i-1],held=q&&q.T&&target>q.a, lo=held?p.a+.01:p.a-.5, hi=p.b+.5, goal=clamp(target,lo,hi),lim=5200*dt; // once it has landed it stays, until the page goes back past the start of the fall
    c=clamp(c+clamp((target-c)*(1-Math.exp(-dt*13)),-lim,lim),lo,hi); if(Math.abs(goal-c)<.2)c=goal; busy=Math.abs(goal-c)>.3||goal>p.b||goal<p.a; }
  coin.c=Math.max(0,c); return busy;
}
export function placeCoin(){
  let i=path.findIndex(p=>coin.c<p.b); if(i<0)i=path.length-1; const p=path[i], u=clamp((coin.c-p.a)/(p.b-p.a)), q=p.f(u);
  coin.x=q.x; coin.y=q.y+body.hop.y; coin.z=q.z||0; coin.rot=p.r0+(p.rf?p.rf(u):(p.rot||0)*u)+(p.hx?p.hx():0); coin.seg=i; coin.air=!!p.T; coin.own=p.own||''; coin.u=u;
}
// pendulum in the bowl, ball on the lever, settling on the last beam
export function stepBodies(dt){
  const b=body; let busy=false; b.arc.on=coin.own==='arc'; b.lev.on=true; b.fin.on=coin.own==='fin';
  const sub=Math.ceil(dt/.008),h=dt/sub;
  for(let k=0;k<sub;k++){
    if(b.arc.on&&!b.arc.held){const a=b.arc; a.v+=(-15.5*Math.sin(a.ph)-a.v*.9)*h; a.ph+=a.v*h; if(a.ph>1.22){a.ph=1.22;a.v*=-.3} if(a.ph<-.88){a.ph=-.88;a.v*=-.3}}
    if(coin.own==='lev'&&!b.lev.held){const l=b.lev,go=l.side||0; const tgt=go*262; l.v+=((tgt-l.x)*9-l.v*3.6)*h; l.x+=l.v*h;}
    if(b.fin.on&&!b.fin.held){const f=b.fin; f.v+=(-f.x*7.5-f.v*2.1)*h; f.x+=f.v*h;}
  }
  if(b.hop.on){busy=true;b.hop.v+=2300*dt;b.hop.y+=b.hop.v*dt;if(b.hop.y>=0){b.hop.y=0;if(b.hop.v>160)b.hop.v*=-.26;else{b.hop.v=0;b.hop.on=false}b.hop.hit=true}}
  if(b.arc.on){ if(!b.arc.held&&Math.abs(b.arc.ph)<.0012&&Math.abs(b.arc.v)<.004){b.arc.ph=b.arc.v=0}else busy=true } if(coin.own==='lev'){const t=(b.lev.side||0)*262; if(!b.lev.held&&Math.abs(b.lev.x-t)<.12&&Math.abs(b.lev.v)<.6){b.lev.x=t;b.lev.v=0}else busy=true} if(b.fin.on){ if(!b.fin.held&&Math.abs(b.fin.x)<.12&&Math.abs(b.fin.v)<.6){b.fin.x=b.fin.v=0}else busy=true }
  return busy;
}
