import * as G from './gl.js';import * as S from './glsl.js';import {sdfOf,packRG} from './sdf.js';import {circPath} from './font.js';
export function inv3(m){const [a,b,c,d,e,f,g,h,i]=m;const A=e*i-f*h,B=f*g-d*i,C=d*h-e*g,D=a*A+b*B+c*C;const k=1/D;return [A*k,(c*h-b*i)*k,(b*f-c*e)*k,B*k,(a*i-c*g)*k,(c*d-a*f)*k,C*k,(b*g-a*h)*k,(a*e-b*d)*k];}
export function lockedCam(cx,cy,w,h,D,ex,ey){const eye=[cx+ex,cy+ey,D];const c=[cx-w/2,cy-h/2,0];return {eye,c,du:[w,0,0],dv:[0,h,0]};}
// swing around a point of the plate; yaw/pitch 0 equals the locked camera
export function orbitCam(tx,ty,tz,w,h,D,yaw,pitch,ex=0,ey=0){const cy=Math.cos(yaw),sy=Math.sin(yaw),cp=Math.cos(pitch),sp=Math.sin(pitch);const F=[sy*cp,sp,cy*cp],X=[cy,0,-sy],Y=[-sy*sp,cp,-cy*sp];
 const T=[tx,ty,tz];const eye=T.map((t,i)=>t+F[i]*(D-tz)+X[i]*ex+Y[i]*ey);const k=(D-tz)/D;const c=T.map((t,i)=>t-X[i]*w/2*k-Y[i]*h/2*k);return {eye,c,du:X.map(v=>v*w*k),dv:Y.map(v=>v*h*k)};}
export function camInv(k){const q=[k.c[0]-k.eye[0],k.c[1]-k.eye[1],k.c[2]-k.eye[2]];return inv3([...k.du,...k.dv,...q]);}
const CELL=22,NSH=40;
export const KIND={basket:{t:'basket',c:[.42,.13,.045],nk:1.15},soccer:{t:'soccer',c:[.62,.62,.62],nk:1.1},tennis:{t:'tennis',c:[.45,.55,.05],fuzz:1,nk:1.2},race:{t:'race',c:[.5,.4,.3],rough:.12,at:b=>b.k/6,ah:1/6}};
export class Renderer{
 constructor(cv){this.cv=cv;const gl=this.gl=G.makeGL(cv);if(!gl)return;this.vao=gl.createVertexArray();gl.bindVertexArray(this.vao);
  this.P={relief:G.prog(gl,S.RELIEF_VS,S.RELIEF_FS),ball:G.prog(gl,S.BALL_VS,S.BALL_FS),down:G.prog(gl,S.POST_VS,S.DOWN_FS),blur:G.prog(gl,S.POST_VS,S.BLUR_FS),fin:G.prog(gl,S.POST_VS,S.FINAL_FS),copy:G.prog(gl,S.POST_VS,S.COPY_FS),bar:G.prog(gl,S.BAR_VS,S.BAR_FS),big:G.prog(gl,S.BIG_VS,S.BIG_FS),rod:G.prog(gl,S.ROD_VS,S.ROD_FS),wall:G.prog(gl,S.RELIEF_VS,S.WALL_FS),bake:G.prog(gl,S.POST_VS,S.BAKE_FS),tag:G.prog(gl,S.TAG_VS,S.TAG_FS)};this.tx={};this.s=1;this.full=0;this.budget=5.4;this.tq=gl.getExtension('EXT_disjoint_timer_query_webgl2');
  this.nb=64*40;this.ballA=new Float32Array(this.nb*4);this.ballT=G.tex(gl,64,40,gl.RGBA32F,gl.RGBA,gl.FLOAT,null,{nearest:1});this.gridN=[0,0];
  this.common={uPen:.026,uEnvK:1,uAmb:.335,uLight:1,uTime:0,uExp:1};this.sun=[-.50,.52,.69];this.sunC=[1.10,.98,.84];this.tints=new Float32Array([.82,.82,.81, 1,.30,.22, .16,.24,.52, .95,.76,.42, .92,.92,.90, .10,.10,.11]);}
 compiled(){const gl=this.gl,x=this.px||(this.px=gl.getExtension('KHR_parallel_shader_compile'));if(!x)return true;return Object.values(this.P).every(p=>gl.getProgramParameter(p.p,x.COMPLETION_STATUS_KHR));}
 setEnv(e){const gl=this.gl;this.env=G.tex(gl,e.W,e.H,gl.RGBA16F,gl.RGBA,gl.HALF_FLOAT,e.half,{mip:1,wrapS:1});this.sh=e.sh;}
 texImg(k,bmp,o={}){const gl=this.gl;const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,t);gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);if(o.r)gl.texImage2D(gl.TEXTURE_2D,0,gl.R8,gl.RED,gl.UNSIGNED_BYTE,bmp);else gl.texImage2D(gl.TEXTURE_2D,0,o.lin?gl.RGBA8:gl.SRGB8_ALPHA8,gl.RGBA,gl.UNSIGNED_BYTE,bmp);
  gl.generateMipmap(gl.TEXTURE_2D);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR_MIPMAP_LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.LINEAR);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_S,o.clamp?gl.CLAMP_TO_EDGE:o.mir?gl.MIRRORED_REPEAT:gl.REPEAT);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,o.mir&&!/_p$/.test(k)?gl.MIRRORED_REPEAT:gl.CLAMP_TO_EDGE);this.tx[k]=t;return t;}
 setMat(m){const gl=this.gl;this.mat=G.tex(gl,m.n,m.n,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,m.data,{mip:1,wrap:1,aniso:8});}
 size(w,h){if(this.w===w&&this.h===h)return;const gl=this.gl;this.w=w;this.h=h;this.cv.width=w;this.cv.height=h;const HF=[gl.RGBA16F,gl.RGBA,gl.HALF_FLOAT];
  for(const k of ['A','AT','B1','B2','B3','B4'])if(this[k]){this[k].t.forEach(t=>gl.deleteTexture(t));gl.deleteFramebuffer(this[k].f);}
  // some phones cannot draw into one half float channel: take four
  this.A=G.fbo(gl,w,h,[HF,this.h4?[gl.RGBA16F,gl.RGBA,gl.HALF_FLOAT,{nearest:1}]:[gl.R16F,gl.RED,gl.HALF_FLOAT,{nearest:1}]]);
  if(!this.h4&&gl.checkFramebufferStatus(gl.FRAMEBUFFER)!==gl.FRAMEBUFFER_COMPLETE&&!gl.isContextLost()){this.h4=1;this.A.t.forEach(t=>gl.deleteTexture(t));gl.deleteFramebuffer(this.A.f);this.A=G.fbo(gl,w,h,[HF,[gl.RGBA16F,gl.RGBA,gl.HALF_FLOAT,{nearest:1}]]);if(gl.checkFramebufferStatus(gl.FRAMEBUFFER)!==gl.FRAMEBUFFER_COMPLETE&&window.__why)window.__why('no half float targets');}
  const f=gl.createFramebuffer();gl.bindFramebuffer(gl.FRAMEBUFFER,f);gl.framebufferTexture2D(gl.FRAMEBUFFER,gl.COLOR_ATTACHMENT0,gl.TEXTURE_2D,this.A.t[0],0);this.A.f2=f;
  const q=(a)=>Math.max(1,Math.round(a));this.B1=G.fbo(gl,q(w/4),q(h/4),[HF]);this.B2=G.fbo(gl,q(w/4),q(h/4),[HF]);this.B3=G.fbo(gl,q(w/16),q(h/16),[HF]);this.B4=G.fbo(gl,q(w/16),q(h/16),[HF]);}
 grid(b,n,x0,yT,w,h){const gl=this.gl;const nx=Math.ceil(w/CELL),ny=Math.ceil(h/CELL);const N=nx*ny*4;if(!this.gA||this.gA.length!==N){this.gA=new Uint16Array(N);this.gB=new Uint16Array(N);if(this.gT){gl.deleteTexture(this.gT);gl.deleteTexture(this.gS);}this.gT=G.tex(gl,nx,ny,gl.RGBA16UI,gl.RGBA_INTEGER,gl.UNSIGNED_SHORT,this.gA,{nearest:1});this.gS=G.tex(gl,nx,ny,gl.RGBA16UI,gl.RGBA_INTEGER,gl.UNSIGNED_SHORT,this.gB,{nearest:1});}
  const lx=this.sun[0]/this.sun[2],ly=this.sun[1]/this.sun[2];if(!this.fl)this.fl=new Int32Array(this.nb+4);for(const [g,T,k] of [[this.gA,this.gT,0],[this.gB,this.gS,1]]){g.fill(0);this.fn=0;for(let i=0;i<n;i++){const z=b[i*4+2]*k;const cx=Math.floor((b[i*4]-lx*z-x0)/CELL),cy=Math.floor((yT-b[i*4+1]+ly*z)/CELL);if(cx<0||cy<0||cx>=nx||cy>=ny)continue;const o=(cy*nx+cx)*4;for(let q=0;q<4;q++)if(!g[o+q]){g[o+q]=i+1;break;}g[o]&&(this.fl[this.fn++]=cx+cy*nx);}
   for(let q=0;q<this.fn;q++){const cx=this.fl[q]%nx,cy=this.fl[q]/nx|0;for(let j=Math.max(0,cy-1);j<=Math.min(ny-1,cy+1);j++)for(let i=Math.max(0,cx-1);i<=Math.min(nx-1,cx+1);i++)g[(j*nx+i)*4+3]|=0x8000;}
   gl.bindTexture(gl.TEXTURE_2D,T);gl.pixelStorei(gl.UNPACK_ALIGNMENT,1);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,nx,ny,gl.RGBA_INTEGER,gl.UNSIGNED_SHORT,g);}this.gridR=[x0,yT,CELL];this.gridN=[nx,ny];}
 // sun and occlusion of the shapes that stand still, once per section; only the touched part again while letters rise
 bake(s){const gl=this.gl;if(s.wall)return;const all=!s.bk;if(!all&&!s.dirty)return;const pd=Math.min(2,Math.max(1,this.dens||2),8192/s.lw,8192/s.lh);if(all){const w=Math.round(s.lw*pd),h=Math.round(s.lh*pd);s.bk=G.fbo(gl,w,h,[[gl.RG8,gl.RG,gl.UNSIGNED_BYTE]]);s.bk.d=pd;}
  const B=s.bk;const d=B.d;let r=[0,0,B.w,B.h];if(!all){const b=s.dirty,m=30,e=s.hmax*1.1+m;r=[(b[0]-s.lx0-m)*d,(b[1]-m)*d,(b[2]-s.lx0+e)*d,(b[3]+e)*d];r=[Math.max(0,Math.floor(r[0])),Math.max(0,Math.floor(r[1])),Math.min(B.w,Math.ceil(r[2])),Math.min(B.h,Math.ceil(r[3]))];}
  s.dirty=null;if(r[2]<=r[0]||r[3]<=r[1])return;const p=G.ready(gl,this.P.bake);gl.useProgram(p.p);gl.bindFramebuffer(gl.FRAMEBUFFER,B.f);gl.viewport(0,0,B.w,B.h);gl.disable(gl.BLEND);if(!all){gl.enable(gl.SCISSOR_TEST);gl.scissor(r[0],r[1],r[2]-r[0],r[3]-r[1]);}
  G.setU(gl,p,{...this.common,uSun:this.sun,uSunC:this.sunC,uRect:[s.lx0,0,s.lw,s.lh],uSdf:s.sdfT,uIdt:s.idT,uShA:s.shA,uShC:s.shC,uHmax:s.hmaxNow??s.hmax,uPinH:s.pinH||0,uKeyN:0,uBar:[0,0,0,0]},{n:0});gl.drawArrays(gl.TRIANGLES,0,3);gl.disable(gl.SCISSOR_TEST);}
 warm(s,V){const gl=this.gl;gl.bindVertexArray(this.vao);this.dens=this.dens||this.w/V.W;let m=20;for(let i=1;i<32;i++)if(s.hNow[i]>m)m=s.hNow[i];s.hmaxNow=Math.max(m,s.pinH||0);this.bake(s);if(s.wall)G.ready(gl,this.P.wall);if(s.rods)G.ready(gl,this.P.rod);if(s.tagA)G.ready(gl,this.P.tag);}
 // o:{cam,view:[cx,cy,w,h] world,org:[ox,oy],sections,ballA,nBalls,big,steps,bar}
 frame(o){const gl=this.gl,C=this.common;gl.bindVertexArray(this.vao);const q=this.tq;let qy=null;if(q){if(this.tqP&&gl.getQueryParameter(this.tqP.o,gl.QUERY_RESULT_AVAILABLE)){const ms=gl.getQueryParameter(this.tqP.o,gl.QUERY_RESULT)/1e6;if(!gl.getParameter(q.GPU_DISJOINT_EXT)&&ms>.05){this.gms=ms;const f=ms/(this.tqP.s**2);this.full=this.full?this.full+(f-this.full)*(f>this.full?.35:.12):f;}gl.deleteQuery(this.tqP.o);this.tqP=null;}if(!this.tqP&&!o.acc){qy=gl.createQuery();gl.beginQuery(q.TIME_ELAPSED_EXT,qy);}}
  if(!o.acc&&this.full&&!this.lock){const t=Math.max(this.min||.5,Math.min(1,Math.sqrt(this.budget/this.full)));if(t<this.s-.06||t>this.s+.11)this.s=Math.round(t*20)/20;}
  const sc=this.sn=o.acc?1:this.s;const w=this.cw=Math.max(2,Math.round(this.w*sc)),h=this.ch=Math.max(2,Math.round(this.h*sc));this.sc=[w/this.w,h/this.h];this.dens=this.w/o.view[2];
  for(const s of o.sections){let m=20;for(let i=1;i<32;i++)if(s.hNow[i]>m)m=s.hNow[i];for(let i=0;i<(s.keyN||0);i++)m=Math.max(m,s.keyP[i*4+1]);s.hmaxNow=Math.max(m,s.pinH||0);this.bake(s);}
  const inv=new Float32Array(camInvCol(o.cam));const px=o.view[2]/w;const n=o.nBalls;
  if(n){gl.bindTexture(gl.TEXTURE_2D,this.ballT);gl.pixelStorei(gl.UNPACK_ALIGNMENT,4);const rows=Math.ceil(n/64);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,64,rows,gl.RGBA,gl.FLOAT,o.ballA.subarray(0,rows*256));}
  const m=o.margin||140;this.grid(o.ballA,n,-o.view[2]/2-m,o.view[3]/2+m,o.view[2]+2*m,o.view[3]+2*m);
  const base={...C,uLb:o.acc?-1.1:-.45,uEye:o.cam.eye,uSun:this.sun,uSunC:o.sunC||this.sunC,uInv:inv,uPx:px,uEnv:this.env,uSH:this.sh,uMat:this.mat,uBalls:this.ballT,uGrid:this.gT,uGridS:this.gS,uGridR:this.gridR,uGridN:this.gridN,uR:10,uBig:o.big,uBigC:o.bigC,uBigN:o.bigN||0,uView:[0,0,o.view[2],o.view[3]],uSteps:o.steps||4,uOrg:[o.org[0]%8192,o.org[1]%8192],uBar:o.shut&&!o.bar[2]?o.shut:o.bar&&!o.bar[2]?o.bar:[0,0,0,0],uTintA:this.tints,uTime:o.time||0};
  gl.viewport(0,0,w,h);gl.bindFramebuffer(gl.FRAMEBUFFER,this.A.f);gl.disable(gl.BLEND);if(sc<1){gl.enable(gl.SCISSOR_TEST);gl.scissor(0,0,w,h);}gl.clearBufferfv(gl.COLOR,0,[.02,.03,.06,1]);gl.clearBufferfv(gl.COLOR,1,[0,0,0,1]);gl.disable(gl.SCISSOR_TEST);
  const secU=s=>s._u||(s._u={uRect:[s.x+s.lx0-o.org[0],-s.y-o.org[1],s.lw,s.lh],uExt:o.ext?[o.ext,o.ext,o.extV||0,o.extV||0]:[0,0,0,s.extB||0],uSdf:s.sdfT,uIdt:s.idT,uShA:s.shA,uShC:s.shC,uHmax:s.hmaxNow??s.hmax,uPinH:s.pinH||0,uPlate:s.plate,uPlate2:s.above&&s.above.plate||s.plate,uKeyN:s.keyN||0,uKeyR:s.keyR,uKeyP:s.keyP,uOff:[s.x-o.org[0],-s.y-o.org[1]]});
  for(const s of o.sections)s._u=null;
  const none=this.none||(this.none=G.tex(gl,1,1,gl.RGBA8,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(4)));
  for(const s of o.sections){const R=G.ready(gl,s.wall?this.P.wall:this.P.relief);gl.useProgram(R.p);const u={n:0};const T=s.tex;const v={...base,...secU(s),uPk:0,uPT0:none,uPT1:none,uPTr:[0,0,1,1],uPTk:[1,1,1,0],uBake:s.bk?s.bk.t[0]:none,uBk:s.bk?1:0};
   if(T&&this.tx[T.a]){v.uPk=T.k;v.uPT0=this.tx[T.a];v.uPT1=T.b?this.tx[T.b]||none:none;v.uPTr=[s.x+T.x-o.org[0],-s.y-T.y-o.org[1],T.w,T.h];v.uPTk=T.m||[1,1,1,0];}
   if(s.wall){const W=s.wall;v.uHp=W.t;v.uHg=[s.x+W.x0-o.org[0],-s.y-W.y0-o.org[1],W.p,W.rp];v.uPlq=[s.x+W.q[0]-o.org[0],-s.y-W.q[1]-o.org[1],W.q[2],W.q[3]];v.uPlqC=W.qc;v.uHmax=W.hm;v.uPH=W.ph||78;}
   G.setU(gl,R,v,u);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);}
  gl.bindFramebuffer(gl.FRAMEBUFFER,this.A.f2);gl.enable(gl.BLEND);
  const rods=(s,sh,a,b)=>{if(b<=a)return;const P=G.ready(gl,this.P.rod);gl.useProgram(P.p);const u={n:0};G.setU(gl,P,{...base,...secU(s),uT:this.A.t[1],uRods:s.rodT,uSh:sh,uBase:a,uShZ:s.shZ??3},u);gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,b-a);};
  const tags=(s,sh)=>{const P=G.ready(gl,this.P.tag);gl.useProgram(P.p);const u={n:0};G.setU(gl,P,{...base,...secU(s),uT:this.A.t[1],uTags:s.tagT,uSh:sh,uLogo:this.tx[s.tagTex]||none},u);gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,s.tagN);};
  gl.blendFunc(gl.ZERO,gl.SRC_COLOR);
  for(const s of o.sections){if(s.rodN){if(!s.rodT)s.rodT=G.tex(gl,128,8,gl.RGBA32F,gl.RGBA,gl.FLOAT,null,{nearest:1});gl.bindTexture(gl.TEXTURE_2D,s.rodT);gl.pixelStorei(gl.UNPACK_ALIGNMENT,4);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,128,8,gl.RGBA,gl.FLOAT,s.rods);if(!s.rodNS)rods(s,1,0,s.rodN);}
   if(s.tagN){if(!s.tagT)s.tagT=G.tex(gl,s.tagA.length/4,1,gl.RGBA32F,gl.RGBA,gl.FLOAT,null,{nearest:1});gl.bindTexture(gl.TEXTURE_2D,s.tagT);gl.pixelStorei(gl.UNPACK_ALIGNMENT,4);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,s.tagA.length/4,1,gl.RGBA,gl.FLOAT,s.tagA);tags(s,1);}}
  gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);for(const s of o.sections)if(s.rodN)rods(s,0,0,s.rodBack??0);
  const B=G.ready(gl,this.P.ball);gl.useProgram(B.p);
  for(const s of o.sections){const cm={...base,...secU(s),uT:this.A.t[1],uRough:.04,uPins:s.pinsT||this.ballT};
   if(s.pinsN){const u={n:0};G.setU(gl,B,{...cm,uKind:1,uBase:0},u);gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,s.pinsN);}
   if(s.bN){const u={n:0};G.setU(gl,B,{...cm,uKind:0,uBase:s.b0},u);gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,s.bN);}}
  for(const s of o.sections)if(s.tagN)tags(s,0);
  const big1=(b,U,T,ex)=>{const p=G.ready(gl,this.P.big);gl.useProgram(p.p);const K=KIND[b.type];const al=this.tx[K.t+'_c'];if(!al)return;const nm=this.tx[K.t+'_n'];const u={n:0};G.setU(gl,p,{...base,...U,uT:T,uB:b.p,uQ:b.q,uAlb:al,uNrm:nm||al,uNk:nm?(K.nk||1):0,uCoat:K.rough||.2,uFuzz:K.fuzz||0,uAt:K.at?[K.at(b),K.ah,0,0]:[0,1,0,0],uSelf:-2-b.i,...ex},u);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);};
  if(o.bigs)for(const b of o.bigs)big1(b,secU(b.sec),this.A.t[1]);
  for(const s of o.sections)if(s.rodN)rods(s,0,s.rodBack??0,s.rodN);
  const plate=(p,c,sh,ex)=>{const b=G.ready(gl,this.P.bar);gl.useProgram(b.p);const u={n:0};G.setU(gl,b,{...base,uEnvK:o.barK??base.uEnvK,uBigN:0,uGridN:[0,0],uBar:sh||[0,0,0,0],...ex,...(o.barCam?{uEye:o.barCam.eye,uInv:new Float32Array(camInvCol(o.barCam))}:{}),uB:[p[0],p[1],o.view[2]*.75,o.view[3]/2],uBarC:c,uPlate:[...(o.barPlate||o.sections[0]?.plate||[0,0,0,0])]},u);gl.drawArrays(gl.TRIANGLE_STRIP,0,4);};
  if(o.shut){const m=o.menu,z=o.shut[1];plate(o.shut,[.90,.885,.855],o.bar,m&&m.n?{uBig:m.hi,uBigC:m.c,uBigN:m.n}:null);
   // the loose balls of the menu lie on the plate: shaded in its own frame, the plate is zero
   if(m&&m.n){const cam=o.barCam||o.cam,U=this.mU||(this.mU={uRect:[1e6,1e6,1,1],uExt:[0,0,0,0],uSdf:none,uIdt:none,uShA:new Float32Array(160),uShC:new Float32Array(160),uHmax:0,uPinH:0,uPlate:[.9,.885,.855,.3],uPlate2:[.9,.885,.855,.3],uKeyN:0,uOff:[0,0]});for(const b of m.list)big1(b,U,none,{uBig:m.lo,uBigC:m.c,uBigN:m.n,uGridN:[0,0],uBar:[0,0,0,0],uEye:[cam.eye[0],cam.eye[1],cam.eye[2]-z],uInv:new Float32Array(camInvCol(cam))});}}
  if(o.bar&&o.bar[1]>0)plate(o.bar,o.barC||[0,.013,.08]);
  gl.disable(gl.BLEND);this.accum(o);this.post(o);if(qy){gl.endQuery(q.TIME_ELAPSED_EXT);this.tqP={o:qy,s:sc};}}
 accum(o){if(!o.acc){this.accN=0;this.src=this.A.t[0];return;}const gl=this.gl;if(!this.ACC||this.ACC.w!==this.w||this.ACC.h!==this.h){if(this.ACC){this.ACC.t.forEach(t=>gl.deleteTexture(t));gl.deleteFramebuffer(this.ACC.f);}this.ACC=G.fbo(gl,this.w,this.h,[[gl.RGBA16F,gl.RGBA,gl.HALF_FLOAT]]);this.accN=0;}
  this.accN++;gl.enable(gl.BLEND);gl.blendColor(0,0,0,1/this.accN);gl.blendFunc(gl.CONSTANT_ALPHA,gl.ONE_MINUS_CONSTANT_ALPHA);this.pass(this.P.copy,{uA:this.A.t[0]},this.ACC);gl.disable(gl.BLEND);this.src=this.ACC.t[0];}
 pass(P,vals,F){const gl=this.gl;const p=G.ready(gl,P);gl.useProgram(p.p);gl.bindFramebuffer(gl.FRAMEBUFFER,F?F.f:null);gl.viewport(0,0,F?F.w:this.w,F?F.h:this.h);const u={n:0};G.setU(gl,p,vals,u);gl.drawArrays(gl.TRIANGLES,0,3);}
 post(o){const {B1,B2,B3,P,sc}=this;this.pass(P.down,{uA:this.src,uD:[1/this.w,1/this.h],uTh:2.4,uSc:sc},B1);
  this.pass(P.blur,{uA:B1.t[0],uD:[1/B1.w,0]},B2);this.pass(P.blur,{uA:B2.t[0],uD:[0,1/B1.h]},B1);
  this.pass(P.fin,{uA:this.src,uB:B1.t[0],uExp:this.common.uExp,uVig:.16,uRes:[this.w,this.h],uSc:sc,uAA:this.noAA?0:o.acc?Math.max(0,1-this.accN/8):1},null);}
}
function camInvCol(k){const q=[k.c[0]-k.eye[0],k.c[1]-k.eye[1],k.c[2]-k.eye[2]];// matrix with columns du,dv,q -> inverse, column-major out
 const [a,d,g]=k.du,[b,e,h]=k.dv,[c,f,i]=q;const m=inv3([a,b,c,d,e,f,g,h,i]);return [m[0],m[3],m[6],m[1],m[4],m[7],m[2],m[5],m[8]];}
export const lin=h=>[1,3,5].map(i=>{const v=parseInt(h.slice(i,i+2),16)/255;return v<=.04045?v/12.92:((v+.055)/1.055)**2.4;});
const TW=64;
// local coordinates: x from the axis of the section, y down from its top. s:{lx0,lw,lh,ds,geo:[{id,c}],pins:[[x,y,r,h]],shapes,plate}
export function jobOf(s){const ds=s.ds||1.25;return {W:Math.round(s.lw*ds),H:Math.round(s.lh*ds),ds,x0:s.lx0,geo:s.geo,pins:s.pins&&s.pins.length?s.pins.map(q=>({id:1,c:circPath(q[0],q[1],q[2])})):null};}
export function solve(j){const r=sdfOf(j.geo,j.W,j.H,j.ds,j.x0,0);const P=j.pins?sdfOf(j.pins,j.W,j.H,j.ds,j.x0,0).S:null;let C=null;if(P){C=new Float32Array(j.W*j.H);for(let i=0;i<C.length;i++)C[i]=Math.min(P[i],r.S[i]);}return {S:r.S,L:r.L,P,C,rg:packRG(r.S,P)};}
export function buildSection(R,s,res){const gl=R.gl;const j=jobOf(s);const r=res||solve(j);const W=j.W,H=j.H;s.S=r.S;s.L=r.L;s.P=r.P;s.C=r.C||r.S;s.W=W;s.H=H;s.dsn=j.ds;
 s.sdfT=G.tex(gl,W,H,gl.RG16F,gl.RG,gl.HALF_FLOAT,r.rg);s.idT=G.tex(gl,W,H,gl.R8,gl.RED,gl.UNSIGNED_BYTE,r.L,{nearest:1});
 s.shA=new Float32Array(NSH*4);s.shC=new Float32Array(NSH*4);s.hNow=new Float32Array(256);s.hmax=0;(s.shapes||[]).forEach((q,i)=>{if(!q)return;s.shA.set([q.h,q.bev??2.4,q.rough??.35,q.metal??0],i*4);s.shC.set([...q.color,1],i*4);s.hNow[i]=q.h;s.hmax=Math.max(s.hmax,q.h);});
 s.keyR=new Float32Array(32);s.keyP=new Float32Array(32);s.keyN=0;s.pinsN=0;s.pinH=0;
 if(s.pins&&s.pins.length){const A=new Float32Array(TW*16*4);s.pins.forEach((q,i)=>A.set([q[0],q[1],q[3],q[2]],i*4));s.pinsT=G.tex(gl,TW,16,gl.RGBA32F,gl.RGBA,gl.FLOAT,A,{nearest:1});s.pinsN=s.pins.length;s.pinH=s.pins[0][3];s.hmax=Math.max(s.hmax,s.pinH);}
 s.bb={};for(const g of s.geo){const b=s.bb[g.id]||(s.bb[g.id]=[1e9,1e9,-1e9,-1e9]);for(const c of g.c)for(const p of c){if(p[0]<b[0])b[0]=p[0];if(p[0]>b[2])b[2]=p[0];if(p[1]<b[1])b[1]=p[1];if(p[1]>b[3])b[3]=p[1];}}
 s.hmax=Math.max(s.hmax,s.hTop||0);s.bk=null;s.dirty=null;s.ready=true;return s;}
export function dropSection(R,s){const gl=R.gl;for(const t of ['sdfT','idT','pinsT','rodT','tagT'])if(s[t]){gl.deleteTexture(s[t]);s[t]=null;}if(s.bk){s.bk.t.forEach(t=>gl.deleteTexture(t));gl.deleteFramebuffer(s.bk.f);s.bk=null;}if(s.wall&&s.wall.t)gl.deleteTexture(s.wall.t);s.wall=null;s.ready=false;}
export function setH(s,id,h){if(s.hNow[id]===h)return;s.shA[id*4]=h;s.hNow[id]=h;const b=s.bb&&s.bb[id];if(!b)return;const d=s.dirty;s.dirty=d?[Math.min(d[0],b[0]),Math.min(d[1],b[1]),Math.max(d[2],b[2]),Math.max(d[3],b[3])]:b.slice();}
