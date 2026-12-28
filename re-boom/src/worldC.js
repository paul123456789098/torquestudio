// World C: everything the blasts threw into the air has landed at the bottom of the page. A real pile, it can be grabbed
import * as THREE from 'three';
import RAPIER from '@dimforge/rapier3d-compat';
import {bindFrame,U,LIGHT,lods,thing,bothFaces} from './jewel.js';
import {clamp,mix,seg,smooth,halton} from './stage.js';
import HULL from './hull.json';
import {bytes,inflate} from './assets.js';
globalThis.__physics=async()=>(await inflate(await bytes('physics.bin'))).buffer;
const D=Math.PI/180,V=(x=0,y=0,z=0)=>new THREE.Vector3(x,y,z),Qe=(x,y,z)=>new THREE.Quaternion().setFromEuler(new THREE.Euler(x,y,z));
const ZB=-1.35,ZF=1.15;
export function createC(S,G,T){
  let FOV=26,TF=Math.tan(13*D),CY=2.6,CZ=10,PITCH=Math.atan(.65/10);
  const {gl}=S,sc=new THREE.Scene(),cam=new THREE.PerspectiveCamera(FOV,1,.1,60);sc.matrixAutoUpdate=false;const objs=[];
  const add=(geo,o={},inst=0)=>thing(sc,objs,geo,o,inst);
  const bg=S.quadMat(LIGHT+`uniform sampler2D tR;uniform mat4 iVP;uniform vec3 uCam;uniform float uSeed,uTop;void main(){vec4 q=iVP*vec4(v*2.-1.,1.,1.);vec3 d=normalize(q.xyz/q.w-uCam);
      vec3 wall=mix(vec3(.0062,.0042,.0225),vec3(.0210,.0118,.067),exp(-pow(length((v-vec2(.5,.42))*vec2(1.0,1.35)),2.)*4.5));vec3 c=wall;
      if(d.y<-.0005){float t=-uCam.y/d.y;vec3 p=uCam+d*t;vec4 mic=texture(uMicro,p.xz*.42);float sm=mic.b;vec3 N=normalize(vec3((mic.r-.5)*.012,1.,(mic.g-.5)*.012));float nv=clamp(-d.y,.02,1.),rough=.11+(sm-.46)*.07,F=.04+.96*pow(1.-nv,5.);
        float rh=.010+.105*sat(min(textureLod(tR,v,1.5).a,textureLod(tR,v+vec2(0.,.03),3.).a)*.6);vec2 j=vec2(hash12(gl_FragCoord.xy+uSeed),hash12(gl_FragCoord.yx+uSeed+7.))-.5;vec3 rf=vec3(0.);int nr=uLo>.5?5:9;for(int i=0;i<nr;i++){float a=float(i)*2.4+j.x*6.28,r=sqrt((float(i)+.5+j.y)/float(nr));vec2 of=vec2(cos(a),sin(a)*2.2)*r*rough*rh+N.xz*.03;rf+=textureLod(tR,v+of,.6+rh*22.*rough).rgb;}rf/=float(nr);
        float kv=keyVis(p,vec3(0,1,0));vec3 irr=softDiff(p,vec3(0,1,0),kv)*.3183;vec3 fl=vec3(.022,.015,.066)*(.95+.1*sm)*irr*mix(.35,1.,kv)+rf*F+rectSpec(p,reflect(d,N),max(rough,.12),kv)*F*.35;c=mix(fl,wall,smoothstep(2.0,-7.,p.z)*smoothstep(-1.5,-7.,p.z));}
      c*=1.-.86*exp(-max(uTop-gl_FragCoord.y,0.)*uSeedK());o=vec4(c,1.);}`.replace('uSeedK()','uTopK').replace('uTop;','uTop,uTopK;'),{...U,tR:{value:null},iVP:{value:new THREE.Matrix4()},uCam:{value:V()},uSeed:{value:0},uTop:{value:1e6},uTopK:{value:.02}});
  const floor=S.backdrop(bg);sc.add(floor);
  // ---------- things
  let seed=77;const R=()=>{seed=(seed*16807)%2147483647;return seed/2147483647;};
  const KL=1.42,KC=.225,KH=.250,KP=.92,NC=104,NH=50;const items=[];
  for(const [k,x,z,r] of[['B',-2.75,-.55,.16],['O',-.35,-.35,-.20],['M',2.25,-.55,-.14]]){const g=G[k];g.computeBoundingBox();const c=g.boundingBox.getCenter(V());items.push({t:'L',k,q0:Qe(-.05,r,{B:.30,O:-.12,M:-.09}[k]),m:add(lods(G,k),{pat:1,patP:[{B:2.83,O:1.96,M:-.52}[k],.735,430,26]}),c,s:KL,p:V(x,3.6+Math.abs(x)*.5,z),q:Qe(-.05,r,r*.7),dl:.02+Math.abs(x+.35)*.06});}
  const PK=[['p_front',0],['p_up',0],['p_up',0],['p_up',0],['p_low',0],['p_mid',0],['p_mid',0],['p_low',0]];PK.forEach(([k],i)=>{const g=G[k];const n=k==='p_up'?V(0,Math.sin(44*D),Math.cos(44*D)):k==='p_low'?V(0,-Math.sin(42*D),Math.cos(42*D)):V(0,0,1);items.push({t:'P',k,m:add(lods(G,k),{pat:2,patP:[0,0,110,13]}),badge:k==='p_front'?add(lods(G,'badge')):null,c:n.multiplyScalar(.9),s:KP,p:V((R()-.5)*6.2,5.6+R()*4,(R()-.5)*1.2),q:Qe(R()*6,R()*6,R()*6),dl:.5+R()*.9});});
  items.push({t:'N',k:'neck',m:add(lods(G,'neck'),{side:THREE.DoubleSide,knurl:1}),c:V(0,1.05,0),s:KP,p:V(.9,8,.2),q:Qe(.6,0,.9),dl:.8});
  const coins=add(lods(G,'coin','ls'),{pat:4,patP:[0,0,84,19],coin:1,iso:1},NC),loops=add(bothFaces(lods(G,'r_loop','ls')),{},NC),chips=add(lods(G,'chip','ls'),{},NH),chipL=add(bothFaces(lods(G,'r_loop','ls'),.92,.018),{},NH);const CC=[[.62,.018,.045],[.075,.045,.30],[.78,.76,.74],[.030,.026,.055]];for(let i=0;i<NH;i++){const c=CC[i%4];chips.userData.A.setXYZW(i,...c,1);}
  for(let i=0;i<NC;i++)items.push({t:'C',i,s:KC*(.94+R()*.12),p:V((R()-.5)*7.0,5.5+R()*6.5,(R()-.5)*1.7),q:Qe(R()*6,R()*6,R()*6),dl:.35+R()*1.7});
  for(let i=0;i<NH;i++)items.push({t:'H',i,s:KH,p:V((R()-.5)*7.0,5.5+R()*6.5,(R()-.5)*1.7),q:Qe(R()*6,R()*6,R()*6),dl:.35+R()*1.7});
  const L=S.lamp;const rig=[L([-3.4,5.4,4.0],[0,.5,0],4.4,2.2,[13.5,12.4,12.2]),L([5.6,2.4,-2.0],[.2,.6,0],.6,4.0,[9,4.8,30]),L([-5.8,2.0,-1.8],[0,.6,0],.5,3.8,[28,4.0,9]),L([.4,5.0,-3.6],[0,.7,0],6.4,.7,[13,10.5,18]),L([5.4,3.6,5.4],[.6,.7,0],2.0,3.0,[7.5,6.4,7.8]),L([-1.6,2.6,9.0],[0,.8,0],7.5,1.6,[5.2,4.6,4.9])];
  const room=S.room(`float y=n.y;c=mix(vec3(.018,.010,.040),vec3(.060,.040,.15),smoothstep(-.7,.5,y));float a=atan(n.x,-n.z);c+=vec3(.95,.80,.70)*smoothstep(.40,.85,y)*(.35+.65*smoothstep(-.2,.75,sin(a*3.+.6)))*.40;c+=vec3(.42,.31,.30)*smoothstep(.25,.95,n.z)*smoothstep(-.25,.3,y)*.42;`);
  const C={cam,sc,objs,off:0,ready:false,started:false,busy:false,items,grab:null,time:0};let world=null,wall=[];
  const _p=V(),_q=new THREE.Quaternion(),_s=V(),_m=new THREE.Matrix4(),_m2=new THREE.Matrix4();
  C.init=async()=>{await RAPIER.init();world=new RAPIER.World({x:0,y:-17,z:0});world.timestep=1/60;C.R=RAPIER;const fx=(d)=>world.createCollider(d.setFriction(.55).setRestitution(.18));fx(RAPIER.ColliderDesc.cuboid(30,1,30).setTranslation(0,-1,0));fx(RAPIER.ColliderDesc.cuboid(30,30,1).setTranslation(0,20,ZB-1));fx(RAPIER.ColliderDesc.cuboid(30,30,1).setTranslation(0,20,ZF+1));
    wall=[-1,1].map(s=>world.createCollider(RAPIER.ColliderDesc.cuboid(1,30,30).setTranslation(s*5,20,0).setFriction(.3)));
    for(const it of items){const b=world.createRigidBody(RAPIER.RigidBodyDesc.dynamic().setTranslation(it.p.x,it.p.y,it.p.z).setRotation(it.q).setLinearDamping(.05).setAngularDamping(it.k==='O'?3.2:it.t==='L'?1.8:.3).setCanSleep(true));it.b=b;const col=d=>world.createCollider(d.setFriction(.5).setRestitution(.22).setDensity(it.t==='L'?1.6:it.t==='C'?3.2:1.2),b);
      if(it.t==='C'||it.t==='H'){const h=(it.t==='C'?.098:.088)*it.s,r=(it.t==='C'?.985:1)*it.s;col(RAPIER.ColliderDesc.roundCylinder(h-.006,r-.006,.006).setRotation(Qe(Math.PI/2,0,0)));}
      else if(it.t==='L'){for(const [x,y,w,h] of HULL[it.k])col(RAPIER.ColliderDesc.cuboid(w*it.s,h*it.s,.21*it.s).setTranslation((x-it.c.x)*it.s,(y-it.c.y)*it.s,0));}
      else{const P=G[it.k+'_l'].attributes.position,a=[];for(let i=0;i<P.count;i+=3)a.push((P.getX(i)-it.c.x)*it.s,(P.getY(i)-it.c.y)*it.s,(P.getZ(i)-it.c.z)*it.s);col(RAPIER.ColliderDesc.convexHull(new Float32Array(a)));}
      b.setEnabled(false);}
    C.ready=true;};
  const cast=(x,y)=>{const nd=V(x/S.W*2-1,1-(y+C.off)/S.H*2,.5).unproject(cam),o=cam.position,d=nd.sub(o).normalize();return{o,d};};
  C.pick=(x,y)=>{if(!world||!C.started)return null;const {o,d}=cast(x,y),ray=new RAPIER.Ray(o,d);const h=world.castRay(ray,40,true,undefined,undefined,undefined,undefined,c=>!!c.parent());if(!h)return null;const b=h.collider.parent();if(!b)return null;return{b,toi:h.timeOfImpact,p:V().copy(o).addScaledVector(d,h.timeOfImpact)};};
  C.take=(x,y)=>{const h=C.pick(x,y);if(!h)return false;const t=h.b.translation(),q=h.b.rotation();C.grab={b:h.b,l:h.p.clone().sub(V(t.x,t.y,t.z)).applyQuaternion(new THREE.Quaternion(q.x,q.y,q.z,q.w).invert()),z:h.p.z,x,y};h.b.wakeUp();C.frozen=false;C.since=0;C.still=0;return true;};
  C.move=(x,y)=>{if(C.grab){C.grab.x=x;C.grab.y=y;C.grab.b.wakeUp();}};C.drop=()=>{C.grab=null;};
  C.kick=(x,y)=>{const h=C.pick(x,y);if(!h)return;C.frozen=false;C.since=0;C.still=0;world.forEachRigidBody(b=>{const t=b.translation(),dx=t.x-h.p.x,dy=t.y-h.p.y,dz=t.z-h.p.z,l=Math.hypot(dx,dy,dz);if(l<1.6){const k=(1.6-l)*b.mass()*3.2;b.applyImpulse({x:dx/(l+.2)*k,y:(dy/(l+.2)+1.3)*k,z:dz/(l+.2)*k*.5},true);}});};
  // s5: {vis visible height in px, off, H, W}
  C.update=(s5,dt)=>{const {H,W}=s5,asp=W/H;if(s5.pt){CZ=18;CY=4.7;TF=2.74/asp/CZ;PITCH=Math.atan(CY/CZ)-Math.atan((1-2*W*.155/H)*TF);}else{CZ=10;CY=2.6;TF=Math.tan(13*D);PITCH=Math.atan(.65/10);}FOV=2*Math.atan(TF)/D;cam.fov=FOV;cam.aspect=asp;cam.position.set(0,CY,CZ);cam.rotation.set(-PITCH,0,0);cam.clearViewOffset();cam.updateProjectionMatrix();cam.updateMatrixWorld(true);C.off=s5.off;C.ex=s5.ex||0;if(!C.ready)return false;
    const hw=s5.pt?2.50:Math.min(6.5,TF*asp*(CZ-.0)*.985);if(Math.abs(hw-(C.hw||0))>.002){C.hw=hw;wall.forEach((c,i)=>c.setTranslation({x:(i?1:-1)*(hw+1),y:20,z:0}));items.forEach(it=>it.b.isEnabled()&&it.b.wakeUp());C.frozen=false;C.since=0;C.still=0;}
    if(!C.started&&s5.vis>(s5.from||H*.22)){C.started=true;C.time=0;const f=Math.min(1,hw/4.1);if(s5.pt)items.forEach(it=>{const L=it.t==='L';it.x=it.t==='C'?it.i>=58:it.t==='H'?it.i>=26:false;it.b.setTranslation(L?{x:{B:-1.80,O:-.31,M:1.45}[it.k],y:3.0+(it.k==='O'?.7:0),z:it.p.z+.1}:{x:it.p.x*f,y:4.2+(it.p.y-5.5)*.8,z:it.p.z},false);});else if(f<1)items.forEach(it=>it.b.setTranslation({x:it.p.x*f,y:it.p.y+(1-f)*3*R(),z:it.p.z},false));}
    if(!C.started)return false;let awake=false;C.time+=dt;
    if(C.time<4)items.forEach(it=>{if(!it.on&&!it.x&&C.time>it.dl){it.on=true;it.b.setEnabled(true);it.b.setLinvel({x:(R()-.5)*1.5,y:-3-R()*3,z:0},true);const w=it.t==='L'?.6:8;it.b.setAngvel({x:(R()-.5)*w,y:(R()-.5)*w,z:(R()-.5)*w},true);}});
    if(C.grab){const g=C.grab,{o,d}=cast(g.x,g.y);const t=(g.z-o.z)/d.z;const tx=o.x+d.x*t,ty=Math.max(.05,o.y+d.y*t);const b=g.b,bt=b.translation(),br=b.rotation();const at=g.l.clone().applyQuaternion(new THREE.Quaternion(br.x,br.y,br.z,br.w)).add(V(bt.x,bt.y,bt.z));const e=V(tx-at.x,ty-at.y,mix(at.z,.55,.6)-at.z);const v=b.linvel(),av=b.angvel();const k=14;b.setLinvel({x:mix(v.x,clamp(e.x*k,-22,22),.55),y:mix(v.y,clamp(e.y*k,-22,22),.55),z:mix(v.z,clamp(e.z*k,-10,10),.4)},true);const tq=at.clone().sub(V(bt.x,bt.y,bt.z)).cross(e).multiplyScalar(5);b.setAngvel({x:av.x*.9+tq.x,y:av.y*.9+tq.y,z:av.z*.9+tq.z},true);}
    if(C.frozen)return false;
    // the letters come down on their feet, then physics takes over
    if(C.time<3.4)for(const it of items){if(it.t!=='L'||!it.on||C.grab)continue;const r=it.b.rotation(),w=it.b.angvel();_q.set(-r.x,-r.y,-r.z,r.w).premultiply(it.q0);if(_q.w<0)_q.set(-_q.x,-_q.y,-_q.z,-_q.w);const a=2*Math.acos(Math.min(1,_q.w)),sn=Math.sqrt(Math.max(1e-9,1-_q.w*_q.w)),k=Math.min(a*9,7)/sn;it.b.setAngvel({x:mix(w.x,_q.x*k,.3),y:mix(w.y,_q.y*k,.3),z:mix(w.z,_q.z*k,.3)},true);}
    const n=Math.max(1,Math.min(3,Math.round(dt*60)));world.timestep=clamp(dt/n,1/240,1/50);for(let i=0;i<n;i++)world.step();
    let live=C.time<3||!!C.grab;C.since=C.grab?0:(C.since||0)+dt;
    for(const it of items){const b=it.b;if(!it.on||b.isSleeping())continue;const v=b.linvel(),w=b.angvel(),sv=Math.hypot(v.x,v.y,v.z),sw=Math.hypot(w.x,w.y,w.z);it.q=sv<.6&&sw<8?(it.q||0)+dt:0;const d=it.q>.25&&!C.grab;if(d!==!!it.d){it.d=d;b.setLinearDamping(d?4:.05);b.setAngularDamping(d?9:it.k==='O'?3.2:it.t==='L'?1.8:.3);}if(sv>.10||sw>.45)live=true;}
    C.still=live?0:(C.still||0)+dt;if(C.still>.3||(C.since>5.5&&C.time>6.5))C.frozen=true;const moved=!C.frozen;
    for(const it of items){const t=it.b.translation(),r=it.b.rotation();_p.set(t.x,t.y,t.z);_q.set(r.x,r.y,r.z,r.w);const on=it.on;if(it.t==='C'||it.t==='H'){_m.compose(_p,_q,_s.setScalar(on?it.s:0));const [a,b]=it.t==='C'?[coins,loops]:[chips,chipL];a.setMatrixAt(it.i,_m);a.userData.B.setXYZW(it.i,r.x,r.y,r.z,r.w);b.setMatrixAt(it.i,_m);b.userData.B.setXYZW(it.i,r.x,r.y,r.z,r.w);}
      else{it.m.visible=!!on;it.m.matrix.compose(_p,_q,_s.setScalar(it.s)).multiply(_m2.makeTranslation(-it.c.x,-it.c.y,-it.c.z));if(it.badge){it.badge.visible=!!on;it.badge.matrix.copy(it.m.matrix);}}}
    for(const m of[coins,loops,chips,chipL]){m.instanceMatrix.needsUpdate=true;m.userData.B.needsUpdate=true;}C.busy=moved;return moved;};
  const hide=[floor,loops,chipL];const setCam=(rt,n)=>{const w=S.pw,h=S.ph,k0=h/S.H;let ox=S.jit[0],oy=S.jit[1]+C.off*k0;cam.position.set(0,CY,CZ);if(n>1){const r=Math.sqrt(halton(n,5))*.022,a=halton(n,7)*6.283,lx=Math.cos(a)*r,ly=Math.sin(a)*r;cam.position.x+=lx;cam.position.y+=ly;const k=h/2/TF/(CZ-.2);ox-=lx*k;oy+=ly*k;}cam.setViewOffset(w,h,ox,oy,w,h);cam.updateMatrixWorld(true);};
  const vis=o=>C.started&&o.visible;
  C.prepare=(rt,n)=>{sc.updateMatrixWorld(true);setCam(rt,n);S.rig(rig);S.setRoom(room,1);U.uGold.value=.40;U.uShOn.value=1;U.uSparkE.value.setScalar(0);U.uCoreC.value.setScalar(0);U.uFloor.value.set(.024,.017,.073,1);if(!C.started&&S.pw>64)objs.forEach(o=>o.visible=false);else [coins,loops,chips,chipL].forEach(o=>o.visible=true);S.level(objs,2);S.shadow(sc,rig[0],[0,.6,0],58,n,hide);
    gl.setRenderTarget(S.T.mir);gl.setClearColor(new THREE.Color(.0062,.0043,.0225),1);gl.clear();sc.matrix.makeScale(1,-1,1);sc.matrixWorldNeedsUpdate=true;sc.updateMatrixWorld(true);S.rig(rig,-1);U.uShOn.value=0;U.uFloor.value.w=0;for(const o of objs)if(o.visible)bindFrame(o,cam);floor.visible=loops.visible=chipL.visible=false;gl.render(sc,cam);floor.visible=true;loops.visible=chipL.visible=C.started||S.pw<=64;U.uShOn.value=1;U.uFloor.value.w=1;S.rig(rig);sc.matrix.identity();sc.matrixWorldNeedsUpdate=true;sc.updateMatrixWorld(true);gl.setClearColor(0,1);bg.uniforms.tR.value=S.T.mir.texture;};
  C.draw=(rt,n)=>{bg.uniforms.iVP.value.multiplyMatrices(cam.matrixWorld,cam.projectionMatrixInverse);bg.uniforms.uCam.value.copy(cam.position);bg.uniforms.uSeed.value=n*13.7;const k=S.ph/S.H;bg.uniforms.uTop.value=(S.H+C.off+(C.ex||0))*k;bg.uniforms.uTopK.value=.018/k;S.level(objs,S.rest?0:1);for(const o of objs)if(o.visible)bindFrame(o,cam);gl.render(sc,cam);};
  C.done=()=>{cam.position.set(0,CY,CZ);cam.clearViewOffset();cam.updateProjectionMatrix();cam.updateMatrixWorld(true);};
  return C;
}
