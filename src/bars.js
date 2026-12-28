// four results, four volumes: a book is exactly as long as its score; the wheel pushes them in along the table, each resting on the one below
import {Section,Turn,env} from './section.js';import {lights,flat} from './ctx.js';import {m4,hex,clamp,outC,Spring} from './engine/math.js';import {Body,pad} from './stack.js';
const R=[['OpenAI GPT-6.1 Sol',.684],['Gemini 3.8 Flash',.757],['Claude Opus 5.5',.785],['Vera Health',.797]],LEN=26.5,SY=.98,SZ=.93,TH=3.2*SY,CL=['#e9eef3','#f2f5f8','#e9eef3','#2fb4e6'];
export class BarStage extends Section{
  constructor(ctx,el){super(ctx,el);this.turn=new Turn(el,{});this.o=R.map(()=>new Spring(0,8));el.addEventListener('pointermove',e=>{if(!this.ready||!this.X||e.pointerType==='touch')return;this.hot(this.turn.on?-1:this.pick(e));el.style.cursor=this.pick(e)>=0?'grab':''});el.addEventListener('pointerleave',()=>this.hot(-1))}
  hot(k){this.o.forEach((s,i)=>{const t=i===k?1:0;if(s.t!==t){s.t=t;this.force=true}})}
  pick(e){const b=this.box,nx=(e.clientX-b.left)/b.width*2-1,ny=1-(e.clientY-b.top)/b.height*2;for(let k=3;k>=0;k--){const L=this.len(k),x=-this.half,z=6.3*SZ,a=m4.pt(this.S.PV,m4.pt(this.X.M,[x,k*TH,z])),c=m4.pt(this.S.PV,m4.pt(this.X.M,[x+L,(k+1)*TH,z]));if(nx>a[0]&&nx<c[0]&&ny>Math.min(a[1],c[1]-(c[1]-a[1]))&&ny<c[1])return k}return-1}
  len(k){return LEN*R[k][1]/.797}
  async load(){const p=await this.c.mesh('book');this.book=R.map(()=>p.inst());await Promise.all([document.fonts.load('40px Season'),document.fonts.load('500 40px Archivo')]);const G=this.c.G;
    this.fo=R.map(([n,v],k)=>{const c=document.createElement('canvas');c.width=512;c.height=2816;const x=c.getContext('2d'),q=1.0685*SY/(this.len(k)/17.5);x.fillStyle='#000';x.fillRect(0,0,512,2816);x.fillStyle='#fff';x.translate(256,1408);x.rotate(Math.PI/2);x.scale(-1,1);x.textBaseline='middle';const put=(t,X,al,f,ls)=>{x.save();x.translate(X,0);x.scale(q,1);x.textAlign=al;x.font=f;x.letterSpacing=ls;x.fillText(t,0,4);x.restore()};put(n,-1270,'left','176px Season','-3px');put(v.toFixed(3),1270,'right','250px Season','-7px');return G.tex({data:c,fmt:'r8',mip:true,aniso:12})});
    const b=new Body(G,pad(2,2,2,.2),[{y:0,t:.1,bd:0,b:0,i:0},{y:.1,t:.1,bd:0,b:0,i:1}]);b.T.fill((i,o)=>{o[0]=1e4+i;o[3]=0});this.nil=b;this.ready=true;this.force=true}
  update(now,dt){let b=this.turn.step(dt);const a=clamp(this.turn.a,-.42,.34);if(a!==this.turn.a){this.turn.a=a;this.turn.v=0}for(const s of this.o)if(!s.rest){s.step(dt);b=true}else s.v=0;return b}
  draw(still,scale){const S=this.S,C=this.c,m=env.small,el=.23+this.turn.t,fov=18,asp=this.ow/this.oh,wv=m?29.5:47,D=wv/asp/2/Math.tan(fov/2*Math.PI/180),ty=m?3.4:5.9,eye=[0,ty+Math.sin(el)*D,Math.cos(el)*D];S.camera(eye,[0,ty,0],fov,D*.4,D*3);
    this.half=LEN/2;const pd=Math.min(60,Math.max(18,env.vw*.032)),cx=(-.5+(pd+env.vw*(m?.012:.030))/this.ow)*wv+this.half,yaw=-.085+this.turn.a,M=m4.trs([cx,0,0],[0,yaw,0]),X=this.X={M,toL:m4.rot3inv(M),pos:[cx,0,0],eyeL:m4.pt(m4.inv(M),eye)};
    const L=lights({ring:0,key:1.32,keyD:[-20,44,34],keyT:.20,fill:.27,sky:.95,floor:[.42,.46,.52],hor:[.20,.23,.27]}),v=clamp((this.sy+.86)/.80),n=this.nil;
    const P0=R.map((_,k)=>{const l=this.len(k),e=1-outC(clamp(v*1.66-k*.22));return{l,x:-this.half+l/2-e*(LEN+12),y:k*TH+k*.012,z:this.o[k].x*1.7,sx:l/17.5}});
    const bx={uBxN:4,uBxC:flat(P0.map(p=>[p.x,p.y+TH/2,p.z,.10]).concat([[0,0,0,0],[0,0,0,0]])),uBxH:flat(P0.map(p=>[p.l/2,TH/2-.02,6.55*SZ,0]).concat([[0,0,0,0],[0,0,0,0]]))},u={...L,...bx,...n.T.u(),uSdf:n.sdf,uSR:n.sr,uToL:X.toL,uPos:X.pos};
    const bs={uBxH:flat(P0.map(p=>[p.l/2-.1,TH/2-.02,6.55*SZ-.55,0]).concat([[0,0,0,0],[0,0,0,0]]))};if(!still||still===1)S.bg({...u,...bs,uQ:1.8,uFlat:1,uSplit:-999,uGroundC:hex('#e9eff5')},still?.4:.17);
    const pl=P0.map((p,k)=>({p:this.book[k],U:{...u,uBxC:u.uBxC.map((q,i)=>i===k*4+1?1e3:q),uM:M,uObj:m4.trs([p.x,p.y,p.z],[0,Math.PI,0],[p.sx,SY,SZ]),uEye:X.eyeL,uCloth1:hex(CL[k]),uFoilC:[.035,.05,.085],uCloth:C.cloth,uClK:[1,p.sx],uFoil:this.fo[k],uFoilM:[1/3.4,1/17.5,-(14.621/3.4)+.5,.5],uExp:1,uSelf:0,uHide:2}})).reverse();if(!still)S.plight(pl);
    const P=[];for(const p of P0)for(const x of[-1,1])for(const z of[-1,1])for(const y of[0,TH])P.push(m4.pt(M,[p.x+x*(p.l/2+.2),p.y+y,p.z+z*6.8*SZ]));S.obj(S.rect(P),PV=>S.pdraw(pl,PV),still,scale);
    S.comp({uRingOn:0,uRingC:[0,0,0],uRingP:[0,0,-1],uRingR:1,uExp:1,uRaw:1})}
}
