// a real highlighter travels over the live text and paints the lines the page stands for
import {Section,env} from './section.js';import {lights} from './ctx.js';import {m4,hex,ss,lin,clamp,lerp,io,Spring} from './engine/math.js';import {Body,pad} from './stack.js';
export class MarkerStage extends Section{
  constructor(ctx,el){super(ctx,el);this.marks=[...el.querySelectorAll('mark')];this.h2=el.querySelector('h2');this.pp=this.marks.map(()=>-1);this.vx=new Spring(0,7)}
  async load(){const b=new Body(this.c.G,pad(2,2,2,.2),[{y:0,t:.1,bd:0,b:0,i:0},{y:.1,t:.1,bd:0,b:0,i:1}]);b.T.fill((i,o)=>{o[0]=1e4+i;o[3]=0});this.nil=b;this.pen=await this.c.mesh('marker');
    // one colour print on the barrel: ring and name
    const im=document.querySelector('.logo .dk');await im.decode().catch(()=>{});const c=document.createElement('canvas');c.width=1024;c.height=192;const x=c.getContext('2d');x.fillStyle='#000';x.fillRect(0,0,1024,192);x.imageSmoothingQuality='high';x.drawImage(im,151,22,276,66,226,12,703,168);x.strokeStyle='#fff';x.lineWidth=17;x.beginPath();x.arc(116,96,56,0,7);x.stroke();this.ink=this.c.G.tex({data:c,fmt:'r8',mip:true,aniso:8});this.ready=true;this.force=true}
  layout(Y){super.layout(Y);const L=this.el.getBoundingClientRect().top+Y;this.R=this.marks.map(m=>{const r=[...m.getClientRects()].map(q=>({x:q.left,w:q.width,y:q.top+Y+q.height*.56,h:q.height}));const sum=r.reduce((a,b)=>a+b.w,0);return{r,sum,y0:r[0].y,y1:r[r.length-1].y}});const h=this.h2.getBoundingClientRect(),v=env.vh;
    // timeline in page pixels: rest, then every mark in turn, then rest again
    this.K=this.R.map(m=>({a:m.y0-v*.60,b:Math.max(m.y1-v*.40,m.y0-v*.60+v*.16)}));for(let i=1;i<this.K.length;i++)if(this.K[i].a<this.K[i-1].b+v*.05)this.K[i].a=this.K[i-1].b+v*.05;this.K.forEach(k=>{if(k.b<k.a+v*.14)k.b=k.a+v*.14});
    this.home={x:env.vw*(env.small?.55:.60),y:h.top+Y+h.height*.62};const f=this.el.querySelector('.ph3').getBoundingClientRect(),m=this.el.querySelector('.v2').getBoundingClientRect();this.end={x:env.small?env.vw*.4:m.left+m.width*.42,y:m.bottom+Y+(env.small?50:v*.13)}}
  at(i,p){const m=this.R[i];let s=p*m.sum;for(const q of m.r){if(s<=q.w)return{x:q.x+s,y:q.y};s-=q.w}const q=m.r[m.r.length-1];return{x:q.x+q.w,y:q.y}}
  pose(Y){const K=this.K,n=K.length,v=env.vh,T=v*.34;let p,lift=0,lay=0,w=0;const go=(a,b,t,la,lb)=>{const e=io(t);w=e;return{x:lerp(a.x,b.x,e),y:lerp(a.y,b.y,e),l:Math.sin(Math.PI*t),lay:lerp(la,lb,ss(la>lb?0:.45,la>lb?.55:1,t))}};
    if(Y<K[0].a){const t=clamp((Y-(K[0].a-T))/T),q=go(this.home,this.at(0,0),t,1,0);return{...q,lift:q.l*2.4}}
    for(let i=0;i<n;i++){if(Y<=K[i].b){const t=lin(K[i].a,K[i].b,Y);return{...this.at(i,t),lift:0,lay:0,on:i}}if(i<n-1&&Y<K[i+1].a){const q=go(this.at(i,1),this.at(i+1,0),lin(K[i].b,K[i+1].a,Y),0,0);return{...q,lift:q.l*1.5}}}
    const q=go(this.at(n-1,1),this.end,clamp((Y-K[n-1].b)/T),0,1);return{...q,lift:q.l*2.2}}
  update(now,dt,Y){const v=(Y-(this.ly??Y))/Math.max(dt,.008)/1400;this.ly=Y;this.vx.t=clamp(v,-1,1);let b=false;if(!this.vx.rest){this.vx.step(dt);b=true}else this.vx.v=0;return b}
  draw(still,scale){const S=this.S,Y=this.sy*env.vh+this.top,cb=still?this.cb:(this.cb=this.box),top=cb.top+0,D=80,ppc=env.small?26:39,fov=2*Math.atan(this.oh/ppc/2/D)*180/Math.PI;S.camera([0,D,0],[0,0,0],fov,20,200,[0,0],[0,0,-1]);
    if(!still)this.R.forEach((m,i)=>{const p=lin(this.K[i].a,this.K[i].b,Y);if(Math.abs(p-this.pp[i])>.0004){this.pp[i]=p;this.marks[i].style.setProperty('--p',(p*100).toFixed(2)+'%')}});
    const q=still?this.q:(this.q=this.pose(Y)),x=(q.x-cb.left-this.ow/2)/ppc,z=(q.y-Y-top-this.oh/2)/ppc,ti=lerp(.96,Math.PI/2,q.lay),az=lerp(-.62,-.36,q.lay)+this.vx.x*.10*(1-q.lay),h=q.lift+.70*q.lay+.02;
    // pen axis leans to the lower right, chisel edge follows the line
    const d=[Math.sin(ti)*Math.cos(az),Math.cos(ti),-Math.sin(ti)*Math.sin(az)],sd=[-Math.sin(az),0,-Math.cos(az)],up=[d[1]*sd[2]-d[2]*sd[1],d[2]*sd[0]-d[0]*sd[2],d[0]*sd[1]-d[1]*sd[0]];const M=new Float32Array([sd[0],sd[1],sd[2],0,d[0],d[1],d[2],0,-up[0],-up[1],-up[2],0,x,h,z,1]);{const c=[sd[1]*d[2]-sd[2]*d[1],sd[2]*d[0]-sd[0]*d[2],sd[0]*d[1]-sd[1]*d[0]];M[8]=c[0];M[9]=c[1];M[10]=c[2]}
    const X={M,toL:m4.rot3inv(M),pos:[x,h,z],eyeL:m4.pt(m4.inv(M),[0,D,0])},L=lights({ring:0,key:1.5,keyD:[-20,34,-22],keyT:.16,fill:.3,fillD:[30,26,20],sky:1.0,floor:[.62,.58,.50],hor:[.34,.33,.31]}),n=this.nil;
    const bx={uBxN:3,uBxC:[0,7.9,0,0, 0,2.2,0,0, 0,.85,0,0, ...new Array(12).fill(0)],uBxH:[.62,5.1,.62,0, .52,.85,.52,0, .22,.8,.16,0, ...new Array(12).fill(0)]},u={...L,...n.T.u(),uSdf:n.sdf,uSR:n.sr,uToL:X.toL,uPos:X.pos};
    if(!still||still===1)S.bg({...u,...bx,uFlat:1,uArea:2,uSplit:-999,uGroundC:[1,1,1]},still?.8:.4);const E=[X.pos,[x+d[0]*13,h+d[1]*13,z+d[2]*13]],P=[];for(const e of E)for(const a of[-1.3,1.3])for(const b of[-1.3,1.3])P.push([e[0]+a,Math.max(0,e[1]),e[2]+b]);
    const pl=[{p:this.pen,U:{...u,...bx,uBxN:0,uM:M,uObj:m4.id(),uEye:X.eyeL,uCloth1:[0,0,0],uFoilC:[0,0,0],uCloth:this.c.cloth,uFoil:this.ink,uFoilM:[4.3,.806,4.5,0],uExp:1,uSelf:0,uHide:0}}];if(still<2)S.plight(pl,still?1:2);S.obj(S.rect(P),PV=>S.pdraw(pl,PV),still,scale);S.comp({uRingOn:0,uRingC:[0,0,0],uRingP:[0,0,-1],uRingR:1,uExp:1,uRaw:2})}
}
