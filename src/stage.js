// one pinned picture: quarter-size studio pass, the object in its own multisampled target, a single pass to the screen
import {FSQ} from './engine/gl.js';import {m4,nrm} from './engine/math.js';import {BGF,PVERT,PFRAG,PLF,COMP,FLATF,EMV,EMF} from './set.glsl.js';
let PG=null,SID=0;const POOL={},TOR={};/** the averaged still picture has one owner at a time */
export const ACC={o:null};
/** one drawing buffer for every picture: its size never changes while the page scrolls */
export const SIZE={w:4,h:4,vw:4,vh:4};
export const setPrograms=G=>PG||(PG={bg:G.prog(FSQ,BGF),prop:G.prog(PVERT,PFRAG),pl:G.prog(FSQ,PLF),comp:G.prog(FSQ,COMP),flat:G.prog(FSQ,FLATF),em:G.prog(EMV,EMF),avg:G.prog(FSQ,`precision highp float;in vec2 vUv;uniform sampler2D uT;uniform vec2 uK;uniform float uA;out vec4 o;void main(){o=vec4(texture(uT,vUv*uK).rgb,texture(uT,vUv*uK).a)*vec4(1.);o*=1.;}`)});
const HAL=(i,b)=>{let f=1,r=0;while(i>0){f/=b;r+=f*(i%b);i=Math.floor(i/b)}return r};
export class Stage{
  constructor(G,canvas){this.id=++SID;this.G=G;this.cv=canvas;this.bm=canvas&&canvas.getContext('bitmaprenderer');this.w=this.h=0;this.k=0;this.dirty=true;setPrograms(G)}
  size(w,h,dpr=1){this.w=w;this.h=h;this.dpr=dpr;const c=this.cv;SIZE.w=Math.max(SIZE.w,w);SIZE.h=Math.max(SIZE.h,h);if(c&&(this.cw!==SIZE.w||this.ch!==SIZE.h)){this.cw=SIZE.w;this.ch=SIZE.h;c.style.width=SIZE.w/dpr+'px';c.style.height=SIZE.h/dpr+'px'}}
  camera(eye,tg,fov,near=2,far=900,shift=[0,0],up=[0,1,0]){this.eye=eye;this.V=m4.look(eye,tg,up);const P=m4.persp(fov*Math.PI/180,this.w/this.h,near,far);P[8]=shift[0];P[9]=shift[1];this.P=P;this.PV=m4.mul(P,this.V);this.iPV=m4.inv(this.PV)}
  /** pool of targets that only grow: shared by all stages */
  pool(name,w,h,opt){const g=this.G;let t=POOL[name];w=Math.max(w,SIZE.vw);h=Math.max(h,SIZE.vh);if(!t||t.w<w||t.h<h){const W=Math.ceil(Math.max(w,t?t.w:0)/64)*64,H=Math.ceil(Math.max(h,t?t.h:0)/64)*64;g.free(t);t=POOL[name]=g.target(W,H,opt)}return t}
  /** screen rectangle (0..1) around world points, padded */
  rect(pts,pad=10){let x0=9,y0=9,x1=-9,y1=-9;for(const p of pts){const q=m4.pt(this.PV,p);x0=Math.min(x0,q[0]);x1=Math.max(x1,q[0]);y0=Math.min(y0,q[1]);y1=Math.max(y1,q[1])}const px=pad*this.dpr/this.w,py=pad*this.dpr/this.h,c=v=>Math.max(0,Math.min(1,v));let r=[c(x0*.5+.5-px),c(y0*.5+.5-py),c(x1*.5+.5+px),c(y1*.5+.5+py)];r=[Math.floor(r[0]*this.w)/this.w,Math.floor(r[1]*this.h)/this.h,Math.ceil(r[2]*this.w)/this.w,Math.ceil(r[3]*this.h)/this.h];return r[2]<=r[0]||r[3]<=r[1]?null:r}
  /** torus of light */
  ring(R,r,M,PV,on=1){const g=this.G;if(!TOR[R+'_'+r]){const n=220,m=14,P=[],N=[],I=[];for(let i=0;i<n;i++)for(let j=0;j<m;j++){const a=i/n*Math.PI*2,b=j/m*Math.PI*2,c=Math.cos(b),q=[Math.cos(a)*c,Math.sin(b),Math.sin(a)*c];P.push(Math.cos(a)*(R+r*c),r*Math.sin(b),Math.sin(a)*(R+r*c));N.push(...q);const x=i*m+j,y=((i+1)%n)*m+j,z=((i+1)%n)*m+(j+1)%m,w=i*m+(j+1)%m;I.push(x,w,y,w,z,y)}TOR[R+'_'+r]=g.mesh({0:{data:new Float32Array(P),size:3},1:{data:new Float32Array(N),size:3}},new Uint16Array(I))}g.use(PG.em,{uPV:PV,uM:M,uEyeW:this.eye,uOn:on});g.draw(TOR[R+'_'+r])}
  bg(U,q=.25,P=PG.bg){const g=this.G,gl=g.gl,w=Math.max(8,Math.round(this.w*q)),h=Math.max(8,Math.round(this.h*q)),name=this.sst?'bgs':'bg'+this.id;let t=POOL[name];if(!t||t.w!==w||t.h!==h){g.free(t);t=POOL[name]=g.target(w,h,{fmt:'rgba16f'})}g.bind(t);gl.disable(gl.DEPTH_TEST);gl.disable(gl.CULL_FACE);gl.disable(gl.BLEND);g.use(P==='flat'?PG.flat:P,{uN:this.sst?[18,14,20]:[11,6,13],uFlat:0,uArea:0,uBxX:0,uSplit:-999,uFall:0,uQ:1,...U,uIPV:this.iPV,uEyeW:this.eye});g.full();this.bgT=t}
  /** draws f(PV) into the object target, resolved; frame n of a still picture is averaged with the ones before */
  obj(rect,f,still=0,scale=1){const v=this.vis;if(rect&&v){rect=[Math.max(rect[0],Math.floor(v[0]*this.w)/this.w),Math.max(rect[1],Math.floor(v[1]*this.h)/this.h),Math.min(rect[2],Math.ceil(v[2]*this.w)/this.w),Math.min(rect[3],Math.ceil(v[3]*this.h)/this.h)];if(rect[2]<=rect[0]||rect[3]<=rect[1])rect=null}this.r=rect;if(!rect){this.ot=null;return}const g=this.G,gl=g.gl,w=Math.max(4,Math.round((rect[2]-rect[0])*this.w*scale)),h=Math.max(4,Math.round((rect[3]-rect[1])*this.h*scale)),t=this.pool('obj',w,h,{samples:4,depth:true});
    const sx=1/(rect[2]-rect[0]),sy=1/(rect[3]-rect[1]),cx=(rect[0]+rect[2])-1,cy=(rect[1]+rect[3])-1,j=still?[(HAL(still,2)-.5)*2/w,(HAL(still,3)-.5)*2/h]:[0,0],T=new Float32Array([sx,0,0,0,0,sy,0,0,0,0,1,0,-cx*sx+j[0],-cy*sy+j[1],0,1]);
    g.bind(t);gl.viewport(0,0,w,h);gl.enable(gl.DEPTH_TEST);gl.depthMask(true);gl.enable(gl.CULL_FACE);gl.disable(gl.BLEND);gl.clearColor(0,0,0,0);gl.clearDepth(1);gl.clear(gl.COLOR_BUFFER_BIT|gl.DEPTH_BUFFER_BIT);f(m4.mul(T,this.PV));
    gl.bindFramebuffer(gl.READ_FRAMEBUFFER,t.ms);gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER,t.fb);gl.blitFramebuffer(0,0,w,h,0,0,w,h,gl.COLOR_BUFFER_BIT,gl.NEAREST);gl.invalidateFramebuffer(gl.READ_FRAMEBUFFER,[gl.DEPTH_ATTACHMENT,gl.COLOR_ATTACHMENT0]);
    this.ot=t;this.ok=[w/t.w,h/t.h];
    if(still){const a=this.pool('acc',w,h,{fmt:'rgba16f'});g.bind(a);gl.viewport(0,0,w,h);gl.disable(gl.DEPTH_TEST);gl.enable(gl.BLEND);gl.blendEquation(gl.FUNC_ADD);gl.blendColor(0,0,0,1/still);gl.blendFunc(gl.CONSTANT_ALPHA,gl.ONE_MINUS_CONSTANT_ALPHA);if(still===1)gl.disable(gl.BLEND);g.use(PG.avg,{uT:t.tex,uK:this.ok});g.full();gl.disable(gl.BLEND);this.ot=a;this.ok=[w/a.w,h/a.h]}}
  comp(U){const g=this.G,gl=g.gl,v=this.vis,oy=SIZE.h-this.h;g.size(SIZE.w,SIZE.h);g.bind(null);gl.viewport(0,oy,this.w,this.h);if(v){gl.enable(gl.SCISSOR_TEST);gl.scissor(Math.floor(v[0]*this.w),oy+Math.floor(v[1]*this.h),Math.ceil((v[2]-v[0])*this.w)+1,Math.ceil((v[3]-v[1])*this.h)+1)}gl.disable(gl.DEPTH_TEST);gl.disable(gl.CULL_FACE);gl.disable(gl.BLEND);g.use(PG.comp,{uRaw:0,uExp:1,...U,uBg:this.bgT.tex,uObjT:this.ot?this.ot.tex:this.bgT.tex,uRect:this.r||[2,2,3,3],uObjK:this.ok||[1,1],uIPV:this.iPV,uEyeW:this.eye,uRes:[this.w,this.h]});g.full();gl.disable(gl.SCISSOR_TEST)}
  clear(){this.bm&&this.bm.transferFromImageBitmap(null)}
  drop(){this.G.cv.transferToImageBitmap().close()}
  show(){this.bm&&this.bm.transferFromImageBitmap(this.G.cv.transferToImageBitmap())}
  /** L: [{p:Prop,U}] light first, outside the multisampled pass */
  plight(L,parts=1){const g=this.G,gl=g.gl;this.ph=((this.ph||0)+1)%parts;gl.disable(gl.DEPTH_TEST);gl.disable(gl.CULL_FACE);gl.disable(gl.BLEND);for(const{p,U}of L){g.bind(p.lm);const n=p.lit===1?parts:1;p.lit=1;g.use(PG.pl,{uQ:1,uSelf:0,...U,uPts:p.pts,uPh:[n,n>1?this.ph:0]});g.full()}}
  pdraw(L,PV){const g=this.G;for(const{p,U}of L){g.use(PG.prop,{uClK:[0,0],uHide:0,uSelf:0,...U,uPV:PV,uPL:p.lm.tex});g.draw(p.mesh)}}
}
