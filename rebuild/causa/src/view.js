// design space: 1512 px wide, 1 px = 1 cm at the plane z = 0; the horizon never moves
import * as THREE from 'three';
export const D=20, EYE=2.4;
export const M={W:1,H:1,k:1,Wd:1512,Hd:827,hz:529,dpr:1};
export const cam=new THREE.PerspectiveCamera();
export function measure(){
  M.W=document.documentElement.clientWidth; M.H=innerHeight;
  M.k=Math.min(M.W/1512,M.H/790); if(process.env.DEV&&window.__k)M.k=window.__k; { const f=(M.k*10).toFixed(4)+'px',st=document.documentElement.style; if(st.fontSize!==f)st.fontSize=f; } // the document and the stones share one scale, whatever the scrollbar takes
  M.Wd=M.W/M.k; M.Hd=M.H/M.k; M.hz=.64*M.Hd;
  const n=3,f=3000,q=.01*n/D;
  cam.position.set(0,EYE,D); cam.rotation.set(0,0,0); cam.updateMatrixWorld(true);
  cam.near=n; cam.far=f;
  M.fr=[-M.Wd/2*q,M.Wd/2*q,M.hz*q,-(M.Hd-M.hz)*q,n,f];
  proj(0,0);
}
export function proj(jx,jy){ // jitter in device pixels
  const [l,r,t,b,n,f]=M.fr, w=(r-l)/(M.W*M.dpr), h=(t-b)/(M.H*M.dpr);
  cam.projectionMatrix.makePerspective(l+jx*w,r+jx*w,t+jy*h,b+jy*h,n,f,cam.coordinateSystem,cam.reversedDepth);
  cam.projectionMatrixInverse.copy(cam.projectionMatrix).invert();
}
export const X=x=>(x-756)*.01;               // design x -> world x
export const Y=sy=>EYE+(M.hz-sy)*.01;        // screen y (design px) -> world y
export const SX=x=>x*100+756, SY=y=>M.hz-(y-EYE)*100;
