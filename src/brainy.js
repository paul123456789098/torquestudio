// questions and answers: the open answer slides the matching volume out of a paper brain
import {Section,Turn,env} from './section.js';import {lights,paperU} from './ctx.js';import {m4,hex,ss,Spring} from './engine/math.js';import {LEVELS} from './geo.js';
export class BrainStage extends Section{
  constructor(ctx,el){super(ctx,el);this.turn=new Turn(el.querySelector('.stick'),{});this.b=[0,1,2,3,4].map(()=>new Spring(0,7))}
  open(i){this.b.forEach((s,k)=>s.t=i>=0&&k===3-i?1:0);this.force=true}
  async load(font){[this.B,this.pr]=await Promise.all([this.c.organ('brain').then(b=>b.twin()),this.c.print('brain',font)]);this.b[3].snap(1);this.ready=true;this.force=true}
  update(now,dt){let b=this.turn.step(dt);for(const s of this.b)if(!s.rest){s.step(dt);b=true}else s.v=0;return b}
  draw(still,scale){const S=this.S,C=this.c,B=this.B,el=.30+this.turn.t,fov=20,asp=this.ow/this.oh,D=27.5/Math.min(1,asp*1.06)/2/Math.tan(fov/2*Math.PI/180),ty=10.9,eye=[0,ty+Math.sin(el)*D,Math.cos(el)*D];S.camera(eye,[0,ty,0],fov,D*.4,D*3);
    const yaw=-1.0+this.turn.a+(this.sy||0)*.45,M=m4.trs([0,0,0],[0,yaw,0]),X={M,toL:m4.rot3inv(M),pos:[0,0,0],eyeL:m4.pt(m4.inv(M),eye)},L=lights({ring:0,key:1.38,keyD:[-26,34,28],keyT:.18,fill:.26,sky:.98,floor:[.42,.46,.52],hor:[.20,.23,.27]});const c=Math.cos(yaw),s=Math.sin(yaw);
    const fr=this.fresh(still,3,[yaw,this.turn.t,...this.b.map(v=>v.x)]);if(fr){B.T.fill((i,o)=>{const l=LEVELS[i],v=this.b[l.b].x,x=v*2.6*(l.bd?1:.94+.12*Math.sin(l.i*1.3)),z=v*1.4;o[0]=.05+l.y;o[1]=x*c-z*s;o[2]=x*s+z*c;o[5]=v>.35&&!l.bd?1:0});this.levels(B,11);B.light(L,X,fr)}
    const u={...L,uBxN:0,uBxC:new Array(24).fill(0),uBxH:new Array(24).fill(0),...B.T.u(),uSdf:B.sdf,uSR:B.sr,uToL:X.toL,uPos:X.pos};if(!still||still===1)S.bg({...u,uBxC:[0,.9,-3.1,0, 0,3.7,-3.6,0, 0,8.6,0,0,...new Array(12).fill(0)],uBxH:[.74,.88,.76,0, 3.9,1,2.7,0, 5.7,3.6,7.2,0,...new Array(12).fill(0)],uBxX:3,uArea:1,uKeyT:.22,uFlat:1,uSplit:-999,uGroundC:hex('#dfe8f0')},still?.4:.17);
    const P=[];for(const x of[-11.5,11.5])for(const y of[0,16])for(const z of[-10,10])P.push([x,y,z]);S.obj(S.rect(P),PV=>B.draw(L,{...X,PV},paperU(C,this.pr,{open:.5})),still,scale);S.comp({uRingOn:0,uRingC:[0,0,0],uRingP:[0,0,-1],uRingR:1,uExp:1,uRaw:1})}
}
