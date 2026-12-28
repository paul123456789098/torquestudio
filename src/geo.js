// paper bodies: unpack outlines, triangulate the sheets, in-plane distance fields. Runs inside a worker.
import earcut from 'earcut';
export const PAGES=52,TP=.05,TB=.24,NL=270;
/** the five books every organ is cut from: y, thickness, board?, book */
export const LEVELS=(()=>{const L=[];let y=0;for(let b=0;b<5;b++)for(let i=0;i<PAGES+2;i++){const bd=i===0||i===PAGES+1,t=bd?TB:TP;L.push({y,t,bd:bd?1:0,b,i});y+=t}L.H=y;return L})();
export async function inflate(bytes){const s=new Blob([bytes]).stream().pipeThrough(new DecompressionStream('deflate-raw'));return new Uint8Array(await new Response(s).arrayBuffer())}
export async function organ(bytes){const n=new DataView(bytes.buffer,bytes.byteOffset).getUint32(0,true);const has=bytes.length>n+4;const[a,b]=await Promise.all([inflate(bytes.subarray(4,4+n)),has?inflate(bytes.subarray(4+n)):null]);return{solid:unpack(a),print:b?unpack(b):null}}
export function unpack(raw){const dv=new DataView(raw.buffer,raw.byteOffset,raw.byteLength),nh=dv.getUint32(0,true),n=dv.getUint32(4,true);let o=8;const head=new Uint16Array(nh);for(let i=0;i<nh;i++,o+=2)head[i]=dv.getUint16(o,true);
  const lo=o,hi=o+2*n,g=i=>{const w=raw[lo+i]|(raw[hi+i]<<8);return w>32767?w-65536:w},levels=[];let h=0,p=0;
  while(h<nh){const no=head[h++],nn=head[h++],rings=[];for(let r=0;r<no+nn;r++){const len=head[h++];let x=0,z=0;const P=new Float32Array(len*2);for(let i=0;i<len;i++){x+=g(p+i);z+=g(n+p+i);P[2*i]=x/500;P[2*i+1]=z/500}p+=len;rings.push(P)}levels.push({outer:rings.slice(0,no),holes:rings.slice(no)})}
  return levels}
const inside=(P,x,y)=>{let c=false;for(let i=0,j=P.length-2;i<P.length;j=i,i+=2){const yi=P[i+1],yj=P[j+1];if((yi>y)!==(yj>y)&&x<(P[j]-P[i])*(y-yi)/(yj-yi)+P[i])c=!c}return c};
/** no edge longer than m, so that light sampled at the points keeps its detail */
function fine(P,m=.32){const n=P.length/2,o=[];for(let i=0;i<n;i++){const j=(i+1)%n,x=P[2*i],y=P[2*i+1],dx=P[2*j]-x,dy=P[2*j+1]-y,k=Math.ceil(Math.hypot(dx,dy)/m);for(let q=0;q<k;q++)o.push(x+dx*q/k,y+dy*q/k)}return new Float32Array(o)}
export const PW=512;
/** pts: outline points (x,z,angle of the normal,level) for the light pass.
 *  V: x,z,u,code | code=level*8+part, part 0 top,1 bottom,2 side low,3 side high; ID: outline point */
export function build(levels){let np=0,nc=0,nt=0;const caps=[];
  levels.forEach((L,l)=>{const O=L.outer.map(r=>fine(r)),H=L.holes.map(r=>fine(r)),used=H.map(()=>false);O.forEach(o=>{const hs=[];H.forEach((h,k)=>{if(!used[k]&&inside(o,h[0],h[1])){used[k]=true;hs.push(h)}});
      const all=[o,...hs],flat=[],hi=[];all.forEach((r,q)=>{if(q)hi.push(flat.length/2);for(const v of r)flat.push(v)});const T=earcut(flat,hi,2);caps.push({l,all,flat,T});np+=flat.length/2;nt+=T.length})});
  const ph=Math.max(1,Math.ceil(np/PW)),pts=new Float32Array(PW*ph*4).fill(-1),nv=np*4+caps.reduce((s,c)=>s+c.all.length*2,0),V=new Float32Array(nv*4),ID=new Uint32Array(nv),Is=[],Ic=[];const IS=new Uint32Array(np*6),IC=new Uint32Array(nt*2);let v=0,a=0,b=0,pi=0;
  const order=caps.slice().reverse(),RG=new Int32Array(levels.length*6).fill(-1); // top sheets first; RG: per level first/end of sides, faces, points
  for(const c of order){const n=c.flat.length/2,code=c.l*8,p0=pi;const base=v,g=c.l*6;if(RG[g]<0){RG[g]=a;RG[g+2]=b;RG[g+4]=pi}
    for(let s=0;s<2;s++)for(let i=0;i<n;i++,v++){V[4*v]=c.flat[2*i];V[4*v+1]=c.flat[2*i+1];V[4*v+3]=code+s;ID[v]=p0+i}
    const T=c.T;for(let i=0;i<T.length;i+=3){const x=T[i],y=T[i+1],z=T[i+2],ax=c.flat[2*x],az=c.flat[2*x+1],k=(c.flat[2*y]-ax)*(c.flat[2*z+1]-az)-(c.flat[2*z]-ax)*(c.flat[2*y+1]-az),f=k<0;
      IC[b++]=base+x;IC[b++]=base+(f?y:z);IC[b++]=base+(f?z:y);IC[b++]=base+n+x;IC[b++]=base+n+(f?z:y);IC[b++]=base+n+(f?y:z)}
    let first=true;for(const r of c.all){const m=r.length/2;let u=0,A=0;const N=new Float32Array(m*2),sb=v,q0=pi;
      for(let i=0;i<m;i++){const j=(i+1)%m,dx=r[2*j]-r[2*i],dz=r[2*j+1]-r[2*i+1],w=Math.hypot(dx,dz)||1;N[2*i]+=dz/w;N[2*i+1]-=dx/w;N[2*j]+=dz/w;N[2*j+1]-=dx/w;A+=r[2*i]*r[2*j+1]-r[2*j]*r[2*i+1]}
      const sg=(A>0?1:-1)*(first?1:-1);first=false;
      for(let i=0;i<=m;i++){const w=i%m;if(i<m){pts[4*pi]=r[2*i];pts[4*pi+1]=r[2*i+1];pts[4*pi+2]=Math.atan2(N[2*i+1]*sg,N[2*i]*sg);pts[4*pi+3]=c.l;pi++}
        for(let s=0;s<2;s++,v++){V[4*v]=r[2*w];V[4*v+1]=r[2*w+1];V[4*v+2]=u;V[4*v+3]=code+2+s;ID[v]=q0+w}
        const j=(w+1)%m;u+=Math.hypot(r[2*j]-r[2*w],r[2*j+1]-r[2*w+1])}
      for(let i=0;i<m;i++){const x=sb+2*i,y=x+2;if(sg>0){IS[a++]=x;IS[a++]=x+1;IS[a++]=y;IS[a++]=y;IS[a++]=x+1;IS[a++]=y+1}else{IS[a++]=x;IS[a++]=y;IS[a++]=x+1;IS[a++]=y;IS[a++]=y+1;IS[a++]=x+1}}}RG[g+1]=a;RG[g+3]=b;RG[g+5]=pi}
  return{V,ID,IS:IS.subarray(0,a),IC:IC.subarray(0,b),pts,np,ph,RG}}
/** exact in-plane signed distance, cm, negative inside, on an SxS grid of half-size R, one slice per level */
export function fields(levels,S,R,range){const out=new Float32Array(S*S*levels.length),px=2*R/S,W=S*2,INF=1e12;
  const cx=new OffscreenCanvas(W,W).getContext('2d',{willReadFrequently:true}),f=new Float64Array(W),vv=new Int32Array(W),z=new Float64Array(W+1);
  const line=(g,o,st)=>{for(let i=0;i<W;i++)f[i]=g[o+i*st];let k=0;vv[0]=0;z[0]=-INF;z[1]=INF;for(let q=1;q<W;q++){let s=((f[q]+q*q)-(f[vv[k]]+vv[k]*vv[k]))/(2*q-2*vv[k]);while(s<=z[k]){k--;s=((f[q]+q*q)-(f[vv[k]]+vv[k]*vv[k]))/(2*q-2*vv[k])}k++;vv[k]=q;z[k]=s;z[k+1]=INF}k=0;for(let q=0;q<W;q++){while(z[k+1]<q)k++;const t=q-vv[k];g[o+q*st]=t*t+f[vv[k]]}};
  const edt=g=>{for(let x=0;x<W;x++)line(g,x,W);for(let y=0;y<W;y++)line(g,y*W,1)};
  const A=new Float64Array(W*W),B=new Float64Array(W*W);
  levels.forEach((L,l)=>{const at=l*S*S;if(!L.outer.length){out.fill(range,at,at+S*S);return}
    cx.clearRect(0,0,W,W);cx.fillStyle='#fff';cx.beginPath();for(const r of[...L.outer,...L.holes]){for(let i=0;i<r.length;i+=2){const x=(r[i]+R)/px*2,y=(r[i+1]+R)/px*2;i?cx.lineTo(x,y):cx.moveTo(x,y)}cx.closePath()}cx.fill('evenodd');
    const im=cx.getImageData(0,0,W,W).data;for(let i=0;i<W*W;i++){const a=im[4*i+3]/255;A[i]=a>=1?0:a<=0?INF:Math.pow(Math.max(0,.5-a),2);B[i]=a<=0?0:a>=1?INF:Math.pow(Math.max(0,a-.5),2)}
    edt(A);edt(B);for(let y=0;y<S;y++)for(let x=0;x<S;x++){let s=0;for(let k=0;k<4;k++){const i=(2*y+(k>>1))*W+2*x+(k&1);s+=Math.sqrt(A[i])-Math.sqrt(B[i])}out[at+y*S+x]=Math.max(-range,Math.min(range,s/8*px))}});
  return out}
