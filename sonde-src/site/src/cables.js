// draws the ropes: one tube geometry, forty instances, positions in a small float texture; plugs as instances of the modelled part
import * as THREE from 'three'; import { hw,cableDepth } from './hw.js'; import { Ropes,NC,NN } from './ropes.js'; import REST from './rest.json'; import { U } from './gl.js'; import { PART } from './parts.js';
export const ropes=new Ropes(REST); let tex,data,plugs=[],mesh; const M=new THREE.Matrix4(),X=new THREE.Vector3(),Y=new THREE.Vector3(),Z=new THREE.Vector3(),O=new THREE.Vector3(),roll=Array.from({length:NC},(_,i)=>new THREE.Vector3(0,1,0));
const VSC=`uniform highp sampler2D uRope;
attribute float aId;
vec3 nd(int n){n=clamp(n,1,${NN-1});vec3 a=texelFetch(uRope,ivec2(n,int(aId)),0).xyz;return vec3(a.x,a.z,-a.y)*.01;}
void cable(inout vec3 p,inout vec3 n){float t=p.y*${(NN-2).toFixed(1)}+1.,f=fract(t);int i=int(t);if(i>${NN-2}){i=${NN-2};f=1.;}
vec3 a=nd(i-1),b=nd(i),c=nd(i+1),d=nd(i+2);vec3 na=texelFetch(uRope,ivec2(clamp(i,1,${NN-1}),int(aId)+${NC}),0).xyz,nb=texelFetch(uRope,ivec2(clamp(i+1,1,${NN-1}),int(aId)+${NC}),0).xyz;if(i==1)a=2.*b-c;if(i>=${NN-2})d=2.*c-b;
vec3 q=.5*((2.*b)+(-a+c)*f+(2.*a-5.*b+4.*c-d)*f*f+(-a+3.*b-3.*c+d)*f*f*f),T=normalize(.5*((-a+c)+2.*(2.*a-5.*b+4.*c-d)*f+3.*(-a+3.*b-3.*c+d)*f*f));
vec3 s=mix(na,nb,f);s=vec3(s.x,s.z,-s.y);s=normalize(s-T*dot(s,T));vec3 w=cross(s,T);n=s*p.x+w*p.z;p=q+n*.0195;}`;
export function build(group){
  data=new Float32Array(NC*NN*8); tex=new THREE.DataTexture(data,NN,NC*2,THREE.RGBAFormat,THREE.FloatType); tex.minFilter=tex.magFilter=THREE.NearestFilter; tex.generateMipmaps=false;
  const rad=9,len=60,pos=[],nor=[],idx=[],uv=[]; for(let j=0;j<=len;j++)for(let i=0;i<=rad;i++){const a=i/rad*Math.PI*2;pos.push(Math.cos(a),j/len,Math.sin(a));nor.push(Math.cos(a),0,Math.sin(a));uv.push(i/rad,j/len)} for(let j=0;j<len;j++)for(let i=0;i<rad;i++){const a=j*(rad+1)+i,b=a+rad+1;idx.push(a,b,a+1,b,b+1,a+1)}
  const g=new THREE.InstancedBufferGeometry(); g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3)); g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2)); g.setIndex(idx); g.setAttribute('aId',new THREE.InstancedBufferAttribute(Float32Array.from({length:NC},(_,i)=>i),1)); g.instanceCount=NC;
  const un={uRope:{value:tex}}; const m=hw({name:'cable',col:[.88,.115,.008],rou:.42,defs:{CABLE:1},cableVS:VSC,un,side:THREE.DoubleSide}); mesh=new THREE.Mesh(g,m); mesh.frustumCulled=false; mesh.layers.set(0); mesh.layers.enable(2); cableDepth.make(VSC,un); group.add(mesh);
  PART.plug.updateMatrixWorld(true); PART.plug.traverse(o=>{ if(o.isMesh){ const k=new THREE.InstancedMesh(o.geometry,o.material,NC); k.frustumCulled=false; k.layers.enable(1); plugs.push(k); group.add(k) } }); write();
}
/** carries a normal along every rope without twisting it, so the tube keeps its girth in the bends */
const nx0=new Float32Array(NC*3); function frames(p){ for(let c=0;c<NC;c++){ let nx=nx0[c*3],ny=nx0[c*3+1],nz=nx0[c*3+2]; if(!(nx||ny||nz)){nx=0;ny=0;nz=1} for(let i=1;i<NN;i++){ const a=(c*NN+Math.max(1,i-1))*3,b=(c*NN+Math.min(NN-1,i+1))*3; let tx=p[b]-p[a],ty=p[b+1]-p[a+1],tz=p[b+2]-p[a+2]; const l=1/(Math.hypot(tx,ty,tz)||1); tx*=l;ty*=l;tz*=l; const d=nx*tx+ny*ty+nz*tz; nx-=d*tx;ny-=d*ty;nz-=d*tz; let m=Math.hypot(nx,ny,nz); if(m<.05){ nx=ty;ny=-tx;nz=0; m=Math.hypot(nx,ny); if(m<.05){nx=0;ny=tz;nz=-ty;m=Math.hypot(ny,nz)} } nx/=m;ny/=m;nz/=m; if(i===1){nx0[c*3]=nx;nx0[c*3+1]=ny;nx0[c*3+2]=nz} const o=((NC+c)*NN+i)*4; data[o]=nx;data[o+1]=ny;data[o+2]=nz } } }
export function write(){
  const p=ropes.p; for(let i=0;i<NC*NN;i++){data[i*4]=p[i*3];data[i*4+1]=p[i*3+1];data[i*4+2]=p[i*3+2]} frames(p); tex.needsUpdate=true;
  for(let c=0;c<NC;c++){ const i=c*NN*3; O.set(p[i]*U,p[i+2]*U,-p[i+1]*U); Z.set(p[i+3]*U,p[i+5]*U,-p[i+4]*U).sub(O).normalize(); const r=roll[c]; if(ropes.on[c])r.lerp(Y.set(0,1,0),.2); Y.copy(r).addScaledVector(Z,-r.dot(Z)).normalize(); r.copy(Y); X.crossVectors(Y,Z); M.makeBasis(X,Y,Z).setPosition(O); for(const k of plugs)k.setMatrixAt(c,M) }
  for(const k of plugs)k.instanceMatrix.needsUpdate=true;
}
export function show(v){ mesh.visible=v; plugs.forEach(k=>k.visible=v) }
