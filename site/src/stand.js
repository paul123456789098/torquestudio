// nine thousand seats, each on its own spring
import data from './seats.json';
export const NX=146,NY=62,{xs,ys,zs}=data;
const N=NX*NY,un=a=>{const o=new Uint8Array(N);let i=0,v=0;for(const c of a){if(v)o.fill(1,i,i+c);i+=c;v^=1;}return o;};
export const NUM=data.n.map(un),NUMP=data.p.map(un),OFF=new Uint8Array(N);
let rs=9;const rnd=()=>{rs=(rs*1664525+1013904223)>>>0;return rs/4294967296;};
export const J=new Float32Array(N).map(rnd),J2=new Float32Array(N).map(rnd);
// letters set in seats: wide cells, so the type is stretched a little
let cv;
export function letters(t,{size=54,asp=1.1,dx=0,dy=0,maxW=134,cols=NX}={}){const S=6;cv||=document.createElement('canvas');cv.width=NX*S;cv.height=NY*S;const c=cv.getContext('2d',{willReadFrequently:true});c.fillStyle='#000';c.fillRect(0,0,cv.width,cv.height);if(t){c.fillStyle='#fff';c.textBaseline='alphabetic';let z=size;c.font=`700 ${z*S}px "Barlow Condensed"`;let m=c.measureText(t),w=m.width*asp/S;if(w>maxW){z*=maxW/w;c.font=`700 ${z*S}px "Barlow Condensed"`;m=c.measureText(t);}c.save();c.translate((NX/2+dx)*S-m.width*asp/2,(NY/2+dy)*S+(m.actualBoundingBoxAscent-m.actualBoundingBoxDescent)/2);c.scale(asp,1);c.fillText(t,0,0);c.restore();}
 const d=c.getImageData(0,0,cv.width,cv.height).data,o=new Uint8Array(N);for(let r=0;r<NY;r++)for(let x=0;x<NX;x++){let s=0;const y0=(NY-1-r)*S;for(let a=0;a<S;a++)for(let b=0;b<S;b++)s+=d[((y0+a)*cv.width+x*S+b)*4];o[r*NX+x]=s>S*S*128?1:0;}return o;}
export class Stand{
 constructor(){this.a=new Float32Array(N);this.v=new Float32Array(N);this.T=new Uint8Array(N);this.hot=new Float32Array(N);this.moving=true;this.p=null;}
 set(b){this.a.set(b);this.v.fill(0);this.T.set(b);this.hot.fill(0);}
 // from: state before, to: state after, w: how far the front has run, D: when it reaches a seat
 front(from,to,w,D){const T=this.T;for(let i=0;i<N;i++)T[i]=w>D[i]?to[i]:from[i];}
 // the visitor's hand over the rows
 touch(x,row,r,k=.34){const r0=Math.max(0,Math.floor(row-r)),r1=Math.min(NY-1,Math.ceil(row+r));for(let q=r0;q<=r1;q++)for(let c=0;c<NX;c++){const e=(xs[c]-x)/.86,f=q-row;if(e*e+f*f<r*r)this.hot[q*NX+c]=k*(.7+.6*J[q*NX+c]);}}
 step(dt){const {a,v,T,hot}=this;let mv=false;const n=Math.max(1,Math.ceil(dt/.008)),h=Math.min(dt,.05)/n;for(let i=0;i<N;i++){let t=T[i];if(hot[i]>0){hot[i]-=dt;t=1-t;mv=true;}const e=t-a[i];if(e>.0015||e<-.0015||v[i]>.02||v[i]<-.02){mv=true;const k=260+140*J[i],c=19+7*J2[i];let x=a[i],y=v[i];for(let s=0;s<n;s++){y+=((t-x)*k-y*c)*h;x+=y*h;if(x>1){x=1;y*=-.28;}else if(x<0){x=0;y*=-.22;}}a[i]=x;v[i]=y;}else if(a[i]!==t){a[i]=t;v[i]=0;mv=true;}}this.moving=mv;return mv;}
}
// orders in which the rows turn
const X=(c)=>(xs[c]-xs[0])/(xs[NX-1]-xs[0]);
export const ORDER={right:mk((c,r)=>X(c)*.80),left:mk((c,r)=>(1-X(c))*.80),out:mk((c,r)=>Math.abs(X(c)-.5)*1.6),rain:mk((c,r,j)=>j*.80),down:mk((c,r)=>(1-r/(NY-1))*.80),up:mk((c,r)=>r/(NY-1)*.80),ring:mk((c,r)=>Math.min(1,Math.hypot((X(c)-.5)*1.7,(r/(NY-1)-.5)*1.0))*.80)};
function mk(f){const o=new Float32Array(N);for(let r=0;r<NY;r++)for(let c=0;c<NX;c++)o[r*NX+c]=.02+f(c,r,J2[r*NX+c])+J[r*NX+c]*.16;return o;}
// where a line of sight meets the rows
export function hit(o,d){const y0=ys[0],y1=ys[NY-1],z0=zs[0]+.55,z1=zs[NY-1]+.55,ny=-(z1-z0),nz=y1-y0;const k=((y0-o[1])*ny+(z0-o[2])*nz)/(d[1]*ny+d[2]*nz);if(!(k>0))return null;const y=o[1]+d[1]*k,x=o[0]+d[0]*k;return [x,(y-y0)/(y1-y0)*(NY-1),o[2]+d[2]*k,y];}
