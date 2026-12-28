import {THREE,tex,clamp,lerp,ss,ease} from './core.js';
import {canMaterial} from './canmat.js'; import {lidMaterial} from './plant.js'; import {makeFill} from './fill.js'; import {RAD,H,profile,rimLite,bodyParts} from './can.js';
/* five cans in a row, left to right. the middle one is the can you have just been inside */
export const ORDER=[1,4,0,2,3];
export const TINT=[[.16,.46,.29],[.46,.62,.13],[.74,.10,.17],[.30,.17,.11],[.17,.28,.80]];
export class Row{
  constructor(w){ this.w=w; this.c=ORDER.map((f,i)=>({f,i,o:0,h:0,vh:0,r:0,vr:0,g:null})); this.gap=107; this.wet={value:null}; }
  async init(){
    const w=this.w, b=bodyParts(48,3), rl=this.rim=rimLite(), env=w.env.studio, S=w.sh; const one=new THREE.DataTexture(new Uint8Array([255]),1,1,THREE.RedFormat); one.needsUpdate=true; const P={an:8,ws:THREE.RepeatWrapping,wt:THREE.ClampToEdgeWrapping}; const G=[.45,.30,.75,.40,.55];
    const [labels,fills]=await Promise.all([Promise.all([2,3,4,5].map(i=>tex(`label${i}.webp`,P))),Promise.all([1,2,3,4,5].map(i=>makeFill(i,env,S,{gloss:G[i-1]})))]); this.g=new THREE.Group(); this.mats=[w.canM]; labels.forEach((l,i)=>{ this.mats[i+1]=canMaterial({label:l,env,sun:S,ink:w.inks[i+1],dew:{uWet:{value:one},uRun:w.dew.uRun0}}); this.mats[i+1].uniforms.dofs.value=(i+1)*37.7; this.mats[i+1].uniforms.fineD.value=0; this.mats[i+1].uniforms.seat.value=1; }); this.mats.wet1=one;
    this.lids=TINT.map(t=>lidMaterial({env,sun:S,nrm:w.lidN,tint:t}));
    for(const q of this.c){ const f=q.f, g=q.g=new THREE.Group(); q.fill=fills[f]; q.fill.visible=false; q.in=new THREE.Group(); q.in.add(q.fill); if(f===0){ g.add(q.in); q.front=w.front; q.back=w.back; q.casters=[]; this.g.add(g); continue; }
      const m=this.mats[f]; q.front=new THREE.Group(); q.back=new THREE.Group(); const fo=new THREE.Mesh(b.frontOut,m), bo=new THREE.Mesh(b.backOut,m); q.front.add(fo,new THREE.Mesh(b.frontIn,w.insM)); q.back.add(bo,new THREE.Mesh(b.backIn,w.insM),new THREE.Mesh(b.edgeL,w.cutM),new THREE.Mesh(b.edgeR,w.cutM)); const seam=new THREE.Mesh(rl.seam,w.alM), pn=new THREE.Mesh(w.geo.panel_lite,this.lids[f]), tb=new THREE.Mesh(w.geo.tab_lite,w.tab.material); pn.position.y=profile.panelY; tb.position.y=profile.panelY+.62; const top=new THREE.Group(); top.add(pn,tb); top.rotation.y=.5+f*1.3; g.add(q.front,q.back,seam,new THREE.Mesh(rl.ring,w.alM),top,q.in); q.casters=[[fo,null],[bo,null],[seam,null],[pn,null]]; this.g.add(g); }
    this.casters=this.c.flatMap(q=>q.casters); }
  /* which can is under the pointer */
  seek(m,o,L){ const wx=m.nx*L.w/2/o.k+(o.x||0), wy=H-o.d+m.ny*L.h/2/o.k; for(const q of this.c) if(Math.abs(wx-(q.i-2)*this.gap)<RAD*1.25&&wy>-14&&wy<H+18) return q.i; return -1; }
  /* p: how far the wave has run, on: is the row in the picture at all */
  update(c,o,on,p){
    const w=this.w; this.g.visible=on; const bs=w.stage.u.base.value; if(!on){ for(const q of this.c){ if(q.f===0) q.fill.visible=false; q.o=q.h=q.r=0; bs[q.i].set(0,0,24.5,q.f===0&&!(o.phase==='five')?1:0); } return false; } let live=false; const m=c.mouse, wx=m.nx*c.L.w/2/o.k+(o.x||0); this.hot=o.phase==='five'&&m.in?this.seek(m,o,c.L):-1;
    for(const q of this.c){ const x=(q.i-2)*this.gap; const over=this.hot===q.i; const T=over?1:0; q.vh+=((T-q.h)*70-q.vh*13)*c.dt; q.h+=q.vh*c.dt; const R=over?clamp((wx-x)/RAD,-1,1)*.42:0; q.vr+=((R-q.r)*60-q.vr*11)*c.dt; q.r+=q.vr*c.dt; if(Math.abs(q.vh)+Math.abs(T-q.h)+Math.abs(q.vr)+Math.abs(R-q.r)>.004) live=true; else { q.h=T; q.r=R; q.vh=q.vr=0; }
      const wave=ease(clamp((p-q.i*.135)/.40)); if(q.f!==0||o.phase==='five'){ q.o=Math.max(wave,0); const a=q.o*Math.PI, k=1+.012*Math.min(1,q.o*12); q.front.rotation.y=a+(q.f===0?0:0); q.front.scale.set(k,1,k); }
      const inside=q.f===0?o.phase==='five':true; q.fill.visible=inside&&q.o>.01; const z=q.h*17; if(q.f===0){ w.can.position.set(0,0,o.phase==='five'?z:0); w.can.rotation.y=o.phase==='five'?q.r:0; q.g.position.z=z; q.g.rotation.y=q.r; } else { q.g.position.set(x,0,z); q.g.rotation.y=q.r-Math.atan2(x,this.dist||900); }
      w.stage.u.base.value[q.i].set(x,z,24.5,1); q.fill.u.C0.value.set(x,0,z); }
    return live; }
  sig(){ return this.g&&this.g.visible?this.c.map(q=>q.o.toFixed(3)+q.h.toFixed(3)+q.r.toFixed(3)).join():''; }
}
