import {T,S} from './engine.js';
export const KIND={lower:'FOAM',upper:'FOAM',insole:'INSOLE',trim:'TRIM',rubber:'RUBBER',plate:'CARBON',shell:'SHELL',tongue:'TONGUE',cagel:'TPU',cagem:'TPU',lace:'LACE',tab:'TAB',sock:'SHELL'};
export const sat=x=>x<0?0:x>1?1:x, ss=(a,b,x)=>{const t=sat((x-a)/(b-a));return t*t*(3-2*t)}, mix=(a,b,t)=>a+(b-a)*t, damp=(a,b,k,dt)=>a+(b-a)*(1-Math.exp(-k*dt));
export const soleB=x=>{const h=Math.max(0,62-x)/62,t=Math.max(0,x-206)/99;return 40*Math.pow(h,2.55)+57*Math.pow(t,2.05)+3*Math.exp(-(((x-136)/20)**2))};
const Q=(x,y,z,a)=>new T.Quaternion().setFromAxisAngle(new T.Vector3(x,y,z),a);
export class Shoe{
  constructor(E,geo,{low=[],mid=false}={}){ this.E=E; this.g=new T.Group(); this.parts={}; for(const k in geo){ const g=low.includes(k)&&geo[k].lod?geo[k].lod:mid&&geo[k].mid?geo[k].mid:geo[k]; const key='mat_'+k; const mt=E[key]||(E[key]=E.mat({kind:KIND[k],uv1:!!g.attributes.aUV,uv2:!!g.attributes.aW,decal:k==='upper'})); const m=new T.Mesh(g,mt); m.frustumCulled=false; m.name=k; this.parts[k]=m; this.g.add(m); } }
  /** put the shoe down: pitch toe-up (rad), lowest point of the sole at height z (mm), centre of the shoe over x (mm); turn: a hand turned it */
  stand(x,z,pitch,turn){ const c=Math.cos(pitch),s=Math.sin(pitch); let lo=1e9; for(let i=0;i<=80;i++){ const a=2+i*3.76; lo=Math.min(lo,a*s+soleB(a)*c); } this.pitch=pitch; this.X0=x-(152*c-20*s); this.Z0=z-lo; const g=this.g,q=Q(0,1,0,-pitch); g.quaternion.copy(q); if(turn) g.quaternion.premultiply(turn); const P=[1.52,0,.55],a=new T.Vector3(...P).applyQuaternion(q),b=new T.Vector3(...P).applyQuaternion(g.quaternion); g.position.set(this.X0*.01,0,this.Z0*.01).add(a).sub(b); return this; }
}
/** free rotation by hand with inertia; springs back to rest pose when asked */
export class Turn{
  constructor(){ this.q=new T.Quaternion(); this.v=new T.Vector3(); this.held=false; }
  drag(dx,dy,cam,k=.0075){ const X=new T.Vector3().setFromMatrixColumn(cam.matrixWorld,0),Y=new T.Vector3().setFromMatrixColumn(cam.matrixWorld,1); const w=Y.multiplyScalar(dx*k).add(X.multiplyScalar(dy*k)); this.acc=(this.acc||new T.Vector3()).add(w); this.apply(w); }
  apply(w){ const a=w.length(); if(a>1e-7) this.q.premultiply(new T.Quaternion().setFromAxisAngle(w.clone().normalize(),a)).normalize(); }
  update(dt,home=0){ if(this.held){ const a=this.acc||new T.Vector3(); this.v.lerp(a.clone().multiplyScalar(1/Math.max(dt,.004)),.35); this.acc=null; return true; } const s=this.v.length(); if(s>.004){ this.apply(this.v.clone().multiplyScalar(dt)); this.v.multiplyScalar(Math.exp(-dt*2.6)); } else this.v.set(0,0,0); let far=0; if(home){ const I=new T.Quaternion(); far=this.q.angleTo(I); if(far>.0015) this.q.slerp(I,1-Math.exp(-dt*home)); else this.q.identity(); } return s>.004||far>.0015; }
}
