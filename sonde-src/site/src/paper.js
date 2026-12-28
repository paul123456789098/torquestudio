// a folded leaflet drops out of the slot and opens one page at a time
import * as THREE from 'three'; import { U } from './gl.js'; import { UU } from './parts.js'; import { clamp,lerp,ss,damp } from './util.js'; import { hw } from './hw.js'; import { DRAWN } from './leaflet.js';
export const N=4,HP=122,WP=440; const SUB=10,ang=new Float32Array(N).fill(84),vel=new Float32Array(N); let mesh,pos,nor,z0,Un,uDec={value:null};
export function build(units,add){
  Un=units; z0=units.slot.z+15; const g=new THREE.BufferGeometry(),nv=N*(SUB+1)*2; pos=new Float32Array(nv*3); nor=new Float32Array(nv*3); const uv=new Float32Array(nv*2),ix=[]; for(let p=0;p<N;p++)for(let s=0;s<=SUB;s++)for(let k=0;k<2;k++){ const i=(p*(SUB+1)+s)*2+k; uv[i*2]=k; uv[i*2+1]=1-(p+s/SUB)/N; if(s<SUB&&k===0)ix.push(i,i+2,i+1,i+1,i+2,i+3) }
  g.setAttribute('position',new THREE.BufferAttribute(pos,3).setUsage(THREE.DynamicDrawUsage)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3).setUsage(THREE.DynamicDrawUsage)); g.setAttribute('uv',new THREE.BufferAttribute(uv,2)); g.setIndex(ix);
  const m=hw({name:'paper',defs:{FREE:1},col:[.8,.77,.7],rou:.82,det:'dL',ds:.05,dt:.05,side:THREE.DoubleSide,un:{tDecP:uDec},extra:'uniform sampler2D tDecP;',surf:'{vec3 pc=texture2D(tDecP,vU).rgb;pc=pow(pc,vec3(2.2));bool bk=dot(vN,cameraPosition-vW)<0.;col=bk?vec3(.70,.67,.60):pc;}'});
  mesh=new THREE.Mesh(g,m); mesh.frustumCulled=false; mesh.layers.enable(1); add(mesh,units.m2.z-20,units.slot.z+UU); DRAWN.then(t=>{uDec.value=t;fresh=true}); shape();
}
let fresh=true;
function shape(){ let y=2.2,z=z0; for(let p=0;p<N;p++){ const a=ang[p]*Math.PI/180*(p%2?-1:1),dy=Math.sin(a),dz=-Math.cos(a); for(let s=0;s<=SUB;s++){ const t=s/SUB,b=Math.sin(Math.PI*t)*(p%2?-1:1)*2.4*clamp(1-ang[p]/90),yy=y+dy*HP*t+b*-dz,zz=z+dz*HP*t+b*dy, db=Math.cos(Math.PI*t)*Math.PI/HP*(p%2?-1:1)*2.4; let ny=-dz+0,nz=dy; ny-=0; const nn=Math.hypot(ny-db*dy,nz-db*dz)||1; for(let k=0;k<2;k++){ const i=((p*(SUB+1)+s)*2+k)*3; pos[i]=(k-.5)*WP*U; pos[i+1]=zz*U; pos[i+2]=yy*U; nor[i]=0; nor[i+1]=(nz-db*dz)/nn; nor[i+2]=(ny-db*dy)/nn } } y+=dy*HP; z+=dz*HP }
  const g=mesh.geometry; g.attributes.position.needsUpdate=g.attributes.normal.needsUpdate=true }
export function update(z,dt,h){ const lead=(z0-(z-h))/HP; let mv=fresh; fresh=false; // how many pages would fit between the slot and the lower edge of the window
  for(let p=0;p<N;p++){ const to=lerp(84,p%2?7:9,ss(p+.18,p+1.12,lead)); const f=(to-ang[p])*70-vel[p]*11.5; vel[p]+=f*dt; ang[p]+=vel[p]*dt; if(Math.abs(to-ang[p])>.02||Math.abs(vel[p])>.05)mv=true; else {ang[p]=to;vel[p]=0} if(ang[p]>87){ang[p]=87;vel[p]*=-.2} }
  if(mv)shape(); return mv }
