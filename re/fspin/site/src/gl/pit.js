import * as THREE from 'three'; import {U,material,share,RUBV,RUBF,METF,HEAT,FLOV,FLOF,BAKV,BAKF,LEDV,LEDF,KERF} from './mat.js'; import {GEOV} from './lib.js'; import {lathe} from './tyre.js'; import {lane} from './lane.js';
export const AX=.395,PITCH=.465,LAMP={x:.345,y:.62,z:.985,tilt:6*Math.PI/180}; const V3=(...a)=>new THREE.Vector3(...a);
const WH=[.86,.93,1.],RED=[1,.03,.016];
function rect(loc,size,W,col,tgt){const c=V3(...loc),d=V3(...tgt).sub(c).normalize(),z=d.clone().negate();                 // Blender: light looks down -Z, Y up track
  const x=V3(0,0,1).cross(z).normalize(),y=z.clone().cross(x);const L=W/(Math.PI*size[0]*size[1]);return{c,x:x.multiplyScalar(size[0]/2),y:y.multiplyScalar(size[1]/2),L:V3(...col).multiplyScalar(L)}}
export const RIG=()=>[rect([.10,-.62,1.95],[2.3,.16],70,WH,[0,-.05,.45]),rect([-2.4,-1.2,1.0],[.22,1.9],30,WH,[-.2,0,.4]),rect([2.9,-1.5,1.25],[1.3,1.5],85,WH,[.62,0,.40]),rect([-1.9,2.1,2.3],[1.6,.3],26,WH,[0,0,.6]),rect([0,2.35,.07],[5.2,.12],46,RED,[0,3,1]),rect([0,2.3,3.3],[4.2,.2],34,RED,[0,3,1.2])];
export const METALS={al:{c:[.30,.30,.315],e:[.86,.86,.87],m:[.33,.16,.35,0]},red:{c:[.62,.010,.012],e:[.95,.30,.26],m:[.27,.16,.35,.35]},st:{c:[.56,.54,.51],e:[.946,.914,.866],m:[.27,.16,.35,0]},ti:{c:[.34,.31,.28],e:[.594,.546,.498],m:[.32,.16,.35,0]},blk:{c:[.030,.030,.032],e:[.22,.22,.23],m:[.46,.16,.35,0]},cb:{c:[.030,.030,.032],e:[.20,.20,.21],m:[.42,.12,.35,0]}};
export function metal(k,def={},uni={},opt={}){const q=METALS[k],d={...def};if(q.m[3])d.COAT=1;return material(GEOV,METF,{uCol:{value:V3(...q.c)},uEdge:{value:V3(...q.e)},uM:{value:new THREE.Vector4(...q.m)},uQ:{value:new THREE.Vector4()},uEx:{value:0},uDim:{value:1},uSelf:{value:V3()},uSelfOn:{value:0},...uni},d,opt)}
export function part(G,k,mat,lod=0){const g=G[k][lod],m=share(mat,{uQ:{value:g.userData.q}});const o=new THREE.Mesh(g,m);o.frustumCulled=false;if(!lod)LODS.push([o,G[k][0],G[k][1]]);return o}
// a picture on the move is drawn with the lighter meshes, a still one with the full ones
const LODS=[];let lodNow=0;export function lod(k){if(k===lodNow)return;lodNow=k;for(const q of LODS)q[0].geometry=q[1+k]}
// profile strip pulled along x with uv for the baked light
function sweep(prof,x){const n=prof.length,p=new Float32Array(n*6),u=new Float32Array(n*4),ix=[];for(let s=0;s<2;s++)for(let i=0;i<n;i++){const q=s*n+i;p.set([s?x:-x,prof[i][0],prof[i][1]],q*3);u.set([s,1-i/(n-1)],q*2)}for(let i=0;i<n-1;i++)ix.push(i,i+n,i+n+1,i,i+n+1,i+1);
  const g=new THREE.BufferGeometry();g.setAttribute('position',new THREE.BufferAttribute(p,3));g.setAttribute('uv',new THREE.BufferAttribute(u,2));g.setIndex(ix);g.boundingSphere=new THREE.Sphere(V3(),1e9);return g}
export function pit(A){
  const{G,J,L,T}=A,bg=new THREE.Scene(),fg=new THREE.Scene(),mr=new THREE.Scene(),rest=new THREE.Group(),restM=new THREE.Group(),st={turn:[0,0,0],blur:[0,0,0],lamps:[1,1,1,1,1]};
  const e=L.e.m,V4=(...a)=>new THREE.Vector4(...a),lit={value:st.lamps};
  // --- tyres
  const og=lathe(J.ov,384),oS=lathe(J.ov.filter((_,i)=>i%4==0||i==J.ov.length-1),96),ig=lathe(J.iv,192,true),wheels=[],shared={tRub:{value:T.rub},tSide:{value:T.side},tE0:{value:T.e0},tE1:{value:T.e1},tTiles:{value:T.tiles},uLit:lit,uEm:{value:V4(e[0],e[1],e[2],e[3])},uLoc:{value:new THREE.Matrix3()}},free={value:0};
  for(let i=0;i<3;i++){const u={...shared,uEm2:{value:V3(1,1,1)},uTurn:{value:0},uBlur:{value:0},uIdx:{value:i},uPrint:{value:1},uAmb:{value:1},uFree:free,uDim:{value:1},uTile:{value:new Int32Array([-1,-1,-1,-1,-1,-1])}};
    // lamps 2..4 share one scale to keep the uniform small
    const m=material(RUBV,RUBF,u,i==2?{BAKED:1,FREE:1}:{BAKED:1}),o=new THREE.Mesh(og,m);o.position.set((i-1)*PITCH,0,AX);o.frustumCulled=false;(i<2?rest:fg).add(o);
    const ml=material(RUBV,RUBF,u,{BAKED:1,LOW:1,HDR:1,MIRROR:1},{side:THREE.BackSide}),om=new THREE.Mesh(oS,ml);om.position.copy(o.position);om.frustumCulled=false;(i<2?restM:mr).add(om);
    const b=new THREE.Mesh(new THREE.CylinderGeometry(.232,.232,i<2?.10:.10,96,1,true).rotateZ(Math.PI/2).translate(i<2?0:-.02,0,0),A.dark);b.position.copy(o.position);b.frustumCulled=false;(i<2?rest:fg).add(b);wheels.push({o,om,u,b})}
  const liner=new THREE.Mesh(ig,material(RUBV,RUBF,{...wheels[2].u,uAmb:{value:.22},uPrint:{value:0}},{PLAIN:1}));liner.position.copy(wheels[2].o.position);liner.frustumCulled=false;liner.visible=false;fg.add(liner);
  // --- right wheel hardware
  const hub=new THREE.Group();hub.position.set(PITCH,0,AX);fg.add(hub);const P={};
  for(const[k,m]of[['rim','al'],['nut','red'],['axle','st'],['disc','cb'],['bell','ti'],['bobbins','st'],['caliper','red']]){P[k]=part(G,k,metal(k==='rim'?'al':m,{LAMPS:1},{uLit:lit}));hub.add(P[k])}
  const heat={value:0};{const m=P.disc.material;m.fragmentShader=m.fragmentShader.replace(METF,HEAT);Object.assign(m.uniforms,{uHeat:heat,uPick:{value:0},uMute:{value:0},uRing:{value:V3(.100,.166,1)}})}
  const mm=metal('al',{LOW:1,HDR:1,MIRROR:1},{uLit:lit},{side:THREE.BackSide}),rm=part(G,'rim',mm,2);const hm=new THREE.Group();hm.position.copy(hub.position);hm.add(rm);mr.add(hm);
  // --- rims on the sides that look at each other, and a full hub on the far left for the last scene
  const rims=[],gap=metal('al',{LAMPS:1},{uLit:lit,uDim:{value:.34}}),plug=new THREE.CircleGeometry(.236,72).rotateY(Math.PI/2);for(const[w,d]of[[0,1],[1,-1],[1,1],[2,-1]]){const o=part(G,'rim',gap,2);o.position.set((w-1)*PITCH,0,AX);o.rotation.z=d<0?Math.PI:0;(w<2?rest:fg).add(o);rims.push(o)}
  const plugs=[0,1,2].map(i=>{const o=new THREE.Mesh(plug,A.dark);o.position.set((i-1)*PITCH-(i===2?.068:0),0,AX);o.frustumCulled=false;(i<2?rest:fg).add(o);return o});
  const hubL=[['rim','al'],['nut','red']].map(([k,m])=>{const o=part(G,k,metal(m,{LAMPS:1},{uLit:lit}));o.position.set(-PITCH,0,AX);o.rotation.z=Math.PI;o.visible=false;rest.add(o);return o});
  // --- stands, shaft, rails
  const red=metal('red',{LAMPS:1},{uLit:lit}),redm=metal('red',{LOW:1,HDR:1,MIRROR:1},{uLit:lit},{side:THREE.BackSide});for(const s of[-1,1]){const p=part(G,'plate',red);p.position.set(s*PITCH/2,0,0);rest.add(p);const q=part(G,'plate',redm,2);q.position.copy(p.position);restM.add(q)}
  const cyl=(r,x0,x1,y,z,seg=48)=>{const g=new THREE.CylinderGeometry(r,r,x1-x0,seg,1,true).rotateZ(Math.PI/2);const n=g.attributes.position.count,a=new Float32Array(n*4).fill(0);for(let i=0;i<n;i++){a[i*4]=g.attributes.position.getX(i);a[i*4+1]=g.attributes.position.getY(i);a[i*4+2]=g.attributes.position.getZ(i);a[i*4+3]=32}
    const nn=new Float32Array(n*2);for(let i=0;i<n;i++){const x=g.attributes.normal.getX(i),yy=g.attributes.normal.getY(i),z=g.attributes.normal.getZ(i),l=Math.abs(x)+Math.abs(yy)+Math.abs(z);let a=x/l,b=yy/l;if(z<0){const p=(1-Math.abs(b))*(a>=0?1:-1),q=(1-Math.abs(a))*(b>=0?1:-1);a=p;b=q}nn[i*2]=a*1023;nn[i*2+1]=b*1023}
    const h=new THREE.BufferGeometry();h.setAttribute('position',new THREE.BufferAttribute(a,4));h.setAttribute('normal',new THREE.BufferAttribute(nn,2));h.setAttribute('ao',new THREE.BufferAttribute(new Uint8Array(n*4).fill(56),4));h.setIndex(g.index);h.boundingSphere=new THREE.Sphere(V3(),1e9);h.userData={q:V4(0,0,0,1)};return[h,V3((x0+x1)/2,y,z)]};
  const addC=(sc,mat,...a)=>{const[h,p]=cyl(...a),m=share(mat,{uQ:{value:h.userData.q}});const o=new THREE.Mesh(h,m);o.position.copy(p);o.frustumCulled=false;sc.add(o);return o};
  const blk=metal('blk',{LAMPS:1},{uLit:lit}),steel=metal('st',{LAMPS:1},{uLit:lit});P.shaft=addC(rest,steel,.040,-.50,.42,0,AX);for(const y of[-.196,.196])addC(rest,blk,.012,-.27,.27,y,.0125,24);
  // --- lamps on their truss
  for(const z of[-.09,.09])addC(bg,blk,.024,-5,5,LAMP.y+.075,LAMP.z+z);
  const disc=new THREE.CircleGeometry(.1165,96).rotateX(Math.PI/2),lamps=[];disc.boundingSphere=new THREE.Sphere(V3(),1e9);
  for(let j=0;j<5;j++){const pos=V3((j-2)*LAMP.x,LAMP.y,LAMP.z),on={value:1},h=part(G,'lamp',metal('blk',{SELF:1},{uLit:lit}));h.position.copy(pos);h.rotation.x=LAMP.tilt;bg.add(h);h.material.uniforms.uSelf.value.copy(U.uLamp.value[j]);
    for(const[s,d]of[[bg,{}],[mr,{HDR:1,MIRROR:1}]]){const l=new THREE.Mesh(disc,material(LEDV,LEDF,{uOn:on},d,{side:THREE.DoubleSide}));l.position.set(0,.0065,0).applyAxisAngle(V3(1,0,0),LAMP.tilt).add(pos);l.rotation.x=LAMP.tilt;l.frustumCulled=false;s.add(l)}
    const hq=part(G,'lamp',metal('blk',{SELF:1,LOW:1,HDR:1,MIRROR:1},{uLit:lit},{side:THREE.BackSide}),2);hq.position.copy(pos);hq.rotation.x=LAMP.tilt;hq.material.uniforms.uSelf=h.material.uniforms.uSelf;hq.material.uniforms.uSelfOn=h.material.uniforms.uSelfOn;mr.add(hq);lamps.push({on,self:h.material.uniforms.uSelfOn})}
  const fz={value:new THREE.Vector2(90,91)};
  // --- floor and scenery
  const fg0=new THREE.PlaneGeometry(16,8.4,170,84).translate(2,-1.4,0);fg0.boundingSphere=new THREE.Sphere(V3(),1e9);
  const floor=new THREE.Mesh(fg0,material(FLOV,FLOF,{tAs:{value:T.as},tAsC:{value:T.asc},tWord:{value:T.word},tF0:{value:T.f0},tF1:{value:T.f1},tRef:{value:null},uFm:{value:V4(e[7],e[8],e[9],e[10])},uFm2:{value:V3((e[11]+e[12]+e[13])/3,0,0)},uWord:{value:V4(-.4253,-1.4850,0,36*Math.PI/180)},uWordS:{value:V4(-.45,2.47,.95,1)},uBox:{value:V4(...L.e.box)},uRes:{value:new THREE.Vector2()},uRefl:{value:1},uFa:{value:V4(0,0,9,1)},uSeg:{value:V4()},uWt:{value:new THREE.Vector2(.17,.17)},uLit:lit}));bg.add(floor);
  for(const k of['shutter','kerb']){const o=k==='kerb'?3:0,g=sweep(L[k].prof,L[k].x),u={uFz:fz,tMap:{value:T.b},uMx:{value:V3(L.b.m[o],L.b.m[o+1],L.b.m[o+2])}};for(let i=0;i<3;i++)u['uR'+i]={value:V4(...L.b.r[o+i])};
    for(const[s,d]of[[bg,{}],[mr,{HDR:1,MIRROR:1}]]){const m=new THREE.Mesh(g,material(BAKV,k==='kerb'?KERF:BAKF,k==='kerb'?{...u,tAs:{value:T.as}}:u,d,{side:THREE.DoubleSide}));m.frustumCulled=false;s.add(m)}}
  fg.add(rest);mr.add(restM);const mean=(e[4]+e[5]+e[6])/3;wheels.forEach(w=>w.u.uEm2.value.y=mean);
  const desk=lane(A,{fg,mr});
  return{desk,rims,plugs,hubL,heat,fz,rest,restM,liner,free,bg,fg,mr,wheels,hub,P,lamps,floor,st,hm,
    sync(){for(let i=0;i<3;i++){wheels[i].u.uTurn.value=st.turn[i];wheels[i].u.uBlur.value=st.blur[i]}hm.rotation.x=0;for(const k of['rim','nut','bell','disc','bobbins'])P[k].rotation.x=st.turn[2]*2*Math.PI;rm.rotation.x=P.rim.rotation.x;const R2=2*Math.PI;[0,1,1,2].forEach((w,i)=>rims[i].rotation.x=st.turn[w]*R2);hubL.forEach(o=>o.rotation.x=st.turn[0]*R2);let s=0;for(let j=0;j<5;j++){lamps[j].on.value=st.lamps[j];lamps[j].self.value=st.lamps[j]*.9;s+=st.lamps[j]}U.uG.value.z=s/5}}}
