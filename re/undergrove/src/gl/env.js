import {THREE,R} from './core.js';
/* light rooms, built from glowing panels and folded into a prefiltered map. dir is where the panel hangs, seen from the object */
function room(base,panels){
  const s=new THREE.Scene(); const mk=(c,i)=>new THREE.MeshBasicMaterial({color:new THREE.Color(c[0]*i,c[1]*i,c[2]*i),side:THREE.DoubleSide,fog:false});
  const g=new THREE.SphereGeometry(500,48,24), col=new Float32Array(g.attributes.position.count*3); for(let i=0;i<g.attributes.position.count;i++){ const y=g.attributes.position.getY(i)/500, c=base(y); col.set(c,i*3); } g.setAttribute('color',new THREE.BufferAttribute(col,3));
  s.add(new THREE.Mesh(g,new THREE.MeshBasicMaterial({vertexColors:true,side:THREE.BackSide})));
  for(const p of panels){ const m=new THREE.Mesh(new THREE.PlaneGeometry(p.w,p.h),mk(p.c||[1,1,1],p.i)); const d=new THREE.Vector3(...p.d).normalize().multiplyScalar(p.r||200); m.position.copy(d); m.lookAt(0,0,0); if(p.roll)m.rotateZ(p.roll); s.add(m); }
  return s;
}
const mix=(a,b,t)=>a.map((x,i)=>x+(b[i]-x)*t);
export function envs(){
  const pm=new THREE.PMREMGenerator(R); const f=s=>pm.fromScene(s,0,1,2000,{size:512}).texture;
  /* the paper studio: warm walls all round, one tall window to the left, a long bounce to the right, two black flags that draw the edges */
  const studio=f(room(y=>y<-.02?mix([.60,.55,.46],[.44,.40,.33],Math.min(1,-y*1.2)):mix([.46,.43,.37],[.40,.385,.35],Math.min(1,y*1.1)),[
    {d:[-1,.42,.78],w:104,h:260,i:10.5,c:[1,.95,.87]},{d:[-1.05,.35,-.55],w:46,h:250,i:3.2,c:[1,.97,.92]},{d:[1,.30,.62],w:56,h:240,i:2.4,c:[.96,.98,1]},{d:[1,.2,-.6],w:30,h:240,i:4.6,c:[1,.95,.88]},{d:[0,1,.12],w:190,h:150,i:2.6},
    {d:[-.46,.05,.92],w:44,h:300,i:.03,r:190},{d:[.34,.05,1],w:78,h:300,i:.04,r:190},{d:[1,.05,.10],w:46,h:320,i:.03,r:190},{d:[-1,.05,.12],w:30,h:320,i:.03,r:190}]));
  /* under the lid: light falls in from the open top, the ground gives back very little */
  const under=f(room(y=>y>0?mix([.050,.034,.022],[.14,.115,.085],y):mix([.050,.034,.022],[.020,.013,.009],-y),[
    {d:[-.35,1,.62],w:170,h:120,i:10,c:[1,.93,.80]},{d:[-1,.55,.35],w:50,h:200,i:3.4,c:[1,.90,.74]},{d:[1,.35,.42],w:36,h:230,i:2.1,c:[.80,.90,1]},{d:[.1,.15,1],w:260,h:70,i:.32,c:[1,.92,.8]}]));
  pm.dispose(); return {studio,under};
}
