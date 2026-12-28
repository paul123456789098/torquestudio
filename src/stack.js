import {LEVELS,PW,organ,build,fields} from './geo.js';
import {hash} from './engine/math.js';
import {FSQ} from './engine/gl.js';
import {VERT,SIDE,CAP,LFRAG,AVERT,AFRAG} from './paper.glsl.js';
export const S=128,R=8.8,RANGE=2.5,PR=.5;
/** everything heavy about one organ; safe to run in a worker. Returns transferable arrays */
export async function prepareInk(bytes,{size=S,half=R}={}){const O=await organ(bytes);return fields(O.print,size,half,PR)}
export async function prepare(bytes,{size=S,half=R}={}){const O=await organ(bytes),m=build(O.solid),F=fields(O.solid,size,half,RANGE);return{...m,F,ex:exposed(F,size,O.solid.length,half),n:O.solid.length,has:Uint8Array.from(O.solid,l=>l.outer.length?1:0),size,half}}
/** sheets that show a wide piece of their face even in a closed stack */
function exposed(F,S,n,half){const o=new Uint8Array(n),A=S*S;for(let l=0;l<n;l++){if(l===n-1){o[l]=1;continue}const a=l*A,b=a+A;for(let i=0;i<A;i++)if(F[a+i]<-.42&&F[b+i]>.05){o[l]=1;break}}return o}
/** n equal sheets with rounded corners, w x h cm */
export function pad(n,w,h,r=.25,size=96){const q=[];for(const[sx,sy,a0]of[[1,1,0],[-1,1,90],[-1,-1,180],[1,-1,270]])for(let i=0;i<=5;i++){const a=(a0+i*18)*Math.PI/180;q.push(sx*(w/2-r)+Math.cos(a)*r,sy*(h/2-r)+Math.sin(a)*r)}const lv={outer:[new Float32Array(q)],holes:[]},half=Math.max(w,h)/2+1.6,m=build(Array.from({length:n},()=>lv));return{...m,F:fields([lv],size,half,RANGE),n,has:new Uint8Array(n).fill(1),size,half,oneLayer:true}}
/** positions of every sheet of one body, kept in a small float texture */
export class Table{constructor(G,n,has,prof=LEVELS,lay=null,ex=null,gm=.10,dm=.24){this.G=G;this.ex=ex;this.gm=gm;this.dm=dm;this.list=new Float32Array(n);this.tl=G.tex({w:n,h:1,data:this.list,fmt:'r32f',filter:'nearest'});this.nl=0;this.n=n;this.prof=prof;this.has=has;this.d=new Float32Array(n*16);this.inv=new Float32Array(2048);this.jit=[];
    for(let i=0;i<n;i++){const L=prof[i];this.jit.push([(hash(i)-.5)*.05,(hash(i+500)-.5)*.05,(hash(i+900)-.5)*.012]);this.d.set([0,hash(i+300),lay??i,0],(n+i)*4);this.d.set([L.t*.985,L.bd,L.b,hash(i+77)],(2*n+i)*4)}
    this.t=G.tex({w:n,h:4,data:this.d,fmt:'rgba32f',filter:'nearest'});this.ti=G.tex({w:2048,h:1,data:this.inv,fmt:'r32f',filter:'nearest'});this.yr=[0,1];this.o=[0,0,0,1,0,0,0]}
  /** f(i,out) fills out=[y,dx,dz,present,angle,mark,glow]; sheets must stay ordered in y */
  fill(f){const o=this.o,n=this.n,d=this.d;let top=-1e9;for(let i=0;i<n;i++){o[1]=o[2]=o[4]=o[5]=o[6]=0;o[3]=1;f(i,o);const j=this.jit[i],k=i*4,k1=(n+i)*4;d[k]=o[0];d[k+1]=j[0]+o[1];d[k+2]=j[1]+o[2];d[k+3]=this.has[i]?o[3]:0;d[k1]=j[2]+o[4];d[k1+3]=o[5];d[(3*n+i)*4]=o[6];top=Math.max(top,o[0]+this.prof[i].t)}
    for(let i=0;i<n;i++){const k=i*4;let op=0;if(d[k+3]>.5){if(i===n-1||d[k+7]<.5||this.ex&&this.ex[i])op=1;else{const g=d[k+4]-d[k]-this.prof[i].t,m=Math.abs(d[k+5]-d[k+1])+Math.abs(d[k+6]-d[k+2])+Math.abs(d[(n+i+1)*4]-d[(n+i)*4])*3;if(g>this.gm||m>this.dm)op=1}}d[(3*n+i)*4+1]=op}const y0=d[0],N=this.inv.length;this.yr=[y0,top];let l=0;for(let i=0;i<N;i++){const y=y0+(i+.5)/N*(top-y0);while(l<n-1&&d[(l+1)*4]<=y)l++;this.inv[i]=l}this.G.up(this.t,d);this.G.up(this.ti,this.inv);return this}
  /** open sheets whose light is drawn now: a sheet that has just opened never waits for its turn */
  turn(parts,ph){const n=this.n,d=this.d,w=this.was||(this.was=new Uint8Array(n));let q=0;const a=this.vis?this.vis[0]:0,b=this.vis?this.vis[1]:n-1;for(let i=0;i<n;i++){const o=d[(3*n+i)*4+1]>.5?1:0;if(!o)w[i]=0;else if(i>=a&&i<=b){if(!w[i]||parts<2||i%parts===ph)this.list[q++]=i;w[i]=1}}this.nl=q;if(q)this.G.up(this.tl,this.list);return q}
  y(i){return this.d[i*4]}
  u(){return{uTab:this.t,uInv:this.ti,uYr:this.yr,uNL:this.n}}}
let P=null;
export const programs=G=>P||(P={side:G.prog(VERT.replace('#define PI','#define SIDE\n#define PI'),SIDE),cap:G.prog(VERT,CAP),light:G.prog(FSQ,LFRAG),atlas:G.prog(AVERT,AFRAG)});
export class Body{
  /** same sheets, own positions and light */
  twin(prof){const b=Object.create(Body.prototype);Object.assign(b,this);b.T=new Table(this.G,this.T.n,this.T.has,prof||this.T.prof,this.lay,this.ex,this.T.gm,this.T.dm);b.fresh=0;b.lit=null;b.lm=this.G.mrt(PW,this.lm.h);b.at=this.G.target(1024,this.rows*32,{fmt:'rgba16f'});b.cl=null;return b}
  constructor(G,p,prof){this.G=G;this.p=p;this.lay=p.oneLayer?0:null;this.ex=p.ex||null;this.rows=Math.ceil(p.n/32);this.at=G.target(1024,this.rows*32,{fmt:'rgba16f'});this.T=new Table(G,p.n,p.has,prof,this.lay,this.ex,p.gm,p.dm);const I=new Uint32Array(p.IS.length+p.IC.length);I.set(p.IS);I.set(p.IC,p.IS.length);this.ns=p.IS.length;this.nc=p.IC.length;
    this.mesh=G.mesh({0:{data:p.V,size:4},1:{data:p.ID,size:1}},I);this.pts=G.tex({w:PW,h:p.ph,data:p.pts,fmt:'rgba32f',filter:'nearest'});this.lm=G.mrt(PW,p.ph);
    this.size=p.size;this.sdf=p.tex||G.arr({w:p.size,h:p.size,d:p.oneLayer?1:p.n,data:p.F});this.sh={ink:null};this.sr=[p.half,RANGE];this.RG=p.RG;this.np=p.np;this.p=null;programs(G)}
  /** keep only levels a..b: contiguous because sheets are stored from the top down */
  clip(a,b){const r=this.RG,n=r.length/6;let hi=Math.min(n-1,b),lo=Math.max(0,a);while(hi>lo&&r[hi*6]<0)hi--;while(lo<hi&&r[lo*6]<0)lo++;if(r[hi*6]<0||r[lo*6]<0){this.cl=[0,0,0,0,0,0];return}this.cl=[r[hi*6],r[lo*6+1],r[hi*6+2],r[lo*6+3],r[hi*6+4],r[lo*6+5]]}
  /** L: lights, X: {M,toL,pos,PV,eye} */
  light(L,X,parts=1){if(this.fresh!==1){parts=1;this.fresh=1;this.lit=null}this.ph=((this.ph||0)+1)%parts;const g=this.G,gl=g.gl,o=this.lm,r0=this.cl?Math.floor(this.cl[4]/PW):0,r1=this.cl?Math.max(r0+1,Math.ceil(this.cl[5]/PW)):o.h,q=this.lit;gl.bindFramebuffer(gl.FRAMEBUFFER,o.fb);gl.viewport(0,0,o.w,o.h);gl.disable(gl.DEPTH_TEST);gl.disable(gl.BLEND);gl.disable(gl.CULL_FACE);gl.enable(gl.SCISSOR_TEST);
    // rows that have just come into view are lit at once, the rest in turns
    const go=(a,b,n)=>{if(b<=a)return;gl.scissor(0,a,PW,b-a);g.use(P.light,{...L,...X.B,...this.T.u(),uSdf:this.sdf,uSR:this.sr,uToL:X.toL,uPos:X.pos,uPts:this.pts,uPA:[.80,.72,.60],uPh:[n,n>1?this.ph:0],uQ:1});g.full()};
    if(parts<2||!q||q[1]<=r0||q[0]>=r1)go(r0,r1,1);else{go(r0,q[0],1);go(q[1],r1,1);go(Math.max(r0,q[0]),Math.min(r1,q[1]),parts)}this.lit=q&&q[0]<=r1&&q[1]>=r0?[Math.min(q[0],r0),Math.max(q[1],r1)]:[r0,r1];gl.disable(gl.SCISSOR_TEST);
    if(this.T.turn(parts,this.ph)){g.bind(this.at);g.use(P.atlas,{...L,...X.B,...this.T.u(),uSdf:this.sdf,uSR:this.sr,uToL:X.toL,uPos:X.pos,uList:this.T.tl,uRows:this.rows,uQ:1});gl.bindVertexArray(g.tri);gl.drawArraysInstanced(gl.TRIANGLES,0,6,this.T.nl);gl.bindVertexArray(null)}}
  draw(L,X,U){if(!this.sh.ink&&U.uInkK)U={...U,uInkK:0};const g=this.G,gl=g.gl;gl.enable(gl.DEPTH_TEST);gl.enable(gl.CULL_FACE);const B={...this.T.u(),uPV:X.PV,uM:X.M,uEye:X.eyeL,...U};
    g.use(P.side,{...B,uL0:this.lm.ts[0],uL1:this.lm.ts[1]});const c=this.cl||[0,this.ns,0,this.nc];g.draw(this.mesh,0,c[0],c[1]-c[0]);
    g.use(P.cap,{...L,...X.B,...B,uL0:this.lm.ts[0],uL1:this.lm.ts[1],uL2:this.lm.ts[2],uAt:this.at.tex,uRows:this.rows,uSdf:this.sdf,uInk:this.sh.ink||this.sdf,uSR:this.sr,uToL:X.toL,uPos:X.pos});g.draw(this.mesh,0,this.ns+c[2],c[3]-c[2])}
}
