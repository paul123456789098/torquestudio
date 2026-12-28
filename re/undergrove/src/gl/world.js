import {THREE,R,rt,V,clamp,lerp,ss,tex} from './core.js';
import {bodyParts,longParts,H,RAD,profile} from './can.js';
import {MAC,TRU,SL,ROOT0,CROWN,GAP} from './layout.js';
import {envs} from './env.js'; import {makeSoil} from './soil.js'; import {makeRoot} from './root.js'; import {Liquid} from './liquid.js';
import {loadGeo} from './geo.js'; import {Sun} from './sun.js'; import {canMaterial,Dew} from './canmat.js'; import {plantMaterial,lidMaterial} from './plant.js'; import {Stage} from './stage.js'; import {innerMaterial,Crumbs} from './inner.js'; import {Row} from './row.js'; import {Ground} from './ground.js'; import {Crate,TX,ZC} from './crate.js';
export const INKS=[[.0060,.0400,.0235],[.0820,.1950,.0200],[.2150,.0040,.0165],[.0125,.0052,.0030],[.0170,.0430,.2500]];
const yW=(d,o)=>H-d-o;
const DIRM=new THREE.Vector3(-62,118,74).normalize();
export class World{
  constructor(L){ this.born=1; this.L=L; this.day=0; this.spin=0; this.spinV=0; this.sway=[0,0,0,0]; this.poke=[0,-999,0,0]; this.t=0; this.sig=''; }
  async init(mark=()=>{}){
    const s=this.scene=new THREE.Scene(); this.env=envs(); mark('env'); const std=(c,o={})=>new THREE.MeshPhysicalMaterial({color:c,roughness:.35,metalness:1,envMap:this.env.studio,side:THREE.DoubleSide,...o});
    const d=this.sun=new THREE.DirectionalLight(0xffffff,3); d.castShadow=true; d.shadow.mapSize.set(2048,2048); d.shadow.radius=5; d.shadow.bias=-.0006; d.shadow.normalBias=.12; s.add(d,d.target);
    const [geo,label,lidN,la,ln]=await Promise.all([loadGeo(),tex('label1.webp',{an:16,ws:THREE.RepeatWrapping,wt:THREE.ClampToEdgeWrapping}),tex('lid_n.webp',{an:8,ws:THREE.ClampToEdgeWrapping,wt:THREE.ClampToEdgeWrapping}),tex('leaf_a.webp',{an:8,ws:THREE.ClampToEdgeWrapping,wt:THREE.ClampToEdgeWrapping}),tex('leaf_n.webp',{an:8,ws:THREE.ClampToEdgeWrapping,wt:THREE.ClampToEdgeWrapping})]); mark('assets1'); this.geo=geo; this.lidN=lidN; this.inks=INKS;
    const S=this.sh=new Sun(2048); this.dew=new Dew(); const env=this.env.studio;
    const b=this.parts=bodyParts(96), can=this.can=new THREE.Group(); this.front=new THREE.Group(); this.back=new THREE.Group();
    const skin=this.canM=canMaterial({label,env,sun:S,dew:this.dew,ink:INKS[0]}), ins=this.insM=std(0xcbbf9c,{roughness:.42}), cut=this.cutM=std(0xffffff,{roughness:.2}), al=this.alM=lidMaterial({env,sun:S,depth:0});
    this.frontOut=new THREE.Mesh(b.frontOut,skin); this.backOut=new THREE.Mesh(b.backOut,skin); this.front.add(this.frontOut,new THREE.Mesh(b.frontIn,ins)); this.back.add(this.backOut,this.backIn=new THREE.Mesh(b.backIn,ins),new THREE.Mesh(b.edgeL,cut),new THREE.Mesh(b.edgeR,cut));
    this.seam=new THREE.Mesh(b.seam,al); this.ring=new THREE.Mesh(b.ring,al); const top=this.top=new THREE.Group(); this.panel=new THREE.Mesh(geo.panel_open,lidMaterial({env,sun:S,nrm:lidN,tint:[.16,.46,.29]})); this.panel.position.y=profile.panelY; this.tab=new THREE.Mesh(geo.tab,lidMaterial({env,sun:S,depth:.6})); this.tab.position.set(0,profile.panelY+.62,0);
    this.plantM=plantMaterial({a:la,n:ln,env,sun:S}); this.plant=new THREE.Mesh(geo.plant,this.plantM); this.plant.frustumCulled=false; top.add(this.panel,this.tab,this.plant);
    can.add(this.front,this.back,this.seam,this.ring,top); s.add(can); this.stage=new Stage(S); s.add(this.stage.group);
    mark('hero built'); this.soil=await makeSoil(); mark('soil'); s.add(this.soil);
    this.root=await makeRoot(this.env.under); mark('root'); this.rootG=new THREE.Group(); s.add(this.rootG); this.root.drums.forEach(m=>this.rootG.add(m));
    const crownRows=[]; for(let i=0;i<=26;i++){ const t=i/26, d_=31+t*9; crownRows.push([d_,18.5*Math.sqrt(1-Math.pow(1-t,2.6))*.98+.2,0,0]); } this.crown=this.root.body(crownRows,1); this.crown.position.y=H; this.rootG.add(this.crown);
    const tail=[]; for(let i=0;i<=90;i++){ const t=i/90; tail.push([ROOT0+SL.len+t*37,13*Math.pow(1-t,1.55)*(1+.05*Math.sin(t*17))+.30*(1-t)+.12,2.6*Math.sin(t*2.6)-1.7*t*t,2.0*Math.sin(t*2.1)]); } this.tail=this.root.body(tail,1); this.tail.position.y=H; this.rootG.add(this.tail);
    this.liq=new Liquid(this.env.under,await tex('caustic.webp',{an:4})); s.add(this.liq.g);
    const lp=longParts(MAC.bottom-H); this.long=new THREE.Group(); this.long.add(new THREE.Mesh(lp.wall,innerMaterial(this.env.under,this.liq.u)),new THREE.Mesh(lp.edgeL,cut),new THREE.Mesh(lp.edgeR,cut)); s.add(this.long);
    this.crumbs=new Crumbs(this.env.under); s.add(this.crumbs.m);
    this.off=SL.map(()=>({x:0,vx:0,a:0,va:0,t:0,vt:0})); this.tips=[.62,.74,.86,.985].map(t=>{ const x=-4.3+2.6*Math.sin(t*2.6)-1.7*t*t, d=ROOT0+SL.len+t*37+GAP*9; return [x/57.4+.5,(MAC.bottom-d)/(MAC.bottom-MAC.level)]; }).filter(q=>q[1]<1).reverse(); this.damps=[]; this.row=new Row(this); this.crate=new Crate(this,this.row); this.casters=[[this.frontOut,null],[this.backOut,null],[this.seam,null],[this.panel,null],[this.tab,null],[this.plant,this.plantM.depthMat]];
  }
  /* the rest of the shelf arrives after the first screen is already up */
  async rest(){ await this.row.init(); this.scene.add(this.row.g); this.crate.init(); this.scene.add(this.crate.g); this.ground=new Ground(this); await this.ground.init(); this.ready=true; }
  /* one small picture of every state, so nothing has to be compiled or uploaded in the middle of a scroll */
  async warm(shots,cam,c){ await R.compileAsync(this.scene,cam); await R.compileAsync(this.ground.scene,this.ground.cam); }
  layout(L){ this.L=L; }
  aperture(o){ return o.phase==='in'?.28:0; }
  /* where the pointer meets the can wall: [mm round the can, height] or null */
  hit(c){ const m=c.mouse, cam=c.cam; const v=this._v||(this._v=new THREE.Vector3()); v.set(m.nx,m.ny,.5).unproject(cam).sub(cam.position).normalize(); const p=cam.position, A=v.x*v.x+v.z*v.z, B=p.x*v.x+p.z*v.z, C=p.x*p.x+p.z*p.z-RAD*RAD, D=B*B-A*C; if(D<0) return null; const t=(-B-Math.sqrt(D))/A, y=p.y+v.y*t; if(y<4||y>150) return null; return [Math.atan2(p.x+v.x*t,p.z+v.z*t)*RAD,y]; }
  hero(o,c){ /* the closed can on paper: turns under the hand, sheds its dew, leaves answer the pointer */
    const m=c.mouse, act=o.open<.02&&o.phase==='open'; let live=false; const h=act&&m.in?this.hit(c):null; this.over=!!h;
    if(m.grab){ this.spinV=(m.dx||0)/c.L.kh/RAD/Math.max(c.dt,.004); this.spin+=(m.dx||0)/c.L.kh/RAD; live=true; } else { this.spinV*=Math.exp(-c.dt*2.2); this.spin+=this.spinV*c.dt; if(!act){ const T=Math.round(this.spin/6.28319)*6.28319; this.spinV*=.8; this.spin+=(T-this.spin)*Math.min(1,c.dt*9); if(Math.abs(T-this.spin)<.0004) this.spin=T; else live=true; } if(Math.abs(this.spinV)>.004) live=true; else this.spinV=0; } m.dx=0;
    let w=null; if(h&&!m.grab){ const q=[h[0]-this.spin*RAD,h[1]]; if(this.lh&&(Math.abs(q[0]-this.lh[0])+Math.abs(q[1]-this.lh[1])>.05)) w={x0:this.lh[0],y0:this.lh[1],x1:q[0],y1:q[1]}; if(w&&Math.abs(w.x1-w.x0)>60) w=null; this.lh=q; } else this.lh=null;
    if(o.open<.5&&o.phase!=='in'){ if(this.dew.step(c.dt,w,act)) live=true; }
    /* leaves: a spring for the whole plant, a softer push near the pointer */
    const k=this.sway; const vx=clamp((m.vx||0)*.00035,-.6,.6); const near=act&&m.in&&m.ny>.02&&Math.abs(m.nx)<.32; const ax=(near?vx*70:0)-this.spinV*.9-k[0]*46-k[2]*3.4; k[2]+=ax*c.dt; k[0]+=k[2]*c.dt; if(Math.abs(k[0])+Math.abs(k[2])>.004) live=true; else k[0]=k[2]=0;
    const P=this.poke; const y=H-o.d; const wx=m.nx*c.L.w/2/o.k, wy=y+m.ny*c.L.h/2/o.k; const on=near&&wy>H-6?1:0; P[2]+=(on*3.2-P[2])*Math.min(1,c.dt*7); P[3]+=(on*4.-P[3])*Math.min(1,c.dt*7); if(on){ P[0]+=(wx-P[0])*Math.min(1,c.dt*14); P[1]+=(wy-P[1])*Math.min(1,c.dt*14); } if(Math.abs(on*3.2-P[2])>.01) live=true;
    this.top.rotation.y=this.spin; this.canM.uniforms.spin.value=this.spin; const u=this.plantM.uniforms; const cs=Math.cos(this.spin),sn=Math.sin(this.spin); u.sway.value.set(k[0]*9*cs,k[0]*9*sn,0,0); u.poke.value.set(P[0]*cs,P[1],P[2],P[3]); return live; }
  update(o,c){
    this.t+=c.dt; const L=c.L; let live=false; const a=o.open*Math.PI; this.front.rotation.y=a; const k=1+.012*(o.open>0?Math.min(1,o.open*12):0); this.front.scale.set(k,1,k);
    const paper=o.phase==='close'||o.phase==='five', gr=paper?(o.phase==='five'?0:1-ss(.30,.80,o.p)):this.born; this.plantM.uniforms.grow.value=Math.max(.0001,gr); this.panel.geometry=gr<.03?this.geo.panel_closed:this.geo.panel_open;
    const mac=o.macro, U=this.soil.u, half=L.h/2/o.k; const dc=o.d; const outside=o.phase!=='in'; if(outside) live=this.hero(o,c)||live;
    const inner=o.open>.015&&o.phase!=='five'; this.soil.visible=this.rootG.visible=inner; this.stage.group.visible=!mac; this.top.visible=dc-half<3||!mac; this.plant.visible=(mac?dc-half<40:true)&&gr>.01; this.seam.visible=this.ring.visible=this.top.visible; this.canM.uniforms.seat.value=mac?0:1; this.canM.uniforms.dewA.value=1-ss(.02,.35,o.open);
    this.back.visible=this.front.visible=!mac; this.can.visible=mac?true:o.phase!=='five'||o.t<.98; this.long.visible=!!mac; if(mac){ this.back.visible=false; }
    const sp=o.spread||0, X0=8.7, m=c.mouse, wx=m.nx*L.w/2/o.k, wy=H-dc+m.ny*half; const dl=U.drum.value; this.hot=-1;
    this.root.drums.forEach((g,i)=>{ const q=SL[i], z=this.off[i]; const dd=ROOT0+q.c+(GAP*sp*i); const near=mac?ss(half*1.75,half*.80,dd-dc)*sp:0; const sgn=i%2?-1:1; const lim=Math.min(10.6,27.0-q.a); const x=mac?lerp(X0-.62*i,sgn*lim,near):X0-.62*i; g.visible=inner&&Math.abs(dd-dc)<half+q.h+16;
      /* a slice answers the hand: it leans to show its cut, slides away and keeps turning */
      let ht=0; if(mac&&g.visible&&m.in){ const dx=wx-(x+z.x), dy=wy-(H-dd); if(Math.abs(dx)<q.a&&Math.abs(dy)<q.h/2+3){ ht=1; this.hot=i; const v=clamp((m.vx||0)*.0009,-2.4,2.4); z.va+=(v*2.2-z.va*.4)*c.dt*6; z.vx+=v*c.dt*14; } } if(m.tap&&ht){ z.va+=5.5*(sgn); z.vt+=1.6; m.tap=false; }
      if(mac){ z.vx+=(-z.x*38-z.vx*6.2)*c.dt; z.x+=z.vx*c.dt; z.va*=Math.exp(-c.dt*1.15); z.a+=z.va*c.dt; z.vt+=((ht*.16-z.t)*46-z.vt*7)*c.dt; z.t+=z.vt*c.dt; if(Math.abs(z.vx)+Math.abs(z.x)*4+Math.abs(z.va)+Math.abs(z.vt)*4>.03) live=true; else { z.vx=z.va=z.vt=0; } } else { z.x=z.a=z.t=0; }
      const X=clamp(x+z.x,-27.6+q.a*.96,27.6-q.a*.96); g.position.set(X,H-dd,mac?-1.5+1.2*near:0); g.rotation.set(mac?.25*near+z.t:0,mac?(i*.9+.5*near+z.a):0,mac?-sgn*.035*near-z.x*.012:0,'XYZ'); dl[i].set(X,H-dd,q.a+.3,q.h/2); });
    U.nd.value=9; this.crown.position.x=X0; const tx=mac?-4.3:X0-.62*9; this.tail.position.set(tx,H-(mac?GAP*9:0),mac?.5:0); this.tail.scale.y=1; if(!mac){ const q=.26; this.tail.scale.y=q; this.tail.position.y=H-(ROOT0+SL.len)*(1-q); }
    U.mac.value=mac; U.dEnd.value=mac?MAC.soilEnd:TRU.soilEnd; U.cave.value.w=sp; U.fall.value=mac?.0035:0;
    for(let i=0;i<4;i++){ const q=this.damps[i]; q?U.damp.value[i].set(q[0],q[1],q[2],q[3]):U.damp.value[i].set(0,0,-999,-998); }
    /* the light follows the window: low from the front on paper, high from the left once you are inside */
    const y=H-dc, mm=mac?1:o.phase==='open'?ss(.46,.72,o.p):o.phase==='in'?1:o.phase==='close'?1-ss(.0,.30,o.p):0; const sd=this.sh.dir.copy(this.sh.d0).lerp(DIRM,mm).normalize(); this.sh.u.sFade.value=o.phase==='open'?ss(.60,.72,o.p):mac||o.phase==='in'?1:o.phase==='close'?1-ss(.0,.22,o.p):0; this.sh.u.sCol.value.set(3.6,3.1,2.45).multiplyScalar(lerp(1,.92,mm));
    const S1=this.sun, q=S1.shadow.camera, fw=mac?38:lerp(70,44,mm), ft=mac?34:lerp(130,46,mm), fb=mac?-34:lerp(-110,-46,mm); S1.target.position.set(0,lerp(80,y,mm),-4*mm); S1.position.copy(sd).multiplyScalar(lerp(320,152,mm)).add(S1.target.position); S1.color.setRGB(1,.90,lerp(.74,.76,mm)); S1.intensity=lerp(3.4,4.6,mm); q.left=-fw;q.right=fw;q.top=ft;q.bottom=fb;q.near=20;q.far=700;q.updateProjectionMatrix();
    this.sun.updateMatrixWorld(); this.sun.target.updateMatrixWorld(); R.shadowMap.needsUpdate=inner;
    U.key.value.set(3.1,2.72,2.2).multiplyScalar(lerp(1,1.15,mm)); U.sky.value.set(.30,.30,.32); const px=c.mouse.nx*L.w/2/o.k, py=y+c.mouse.ny*half; U.lamp.value.set(2.2,1.6,1.0).multiplyScalar(mac); U.lampP.value.set(px,py,16,.012);
    /* below the soil: water, and the one light you carry */
    const cm=mac||o.phase==='in'?1:o.phase==='close'?1-ss(.03,.42,o.p):0;
    const Lq=this.liq, lv=mac?MAC.level:TRU.level, bt=mac?MAC.bottom:H, vis=o.open>.02&&dc+half>lv-2&&dc-half<bt; Lq.g.visible=vis; if(vis||mac) Lq.layout(mac); const p=cm>0?this.day:1, days=Math.min(21,this.days||0);
    const u=Lq.u, dark=cm*ss(0,.16,this.day); Lq.step=this.dayStep||6.2; u.tyo.value=H-MAC.level-(this.dayTop||30)+(mac?0:MAC.bottom-H); u.tal.value=o.phase==='open'?0:1; const g=days?Lq.spot(days):[0,yW(lv,8)]; const own=m.in&&cm>.5?1:0; this.lw=(this.lw||0)+(own-(this.lw||0))*Math.min(1,c.dt*3); const lx=lerp(g[0],wx,this.lw), ly=lerp(g[1],wy,this.lw); const LP=u.lampP.value; const k9=Math.min(1,c.dt*9); if(!this.lset){ LP.set(lx,ly,-3.5); this.lset=1; } LP.x+=(lx-LP.x)*k9; LP.y+=(ly-LP.y)*k9; LP.z=-3.5; if(vis&&Math.abs(lx-LP.x)+Math.abs(ly-LP.y)>.04) live=true; u.lamp.value.set(11.5,8.0,4.4).multiplyScalar(cm*(.05+.95*dark));
    let stir=null; if(mac&&vis&&m.in&&wy<H-lv){ const sx=wx/57.4+.5, sy=(wy-u.dom.value.x)/u.dom.value.y; const q=this.st||(this.st=[sx,sy]); const vx=(sx-q[0])/Math.max(c.dt,.004), vy=(sy-q[1])/Math.max(c.dt,.004); this.st=[sx,sy]; if(Math.abs(vx)+Math.abs(vy)<12) stir={x:sx,y:sy,fx:clamp(vx,-2.4,2.4)*.55,fy:clamp(vy,-2.4,2.4)*.55}; } else this.st=null;
    live=Lq.update(c.dt,p,{mac,cm,vis,y,half,days,stir,shake:0,calm:c.calm,root:this.tips,leak:this.leak||0})||live;
    live=this.crumbs.update(c.dt,c.vel,y,half,mac&&dc<MAC.soilEnd+20&&dc>14,H-MAC.level)||live;
    for(const q of u.drop.value) if(q.z>0&&q.z<4) q.z+=c.dt;
    this.stage.wide(paper,ss(.05,.8,o.t||0)); if(this.ready){ live=this.row.update(c,o,paper&&(o.t||0)<.98,o.wave||0)||live; live=this.crate.update(c,o.phase==='five'&&(o.t||0)>0)||live; live=this.ground.update(c,o.gy)||live; } else if(paper) live=true;
    return live;
  }
  shadows(o,live,n){ /* only the paper sets need them, and only when something in them has moved */
    if(o.macro){ this.sig=''; return; } const f=this.frontOut, sig=[this.front.rotation.y,this.spin,...this.plantM.uniforms.sway.value.toArray(),...this.plantM.uniforms.poke.value.toArray(),this.plantM.uniforms.grow.value,this.stage.q,this.sh.dir.x].map(v=>v.toFixed(3)).join()+(this.ready?this.row.sig()+this.crate.sig():'')+o.phase; const moved=sig!==this.sig; if(moved){ this.sig=sig; this.scene.updateMatrixWorld(); const w=this.stage.isB; if(w){ const q=this.stage.q; this.sh.aim(new THREE.Vector3(lerp(10,TX,q),70,lerp(0,ZC,q)),lerp(290,215,q),lerp(165,215,q)); } else this.sh.aim(new THREE.Vector3(8,112,0),142,126); this.sh.draw(w&&this.ready?[...this.casters,...(this.row.g.visible?this.row.casters:[]),...(this.crate.g.visible?this.crate.casters:[])]:this.casters); } this.stage.bake(moved); if(this.stage.n<16) this.more=true; else this.more=false; }
  render(cam,o,n,moving){ const sd=n*.7548; this.sh.u.sQ.value=moving?0:1; this.canM.uniforms.sSeed.value=this.plantM.uniforms.sSeed.value=this.alM.uniforms.sSeed.value=this.panel.material.uniforms.sSeed.value=this.tab.material.uniforms.sSeed.value=sd; R.setRenderTarget(rt); R.setClearColor(0,0); R.clear(true,true,true); R.render(this.scene,cam); if(this.ready&&this.ground.on&&o.phase==='five') this.ground.render(cam); }
}
