// a hollow book: two halves of paper slide in and close around the heart, a ring of light locks them
import {Section,Turn,env,fitW} from './section.js';import {lights,paperU,flat} from './ctx.js';import {m4,hex,ss,clamp,hash,io,Spring,lerp} from './engine/math.js';import {LEVELS} from './geo.js';
const N=LEVELS.length,BAND=[3,2,1,0];
export class SafeStage extends Section{
  constructor(ctx,el){super(ctx,el);this.turn=new Turn(el,{});this.out=[0,1,2,3].map(()=>new Spring(0,9));this.lock=new Spring(0,5);el.querySelectorAll('#std button').forEach((b,i)=>{const h=v=>{this.out[i].t=v;this.force=true};b.addEventListener('pointerenter',()=>h(1));b.addEventListener('pointerleave',()=>h(0));b.addEventListener('focus',()=>h(1));b.addEventListener('blur',()=>h(0));b.addEventListener('click',()=>open('https://trust.verahealth.ai/','_blank','noopener'))})}
  async load(font){const[a,b,h,p]=await Promise.all([this.c.organ('safeL',{print:false,dm:.9,ex:false}),this.c.organ('safeR',{print:false,dm:.9,ex:false}),this.c.organ('heart'),this.c.print('heart',font)]);this.L=a;this.R=b;this.Hh=h.twin();this.pr=p;this.ready=true;this.force=true}
  update(now,dt){let b=this.turn.step(dt);this.lock.t=this.sy>.02?1:0;for(const s of[...this.out,this.lock])if(!s.rest){s.step(dt);b=true}else s.v=0;return b}
  draw(still,scale){const S=this.S,C=this.c,m=env.small,el=.21+this.turn.t,D=76,ty=8.0,eye=[0,ty+Math.sin(el)*D,Math.cos(el)*D];S.camera(eye,[0,ty,0],m?fitW(24.5,D,this.ow/this.oh):25,10,300,[m?0:-.05,m?.16:0]);
    const yaw=-.30+this.turn.a,M=m4.trs([0,0,0],[0,yaw,0]),X={M,toL:m4.rot3inv(M),pos:[0,0,0],eyeL:m4.pt(m4.inv(M),eye)},v=clamp((this.sy+.62)/.68),lk=this.lock.x,ry=7.7;
    const L=lights({key:1.05,keyH:'#ffeedd',keyD:[-32,30,34],fill:.24,sky:.42,floor:[.10,.16,.30],hor:[.05,.08,.15],ring:.95*lk,ringP:[0,ry,0],ringR:10.1,ringU:[1,0,0],ringV:[0,0,1]});
    const shut=i=>{const q=clamp(v*1.55-i/N*.55);return 1-Math.pow(1-q,3)},hid=v>=.999,Bs=hid?[this.L,this.R]:[this.L,this.R,this.Hh];
    const fr=this.fresh(still,2,[v,lk,yaw,...this.out.map(o=>o.x)]);if(fr){for(const[b,sg]of[[this.L,-1],[this.R,1]]){b.T.fill((i,o)=>{const e=1-shut(i);o[0]=LEVELS[i].y;o[1]=sg*(e*19+.012);o[2]=e*(hash(i)-.5)*.6;const k=BAND.indexOf(LEVELS[i].b);if(k>=0){const u=this.out[k].x;o[1]+=sg*u*.9*(LEVELS[i].bd?1:.8+.4*hash(i+4));o[5]=u>.3&&!LEVELS[i].bd?1:0}});this.levels(b,11);b.light(L,X,fr)}if(!hid){this.Hh.T.fill((i,o)=>{o[0]=LEVELS[i].y});this.levels(this.Hh);this.Hh.light(L,X,fr)}}
    if(!still){const k=(m?1:ss(.68,.95,v)).toFixed(3);if(k!==this.tk){this.tk=k;this.tx=this.tx||this.el.querySelector('.sf-t');this.tx.style.opacity=k;this.tx.style.transform=`translateY(${((1-k)*34).toFixed(1)}px)`;this.st=this.st||this.el.querySelector('#std');this.st.style.opacity=k;this.st.style.transform=this.tx.style.transform}}
    if(!still||still===1)S.bg({uGround:hex('#0f1a33'),uRingP:[0,ry,0],uRingU:[1,0,0],uRingV:[0,0,1],uRingR:10.1,uGlow:lk*1.15,uPool:[.5,.45,2.4,.5]},still?.4:.17,'flat');
    const P=[];const w=v<1?30:13;for(const x of[-w,w])for(const y of[-.5,16.4])for(const z of[-10,12])P.push([x,y,z]);S.obj(S.rect(P),PV=>{if(lk>.02)S.ring(10.1,.14,m4.trs([0,ry,0]),PV,lk);for(const b of Bs)b.draw(L,{...X,PV},paperU(C,this.pr,{ink:0,open:.4}))},still,scale);
    S.comp({uRaw:1,uRingOn:0,uRingC:[0,0,0],uRingP:[0,0,0],uRingR:1,uExp:1})}
}
