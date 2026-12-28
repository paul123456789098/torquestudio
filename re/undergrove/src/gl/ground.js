import {THREE,R,rt,V,clamp,lerp,ss} from './core.js';
import {makeSoil} from './soil.js'; import {plantMaterial} from './plant.js'; import {H} from './can.js';
/* the page ends where it was going all along: a strip of real ground slides up over the paper, with the plant above the line and its whole root below */
export const GK=5.6;
export class Ground{
  constructor(w){ this.w=w; this.k=[0,0]; }
  async init(){
    const w=this.w, s=this.scene=new THREE.Scene(); const so=this.soil=await makeSoil(true); s.add(so); const U=this.u=so.u; U.mac.value=1; U.dTop.value=10; U.dEnd.value=230; U.cave.value.set(28,44,0,0); U.fall.value=.0135; U.key.value.set(3.7,3.2,2.55); U.sky.value.set(.34,.34,.36);
    const free={u:{...w.sh.u,sMat:{value:new THREE.Matrix4().set(0,0,0,2,0,0,0,2,0,0,0,.5,0,0,0,1)}}}; const pu=w.plantM.uniforms; this.pm=plantMaterial({a:pu.tA.value,n:pu.tN.value,env:w.env.studio,sun:free}); this.g=new THREE.Group(); this.plant=new THREE.Mesh(w.geo.plant,this.pm); this.plant.frustumCulled=false; this.plant.position.set(-8.7,0,0); this.g.add(this.plant);
    const rows=[]; for(let i=0;i<=26;i++){ const t=i/26; rows.push([31+t*9,18.5*Math.sqrt(1-Math.pow(1-t,2.6))*.98+.2,0,0]); } for(let i=1;i<=150;i++){ const t=i/150; rows.push([40+t*118,18.7*Math.pow(1-t,.86)*(1+.035*Math.sin(t*21))+.12,3.4*Math.sin(t*4.1)*t-3*t*t,2.6*t]); } this.root=w.root.body(rows,1); this.root.position.y=H; this.g.add(this.root); this.g.position.set(0,-7,-3.5); s.add(this.g);
    const l=this.sun=new THREE.DirectionalLight(0xffffff,3.6); l.color.setRGB(1,.90,.76); l.castShadow=true; l.shadow.mapSize.set(1024,1024); l.shadow.radius=4; l.shadow.bias=-.0006; l.shadow.normalBias=.15; const q=l.shadow.camera; q.left=-60;q.right=60;q.top=90;q.bottom=-90;q.near=10;q.far=500; s.add(l,l.target); this.cam=new THREE.PerspectiveCamera(20,1,20,2000); this.on=false; }
  /* y: where the ground line stands in the window, in css px from the top */
  update(c,y){ const L=c.L, on=this.on=y<L.h+75*GK; if(!on) return false; const cam=this.cam, D=L.h/(2*GK*c.TF); cam.aspect=L.w/L.h; const Y=H-10+(y-L.h/2)/GK; cam.position.set(0,Y,D); cam.updateProjectionMatrix(); cam.updateMatrixWorld(); const gx=L.w/GK*.265; this.g.position.x=gx; this.sun.position.set(gx-70,H+90,110); this.sun.target.position.set(gx,H-70,0); this.sun.updateMatrixWorld(); this.sun.target.updateMatrixWorld();
    const m=c.mouse, k=this.k; const near=m.in&&m.ny>-.9?1:0; k[1]+=((near?clamp((m.vx||0)*.00030,-.5,.5):0)*60-k[0]*40-k[1]*3.2)*c.dt; k[0]+=k[1]*c.dt; let live=Math.abs(k[0])+Math.abs(k[1])>.004; if(!live) k[0]=k[1]=0; this.pm.uniforms.sway.value.set(k[0]*9,0,0,0);
    const d=this.u.damp.value; for(let i=0;i<4;i++){ const b=(this.boxes||[])[i]; b?d[i].set(b[0],b[1],b[2],b[3]):d[i].set(0,0,-999,-998); } const px=m.nx*L.w/2/GK, py=Y+m.ny*L.h/2/GK; this.u.lamp.value.set(1.9,1.4,.9).multiplyScalar(m.in?1:0); this.u.lampP.value.set(px,py,34,.0011); return live; }
  render(main){ const c=this.cam; c.updateProjectionMatrix(); const e=c.projectionMatrix.elements; e[8]+=main.userData.sx||0; e[9]+=main.userData.sy||0; c.projectionMatrixInverse.copy(c.projectionMatrix).invert(); R.setRenderTarget(rt); R.clearDepth(); R.shadowMap.needsUpdate=true; R.render(this.scene,c); } /* same sub-pixel walk as the main camera */
}
