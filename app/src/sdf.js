// shapes (contours, page coords) -> signed distance (design px, minus = inside) and id of the nearest shape.
// Exact distances in a narrow band around every outline; further away the nearest outline point is carried outwards.
export function sdfOf(shapes,W,H,ds,x0,y0){ // shapes:[{id,c:[contours]}]; texel centre (i+.5)/ds + x0
 const N=W*H;const D=new Float32Array(N).fill(1e9),L=new Uint8Array(N),X=new Float32Array(N).fill(-1e5),Y=new Float32Array(N).fill(-1e5);
 const cv=new OffscreenCanvas(W,H),cx=cv.getContext('2d',{willReadFrequently:true});
 for(const s of shapes){cx.fillStyle=`rgb(${s.id*6},0,0)`;const P=new Path2D();for(const c of s.c){c.forEach((p,i)=>{const X=(p[0]-x0)*ds,Y=(p[1]-y0)*ds;i?P.lineTo(X,Y):P.moveTo(X,Y);});P.closePath();}cx.fill(P,s.eo?'evenodd':'nonzero');}
 const im=cx.getImageData(0,0,W,H).data;const B=2.2;
 // an outline that runs inside its own shape (overlapping strokes) is not an edge
 const own=(x,y,id)=>{x=Math.round(x);y=Math.round(y);if(x<0||y<0||x>=W||y>=H)return false;const o=(y*W+x)*4;return im[o+3]===255&&im[o]===id*6;};
 for(const s of shapes)for(const c of s.c){const n=c.length;for(let i=0;i<n;i++){const a=c[i],b=c[(i+1)%n];const ax=(a[0]-x0)*ds-.5,ay=(a[1]-y0)*ds-.5,bx=(b[0]-x0)*ds-.5,by=(b[1]-y0)*ds-.5;const dx=bx-ax,dy=by-ay,ll=dx*dx+dy*dy;if(ll<1e-9)continue;
   const steps=Math.max(1,Math.ceil(Math.max(Math.abs(dx),Math.abs(dy))/24)),ln=Math.sqrt(ll),ox=-dy/ln*1.7,oy=dx/ln*1.7;for(let q=0;q<steps;q++){const px=ax+dx*q/steps,py=ay+dy*q/steps,qx=ax+dx*(q+1)/steps,qy=ay+dy*(q+1)/steps;if(own(ax+(bx-ax)*(q+.5)/steps+ox,ay+(by-ay)*(q+.5)/steps+oy,s.id)&&own(ax+(bx-ax)*(q+.5)/steps-ox,ay+(by-ay)*(q+.5)/steps-oy,s.id))continue;
    const X0=Math.max(0,Math.ceil(Math.min(px,qx)-B)),X1=Math.min(W-1,Math.floor(Math.max(px,qx)+B)),Y0=Math.max(0,Math.ceil(Math.min(py,qy)-B)),Y1=Math.min(H-1,Math.floor(Math.max(py,qy)+B));
    for(let y=Y0;y<=Y1;y++)for(let x=X0;x<=X1;x++){let t=((x-ax)*dx+(y-ay)*dy)/ll;t=t<0?0:t>1?1:t;const ex=x-ax-dx*t,ey=y-ay-dy*t;const e=ex*ex+ey*ey;const o=y*W+x;if(e<D[o]){D[o]=e;L[o]=s.id;X[o]=ax+dx*t;Y[o]=ay+dy*t;}}}}}
 // carry the nearest point of the outline over the whole field
 const t=(o,q,x,y)=>{const dx=x-X[q],dy=y-Y[q],e=dx*dx+dy*dy;if(e<D[o]){D[o]=e;X[o]=X[q];Y[o]=Y[q];L[o]=L[q];}};
 for(let y=0;y<H;y++){let o=y*W;for(let x=0;x<W;x++,o++){if(D[o]<4)continue;if(x)t(o,o-1,x,y);if(y){t(o,o-W,x,y);if(x)t(o,o-W-1,x,y);if(x<W-1)t(o,o-W+1,x,y);}}o=y*W+W-2;for(let x=W-2;x>=0;x--,o--)if(D[o]>=4)t(o,o+1,x,y);}
 for(let y=H-1;y>=0;y--){let o=y*W+W-1;for(let x=W-1;x>=0;x--,o--){if(D[o]<4)continue;if(x<W-1)t(o,o+1,x,y);if(y<H-1){t(o,o+W,x,y);if(x<W-1)t(o,o+W+1,x,y);if(x)t(o,o+W-1,x,y);}}o=y*W+1;for(let x=1;x<W;x++,o++)if(D[o]>=4)t(o,o-1,x,y);}
 const S=new Float32Array(N);for(let i=0;i<N;i++){const d=Math.sqrt(D[i])/ds;const a=im[i*4+3];S[i]=a>127?-Math.min(d,60):Math.min(d,90);if(a===255){const r=im[i*4];if(r%6===0)L[i]=r/6;}}
 return {S,L};}
const fb=new Float32Array(1),ib=new Int32Array(fb.buffer);
export function toHalf(x){fb[0]=x;const b=ib[0];const s=(b>>16)&0x8000;const e=((b>>23)&255)-112;const m=b&0x7fffff;if(e<=0)return s;if(e>30)return s|0x7bff;return s|(e<<10)|(m>>13);}
export function packRG(a,b){const o=new Uint16Array(a.length*2);const n9=toHalf(90);for(let i=0;i<a.length;i++){o[i*2]=toHalf(a[i]);o[i*2+1]=b?toHalf(b[i]):n9;}return o;}
