import {THREE,rnd,clamp} from './core.js';
import {SOILFS,soilMaps} from './soil.js';
/* loose crumbs of ground: real little bodies that sit on the edge of the cut, hang under it and fall past you */
const hash=(x,y,z)=>{ let h=Math.imul(x,374761393)^Math.imul(y,668265263)^Math.imul(z,2147483647); h=Math.imul(h^h>>>13,1274126177); return ((h^h>>>16)>>>0)/4294967296; };
function vn(x,y,z){ const i=Math.floor(x),j=Math.floor(y),k=Math.floor(z),f=x-i,g=y-j,h=z-k,s=t=>t*t*(3-2*t),u=s(f),v=s(g),w=s(h),L=(a,b,t)=>a+(b-a)*t; return L(L(L(hash(i,j,k),hash(i+1,j,k),u),L(hash(i,j+1,k),hash(i+1,j+1,k),u),v),L(L(hash(i,j,k+1),hash(i+1,j,k+1),u),L(hash(i,j+1,k+1),hash(i+1,j+1,k+1),u),v),w)*2-1; }
export function clodGeo(seed,sub=9){ /* a cube blown up to a ball, then broken by four sizes of noise */
  const P=[],I=[],n=sub+1,o=seed*7.31; const faces=[[0,1,2],[1,2,0],[2,0,1]]; for(const[a,b,c]of faces)for(const s of[-1,1]){ const k0=P.length/3; for(let j=0;j<=sub;j++)for(let i=0;i<=sub;i++){ const v=[0,0,0]; v[a]=Math.tan((i/sub*2-1)*.7853982); v[b]=Math.tan((j/sub*2-1)*.7853982); v[c]=s; const l=Math.hypot(...v); P.push(v[0]/l,v[1]/l,v[2]/l); } for(let j=0;j<sub;j++)for(let i=0;i<sub;i++){ const q=k0+j*n+i; s>0?I.push(q,q+1,q+n,q+1,q+n+1,q+n):I.push(q,q+n,q+1,q+1,q+n,q+n+1); } }
  const N=P.length/3,A=new Float32Array(N),D=new Float32Array(N), sx=.80+.35*hash(seed,1,2), sy=.66+.26*hash(seed,3,4); const rad=(x,y,z)=>{ const a=vn(x*1.35+o,y*1.35,z*1.35), b=vn(x*3.1+o,y*3.1+5,z*3.1), c=vn(x*7.3,y*7.3+o,z*7.3), d=vn(x*15.+o,y*15.,z*15.); return 1+.34*a+.20*b+.13*(.5-Math.abs(c))+.05*d; };
  const nor=new Float32Array(N*3), pos=new Float32Array(N*3); const at=(x,y,z)=>{ const r=rad(x,y,z); return [x*r*sx,y*r*sy,z*r]; };
  for(let i=0;i<N;i++){ const x=P[i*3],y=P[i*3+1],z=P[i*3+2], p=at(x,y,z); pos.set(p,i*3); const e=.03, t=Math.abs(y)<.9?[z,0,-x]:[1,0,0], tl=Math.hypot(...t); const u=t.map(v=>v/tl), w=[y*u[2]-z*u[1],z*u[0]-x*u[2],x*u[1]-y*u[0]]; const mv=(d,s)=>{ const q=[x+d[0]*s,y+d[1]*s,z+d[2]*s],l=Math.hypot(...q); return at(q[0]/l,q[1]/l,q[2]/l); }; const a=mv(u,e),b=mv(u,-e),c=mv(w,e),d=mv(w,-e), U=[a[0]-b[0],a[1]-b[1],a[2]-b[2]],W=[c[0]-d[0],c[1]-d[1],c[2]-d[2]]; let q=[U[1]*W[2]-U[2]*W[1],U[2]*W[0]-U[0]*W[2],U[0]*W[1]-U[1]*W[0]]; if(q[0]*x+q[1]*y+q[2]*z<0) q=q.map(v=>-v); const l=Math.hypot(...q); nor.set(q.map(v=>v/l),i*3); A[i]=clamp((rad(x,y,z)-.72)/.55); }
  const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.BufferAttribute(nor,3)); g.setAttribute('ao',new THREE.BufferAttribute(A,1)); g.setIndex(I); return g; }
export function clodMaterial(U){
  const u=THREE.UniformsUtils.merge([THREE.UniformsLib.lights,{sit:{value:1}}]); for(const k of['tA','tL','tN','key','sky','lamp','lampP','mac']) u[k]=U[k];
  return new THREE.ShaderMaterial({lights:true,uniforms:u,vertexShader:`
   #include <common>
   #include <shadowmap_pars_vertex>
   attribute float ao; varying vec3 vW,vN,vP,vO; varying float vA,vK; void main(){ mat4 M=modelMatrix*instanceMatrix; vec4 worldPosition=M*vec4(position,1.); vW=worldPosition.xyz; vN=normalize(mat3(M)*normal); vec3 s=vec3(length(M[0].xyz)); vec3 o=fract(instanceMatrix[3].xyz*vec3(.37,.71,.53)+s*1.7)*57.; vP=position*s+o; vO=normal; vA=ao; vK=position.y; vec3 transformedNormal=normalMatrix*mat3(instanceMatrix)*normal;
   #include <shadowmap_vertex>
   gl_Position=projectionMatrix*viewMatrix*worldPosition; }`,
   fragmentShader:`
   #include <common>
   #include <packing>
   #include <lights_pars_begin>
   #include <shadowmap_pars_fragment>
   varying vec3 vW,vN,vP,vO; varying float vA,vK; uniform float mac,sit; ${SOILFS}
   void main(){ vec3 n=normalize(vN), w=pow(abs(normalize(vO)),vec3(5.)); w/=w.x+w.y+w.z; vec2 a=vP.zy/57.4,b=vP.xz/57.4,c=vP.xy/57.4; vec3 al=(soilAlb(a)*w.x+soilAlb(b)*w.y+soilAlb(c)*w.z)/2.2*1.12; vec3 l=texture2D(tL,a).rgb*w.x+texture2D(tL,b).rgb*w.y+texture2D(tL,c).rgb*w.z; l*=l; float sk=texture2D(tN,a).b*w.x+texture2D(tN,b).b*w.y+texture2D(tN,c).b*w.z; sk*=sk;
     float sh=1.;
     #if defined(USE_SHADOWMAP) && NUM_DIR_LIGHT_SHADOWS > 0
     DirectionalLightShadow s=directionalLightShadows[0]; sh=getShadow(directionalShadowMap[0],s.shadowMapSize,s.shadowIntensity,s.shadowBias,s.shadowRadius,vDirectionalShadowCoord[0]);
     #endif
     vec3 L=vec3(-.41,.78,.49); 
     #if NUM_DIR_LIGHTS > 0
     L=normalize((vec4(directionalLights[0].direction,0.)*viewMatrix).xyz);
     #endif
     float nl=max(0.,dot(n,L)*.92+.08), cav=mix(.35,1.,vA); float m=(l.r+l.g+l.b)*.62; vec3 E=key*nl*m*cav*sh+sky*sk*cav*(.62+.38*n.y); vec3 lv=lampP.xyz-vW; float ld=length(lv); E+=lamp*max(0.,dot(n,lv/ld))*cav*sk/(1.+ld*ld*lampP.w); vec3 v=normalize(cameraPosition-vW); float g=pow(max(0.,dot(n,normalize(L+v))),30.)*smoothstep(.10,.30,l.g); gl_FragColor=vec4(al*E+key*g*sh*.012,1.); }`}); }
/* three weights of the same crumbs: heavy ones close up, light ones where they are a few pixels wide */
export const clodSet=()=>[[1,2,3,4,5].map(i=>clodGeo(i)),[1,2,3].map(i=>clodGeo(i,5)),[4,5].map(i=>clodGeo(i,3))];
export function scatter(mat,set,list,mid=.85,low=.38){ /* list: [x,y,z,r] */ const g=new THREE.Group(), o=new THREE.Object3D(), r=rnd(17), geos=set.flat(), per=geos.map(()=>[]), n=[0,0,0], at=[0,set[0].length,set[0].length+set[1].length]; list.forEach(q=>{ const w=q[3]<low?2:q[3]<mid?1:0; per[at[w]+n[w]++%set[w].length].push(q); }); geos.forEach((G,k)=>{ if(!per[k].length) return; const m=new THREE.InstancedMesh(G,mat,per[k].length); per[k].forEach((q,i)=>{ o.position.set(q[0],q[1],q[2]); o.rotation.set(r()*6.28,r()*6.28,r()*6.28); o.scale.setScalar(q[3]); o.updateMatrix(); m.setMatrixAt(i,o.matrix); }); m.frustumCulled=false; m.castShadow=k<at[2]; m.receiveShadow=true; g.add(m); }); return g; }
export const n1=(x,y)=>Math.sin(x*.31+1.7*Math.sin(y*.23))*.5+Math.sin(x*.77-y*.41+2)*.3+Math.sin(x*1.9+y*1.3)*.12;
/* the line where the top breaks off, and the ragged line underneath, in mm of depth */
export const lipTop=x=>.55*n1(x*1.3,3), lipEnd=x=>(2.6*n1(x*1.1,11)+1.5*n1(x*2.7,5))*.9+.55*n1(x*1.3,3);
