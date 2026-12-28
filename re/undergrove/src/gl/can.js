import {THREE,rnd,lerp,clamp} from './core.js';
import P from './can_profile.json';
export const H=P.H, RAD=P.R, T=.26;
/* a swept part of the body: outside, inside and the two cut edges. a0,a1 in degrees, 0 = toward the viewer (+z), 90 = +x */
function normals2(p){ const n=[]; for(let i=0;i<p.length;i++){ const a=p[Math.max(0,i-1)],b=p[Math.min(p.length-1,i+1)]; const dx=b[0]-a[0],dy=b[1]-a[1],l=Math.hypot(dx,dy)||1; n.push([dy/l,-dx/l]); } return n; }
export function sweep(prof,a0,a1,seg,flip=false,uvAll=true){
  const N=prof.length,n2=normals2(prof),pos=new Float32Array((seg+1)*N*3),nor=new Float32Array(pos.length),uv=new Float32Array((seg+1)*N*2),tan=new Float32Array((seg+1)*N*4),ix=[]; const s=flip?-1:1; let k=0;
  for(let j=0;j<=seg;j++){ const th=lerp(a0,a1,j/seg)*Math.PI/180,sn=Math.sin(th),cs=Math.cos(th);
    for(let i=0;i<N;i++,k++){ const [r,y]=prof[i],[nr,ny]=n2[i]; pos.set([r*sn,y,r*cs],k*3); nor.set([nr*sn*s,ny*s,nr*cs*s],k*3); uv.set([.5+th/(2*Math.PI),y/H],k*2); tan.set([cs,0,-sn,1],k*4);
      if(j<seg&&i<N-1){ const a=k,b=k+1,c=k+N,d=k+N+1; flip?ix.push(a,b,c,b,d,c):ix.push(a,c,b,b,c,d); } } }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('uv',new THREE.BufferAttribute(uv,2)); g.setAttribute('tangent',new THREE.BufferAttribute(tan,4)); g.setIndex(k>65535?new THREE.BufferAttribute(new Uint32Array(ix),1):ix); return g;
}
export const inner=prof=>{const n=normals2(prof);return prof.map((p,i)=>[Math.max(0,p[0]-n[i][0]*T),p[1]-n[i][1]*T])};
export function edge(prof,deg){ /* the flat strip between outside and inside at a cut */
  const q=inner(prof),N=prof.length,pos=[],nor=[],ix=[],th=deg*Math.PI/180,sn=Math.sin(th),cs=Math.cos(th),nz=[cs,0,-sn],s=Math.abs(deg)===90?1:-1; const nn=deg>0?[-cs,0,sn]:[cs,0,-sn];
  for(let i=0;i<N;i++){ for(const p of[prof[i],q[i]]){ pos.push(p[0]*sn,p[1],p[0]*cs); nor.push(0,0,1);} if(i<N-1){const a=i*2; ix.push(a,a+1,a+2,a+1,a+3,a+2);} }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3)); g.setAttribute('uv',new THREE.Float32BufferAttribute(new Float32Array(N*4),2)); g.setIndex(ix); return g;
}
/* skip: take every n-th point of the profile, for cans that stand further away */
export function bodyParts(seg=96,skip=1){
  const o=P.outer.filter((p,j,a)=>j%skip===0||j===a.length-1), i=inner(o), wall=o;
  return { frontOut:sweep(wall,-90,90,seg), frontIn:sweep(i,-90,90,seg>>1,true), backOut:sweep(wall,90,270,seg), backIn:sweep(i,90,270,seg,true), edgeL:edge(o,-90), edgeR:edge(o,90),
    seam:sweep(P.seam,-180,180,seg*2), ring:sweep(P.ring,-180,180,seg*2) };
}
/* a cheaper rim for the cans that stand further away */
export const rimLite=()=>{ const th=(a,n)=>a.filter((_,i)=>i%n===0||i===a.length-1); return { seam:sweep(th(P.seam,2),-180,180,72), ring:sweep(th(P.ring,3),-180,180,72) }; };
/* the long can you travel through: same shoulder, same base, more wall between them */
export function longParts(add){ const o=P.outer.map(([r,y])=>[r,y>90?y:y-add]), i=inner(o); return { wall:sweep(i,90,270,96,true), edgeL:edge(o,-90), edgeR:edge(o,90) }; }
export const profile=P;
