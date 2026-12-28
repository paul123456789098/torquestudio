import {LEVELS,PW,organ,build,fields} from './geo.js';
import {hash} from './engine/math.js';
import {FSQ} from './engine/gl.js';
import {VERT,SIDE,CAP,LFRAG} from './paper.glsl.js';
export const S=128,R=8.8,RANGE=2.5,PR=.5;
/** everything heavy about one organ; safe to run in a worker. Returns transferable arrays */
export async function prepare(bytes,{size=S,half=R,print=true}={}){const O=await organ(bytes),m=build(O.solid),F=fields(O.solid,size,half,RANGE),I=print&&O.print?fields(O.print,size,half,PR):null;return{...m,F,I,n:O.solid.length,has:Uint8Array.from(O.solid,l=>l.outer.length?1:0),size,half}}
/** n equal sheets with rounded corners, w x h cm */
export function pad(n,w,h,r=.25,size=96){const q=[];for(const[sx,sy,a0]of[[1,1,0],[-1,1,90],[-1,-1,180],[1,-1,270]])for(let i=0;i<=5;i++){const a=(a0+i*18)*Math.PI/180;q.push(sx*(w/2-r)+Math.cos(a)*r,sy*(h/2-r)+Math.sin(a)*r)}const lv={outer:[new Float32Array(q)],holes:[]},half=Math.max(w,h)/2+1.6,m=build(Array.from({length:n},()=>lv));return{...m,F:fields([lv],size,half,RANGE),I:null,n,has:new Uint8Array(n).fill(1),size,half,oneLayer:true}}
/** positions of every sheet of one body, kept in a small float texture */
export class Table{constructor(G,n,has,prof=LEVELS,lay=null){this.G=G;this.n=n;this.prof=prof;this.has=has;this.d=new Float32Array(n*16);this.inv=new Float32Array(2048);this.jit=[];
    for(let i=0;i<n;i++){const L=prof[i];this.jit.push([(hash(i)-.5)*.05,(hash(i+500)-.5)*.05,(hash(i+900)-.5)*.012]);this.d.set([0,hash(i+300),lay??i,0],(n+i)*4);this.d.set([L.t*.985,L.bd,L.b,hash(i+77)],(2*n+i)*4)}
    this.t=G.tex({w:n,h:4,data:this.d,fmt:'rgba32f',filter:'nearest'});this.ti=G.tex({w:2048,h:1,data:this.inv,fmt:'r32f',filter:'nearest'});this.yr=[0,1];this.o=[0,0,0,1,0,0,0]}
  /** f(i,out) fills out=[y,dx,dz,present,angle,mark,glow]; sheets must stay ordered in y */
  fill(f){const o=this.o,n=this.n,d=this.d;let top=-1e9;for(let i=0;i<n;i++){o[1]=o[2]=o[4]=o[5]=o[6]=0;o[3]=1;f(i,o);const j=this.jit[i],k=i*4,k1=(n+i)*4;d[k]=o[0];d[k+1]=j[0]+o[1];d[k+2]=j[1]+o[2];d[k+3]=this.has[i]?o[3]:0;d[k1]=j[2]+o[4];d[k1+3]=o[5];d[(3*n+i)*4]=o[6];top=Math.max(top,o[0]+this.prof[i].t)}
    const y0=d[0],N=this.inv.length;this.yr=[y0,top];let l=0;for(let i=0;i<N;i++){const y=y0+(i+.5)/N*(top-y0);while(l<n-1&&d[(l+1)*4]<=y)l++;this.inv[i]=l}this.G.up(this.t,d);this.G.up(this.ti,this.inv);return this}
  y(i){return this.d[i*4]}
  u(){return{uTab:this.t,uInv:this.ti,uYr:this.yr,uNL:this.n}}}
let P=null;
export const programs=G=>P||(P={side:G.prog(VERT.replace('#define PI','#define SIDE\n#define PI'),SIDE),cap:G.prog(VERT,CAP),light:G.prog(FSQ,LFRAG)});
export class Body{
  /** same sheets, own positions and light */
  twin(prof){const b=Object.create(Body.prototype);Object.assign(b,this);b.T=new Table(this.G,this.T.n,this.T.has,prof||this.T.prof,this.lay);b.lm=this.G.mrt(PW,this.lm.h);b.cl=null;return b}
  constructor(G,p,prof){this.G=G;this.p=p;this.lay=p.oneLayer?0:null;this.T=new Table(G,p.n,p.has,prof,this.lay);const I=new Uint32Array(p.IS.length+p.IC.length);I.set(p.IS);I.set(p.IC,p.IS.length);this.ns=p.IS.length;this.nc=p.IC.length;
    this.mesh=G.mesh({0:{data:p.V,size:4},1:{data:p.ID,size:1}},I);this.pts=G.tex({w:PW,h:p.ph,data:p.pts,fmt:'rgba32f',filter:'nearest'});this.lm=G.mrt(PW,p.ph);
    this.sdf=G.arr({w:p.size,h:p.size,d:p.oneLayer?1:p.n,data:p.F});this.ink=p.I?G.arr({w:p.size,h:p.size,d:p.n,data:p.I}):this.sdf;this.sr=[p.half,RANGE];this.RG=p.RG;this.np=p.np;this.p=null;programs(G)}
  /** keep only levels a..b: contiguous because sheets are stored from the top down */
  clip(a,b){const r=this.RG,n=r.length/6;let hi=Math.min(n-1,b),lo=Math.max(0,a);while(hi>lo&&r[hi*6]<0)hi--;while(lo<hi&&r[lo*6]<0)lo++;this.cl=[r[hi*6],r[lo*6+1],r[hi*6+2],r[lo*6+3],r[hi*6+4],r[lo*6+5]]}
  /** L: lights, X: {M,toL,pos,PV,eye} */
  light(L,X){const g=this.G,gl=g.gl,o=this.lm;gl.bindFramebuffer(gl.FRAMEBUFFER,o.fb);gl.viewport(0,0,o.w,o.h);gl.disable(gl.DEPTH_TEST);gl.disable(gl.BLEND);gl.disable(gl.CULL_FACE);if(this.cl){const y0=Math.floor(this.cl[4]/PW),y1=Math.ceil(this.cl[5]/PW);gl.enable(gl.SCISSOR_TEST);gl.scissor(0,y0,PW,Math.max(1,y1-y0))}g.use(P.light,{...L,...X.B,...this.T.u(),uSdf:this.sdf,uSR:this.sr,uToL:X.toL,uPos:X.pos,uPts:this.pts,uPA:[.80,.72,.60],uQ:1});g.full();gl.disable(gl.SCISSOR_TEST)}
  draw(L,X,U){const g=this.G,gl=g.gl;gl.enable(gl.DEPTH_TEST);gl.enable(gl.CULL_FACE);const B={...this.T.u(),uPV:X.PV,uM:X.M,uEye:X.eyeL,...U};
    g.use(P.side,{...B,uL0:this.lm.ts[0],uL1:this.lm.ts[1]});const c=this.cl||[0,this.ns,0,this.nc];g.draw(this.mesh,0,c[0],c[1]-c[0]);
    g.use(P.cap,{...L,...X.B,...B,uL0:this.lm.ts[0],uL1:this.lm.ts[1],uL2:this.lm.ts[2],uSdf:this.sdf,uInk:this.ink,uSR:this.sr,uToL:X.toL,uPos:X.pos});g.draw(this.mesh,0,this.ns+c[2],c[3]-c[2])}
}
