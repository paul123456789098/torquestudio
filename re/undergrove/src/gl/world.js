import {THREE,R,rt,V,clamp,lerp,ss} from './core.js';
import {bodyParts,H,RAD} from './can.js';
import {MAC,TRU,SL,ROOT0,CROWN,GAP} from './layout.js';
import {envs} from './env.js'; import {makeSoil} from './soil.js'; import {makeRoot} from './root.js'; import {Liquid} from './liquid.js';
export class World{
  constructor(L){ this.L=L; this.day=0; }
  async init(){
    const s=this.scene=new THREE.Scene(); this.env=envs(); const std=(c,o={})=>new THREE.MeshPhysicalMaterial({color:c,roughness:.35,metalness:1,envMap:this.env.studio,side:THREE.DoubleSide,...o});
    const d=this.sun=new THREE.DirectionalLight(0xffffff,3); d.castShadow=true; d.shadow.mapSize.set(2048,2048); d.shadow.radius=5; d.shadow.bias=-.0006; d.shadow.normalBias=.12; s.add(d,d.target);
    const b=bodyParts(96), can=this.can=new THREE.Group(); this.front=new THREE.Group(); this.back=new THREE.Group();
    const al=std(0xd9dadb), ins=std(0xcbbf9c,{roughness:.42}), cut=std(0xffffff,{roughness:.2}); this.front.add(new THREE.Mesh(b.frontOut,al),new THREE.Mesh(b.frontIn,ins)); this.back.add(new THREE.Mesh(b.backOut,al),new THREE.Mesh(b.backIn,ins),new THREE.Mesh(b.edgeL,cut),new THREE.Mesh(b.edgeR,cut));
    can.add(this.front,this.back,new THREE.Mesh(b.seam,al),new THREE.Mesh(b.ring,al)); s.add(can);
    this.soil=await makeSoil(); s.add(this.soil);
    this.root=await makeRoot(this.env.under); this.rootG=new THREE.Group(); s.add(this.rootG); this.root.drums.forEach(m=>this.rootG.add(m));
    const crownRows=[]; for(let i=0;i<=26;i++){ const t=i/26, d_=31+t*9; crownRows.push([d_,18.5*Math.sqrt(1-Math.pow(1-t,2.6))*.98+.2,0,0]); } this.crown=this.root.body(crownRows,1); this.crown.position.y=H; this.rootG.add(this.crown);
    const tail=[]; for(let i=0;i<=60;i++){ const t=i/60; tail.push([ROOT0+SL.len+t*20,13*Math.pow(1-t,1.25)*(1-.25*Math.sin(t*3.1))+.35,Math.sin(t*2.2)*2.2,Math.sin(t*3)*1.2]); } this.tail=this.root.body(tail,1); this.tail.position.y=H; this.rootG.add(this.tail);
    this.liq=new Liquid(this.env.under); s.add(this.liq.g);
    this.off=SL.map(()=>({x:0,r:0,y:0}));
  }
  layout(L){ this.L=L; }
  aperture(o){ return o.phase==='in'?.28:0; }
  update(o,c){
    const a=o.open*Math.PI; this.front.rotation.y=a; const k=1+.012*(o.open>0?Math.min(1,o.open*12):0); this.front.scale.set(k,1,k);
    const mac=o.macro, U=this.soil.u, half=c.L.h/2/o.k; const dc=o.d;
    const x0=4.6; let dl=U.drum.value; U.nd.value=0;
    this.root.drums.forEach((m,i)=>{ const q=SL[i]; const dd=ROOT0+q.c+(mac?GAP*i:0); const near=mac?ss(half*1.05,half*.25,dd-dc):0; const sgn=i%2?-1:1; const x=mac?lerp(x0-.3*i,sgn*4.4,near):x0-.35*i; m.position.set(x,H-dd,mac?-1.5+1.2*near:0); m.rotation.set(mac?.30*near:0,mac?(i*.9+.5*near):0,mac?-sgn*.035*near:0,'XYZ'); m.visible=Math.abs(dd-dc)<half+q.h+16; dl[i].set(x,H-dd,q.a+.3,q.h/2); });
    U.nd.value=9; this.crown.position.x=x0; this.tail.position.set(mac?0:x0-3.2,H-(mac?GAP*9:0),0);
    U.mac.value=mac; U.dEnd.value=mac?MAC.soilEnd:TRU.soilEnd; U.cave.value.w=mac; U.fall.value=mac?.0035:0;
    this.back.scale.y=mac?2.2:1; this.back.position.y=mac?H-H*2.2:0;
    /* the light follows the window */
    const y=H-dc; if(mac){ this.sun.position.set(-62,y+118,70); this.sun.target.position.set(0,y,-4); this.sun.color.setRGB(1,.90,.76); this.sun.intensity=4.6; const q=this.sun.shadow.camera; q.left=-38;q.right=38;q.top=34;q.bottom=-34;q.near=20;q.far=300;q.updateProjectionMatrix(); }
    else { this.sun.position.set(-160,y+220,240); this.sun.target.position.set(0,y,0); this.sun.color.setRGB(1,.95,.88); this.sun.intensity=3.2; const q=this.sun.shadow.camera; q.left=-90;q.right=90;q.top=150;q.bottom=-120;q.near=50;q.far=700;q.updateProjectionMatrix(); }
    this.sun.updateMatrixWorld(); this.sun.target.updateMatrixWorld(); R.shadowMap.needsUpdate=true;
    U.key.value.set(3.1,2.72,2.2).multiplyScalar(mac?1.15:1.0); U.sky.value.set(.30,.30,.32); const px=c.mouse.nx*c.L.w/2/o.k, py=y+c.mouse.ny*half; U.lamp.value.set(2.2,1.6,1.0).multiplyScalar(mac); U.lampP.value.set(px,py,16,.012);
    const Lq=this.liq, lv=mac?MAC.level:TRU.level, bt=mac?MAC.bottom:H, vis=o.open>.02&&dc+half>lv&&dc-half<bt; Lq.g.visible=vis; if(vis){ Lq.layout(mac); } const p=this.day; const days=Math.min(21,Math.floor(p*21.999));
    const busy=Lq.update(c.dt,mac?p:1,{vis,y,half,days,stir:null,shake:0});
    return busy;
  }
  render(cam){ R.setRenderTarget(rt); R.setClearColor(0,0); R.clear(true,true,true); R.render(this.scene,cam); }
}
