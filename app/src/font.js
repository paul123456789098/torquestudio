import GL from './glyphs.json';
const cache={};
function flat(font,ch,q=1){const k=font+ch+q;if(cache[k])return cache[k];const F=GL[font];const g=F.g[ch]||F.g[' '];const t=g[1]?g[1].split(' '):[];const C=[];let cur=null,x=0,y=0,i=0;const N=()=>+t[i++];
 while(i<t.length){const op=t[i++];if(op==='M'){cur=[];C.push(cur);x=N();y=N();cur.push([x,y]);}else if(op==='L'){x=N();y=N();cur.push([x,y]);}
  else if(op==='Q'){const a=N(),b=N(),c=N(),d=N();for(let s=1;s<=8*q;s++){const u=s/(8*q),v=1-u;cur.push([v*v*x+2*u*v*a+u*u*c,v*v*y+2*u*v*b+u*u*d]);}x=c;y=d;}
  else if(op==='C'){const a=N(),b=N(),c=N(),d=N(),e=N(),f=N();for(let s=1;s<=10*q;s++){const u=s/(10*q),v=1-u;cur.push([v*v*v*x+3*v*v*u*a+3*v*u*u*c+u*u*u*e,v*v*v*y+3*v*v*u*b+3*v*u*u*d+u*u*u*f]);}x=e;y=f;}}
 return cache[k]={w:g[0],C};}
// contours of a string, page coordinates (y down), baseline at y
export function textPath(str,{font='c7',size=100,x=0,y=0,align='center',track=0}={}){const F=GL[font];const s=size/F.u;const q=size>260?4:size>140?2:1;let w=0;const pos=[];for(let i=0;i<str.length;i++){const g=flat(font,str[i],q);pos.push(w);w+=g.w*s+track;const k=F.k[str[i]+str[i+1]];if(k)w+=k*s;}w-=track;
 const x0=x-(align==='center'?w/2:align==='right'?w:0);const out=[];const boxes=[];for(let i=0;i<str.length;i++){const g=flat(font,str[i],q);for(const c of g.C)out.push(c.map(p=>[x0+pos[i]+p[0]*s,y-p[1]*s]));boxes.push([x0+pos[i],g.w*s]);}
 out.width=w;out.x0=x0;out.boxes=boxes;return out;}
export const fontCap=(font,size)=>GL[font].cap/GL[font].u*size;
export function rrPath(x,y,w,h,r){r=Math.min(r,w/2,h/2);const p=[];const q=Math.max(4,Math.ceil(r));for(const [cx,cy,a] of [[x+w-r,y+r,-90],[x+w-r,y+h-r,0],[x+r,y+h-r,90],[x+r,y+r,180]])for(let i=0;i<=q;i++){const t=(a+90*i/q)*Math.PI/180;p.push([cx+Math.cos(t)*r,cy+Math.sin(t)*r]);}return [p];}
export function circPath(x,y,r,n=0){n=n||Math.max(16,Math.ceil(r*2));const p=[];for(let i=0;i<n;i++){const t=i/n*2*Math.PI;p.push([x+Math.cos(t)*r,y+Math.sin(t)*r]);}return [p];}
// a thick smooth line through points
export function strokePath(pts,w){const L=[],R=[];const n=pts.length;for(let i=0;i<n;i++){const a=pts[Math.max(0,i-1)],b=pts[Math.min(n-1,i+1)];let dx=b[0]-a[0],dy=b[1]-a[1];const l=Math.hypot(dx,dy)||1;dx/=l;dy/=l;L.push([pts[i][0]-dy*w/2,pts[i][1]+dx*w/2]);R.push([pts[i][0]+dy*w/2,pts[i][1]-dx*w/2]);}
 const cap=(p,q,m)=>{const o=[];const a0=Math.atan2(p[1]-m[1],p[0]-m[0]);for(let i=1;i<8;i++){const t=a0-i/8*Math.PI;o.push([m[0]+Math.cos(t)*w/2,m[1]+Math.sin(t)*w/2]);}return o;};
 return [[...L,...cap(L[n-1],R[n-1],pts[n-1]),...R.reverse(),...cap(R[R.length-1],L[0],pts[0])]];}
export function area(c){let a=0;for(let i=0;i<c.length;i++){const p=c[i],q=c[(i+1)%c.length];a+=p[0]*q[1]-q[0]*p[1];}return a/2;}
