// the real camera of every shot
export const lerp=(a,b,t)=>a+(b-a)*t,clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x);};
export function rot(q){const [x,y,z,w]=q;return new Float32Array([1-2*(y*y+z*z),2*(x*y+z*w),2*(x*z-y*w),2*(x*y-z*w),1-2*(x*x+z*z),2*(y*z+x*w),2*(x*z+y*w),2*(y*z-x*w),1-2*(x*x+y*y)]);}
export const mk=(p,q,lens)=>({p:[...p],R:rot(q),tx:18/lens,q,lens});
// from a list of [x y z qx qy qz qw lens] starting at film frame f0
export function along(L,f0,f){const t=clamp(f-f0,0,L.length-1),i=Math.max(0,Math.min(L.length-2,Math.floor(t))),k=t-i,a=L[i],b=L[i+1]||a;let s=0;for(let j=3;j<7;j++)s+=a[j]*b[j];s=s<0?-1:1;const q=[3,4,5,6].map(j=>a[j]*(1-k)+b[j]*s*k),n=Math.hypot(...q);return mk([0,1,2].map(j=>lerp(a[j],b[j],k)),q.map(v=>v/n),lerp(a[7],b[7],k));}
export const look=(p,l,lens)=>{const d=l.map((v,i)=>p[i]-v),n=Math.hypot(...d),z=d.map(v=>v/n);let x=[-z[1],z[0],0];const m=Math.hypot(...x);x=x.map(v=>v/m);const y=[z[1]*x[2]-z[2]*x[1],z[2]*x[0]-z[0]*x[2],z[0]*x[1]-z[1]*x[0]];return {p:[...p],R:new Float32Array([...x,...y,...z]),tx:18/lens,lens};};
export const move=(c,dx,dy,dz=0)=>({...c,p:[0,1,2].map(i=>c.p[i]+c.R[i]*dx+c.R[3+i]*dy-c.R[6+i]*dz)});
export const toWorld=(c,v)=>[0,1,2].map(i=>c.R[i]*v[0]+c.R[3+i]*v[1]+c.R[6+i]*v[2]);
// a world point in the frame of a camera: x and y in tangents, z the distance ahead
export const see=(c,P)=>{const d=P.map((v,i)=>v-c.p[i]),l=[0,1,2].map(k=>d[0]*c.R[k*3]+d[1]*c.R[k*3+1]+d[2]*c.R[k*3+2]);return [l[0]/-l[2],l[1]/-l[2],-l[2]];};
