// a drawer of index cards; the scroll sends a heartbeat through them, a finger lifts them
import {Section,env} from './section.js';import {lights,paperU,flat} from './ctx.js';import {m4,hex,ss,clamp,hash,Spring,lerp} from './engine/math.js';import {Body,pad} from './stack.js';import {rbox,join,Prop} from './mesh.js';
const N=250,SP=.29,W=7.6,H=5.3,Z=3.05,WH=4.9,DN=19,BE=.44,CB=Math.cos(BE),SB=Math.sin(BE);const PROF=Array.from({length:N},(_,i)=>({y:(i-N/2)*SP*CB,t:.12,bd:0,b:(i*3)%5,i}));
const G=(x,c,w)=>Math.exp(-((x-c)*(x-c))/(w*w));const ecg=x=>{x-=Math.floor(x);return .62*G(x,.24,.034)-.62*G(x,.385,.012)+4.7*G(x,.42,.0135)-1.25*G(x,.458,.014)+1.15*G(x,.66,.052)};
export class PulseStage extends Section{
  constructor(ctx,el){super(ctx,el);this.amp=new Spring(.8,3);this.h=new Spring(0,8);this.hx=new Spring(0,14);const v=el.querySelector('.view');v.addEventListener('pointermove',e=>{if(!this.X||e.pointerType==='touch')return;const b=this.box,nx=(e.clientX-b.left)/b.width*2-1,ny=1-(e.clientY-b.top)/b.height*2,q=m4.pt(this.S.PV,[0,W,0]),on=Math.abs(ny-q[1])<.34&&!e.target.closest('a');const x=nx*this.hw;if(on){if(!this.h.t)this.hx.snap(x);this.hx.t=x}if(on!==!!this.h.t){this.h.t=on?1:0;v.style.cursor=on?'pointer':''}});v.addEventListener('pointerleave',()=>{this.h.t=0})}
  async load(font){this.B=new Body(this.c.G,{...pad(N,W,H,.3),gm:.3,dm:.9},PROF);this.pr=await this.c.print('heart',font);const G0=this.c.G;const dn=env.small?90:DN;this.wall=new Prop(G0,join(rbox(84,WH+dn,.5,.16,0,5,[0,(WH-dn)/2,Z]),rbox(84,WH,.42,.11,0,4,[0,WH/2,-Z])));
    // brass holder with the partner's name on a paper label
    const lw=11.6,lh=2.9;this.lab=new Prop(G0,join(rbox(lw+.5,.18,.14,.05,2,3,[0,WH/2-lh/2-.02,Z+.36]),rbox(.18,lh+.2,.14,.05,2,3,[-lw/2-.12,WH/2,Z+.36]),rbox(.18,lh+.2,.14,.05,2,3,[lw/2+.12,WH/2,Z+.36])));
    const c=document.createElement('canvas');c.width=2320;c.height=580;const x=c.getContext('2d');x.fillStyle='#f6efe0';x.fillRect(0,0,c.width,c.height);const im=new Image();im.src=this.el.querySelector('.ac-t img').src;await im.decode().catch(()=>{});x.globalCompositeOperation='multiply';const w=2010,hh=w/5;x.drawImage(im,(c.width-w)/2+30,(c.height-hh)/2,w,hh);this.tx=G0.tex({data:c,mip:true,aniso:8});
    const p=rbox(lw,lh,.05,.02,5,1,[0,WH/2,Z+.275]);for(let i=0;i<p.P.length/3;i++){p.U[2*i]=p.P[3*i]/lw+.5;p.U[2*i+1]=.5-(p.P[3*i+1]-WH/2)/lh}this.paper=new Prop(G0,p);this.ready=true;this.force=true}
  update(now,dt,Y){const v=Math.abs(Y-(this.ly??Y))/env.vh/Math.max(dt,.008);this.ly=Y;this.amp.t=lerp(.8,1.12,clamp(v*.8));let b=false;for(const s of[this.amp,this.h,this.hx])if(!s.rest){s.step(dt);b=true}else s.v=0;return b}
  draw(still,scale){const S=this.S,C=this.c,B=this.B,m=env.small,asp=this.ow/this.oh,el=.24,fov=20,wv=m?30:58,D=wv/asp/2/Math.tan(fov/2*Math.PI/180);this.hw=wv/2;const ty=4.0+(m?-wv/asp*.13:0),eye=[0,ty+Math.sin(el)*D,Math.cos(el)*D];S.camera(eye,[0,ty,0],fov,D*.4,D*3,[0,0]);
    const M=new Float32Array([0,1,0,0,-CB,0,SB,0,SB,0,CB,0,0,5.3,0,1]),X=this.X={M,toL:m4.rot3inv(M),pos:[0,5.3,0],eyeL:m4.pt(m4.inv(M),eye)};const L=lights({ring:0,key:1.45,keyD:[-26,40,34],keyT:.19,fill:.28,sky:.98,floor:[.30,.42,.54],hor:[.24,.28,.33]});
    const ph=(this.sy||0)*1.05,a=this.amp.x;if(!still){B.T.fill((i,o)=>{const x=-(i-N/2)*SP,e=ecg(x/27-ph+.42)*a,h=this.h.x*2.3*Math.exp(-Math.pow((x-this.hx.x)/1.7,2));o[0]=PROF[i].y;o[1]=e+h+(hash(i)-.5)*.16;o[2]=x*SB+(hash(i+9)-.5)*.12;o[5]=Math.abs(e)>2.2?1:0})}const fr=this.fresh(still,2,[ph,a,this.h.x,this.hx.x]);if(fr)B.light(L,X,fr);
    
    // the drawer lives in world space; shadows of the cards come from their own space
    const bxl={uBxN:0,uBxC:new Array(24).fill(0),uBxH:new Array(24).fill(0)},uni={...L,...B.T.u(),uSdf:B.sdf,uSR:B.sr,uToL:X.toL,uPos:X.pos};
    if(!still||still===1)S.bg({...uni,...bxl,uFlat:1,uSplit:-Z+.2,uGroundC:hex('#e9eff5'),uGround2:hex('#e9eff5')},still?.4:.17);
    const O=m4.inv(M),q={...uni,...bxl,uM:M,uObj:O,uEye:X.eyeL,uCloth1:hex('#12306a'),uFoilC:[.9,.78,.5],uCloth:C.cloth,uFoil:C.none,uFoilM:[.05,.05,.5,.5],uExp:1,uSelf:0,uHide:0},pl=[{p:this.wall,U:q},{p:this.lab,U:q},{p:this.paper,U:{...q,uFoil:this.tx}}];if(fr)S.plight(pl,fr);
    S.obj(S.rect([[-45,m?-90:-DN-1,Z+1],[45,m?-90:-DN-1,Z+1],[-45,16.5,0],[45,16.5,0]]),PV=>{B.draw(L,{...X,PV},paperU(C,this.pr,{ink:0,open:.5}));S.pdraw(pl,PV)},still,scale);
    S.comp({uRingOn:0,uRingC:[0,0,0],uRingP:[0,0,-1],uRingR:1,uExp:1,uRaw:1})}
}
