// the dropped zero: a small rigid body with a ring of contact points
import * as THREE from 'three'; import { U } from './gl.js';
const HX=25.5,HZ=23.6,HY=4.75;                                 // half width, half height, half thickness in mm
const PTS=[]; for(let i=0;i<20;i++){const a=i/20*Math.PI*2,x=Math.sign(Math.cos(a))*Math.abs(Math.cos(a))**.82*HX,z=Math.sign(Math.sin(a))*Math.abs(Math.sin(a))**.82*HZ;PTS.push(new THREE.Vector3(x,z,HY),new THREE.Vector3(x,z,-HY))}
const I=new THREE.Vector3((HZ*HZ*2.1+HY*HY*1.4)/4,(HX*HX*2.1+HY*HY*1.4)/4,(HX*HX+HZ*HZ)*2.1/4);
const q1=new THREE.Quaternion(),r=new THREE.Vector3(),v=new THREE.Vector3(),n=new THREE.Vector3(),t=new THREE.Vector3(),a=new THREE.Vector3(),b=new THREE.Vector3(),qi=new THREE.Quaternion();
export class Zero{
  /** o: the object, its origin at the baseline; home in scene units (centre of the digit) */
  constructor(o,centre){ this.o=o; this.c=centre.clone().multiplyScalar(100); this.pos=new THREE.Vector3(); this.q=new THREE.Quaternion(); this.v=new THREE.Vector3(); this.w=new THREE.Vector3(); this.state='home'; this.t=0; this.home=new THREE.Vector3(); this.grab=null; this.sleep=0 }
  drop(){ if(this.state==='loose')return; if(!this.pos.lengthSq())this.pos.copy(this.home); this.state='loose'; this.v.set(95,150,470); this.w.set(-3.4,1.1,-2.2); this.sleep=0 }
  back(){ if(this.state!=='loose')return; this.state='back'; this.t=0; this.p0=this.pos.clone(); this.q0=this.q.clone() }
  invI(vv){ qi.copy(this.q).invert(); vv.applyQuaternion(qi); vv.set(vv.x/I.x,vv.y/I.y,vv.z/I.z); return vv.applyQuaternion(this.q) }
  hit(nx,ny,nz,d,e,mu){ let any=false; for(const p of PTS){ r.copy(p).applyQuaternion(this.q); const h=(this.pos.x+r.x)*nx+(this.pos.y+r.y)*ny+(this.pos.z+r.z)*nz-d; if(h>=0)continue; any=true; n.set(nx,ny,nz); v.crossVectors(this.w,r).add(this.v); const vn=v.dot(n); a.crossVectors(r,n); const k=1+a.dot(this.invI(b.copy(a))); let j=0; if(vn<0)j=-(1+(vn<-60?e:0))*vn/k/2.2; j+=Math.min(-h,1.5)*9/k; if(j>0){ this.v.addScaledVector(n,j); this.w.add(this.invI(a.crossVectors(r,n).multiplyScalar(j))); t.copy(v).addScaledVector(n,-vn); const tl=t.length(); if(tl>1){ t.multiplyScalar(-1/tl); a.crossVectors(r,t); const kt=1+a.dot(this.invI(b.copy(a))); const jt=Math.min(tl/kt/2.2,mu*j); this.v.addScaledVector(t,jt); this.w.add(this.invI(a.crossVectors(r,t).multiplyScalar(jt))) } } } return any }
  step(dt){
    if(this.state==='home'){ const m=this.pos.distanceToSquared(this.home)>1e-6; this.pos.copy(this.home); this.q.identity(); this.sync(); return m }
    if(this.state==='back'){ this.t=Math.min(1,this.t+dt/.95); const k=this.t,e=k<.8?(k/.8)**2*(3-2*k/.8):1,g=k<.8?22:22*(1-((k-.8)/.2)**2); this.pos.lerpVectors(this.p0,this.home,e); this.pos.y+=Math.sin(Math.PI*Math.min(1,k/.8))*46; this.pos.z+=Math.sin(Math.PI*Math.min(1,k/.8))*60+(k<.8?g*e:g); this.q.slerpQuaternions(this.q0,q1.identity(),Math.min(1,e*1.1)); if(k>=1)this.state='home'; this.sync(); return true }
    if(this.sleep>40&&!this.grab)return false;
    const N=Math.max(2,Math.round(dt/.004)),h=dt/N; for(let s=0;s<N;s++){
      this.v.y-=9800*h; if(this.grab){ v.copy(this.grab).sub(this.pos); this.v.addScaledVector(v,h*900).multiplyScalar(1-h*26); this.w.multiplyScalar(1-h*5) }
      const c=this.hit(0,1,0,0,.34,.42); if(this.pos.y>30&&Math.abs(this.pos.x)<300)this.hit(0,0,1,this.pos.y<140?14:8,.3,.3); else if(Math.abs(this.pos.x)<300&&this.pos.z<60)this.hit(0,0,1,-20,.3,.3);
      const d=c?.9965:.9995; this.v.multiplyScalar(Math.pow(d,h/.004)); this.w.multiplyScalar(Math.pow(c?.985:.999,h/.004)); const wl=this.w.length(); if(wl>40)this.w.multiplyScalar(40/wl);
      this.pos.addScaledVector(this.v,h); if(wl>1e-5){ a.copy(this.w).divideScalar(wl); this.q.premultiply(qi.setFromAxisAngle(a,wl*h)).normalize() } }
    if(this.v.lengthSq()<120&&this.w.lengthSq()<.05)this.sleep++; else this.sleep=0; this.sync(); return true }
  sync(){ r.copy(this.c).applyQuaternion(this.q); this.o.quaternion.copy(this.q); this.o.position.set((this.pos.x-r.x)*U,(this.pos.y-r.y)*U,(this.pos.z-r.z)*U) }
}
