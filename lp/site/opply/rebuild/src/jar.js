import {THREE,R,V,tex,bytes,clamp,lerp,inv,TAU} from './core.js';
import {GLTFLoader} from 'three/examples/jsm/loaders/GLTFLoader.js';
import {MeshoptDecoder} from 'three/examples/jsm/libs/meshopt_decoder.module.js';
import {EXRLoader} from 'three/examples/jsm/loaders/EXRLoader.js';
import {jarLabel,C} from './print.js';
const GL=new GLTFLoader(); GL.setMeshoptDecoder(MeshoptDecoder);
export async function glb(n){ const u=await bytes(n); const g=await new Promise((a,b)=>GL.parse(u.buffer.slice(u.byteOffset,u.byteOffset+u.byteLength),'',a,b)); const o={}; g.scene.updateMatrixWorld(true); g.scene.traverse(m=>{ if(m.isMesh){ const k=m.name.replace(/[._]\d+$/,''); const q=m.geometry; for(const n in q.attributes){ const a=q.attributes[n]; if(a.array instanceof Float32Array&&!a.isInterleavedBufferAttribute)continue; const c=a.itemSize,f=new Float32Array(a.count*c); for(let i=0;i<a.count;i++){ f[i*c]=a.getX(i); if(c>1)f[i*c+1]=a.getY(i); if(c>2)f[i*c+2]=a.getZ(i); if(c>3)f[i*c+3]=a.getW(i); } q.setAttribute(n,new THREE.BufferAttribute(f,c)); } q.applyMatrix4(m.matrixWorld); const w=q.attributes.uv; if(w)for(let i=0;i<w.count;i++)w.setY(i,1-w.getY(i)); o[k]=q; } }); return o; }
/* 360 picture of the set, shot in Blender from the object's place. Its centre looks into the shelf (-Z) */
export async function envFrom(n,size=null){
  const u=await bytes(n); const d=new EXRLoader().parse(u.buffer.slice(u.byteOffset,u.byteOffset+u.byteLength)); const W=d.width,H=d.height,c=d.data.length/(W*H),q=W/4|0,o=new d.data.constructor(d.data.length);
  for(let y=0;y<H;y++){ const r=y*W*c; o.set(d.data.subarray(r+q*c,r+W*c),r); o.set(d.data.subarray(r,r+q*c),r+(W-q)*c); }
  const t=new THREE.DataTexture(o,W,H,d.format??THREE.RGBAFormat,d.type); t.mapping=THREE.EquirectangularReflectionMapping; t.minFilter=t.magFilter=THREE.LinearFilter; t.flipY=false; t.needsUpdate=true; if(d.colorSpace)t.colorSpace=d.colorSpace;
  const p=new THREE.PMREMGenerator(R); const e=p.fromEquirectangular(t).texture; t.dispose(); p.dispose(); return e; }
export const brand={name:'Your brand',version:0,caret:null};
export const P={}; // shared parts
const LW=4096,LH=916; let cv,cx;
export function redraw(){ const r=jarLabel(cx,brand.name,LW,LH); brand.caret=r; brand.version++; P.print.needsUpdate=true; }
export async function loadJar(){
  const [a,b,pn,pr,mk,sn]=await Promise.all([glb('jar0.glb'),glb('jar1.glb'),tex('paper_n.webp',{rep:true,aniso:8}),tex('paper_r.webp',{rep:true}),tex('marks.webp',{rep:true}),tex('spread_n.webp',{rep:true})]);
  P.g=[a,b]; for(const g of P.g){ const l=g.label,p=l.attributes.position,n=l.attributes.normal; for(let i=0;i<p.count;i++){ const x=p.getX(i),z=p.getZ(i),r=Math.hypot(x,z)||1; n.setXYZ(i,x/r,0,z/r); } } cv=document.createElement('canvas'); cv.width=LW; cv.height=LH; cx=cv.getContext('2d',{alpha:false}); P.print=new THREE.CanvasTexture(cv); P.print.colorSpace=THREE.SRGBColorSpace; P.print.anisotropy=R.capabilities.getMaxAnisotropy(); P.pn=pn; P.pr=pr; P.mk=mk; P.sn=sn; redraw();
  const T=(t,x,y)=>{ const q=t.clone(); q.repeat.set(x,y); q.needsUpdate=true; q.source=t.source; return q; };
  P.pnL=T(pn,9,2.05); P.prL=T(pr,9,2.05); P.mkLid=T(mk,3,1.4); P.mkG=T(mk,3,2); P.snS=T(sn,3,1.2);
}
const AO=(h0,h1,lo)=>`diffuseColor.rgb*=mix(${lo.toFixed(2)},1.,smoothstep(${h0.toFixed(3)},${h1.toFixed(3)},vY));`;
function patch(m,{frag='',spec='',end='',u={},rr=null,tint=0}){ m.onBeforeCompile=s=>{ Object.assign(s.uniforms,m.userData.u,u); s.vertexShader=s.vertexShader.replace('#include <common>','#include <common>\nvarying float vY;').replace('#include <begin_vertex>','#include <begin_vertex>\nvY=position.y;');
  s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nvarying float vY;uniform float uDim;uniform vec3 uTint;').replace('#include <map_fragment>','#include <map_fragment>\n'+frag); if(rr)s.fragmentShader=s.fragmentShader.replace('#include <roughnessmap_fragment>',`float roughnessFactor=mix(${rr[0].toFixed(3)},${rr[1].toFixed(3)},texture2D(roughnessMap,vRoughnessMapUv).g);`); s.fragmentShader=s.fragmentShader.replace('#include <opaque_fragment>',spec+'\noutgoingLight*=uDim;'+(tint?'outgoingLight*=uTint;':'')+'\n#include <opaque_fragment>'+end); }; m.customProgramCacheKey=()=>frag+spec+end+rr+tint; return m; }
/* one set of materials per lighting place, so rows further back can be darker */
export function jarMats(env,dim=1,lidEnv=env,envB=null){
  const u={uDim:{value:dim},uTint:{value:new THREE.Color(1,1,1)}}; if(envB){ u.envMapB={value:envB}; u.envK={value:0}; } const mk=(o,p)=>{ const m=new THREE.MeshPhysicalMaterial({envMap:env,envMapIntensity:1,...o}); if(envB)m.defines.OP_ENV2=''; m.userData.u=u; return patch(m,p||{}); };
  const label=mk({map:P.print,normalMap:P.pnL,normalScale:new THREE.Vector2(.5,.5),roughnessMap:P.prL,roughness:1,specularIntensity:.62},{rr:[.46,.66],tint:1,frag:'diffuseColor.rgb*=mix(.80,1.,smoothstep(.675,.60,vY))*mix(.86,1.,smoothstep(.105,.17,vY));'});
  const lid=mk({envMap:lidEnv,color:new THREE.Color('#5A22E8'),roughnessMap:P.mkLid,roughness:1,clearcoat:.55,clearcoatRoughness:.17,clearcoatRoughnessMap:P.mkLid},{rr:[.20,.38],frag:'diffuseColor.rgb*=mix(.55,1.,smoothstep(.812,.85,vY));'});
  const spread=mk({color:new THREE.Color().setRGB(.058,.0185,.0068),roughness:.40,normalMap:P.snS,normalScale:new THREE.Vector2(.35,.35),specularIntensity:.55,clearcoat:.14,clearcoatRoughness:.12},{frag:'diffuseColor.rgb*=mix(.35,1.,smoothstep(.80,.70,vY));',spec:'outgoingLight*=mix(.25,1.,smoothstep(.80,.725,vY));'});
  const glass=mk({color:0x000000,roughness:1,roughnessMap:P.mkG,ior:1.52,transparent:true,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,depthWrite:false},{rr:[.02,.12],end:`
   { float nv=saturate(dot(normal,normalize(vViewPosition))); float f=.04+.96*pow(1.-nv,5.); float rim=smoothstep(.30,.02,nv); gl_FragColor.a=clamp(f+rim*.55,0.,1.);
     float base=smoothstep(.115,.045,vY)*(1.-.5*rim); if(base>.01){ vec3 q=refract(-normalize(vViewPosition),normal,.62); q=transformDirectionByInverseViewMatrix(q,viewMatrix); vec3 e=opEnv(envMapRotation*normalize(q*vec3(1.6,-.55,1.)),1.2).rgb+opEnv(envMapRotation*normalize(vec3(q.x*2.2,abs(q.y)+.35,-q.z)),1.).rgb*.35; gl_FragColor.rgb+=min(e,vec3(1.5))*base*.24*uDim; gl_FragColor.a=max(gl_FragColor.a,base*.30); } }`});
  return {label,lid,spread,glass,u}; }
export function jar(m,lod=0){ const g=P.g[lod],o=new THREE.Group(),s=new THREE.Group(); o.add(s); o.spin=s; o.m=m; const add=(k,mt,y=0,ord=0)=>{ if(!g[k])return; const e=new THREE.Mesh(g[k],mt); e.position.y=y; e.renderOrder=ord; s.add(e); o[k]=e; return e; };
  add('spread_side',m.spread); add('spread_top',m.spread); add('label',m.label,0,1); add('glass',m.glass,0,2); add('lugs',m.glass,0,2); o.lidG=new THREE.Group(); o.lidG.position.y=.815; s.add(o.lidG); for(const k of['lid','lid_in'])if(g[k]){ const e=new THREE.Mesh(g[k],m.lid); o.lidG.add(e); o[k]=e; } return o; }
