import {THREE,tex,bytes,clamp,ss,lerp,rnd} from './core.js';
import {SL} from './layout.js';
/* the taproot: skin displaced from the same height field its maps were made of, nine slices with a real cut face */
async function field(){ const b=await bytes('skin_h.webp'), im=await createImageBitmap(new Blob([b],{type:'image/webp'}),{colorSpaceConversion:'none',premultiplyAlpha:'none'}); const c=new OffscreenCanvas(im.width,im.height),x=c.getContext('2d',{willReadFrequently:true}); x.drawImage(im,0,0); const d=x.getImageData(0,0,im.width,im.height).data,W=im.width,Hh=im.height;
  return (u,v)=>{ u=((u%1)+1)%1*W; v=((v%1)+1)%1*Hh; const x0=Math.floor(u),y0=Math.floor(v),fx=u-x0,fy=v-y0,g=(x,y)=>d[((y%Hh)*W+(x%W))*4]; return lerp(lerp(g(x0,y0),g(x0+1,y0),fx),lerp(g(x0,y0+1),g(x0+1,y0+1),fx),fy)/255*2.4-1.0; }; }
export const outline=(th,d)=>1+.034*Math.sin(2*th+.6+d*.021)+.021*Math.sin(3*th+2.1-d*.034)+.010*Math.sin(5*th+d*.05+.7);
export async function makeRoot(env){
  const [hf,sa,sn,fa,fn]=await Promise.all([field(),tex('skin_a.webp',{srgb:true}),tex('skin_n.webp'),tex('face_a.webp',{srgb:true,ws:THREE.ClampToEdgeWrapping,wt:THREE.ClampToEdgeWrapping}),tex('face_n.webp',{ws:THREE.ClampToEdgeWrapping,wt:THREE.ClampToEdgeWrapping})]);
  /* normals come as xy + sky visibility in blue: rebuild z, use blue as occlusion */
  const patch=(m,o)=>{ m.onBeforeCompile=s=>{ s.uniforms.uSS=m.userData.uSS={value:o.ss}; s.uniforms.uEdge={value:o.edge||0};
    s.fragmentShader=s.fragmentShader.replace('#include <common>','#include <common>\nuniform float uSS,uEdge; float gSky;')
     .replace('#include <normal_fragment_maps>',`{ vec3 q=texture2D(normalMap,vNormalMapUv).xyz; gSky=q.z*q.z; vec3 mapN=vec3((q.xy*2.-1.)*normalScale,0.); mapN.z=sqrt(max(.02,1.-dot(mapN.xy,mapN.xy))); normal=normalize(tbn*mapN); }`)
     .replace('#include <aomap_fragment>',`{ float a=mix(1.,gSky,.92); reflectedLight.indirectDiffuse*=a; reflectedLight.indirectSpecular*=mix(.35,1.,a); reflectedLight.directDiffuse*=mix(.55,1.,smoothstep(.1,.75,gSky)); }`)
     .replace('#include <lights_fragment_end>',`#include <lights_fragment_end>
      #if NUM_DIR_LIGHTS > 0
      { vec3 Ls=directionalLights[0].direction; float w=dot(geometryNormal,Ls); float wrap=max(0.,(w+uSS)/((1.+uSS)*(1.+uSS)))-max(0.,w); reflectedLight.directDiffuse+=directionalLights[0].color*material.diffuseColor*vec3(1.,.80,.52)*max(0.,wrap)*.36; }
      #endif`);
    if(o.rough) s.fragmentShader=s.fragmentShader.replace('#include <roughnessmap_fragment>',`float roughnessFactor=roughness; { vec3 dc=diffuseColor.rgb; float lum=dot(dc,vec3(.3,.6,.1)); ${o.rough} }`); }; return m; };
  const skin=patch(new THREE.MeshPhysicalMaterial({map:sa,normalMap:sn,normalScale:new THREE.Vector2(1.15,1.15),roughness:.6,envMap:env,envMapIntensity:1,clearcoat:.35,clearcoatRoughness:.28}),{ss:.35,rough:'roughnessFactor=mix(.86,.46,smoothstep(.05,.42,lum));'});
  const face=patch(new THREE.MeshPhysicalMaterial({map:fa,normalMap:fn,normalScale:new THREE.Vector2(1.3,1.3),roughness:.34,envMap:env,envMapIntensity:1,color:0xfffaf0,clearcoat:.55,clearcoatRoughness:.16}),{ss:.55,rough:'roughnessFactor=mix(.52,.30,smoothstep(.3,.7,lum));'});
  const NT=224;
  function drum(s,i){
    const pos=[],nor=[],tan=[],uv=[],ix=[]; const bev=.38; const rows=[]; const n=Math.ceil(s.h/.42); for(let j=0;j<=n;j++) rows.push(j/n*s.h); rows.splice(1,0,.09,.22); rows.splice(rows.length-1,0,s.h-.22,s.h-.09);
    const rad=(th,y)=>{ const d=s.y+y, r=lerp(s.a,s.b,y/s.h)*outline(th,d), u=th/(2*Math.PI), v=(40+d)/120; const e=Math.min(y,s.h-y); return r+hf(u,v)*.95-(e<bev?(1-Math.sqrt(Math.max(0,1-Math.pow(1-e/bev,2))))*.34:0); };
    for(const y of rows) for(let k=0;k<=NT;k++){ const th=k/NT*2*Math.PI, r=rad(th,y), sn_=Math.sin(th),cs=Math.cos(th); pos.push(r*sn_,s.h/2-y,r*cs); const e=1e-2, R=t=>lerp(s.a,s.b,y/s.h)*outline(t,s.y+y), dr=(R(th+e)-R(th-e))/(2*e), r0=R(th); /* smooth body normal, the map carries the rest */
      let nx=r0*sn_-dr*cs, nz=r0*cs+dr*sn_, l=Math.hypot(nx,nz); let ny=(s.a-s.b)/s.h*-.0; const em=Math.min(y,s.h-y); const t=em<bev?(1-em/bev)*.55*(y<s.h/2?1:-1):0; nx/=l;nz/=l; const c=Math.sqrt(1-t*t); nor.push(nx*c,t,nz*c); tan.push(cs,0,-sn_,-1); uv.push(k/NT,(40+s.y+y)/120); }
    const w=NT+1; for(let j=0;j<rows.length-1;j++)for(let k=0;k<NT;k++){ const a=j*w+k; ix.push(a,a+w,a+1,a+1,a+w,a+w+1); }
    const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3)); g.setAttribute('tangent',new THREE.Float32BufferAttribute(tan,4)); g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2)); g.setIndex(ix);
    const cap=(y,up)=>{ const P=[],N=[],T=[],U=[],I=[]; const rr=[0,.25,.5,.7,.85,.95,1], rot=i*2.399+(up?0:1.1), mx=(s.a+s.b)/2; for(const q of rr)for(let k=0;k<=NT;k++){ const th=k/NT*2*Math.PI, r=rad(th,y)*q, x=Math.sin(th),z=Math.cos(th); const dome=(1-q*q)*.10*(up?1:-1)+.05*Math.sin(x*q*5+i)*Math.cos(z*q*4)*(up?1:-1); P.push(r*x,(up?s.h/2:-s.h/2)+dome,r*z); N.push(0,up?1:-1,0); const a=th+rot; U.push(.5+Math.sin(a)*q*.476+.012,.5-Math.cos(a)*q*.476+.008); const ca=Math.cos(rot),sa_=Math.sin(rot); T.push(ca,0,up?-sa_*1:-sa_,up?1:-1); }
      for(let j=0;j<rr.length-1;j++)for(let k=0;k<NT;k++){ const a=j*w+k; up?I.push(a,a+w,a+1,a+1,a+w,a+w+1):I.push(a,a+1,a+w,a+1,a+w+1,a+w); }
      const c=new THREE.BufferGeometry(); c.setAttribute('position',new THREE.Float32BufferAttribute(P,3)); c.setAttribute('normal',new THREE.Float32BufferAttribute(N,3)); c.setAttribute('tangent',new THREE.Float32BufferAttribute(T,4)); c.setAttribute('uv',new THREE.Float32BufferAttribute(U,2)); c.setIndex(I); return c; };
    const G=new THREE.Group(); const a=new THREE.Mesh(g,skin), b=new THREE.Mesh(cap(0,true),face), c=new THREE.Mesh(cap(s.h,false),face); for(const m of[a,b,c]){ m.castShadow=m.receiveShadow=true; G.add(m);} return G;
  }
  /* shoulder and tail share the sweep: rows of [depth, radius, centre x, centre z] */
  function body(rows,vd,nt=NT,dscale=1){ const pos=[],nor=[],tan=[],uv=[],ix=[],w=nt+1; rows.forEach((q,j)=>{ const [d,r,cx=0,cz=0]=q, p=rows[Math.max(0,j-1)],n=rows[Math.min(rows.length-1,j+1)], sl=(n[1]-p[1])/Math.max(1e-3,n[0]-p[0]); for(let k=0;k<=nt;k++){ const th=k/nt*2*Math.PI,s=Math.sin(th),c=Math.cos(th),R=r*outline(th,d-40)+hf(k/nt,d/120)*.95*dscale*Math.min(1,r/9); pos.push(cx+R*s,-d,cz+R*c); const l=Math.hypot(1,sl); nor.push(s/l,sl/l,c/l); tan.push(c,0,-s,-1); uv.push(k/nt*vd,d/120); if(j<rows.length-1&&k<nt){ const a=j*w+k; ix.push(a,a+w,a+1,a+1,a+w,a+w+1);} } });
    const g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.Float32BufferAttribute(pos,3)); g.setAttribute('normal',new THREE.Float32BufferAttribute(nor,3)); g.setAttribute('tangent',new THREE.Float32BufferAttribute(tan,4)); g.setAttribute('uv',new THREE.Float32BufferAttribute(uv,2)); g.setIndex(ix); const m=new THREE.Mesh(g,skin); m.castShadow=m.receiveShadow=true; return m; }
  return {skin,face,drums:SL.map(drum),body,hf};
}
