// hands: the disc rolls on its beam, the beam gives way, loose stones turn
import {M,SX,SY,X,Y} from './view.js';
import {A,R,coin,sec,body,WALL,COL} from './story.js';
import {S} from './scroll.js';
import {spin,wall} from './world.js';
import {clamp,lerp,RAD,smooth} from './lib.js';
export const hero={x:0,v:0,push:0,pt:0,drag:false,on:false};
let grab=null,px=0,py=0,cv,wake,hover=null;
const inDisc=(x,y)=>Math.hypot(x-coin.x,y-coin.y)<R+6;
const beamHit=(x,y)=>{const b=A.beam,a=-b.th*RAD,dx=x-b.x,dy=y-b.y,u=dx*Math.cos(a)+dy*Math.sin(a),v=-dx*Math.sin(a)+dy*Math.cos(a);return Math.abs(u)<690&&v>-60&&v<14?u:null};
// stones that can be turned: name, where, size
export const over={col:-1}; // which day the hand is on
const colAt=(x,y)=>{if(!(A.s>sec.fore.top-300&&A.s<sec.fore.top+1300))return -1;const i=Math.round((x-COL.x0)/COL.pitch);if(i<0||i>=COL.n)return -1;return y>A.col[i].top&&y<M.hz+240?i:-1};
export const loose=[]; // filled by the world: ()=>[name,x,top,halfWidth,height]
const inWall=(x,y)=>{const wy=y-A.wall.top;if(wy<0||wy>WALL.h)return null;for(const b of wall.blocks)if(Math.abs(b.x-x)<b.w/2&&wy>b.y&&wy<b.y+54)return b;return null};
const pick=(x,y)=>{ if(inDisc(x,y)&&coin.z>-1&&!(coin.c>sec.integ.top-165&&coin.c<sec.integ.top+816))return{t:'disc'}; const wb=inWall(x,y); if(wb)return{t:'block',b:wb}; const ci=colAt(x,y); if(ci>=0)return{t:'col',i:ci}; if(!A.fin&&S.s<700){const u=beamHit(x,y);if(u!==null&&S.s<560)return{t:'beam',u}} for(const f of loose){for(const l of f()){const[n,lx,top,hw,h]=l;if(Math.abs(x-lx)<hw&&y>top-8&&y<Math.min(top+h,M.hz+150))return{t:'spin',n}}} return null};
export function initTouch(c,w,splash){
  cv=c;wake=w; const at=e=>[(e.clientX-M.W/2)/M.k+756,e.clientY/M.k];
  loose.push(()=>A.pil.map((p,i)=>['pil'+i,p.x,p.top,118,250]),()=>[['lift',A.lift.x,A.lift.top,130,150]],()=>A.ste.map((p,i)=>['ste'+i,p.x,p.top,165,452]),()=>A.pu>.05?[['post',A.proof.x-340,A.proof.top-300,85,300],['cs',A.proof.x,A.proof.top-260,100,260],['dia',A.proof.x+340,A.proof.top-506,60,506]]:[]);
  addEventListener('pointermove',e=>{ const[x,y]=at(e); if(grab){ if(grab.t==='disc'){ if(hero.on&&hero.drag)hero.want=x-grab.dx; const g=x-grab.dx; if(grab.own==='arc'){const a=body.arc,nx=clamp(Math.atan2(g-A.arc.x,Math.max(40,y-A.arc.cy)),-.86,1.2),n=performance.now(),dt=Math.max(.006,(n-grab.lt)/1000);a.v=a.v*.6+clamp((nx-a.ph)/dt,-9,9)*.4;a.ph=nx;grab.lt=n} if(grab.own==='lev'){const l=body.lev;l.v=0;l.x=clamp(g-A.lev.x,-300,300)} if(grab.own==='fin'){const f=body.fin;f.v=0;f.x=clamp(g-756,-540,540)} } if(grab.t==='beam')grab.u=beamHit(x,y)??grab.u; if(grab.t==='spin'){spin[grab.n].t=clamp((x-px)*.0052+grab.a0,-1.05,1.05)} if(grab.t==='block')press(x,y,.6); if(grab.move)grab.move(x,y); wake(); return }
    if(e.target!==cv){ if(hover){hover=null;cv.style.cursor=''} if(over.col>=0){over.col=-1;wake()} return } const h=pick(x,y); if(h&&(!hover||hover.t!==h.t||hover.n!==h.n)){ // a stone answers before it is taken
      if(h.t==='spin'&&spin[h.n])spin[h.n].v+=.42; if(h.t==='disc'){if(hero.on&&!hero.v)hero.v=x<coin.x?95:-95;else if(coin.own==='arc'&&Math.abs(body.arc.v)<.02)body.arc.v=x<coin.x?.5:-.5;else if(coin.own==='lev'&&Math.abs(body.lev.v)<1)body.lev.v=x<coin.x?90:-90;else if(coin.own==='fin'&&Math.abs(body.fin.v)<1)body.fin.v=x<coin.x?95:-95} wake() }
    cv.style.cursor=h?h.t==='col'||h.t==='block'?'pointer':'grab':''; hover=h; const c=h&&h.t==='col'?h.i:-1; if(c!==over.col){over.col=c;wake()} },{passive:true});
  cv.addEventListener('pointerdown',e=>{ if(e.button)return; const[x,y]=at(e); const h=pick(x,y)||extra(x,y); if(!h){if(y>M.hz+20)splash(x,y);return} grab=h; px=x;py=y; cv.setPointerCapture(e.pointerId); if(h.t==='block')press(x,y,1); cv.style.cursor='grabbing'; if(h.t==='disc'){grab.dx=x-coin.x;grab.own=coin.own;hero.want=coin.x;hero.drag=hero.on; if(coin.own==='arc'){body.arc.held=true;grab.lp=body.arc.ph;grab.lt=performance.now()} else if(coin.own==='lev'){body.lev.held=true;body.lev.side=0} else if(coin.own==='fin')body.fin.held=true; else if(!hero.on&&coin.own===''&&!coin.air){body.hop.v=-420;body.hop.on=true} } if(h.t==='spin'){const s=spin[h.n];if(s){s.held=true;grab.a0=s.a;s.dv+=.55}} if(h.down)h.down(x,y); wake(); });
  const up=e=>{ if(!grab)return; if(grab.t==='spin'&&spin[grab.n]){spin[grab.n].held=false} if(grab.t==='disc'){const l=body.lev;if(l.held){l.held=false;l.side=l.x<-90?-1:l.x>90?1:0} body.arc.held=body.fin.held=false} if(grab.up)grab.up(); hero.drag=false; grab=null; cv.style.cursor=''; wake() }; addEventListener('pointerup',up); addEventListener('pointercancel',up); addEventListener('blur',up);
}
const press=(x,y,k)=>{const wy=y-A.wall.top;for(const b of wall.blocks){const dx=b.x-x,dy=b.y+26-wy,d=Math.hypot(dx,dy);if(d<230){const q=k*.32*Math.exp(-d*d/6400);if(q>b.push){b.push=q;const g=q*d/32;b.pty=Math.atan(g*dx/Math.max(d,1));b.ptx=Math.atan(g*dy/Math.max(d,1))}}}};
export const extras=[]; const extra=(x,y)=>{for(const f of extras){const h=f(x,y);if(h)return h}return null};
export function stepTouch(dt){
  hero.on=S.s<40&&coin.c<40; const h=hero; let b=false;
  // the beam under a hand
  const pt=grab&&grab.t==='beam'?clamp(grab.u/620,-1,1):0; h.push+=(pt-h.push)*(1-Math.exp(-dt*9)); if(Math.abs(h.push)<.0005&&!pt)h.push=0;
  if(h.on){ if(h.drag){const w=clamp((h.want??coin.x)-756,-560,560); const v=(w-h.x)*16; h.v+=(v-h.v)*(1-Math.exp(-dt*24)); h.x+=h.v*dt}
    else { const g=Math.abs(h.push)>.02?Math.sin(h.push*9*RAD)*5200:-h.x*7.5; h.v+=(g-h.v*(Math.abs(h.push)>.02?.8:2.1))*dt; h.x+=h.v*dt; if(h.x>560){h.x=560;h.v*=-.25} if(h.x<-560){h.x=-560;h.v*=-.25} if(Math.abs(h.x)<.15&&Math.abs(h.v)<.6&&!pt){h.x=h.v=0} } }
  else { h.x*=Math.exp(-dt*10); h.v=0; if(Math.abs(h.x)<.2)h.x=0 }
  b=h.drag||h.x!==0||h.v!==0||h.push!==0; 
  if(!A.fin&&S.s<900){ const load=clamp(h.x/592*1.05,-1,1); A.beam.th+=-(Math.sign(load)*smooth(Math.abs(load))*8.6*(1-Math.min(1,Math.abs(h.push)*1.2))+h.push*8.6)*(A.beam.on?1:.0); A.beam.s+=h.x; }
  for(const f of steps)b=f(dt,grab)||b; return b;
}
export const steps=[(dt,g)=>{let b=false;for(let i=0;i<COL.n;i++){const c=A.col[i],t=g&&g.t==='col'&&Math.abs(over.col-i)<3?16-Math.abs(over.col-i)*5:over.col===i?-9:0;const d=(c.dip||0);c.dv=(c.dv||0)+((t-d)*190-(c.dv||0)*15)*dt;c.dip=d+c.dv*dt;if(Math.abs(t-c.dip)>.05||Math.abs(c.dv)>.4)b=true;else{c.dip=t;c.dv=0}}return b}];
