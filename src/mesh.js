// meshes modelled in Blender: unpack the compact binary into one vertex array
import {inflate} from './geo.js';
export async function unmesh(bytes){const r=await inflate(bytes),dv=new DataView(r.buffer,r.byteOffset),n=dv.getUint32(0,true),m=dv.getUint32(4,true);let o=8;
  const plane=(c)=>{const N=n*c,out=new Int16Array(N);for(let i=0;i<N;i++)out[i]=r[o+i]|(r[o+N+i]<<8);o+=2*N;return out};
  const p=plane(3),P=new Float32Array(n*3);for(let c=0;c<3;c++){let a=0;for(let i=0;i<n;i++){a=(a+p[c*n+i])<<16>>16;P[3*i+c]=a/1000}}
  const Nn=new Int8Array(n*4);for(let c=0;c<3;c++){let a=0;for(let i=0;i<n;i++){a=(a+r[o++])<<24>>24;Nn[4*i+c]=a}}
  const u=plane(2),U=new Float32Array(n*2);for(let c=0;c<2;c++){let a=0;for(let i=0;i<n;i++){a=(a+u[c*n+i])<<16>>16;U[2*i+c]=a/500}}
  const A=new Uint8Array(n*4);for(let i=0;i<n;i++){A[4*i]=r[o+i];A[4*i+1]=r[o+n+i]}o+=2*n;
  const I=new Uint32Array(m);let a=0;for(let i=0;i<m;i++){const z=r[o+i]|(r[o+m+i]<<8)|(r[o+2*m+i]<<16);a+=(z>>>1)^-(z&1);I[i]=a}
  return{P,N:Nn,U,A,I}}
/** a mesh that carries its own light, one texel per vertex */
export class Prop{constructor(G,m){const n=this.n=m.P.length/3,h=this.h=Math.ceil(n/512);this.G=G;this.mesh=upMesh(G,m);this.d=new Float32Array(512*h*2*4);this.fill(m.P,m.N);this.pts=G.tex({w:512,h:h*2,data:this.d,fmt:'rgba32f',filter:'nearest'});this.lm=G.target(512,h,{fmt:'rgba16f',filter:'nearest'})}
  fill(P,N){const d=this.d,o=512*this.h*4;for(let i=0;i<this.n;i++){d[4*i]=P[3*i];d[4*i+1]=P[3*i+1];d[4*i+2]=P[3*i+2];d[4*i+3]=1;d[o+4*i]=N[4*i]/127;d[o+4*i+1]=N[4*i+1]/127;d[o+4*i+2]=N[4*i+2]/127}}
  put(P,N){this.fill(P,N);this.G.up(this.pts,this.d);this.G.put(this.mesh,0,P);this.G.put(this.mesh,1,N)}
  /** same shape, own light */
  inst(){const q=Object.create(Prop.prototype);Object.assign(q,this);q.lit=0;q.lm=this.G.target(512,this.h,{fmt:'rgba16f',filter:'nearest'});return q}}
export const upMesh=(G,m)=>G.mesh({0:{data:m.P,size:3},1:{data:m.N,size:3,norm:true,stride:4},2:{data:m.U,size:2},3:{data:m.A,size:2,stride:4}},m.I);
/** a slab with rounded edges, uv in cm; m: material byte */
export function rbox(w,h,d,r=.1,m=0,seg=4,at=[0,0,0]){const P=[],N=[],U=[],A=[],I=[];const hx=w/2-r,hy=h/2-r,hz=d/2-r;const F=[[[1,0,0],[0,0,-1],[0,1,0],hz,hy,hx],[[-1,0,0],[0,0,1],[0,1,0],hz,hy,hx],[[0,1,0],[1,0,0],[0,0,-1],hx,hz,hy],[[0,-1,0],[1,0,0],[0,0,1],hx,hz,hy],[[0,0,1],[1,0,0],[0,1,0],hx,hy,hz],[[0,0,-1],[-1,0,0],[0,1,0],hx,hy,hz]];
  const T=[];for(let i=0;i<=seg;i++)T.push([-1,-Math.tan((1-i/seg)*Math.PI/4)]);for(let i=0;i<=seg;i++)T.push([1,Math.tan(i/seg*Math.PI/4)]);const n=T.length;
  for(const[nn,u,v,a,b,c]of F){const o=P.length/3;for(const[sv,tv]of T)for(const[su,tu]of T){const q=[0,1,2].map(k=>nn[k]+u[k]*tu+v[k]*tv),l=Math.hypot(...q),e=q.map(x=>x/l),core=[0,1,2].map(k=>nn[k]*c+u[k]*su*a+v[k]*sv*b);const p=core.map((x,k)=>x+e[k]*r+at[k]);P.push(...p);N.push(...e.map(x=>Math.round(x*127)),0);U.push(su*a+tu*r+u[0]*0,sv*b+tv*r);A.push(m,255,0,0)}
    for(let j=0;j<n-1;j++)for(let i=0;i<n-1;i++){const x=o+j*n+i;I.push(x,x+1,x+n+1,x,x+n+1,x+n)}}
  return{P:new Float32Array(P),N:new Int8Array(N),U:new Float32Array(U),A:new Uint8Array(A),I:new Uint32Array(I)}}
export function join(...L){let n=0,m=0;for(const a of L){n+=a.P.length/3;m+=a.I.length}const o={P:new Float32Array(n*3),N:new Int8Array(n*4),U:new Float32Array(n*2),A:new Uint8Array(n*4),I:new Uint32Array(m)};let v=0,q=0;for(const a of L){o.P.set(a.P,v*3);o.N.set(a.N,v*4);o.U.set(a.U,v*2);o.A.set(a.A,v*4);for(let i=0;i<a.I.length;i++)o.I[q+i]=a.I[i]+v;v+=a.P.length/3;q+=a.I.length}return o}
