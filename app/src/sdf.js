// shapes (contours, page coords) -> signed distance (design px, minus = inside) and id of the nearest shape.
// Exact distances in a narrow band around every outline, a distance transform further away.
const INF=1e12;
function pass(d,lab,n,stride,count,step,f,v,z,l){for(let c=0;c<count;c++){const o=c*step;for(let i=0;i<n;i++){f[i]=d[o+i*stride];l[i]=lab[o+i*stride];}
 let k=0;v[0]=0;z[0]=-INF;z[1]=INF;for(let q=1;q<n;q++){let s;do{const r=v[k];s=(f[q]-f[r]+q*q-r*r)/(q-r)*.5;}while(s<=z[k]&&--k>-1);k++;v[k]=q;z[k]=s;z[k+1]=INF;}
 for(let q=0,j=0;q<n;q++){while(z[j+1]<q)j++;const r=v[j];d[o+q*stride]=f[r]+(q-r)*(q-r);lab[o+q*stride]=l[r];}}}
export function sdfOf(shapes,W,H,ds,x0,y0){ // shapes:[{id,c:[contours]}]; texel centre (i+.5)/ds + x0
 const N=W*H;const D=new Float32Array(N).fill(INF),L=new Uint8Array(N);
 const cv=new OffscreenCanvas(W,H),cx=cv.getContext('2d',{willReadFrequently:true});
 for(const s of shapes){cx.fillStyle=`rgb(${s.id*6},0,0)`;const P=new Path2D();for(const c of s.c){c.forEach((p,i)=>{const X=(p[0]-x0)*ds,Y=(p[1]-y0)*ds;i?P.lineTo(X,Y):P.moveTo(X,Y);});P.closePath();}cx.fill(P,s.eo?'evenodd':'nonzero');}
 const im=cx.getImageData(0,0,W,H).data;const B=2.2;
 for(const s of shapes)for(const c of s.c){const n=c.length;for(let i=0;i<n;i++){const a=c[i],b=c[(i+1)%n];const ax=(a[0]-x0)*ds-.5,ay=(a[1]-y0)*ds-.5,bx=(b[0]-x0)*ds-.5,by=(b[1]-y0)*ds-.5;const dx=bx-ax,dy=by-ay,ll=dx*dx+dy*dy;if(ll<1e-9)continue;
   const steps=Math.max(1,Math.ceil(Math.max(Math.abs(dx),Math.abs(dy))/24));for(let q=0;q<steps;q++){const px=ax+dx*q/steps,py=ay+dy*q/steps,qx=ax+dx*(q+1)/steps,qy=ay+dy*(q+1)/steps;
    const X0=Math.max(0,Math.ceil(Math.min(px,qx)-B)),X1=Math.min(W-1,Math.floor(Math.max(px,qx)+B)),Y0=Math.max(0,Math.ceil(Math.min(py,qy)-B)),Y1=Math.min(H-1,Math.floor(Math.max(py,qy)+B));
    for(let y=Y0;y<=Y1;y++)for(let x=X0;x<=X1;x++){let t=((x-ax)*dx+(y-ay)*dy)/ll;t=t<0?0:t>1?1:t;const ex=x-ax-dx*t,ey=y-ay-dy*t;const e=ex*ex+ey*ey;const o=y*W+x;if(e<D[o]){D[o]=e;L[o]=s.id;}}}}}
 const m=Math.max(W,H);const f=new Float64Array(m),v=new Int32Array(m),z=new Float64Array(m+1),l=new Uint8Array(m);
 pass(D,L,H,W,W,1,f,v,z,l);pass(D,L,W,1,H,W,f,v,z,l);
 const S=new Float32Array(N);for(let i=0;i<N;i++){const d=Math.sqrt(D[i])/ds;const a=im[i*4+3];S[i]=a>127?-Math.min(d,60):Math.min(d,90);if(a===255){const r=im[i*4];if(r%6===0)L[i]=r/6;}}
 return {S,L};}
const fb=new Float32Array(1),ib=new Int32Array(fb.buffer);
export function toHalf(x){fb[0]=x;const b=ib[0];const s=(b>>16)&0x8000;const e=((b>>23)&255)-112;const m=b&0x7fffff;if(e<=0)return s;if(e>30)return s|0x7bff;return s|(e<<10)|(m>>13);}
export function packRG(a,b){const o=new Uint16Array(a.length*2);const n9=toHalf(90);for(let i=0;i<a.length;i++){o[i*2]=toHalf(a[i]);o[i*2+1]=b?toHalf(b[i]):n9;}return o;}
