// eighteen advisors, eighteen vertebrae: the spine slides down through a scanner ring with the page
import {Section,Turn,env} from './section.js';import {lights,paperU} from './ctx.js';import {m4,hex,ss,lerp,clamp,Spring} from './engine/math.js';import D from '../data/spine.json';
const PROF=[];{let y=0;D.t.forEach((t,i)=>{PROF.push({y,t,bd:D.k[i]==='1'?1:0,b:(D.v[i]*2+3)%5,disc:D.k[i]==='2',v:D.v[i],i});y+=t})}const TOP=PROF[649].y+PROF[649].t;
const GRP=Array.from({length:18},()=>null);for(const[a,b,v]of D.g)GRP[v]={a,b,y0:PROF[a].y,y1:PROF[b-1].y+PROF[b-1].t};
const EL=11*Math.PI/180;
export class SpineStage extends Section{
  constructor(ctx,el){super(ctx,el);this.docs=[...el.querySelectorAll('#docs li')];this.turn=new Turn(el,{});this.hv=GRP.map(()=>new Spring(0,9));this.docs.forEach((d,k)=>{d.addEventListener('pointerenter',()=>{this.hv[k].t=1;this.force=true});d.addEventListener('pointerleave',()=>{this.hv[k].t=0;this.force=true})});this.op=this.docs.map(()=>-1)}
  async load(font){[this.B,this.pr]=await Promise.all([this.c.organ('spine',{prof:PROF,print:false,size:112,half:7.6}),this.c.print('spine',font)]);this.ready=true;this.force=true}
  layout(Y){this.ppc=env.small?35:Math.min(62,Math.max(44,env.vw*.0372));const c=this.ppc*Math.cos(EL);this.docs.forEach((d,k)=>{d.style.height=(GRP[k].y1-GRP[k].y0)*c+'px'});super.layout(Y);this.lt=this.docs[0].getBoundingClientRect().top+Y}
  update(now,dt){let b=this.turn.step(dt);for(const s of this.hv)if(!s.rest){s.step(dt);b=true}else s.v=0;return b}
  draw(still,scale){const S=this.S,C=this.c,B=this.B,Y=Math.max(0,this.sy)*env.vh+this.top,cp=this.ppc*Math.cos(EL),yq=TOP-(Y+env.vh/2-this.lt)/cp,yc=Math.max(yq,2.9),hh=env.vh/2/this.ppc,fov=9,Ds=hh/Math.tan(fov/2*Math.PI/180);this.yc=yc;
    const cx=env.small?-.64:0,eye=[0,yc+Math.sin(EL+this.turn.t*.5)*Ds,Math.cos(EL+this.turn.t*.5)*Ds];S.camera(eye,[0,yc,0],fov,Ds*.6,Ds*1.6,[-cx,0]);
    const yaw=.62+(TOP-yc)/TOP*-2.5+this.turn.a,M=m4.trs([0,0,0],[0,yaw,0]),X={M,toL:m4.rot3inv(M),pos:[0,0,0],eyeL:m4.pt(m4.inv(M),eye)};const rs=lerp(.235,.5,ss(.0,.75,this.sy)),ro=(.5-rs)*env.vh/cp,ry=yc+.2+ro,on=ss(-.12,.34,this.sy);
    const L=lights({key:.62,keyH:'#ffe9d2',keyD:[-30,20,34],fill:.16,sky:.34,floor:[.10,.16,.30],hor:[.05,.08,.15],ring:2.3*on,ringP:[0,ry,0],ringR:4.78,ringU:[1,0,0],ringV:[0,0,1]});
    const a=yc-hh-1.6,b=yc+hh+1.6;let lo=0,hi=PROF.length-1;while(lo<hi&&PROF[lo].y<a)lo++;while(hi>lo&&PROF[hi].y>b)hi--;B.clip(lo,hi);const off=yc>TOP+hh+1||yc<-hh-1;
    if(!still){const sl=GRP.map((g,k)=>{const d=((g.y0+g.y1)/2-yc-ro)/1.9;return(env.small?0:(k%2?1:-1)*Math.min(.8,Math.exp(-d*d)*.6+this.hv[k].x*.75))});const c=Math.cos(yaw),s=Math.sin(yaw);B.T.fill((i,o)=>{const p=PROF[i],w=p.disc?0:sl[p.v];o[0]=p.y;o[1]=w*c;o[2]=1.7+w*s;o[5]=p.disc?1:0;o[6]=0});
      this.docs.forEach((d,k)=>{const y=((GRP[k].y0+GRP[k].y1)/2-yq-ro)*cp/env.vh,o=lerp(.42,1,ss(.34,.10,Math.abs(y))).toFixed(2);if(o!==this.op[k]){this.op[k]=o;d.style.opacity=o}})}
    B.T.vis=[lo,hi];if(still<2&&!off)B.light(L,X,still?1:env.scale<.72?4:2);
    if(!still||still===1)S.bg({uGround:hex('#0f1a33'),uRingP:[0,ry,0],uRingU:[1,0,0],uRingV:[0,0,1],uRingR:4.78,uGlow:on,uPool:[.5,.5,3,0]},still?.4:.17,'flat');
    const w=6.2;S.obj(S.rect([[-w,yc-hh*1.2,0],[w,yc-hh*1.2,0],[-w,yc+hh*1.2,0],[w,yc+hh*1.2,0]]),PV=>{if(on>.02)S.ring(4.78,.125,m4.trs([0,ry,0]),PV,on);if(!off)B.draw(L,{...X,PV},paperU(C,this.pr,{ink:0,open:0}))},still,scale);
    S.comp({uRaw:1,uRingOn:0,uRingC:[0,0,0],uRingP:[0,0,0],uRingR:1,uExp:1})}
}
