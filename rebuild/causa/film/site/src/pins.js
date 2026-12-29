// words that live inside the film: a page element is laid on a plane of the world and follows the camera
import {clamp} from './mat.js'; import {AR,PT} from './reel.js';
export const m2=(L,x,y,z)=>L.point(x,y,z);
export function lay(el,L,O,U,V,k){ // O: top left corner, U and V: directions of the page's x and y, k metres per px
  const m=L.now,c=L.crop,w=L.w,h=L.h; const X=i=>(m[i]-c[0]*m[8+i])/c[2]*w,Y=i=>(m[4+i]-c[1]*m[8+i])/c[3]*h,W=i=>m[8+i]; const d=(f,v)=>(f(0)*v[0]+f(1)*v[1]+f(2)*v[2]), p=f=>d(f,O)+f(3); const wo=p(W); if(wo<.2){hide(el);return false}
  const q=[d(X,U)*k,d(Y,U)*k,d(W,U)*k,d(X,V)*k,d(Y,V)*k,d(W,V)*k,p(X),p(Y)].map(v=>v/wo); show(el); el.style.transform=`matrix3d(${q[0].toFixed(6)},${q[1].toFixed(6)},0,${q[2].toFixed(9)},${q[3].toFixed(6)},${q[4].toFixed(6)},0,${q[5].toFixed(9)},0,0,1,0,${q[6].toFixed(3)},${q[7].toFixed(3)},0,1)`; return true }
export const show=el=>{if(el._h!==0){el._h=0;el.style.visibility='visible'}}, hide=el=>{if(el._h!==1){el._h=1;el.style.visibility='hidden'}};
export function dot(el,L,x,y,z,ax=.5,ay=1,s=1){ const p=L.point(x,y,z); if(p[2]<.2||p[0]<-.2||p[0]>1.2||p[1]<-.3||p[1]>1.3){hide(el);return null} show(el); let X=p[0]*L.w; if(PT){ /* a bubble never leaves the narrow window by half */ const w=el.offsetWidth,m=L.w*.031,l=Math.min(Math.max(X,0),L.w)-ax*w; if(w<L.w-2*m)X+=Math.min(Math.max(l,m),L.w-m-w)-l } el.style.transform=`translate(${X.toFixed(2)}px,${(p[1]*L.h).toFixed(2)}px) translate(${-ax*100}%,${-ay*100}%) scale(${s})`; return p }
export const xf=(M,x,y,z)=>[M[0]*x+M[1]*y+M[2]*z+M[3],M[4]*x+M[5]*y+M[6]*z+M[7],M[8]*x+M[9]*y+M[10]*z+M[11]];
export const dr=(M,x,y,z)=>[M[0]*x+M[1]*y+M[2]*z,M[4]*x+M[5]*y+M[6]*z,M[8]*x+M[9]*y+M[10]*z];
// a plane that faces the camera of picture m: at window place x,y (0..1) and d metres away
export function facing(L,m,x,y,d,turn=0){ const c=L.crop,u=c[0]+x*c[2],v=c[1]+y*c[3],a=m.a,H=AR; const r=[(u-.5+m.s[0])*a,((.5-v)*H+m.s[1])*a,-1]; const M=m.c; const O=xf(M,r[0]*d,r[1]*d,-d); let U=[M[0],M[4],M[8]]; const l=Math.hypot(U[0],U[1])||1; let ux=U[0]/l,uy=U[1]/l; const C=Math.cos(turn),S=Math.sin(turn); U=[ux*C-uy*S,ux*S+uy*C,0]; return{O,U,V:[0,0,-1],k:d*a*c[2]/L.w} }
