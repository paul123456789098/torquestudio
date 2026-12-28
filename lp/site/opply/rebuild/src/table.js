import {THREE,R,V,Cam,tex,clamp,lerp,inv,ss,eo,ei,s5,damp,region,screenRT,pass,rawMat,TAU,mobile} from './core.js';
import {glb,jar,jarMats,P,brand} from './jar.js';
import {drawName,shape,barcode,ring,C} from './print.js';
import {ZONES,drawZone} from './zones.js';
/* top-down view. World units are css pixels, the sheet lies at z=0, so it lines up with the page exactly */
const S={ready:false,c:0,items:[]}; export default S;
const cam=new Cam(), FOV=.42; // half height slope
const back=new THREE.Scene(), objs=new THREE.Scene(), jarS=new THREE.Scene(); S.back=back; S.objs=objs; S.cam=cam;
let rt,rtJ,sun,sun2,sheetM,teal=[],white,ground,groundM,M,J; export const U=()=>S.u;
export function layout(){ S.u=mobile?V.h/900:Math.min(V.w/1512,V.h/800); S.k=.82*V.h; if(mobile)S.k=.62*V.h; S.R=S.k*.41; S.H=Math.round((mobile?.60:.66)*V.h); S.zu=S.H/546; let x=0; S.z=ZONES.map(z=>{const w=Math.round(z.w*S.zu),o={x,w};x+=w;return o}); S.L=x; S.Xc=mobile?V.w*.80:V.w-S.R-28*S.u; S.end=S.L+V.w+S.R*1.35; }
function camera(){ const h=V.h/2,w=V.w/2,D=h/FOV; cam.frustum(-w/D,w/D,FOV,-FOV,D*.12,D*1.6); cam.position.set(0,0,D); cam.quaternion.identity(); cam.updateMatrixWorld(true); }
const LIGHT=new THREE.Vector3(-.42,.86,1.15).normalize();
export async function load(env){
  const T=(n,o)=>tex(n+'.webp',o); const [pr,nc,nn,nr,bc,bn,br,kc,kn,cn,ca,cu]=await Promise.all([glb('props.glb'),T('nut_c',{srgb:true}),T('nut_n'),T('nut_r'),T('bean_c',{srgb:true}),T('bean_n'),T('bean_r'),T('kraft_c',{srgb:true,rep:true}),T('kraft_n',{rep:true}),T('cube_n'),T('cube_ao'),glb('cube.glb')]);
  S.geo={...pr,cube:cu.lo||Object.values(cu)[0]}; const E={envMap:env,envMapIntensity:1};
  S.mats={nut:new THREE.MeshPhysicalMaterial({...E,map:nc,normalMap:nn,normalScale:new THREE.Vector2(.9,.9),roughnessMap:nr,roughness:1,specularIntensity:.7}),bean:new THREE.MeshPhysicalMaterial({...E,map:bc,normalMap:bn,normalScale:new THREE.Vector2(.9,.9),roughnessMap:br,roughness:1,specularIntensity:.6}),
    cube:new THREE.MeshPhysicalMaterial({...E,color:new THREE.Color().setRGB(.93,.92,.95),normalMap:cn,normalScale:new THREE.Vector2(1.1,1.1),aoMap:ca,aoMapIntensity:.55,roughness:.42,specularIntensity:1,emissive:new THREE.Color().setRGB(.055,.05,.07)}),
    kraft:new THREE.MeshPhysicalMaterial({...E,map:kc,normalMap:kn,normalScale:new THREE.Vector2(.7,.7),roughness:.78,specularIntensity:.4}),tape:new THREE.MeshPhysicalMaterial({...E,color:'#7A34FF',roughness:.22,clearcoat:.6,clearcoatRoughness:.12}),
    lid:new THREE.MeshPhysicalMaterial({...E,color:'#5A22E8',roughness:.36,clearcoat:.55,clearcoatRoughness:.08}),lidT:new THREE.MeshPhysicalMaterial({...E,color:'#18BFC4',roughness:.36,clearcoat:.55,clearcoatRoughness:.08})};
  sun=new THREE.DirectionalLight('#fff4fb',2.35); sun.castShadow=true; sun.shadow.mapSize.set(2048,2048); sun.shadow.bias=-.0006; sun.shadow.normalBias=1.2; sun.shadow.radius=5; sun.shadow.intensity=.86; S.sun=sun; objs.add(sun,sun.target); sun2=new THREE.DirectionalLight('#fff4fb',2.35); 
  const amb=()=>new THREE.HemisphereLight('#cdbcff','#7a5cff',.62); objs.add(amb()); 
  /* sheets */
  const pn=P.pn.clone(); pn.repeat.set(1,1); S.pn=pn;
  sheetM=(o)=>{ const m=new THREE.MeshStandardMaterial({roughness:.66,normalMap:P.pn,normalScale:new THREE.Vector2(.34,.34),envMap:null,...o}); m.onBeforeCompile=s=>{ s.vertexShader=s.vertexShader.replace('#include <uv_vertex>','#include <uv_vertex>\n#ifdef USE_NORMALMAP\n vNormalMapUv=(modelMatrix*vec4(position,1.)).xy*uvOff.z+uvOff.xy;\n#endif').replace('#include <common>','#include <common>\nuniform vec3 uvOff;'); s.uniforms.uvOff=S.uvOff; }; return m; };
  S.uvOff={value:new THREE.Vector3(0,0,1/520)}; S.sheetScene=objs;
  for(let i=0;i<ZONES.length;i++){ const cv=document.createElement('canvas'); const t=new THREE.CanvasTexture(cv); t.colorSpace=THREE.SRGBColorSpace; t.generateMipmaps=false; t.minFilter=THREE.LinearFilter; t.anisotropy=1; const m=new THREE.Mesh(new THREE.PlaneGeometry(1,1),sheetM({map:t,color:'#fff'})); m.receiveShadow=true; m.cv=cv; m.renderOrder=2; teal.push(m); back.add(m); }
  white=new THREE.Mesh(new THREE.PlaneGeometry(1,1),sheetM({color:new THREE.Color('#F4F1FD')})); white.receiveShadow=true; white.renderOrder=2; back.add(white); S.white=white;
  ground=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.MeshStandardMaterial({color:new THREE.Color('#2B0F78'),roughness:.55,envMap:env,envMapIntensity:.35})); ground.receiveShadow=true; ground.renderOrder=0; ground.position.z=-3; back.add(ground); S.ground=ground;
  sun2.castShadow=false; back.add(sun,sun.target,amb());
  // soft paper lift under the strip
  S.edge=new THREE.Mesh(new THREE.PlaneGeometry(1,1),new THREE.ShaderMaterial({transparent:true,depthWrite:false,toneMapped:false,uniforms:{sz:{value:new THREE.Vector4()},cl:{value:1e5}},vertexShader:'varying vec2 p;uniform vec4 sz;void main(){p=uv*(sz.xy+2.*sz.z)-sz.z;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:'varying vec2 p;uniform vec4 sz;uniform float cl;void main(){vec2 d=max(max(-p,p-sz.xy),0.);float a=exp(-dot(d,d)/(sz.z*sz.z*.10))*.62;if(p.x>cl)a=0.;gl_FragColor=vec4(.03,.0,.11,a);}'})); S.edge.renderOrder=1; back.add(S.edge);
  /* the rolling jar */
  M=jarMats(env,1.06); J=jar(M,0); J.traverse(o=>{ if(o.isMesh&&o!==J.glass&&o!==J.lugs)o.castShadow=true; }); S.jar=J; objs.add(J);
  rt=screenRT(4); rtJ=screenRT(4); layout(); build(); S.ready=true;
}
export function paint(){ S.z.forEach((z,i)=>{ const m=teal[i],c=m.cv,W=Math.round(z.w*V.dpr),H=Math.round(S.H*V.dpr); if(c.width!==W||c.height!==H){ c.width=W;c.height=H; m.material.map.dispose(); } const x=c.getContext('2d',{alpha:false}); x.setTransform(1,0,0,1,0,0); x.fillStyle=C.teal; x.fillRect(0,0,W,H); x.scale(S.zu*V.dpr,S.zu*V.dpr); drawZone(x,i,ZONES[i].w,546,S.state||{}); m.material.map.needsUpdate=true; }); }
/* ---------- things lying on the sheet */
const q=new THREE.Quaternion(),e=new THREE.Euler(),v=new THREE.Vector3(),mt=new THREE.Matrix4();
function put(kind,g,m,o){ const x=new THREE.Mesh(g,m); x.castShadow=true; x.receiveShadow=true; objs.add(x); const it={kind,m:x,x:0,y:0,z:0,r:40,s:100,vx:0,vy:0,a:0,q0:new THREE.Quaternion(),t:0,at:1e9,del:0,h:0,on:false,...o}; S.items.push(it); return it; }
function build(){ let sd=7; const r=()=>(sd=(sd*16807)%2147483647)/2147483647;
  const Z=i=>ZONES.slice(0,i).reduce((a,z)=>a+z.w,0);
  // intelligence: a price chart made of sugar cubes
  const cols=[2,2,3,3,4,5]; let n=0; cols.forEach((h,i)=>{ for(let k=0;k<h;k++)put('cube',S.geo.cube,S.mats.cube,{zone:2,sx:Z(2)+498+i*76,sy:470-k*72,s:70,r:37,a:(r()-.5)*.10,del:(n++)*.035,h:35,box:1}); });
  // network: nuts and beans, three of them fit the spec
  const pts=[]; let guard=0; while(pts.length<44&&guard++<4000){ const x=440+r()*500,y=40+r()*466; if(pts.every(p=>Math.hypot(p[0]-x,p[1]-y)>56))pts.push([x,y]); }
  pts.forEach(([x,y],i)=>{ const b=i%3==1; put(b?'bean':'nut',b?S.geo.bean:S.geo['nut'+(i%2)],b?S.mats.bean:S.mats.nut,{zone:3,sx:Z(3)+x,sy:y,s:b?330:370,r:b?24:25,h:b?14:25,del:.02*i,q0:b?new THREE.Quaternion().setFromEuler(e.set(0,0,r()*TAU)):new THREE.Quaternion().setFromEuler(e.set(r()*TAU,r()*TAU,r()*TAU)),lie:b}); });
  // agents: the shipping case that travels along the route
  const g=new THREE.Group(); for(const k of['case','tape','sticker']){ const x=new THREE.Mesh(S.geo[k],k=='case'?S.mats.kraft:k=='tape'?S.mats.tape:(S.stk=new THREE.MeshStandardMaterial({color:'#fff',roughness:.6}))); x.castShadow=k=='case'; x.receiveShadow=true; g.add(x); } objs.add(g); S.case=g;
  // finance: what the three invoices bought
  put('cube',S.geo.cube,S.mats.cube,{zone:4,sx:Z(4)+470,sy:214,s:78,r:42,a:.2,h:39,del:0,box:1}); put('lid',S.geo.lidm,S.mats.lid,{zone:4,sx:Z(4)+470,sy:318,s:118,r:48,h:0,del:.1,flat:1}); put('lid',S.geo.lidm,S.mats.lidT,{zone:4,sx:Z(4)+470,sy:422,s:118,r:48,h:0,del:.2,flat:1});
}
export const route=(t)=>{ // agents route in zone units, t 0..5
  const P0=[[478,150],[650,150],[822,150],[822,390],[650,390],[478,390]]; const i=Math.min(4,Math.floor(t)),f=ss(clamp(t-i)); return [lerp(P0[i][0],P0[i+1][0],f),lerp(P0[i][1],P0[i+1][1],f)]; };
/* c: how much sheet has been laid, px */
export function update(c,dt,page){
  S.c=c; camera(); const w=V.w,h=V.h,u=S.zu; const X=S.X=lerp(w*.5,S.Xc,s5(clamp(c/(w*.62))))+Math.max(0,c-(S.L+S.Xc))*1.0; const x0=X-c-w/2; S.x0=x0; const dx=page?.y||0; // page.y: stage already scrolled away
  const cy=dx; S.uvOff.value.x=-x0/520; S.uvOff.value.y=-dx/520;
  S.z.forEach((z,i)=>{ const m=teal[i]; const vis=clamp(c-z.x,0,z.w); m.visible=vis>.5&&x0+z.x+vis>-w/2-2&&x0+z.x<w/2+2; if(!m.visible)return; m.scale.set(vis,S.H,1); m.position.set(x0+z.x+vis/2,cy,0); const f=vis/z.w,uv=m.geometry.attributes.uv; if(m._f!==f){ m._f=f; uv.setX(1,f);uv.setX(3,f);uv.needsUpdate=true; } });
  const sw=Math.max(0,c-S.L); white.visible=sw>.5||page?.white; if(page?.white){ const t=page.top,b=page.bottom; white.scale.set(w+4,b-t,1); white.position.set(0,h/2-(t+b)/2,0); } else { white.scale.set(Math.min(sw,w*1.6),h*1.02,1); white.position.set(x0+S.L+Math.min(sw,w*1.6)/2,cy,0); }
  ground.visible=!page?.white||page.top>0||page.bottom<h; ground.scale.set(w*1.3,h*1.3,1); 
  const E=S.edge.material.uniforms, len=Math.min(c,S.L); S.edge.visible=len>2&&!page?.white; E.sz.value.set(len,S.H,26*S.u,0); S.edge.scale.set(len+52*S.u,S.H+52*S.u,1); S.edge.position.set(x0+len/2+3*S.u,cy-7*S.u,-1);
  // jar
  const k=S.k; J.visible=X-w/2<w/2+S.R*1.2&&!page?.white; J.position.set(X-w/2,cy-k*.4875,S.R+1); J.scale.setScalar(k); J.spin.rotation.y=-(c/S.R)+S.spin0; J.rotation.set(0,0,0);
  // case on its route
  const z1=ZONES[0].w*u, on=c>z1+980*u*.62; const tt=clamp((c-z1-560*u)/(ZONES[1].w*u*.95))*5; const [rx,ry]=route(tt); const g=S.case; g.visible=c>z1+300*u&&c<S.L; if(g.visible){ S.cd=damp(S.cd??1,c>z1+(478+150)*u?0:1,7,dt); g.position.set(x0+z1+rx*u,cy+S.H/2-ry*u,Math.pow(S.cd,1.4)*700); g.scale.setScalar(72*u*1.0); g.rotation.set(Math.PI/2,0,0); } else S.cd=1; S.route=tt;
  // loose things
  let moving=S.cd>.002&&S.cd<.998; const lift=780; for(const o of S.items){ if(o.zone){ const zx=o.sx*u, want=c>zx+S.R*.55+40*u&&c<S.L+w*1.2; if(want!==o.on){ o.on=want; o.t0=V.t+(want?o.del:0); } const T=want?clamp((V.t-o.t0)/.52):1-clamp((V.t-o.t0)/.28); o.p=damp2(o,T,want); o.m.visible=T>0; if(!o.m.visible)continue; if(T>0&&T<1)moving=true;
      const f=want?fall(T):1-Math.pow(1-T,2); o.zf=want?f*lift:(1-T)*(1-T)*lift; const px=x0+(o.sx+(o.ox||0))*u, py=cy+S.H/2-(o.sy+(o.oy||0))*u; o.px=px;o.py=py; o.m.position.set(px,py,(o.h*u)+o.zf); o.m.scale.setScalar(o.s*u); pose(o,T,want); } }
  S.moving=moving; sunFit(); return moving; }
const damp2=()=>0, fall=T=>{ if(T<.62){const a=T/.62;return 1-a*a;} if(T<.86){const a=(T-.62)/.24;return .055*4*a*(1-a);} const a=(T-.86)/.14; return .010*4*a*(1-a); };
const qa=new THREE.Quaternion(),qb=new THREE.Quaternion(),ax=new THREE.Vector3();
function pose(o,T,want){ if(o.box){ e.set(0,0,o.a+(o.oa||0)+(1-T)*2.2*(o.del*9%2-1)); o.m.quaternion.setFromEuler(e); if(T<1)o.m.quaternion.multiply(qa.setFromEuler(e.set((1-T)*2.6,(1-T)*1.7,0))); } else if(o.flat){ o.m.quaternion.setFromEuler(e.set(Math.PI/2+(1-T)*1.4,0,0)); } else { o.m.quaternion.copy(o.qr||o.q0); if(T<1)o.m.quaternion.premultiply(qa.setFromEuler(e.set((1-T)*4,(1-T)*3,0))); } }
function sunFit(){ const w=V.w,h=V.h,c=sun.shadow.camera,D=1400; sun.target.position.set(0,0,0); sun.position.copy(LIGHT).multiplyScalar(D); const e=Math.hypot(w,h)*.52; if(c.right!==e){ c.left=-e;c.right=e;c.top=e;c.bottom=-e;c.near=200;c.far=2600;c.updateProjectionMatrix(); } sun.updateMatrixWorld(); sun.target.updateMatrixWorld(); }
export function render(){ if(back.children.indexOf(sun)<0)back.add(sun,sun.target); R.shadowMap.needsUpdate=true; objs.add(sun,sun.target); objs.updateMatrixWorld(true); R.setRenderTarget(null); R.setViewport(0,0,V.w,V.h);
  // shadows are cast by `objs`, received by the sheets: draw both through one scene list
  objs.add(back); for(const o of objs.children)if(o!==back&&!o.isLight){ o._v=o.visible; } const vis=[]; 
  layer(1); R.render(objs,cam.full()); layer(2); region(rt,objs,cam,bounds(),null,true); layer(0); objs.remove(back); }
function layer(n){ back.visible=n!==2; for(const o of objs.children){ if(o===back||o.isLight)continue; o.traverse(m=>{ if(m.isMesh){ if(m._cw===undefined)m._cw=m.material.colorWrite; } }); } S.pass=n; cam.layers.set(n===1?0:n===2?1:0); if(n===2)cam.layers.enable(1); }
const bb=[0,0,0,0]; function bounds(){ let a=1e9,b=1e9,c=-1e9,d=-1e9; const add=(x,y,r)=>{ a=Math.min(a,x-r);c=Math.max(c,x+r);b=Math.min(b,y-r);d=Math.max(d,y+r); }; if(J.visible)add(J.position.x,J.position.y+S.k*.49,S.k*.60); for(const o of S.items)if(o.m.visible){ const f=1/(1-Math.min(.8,o.m.position.z*FOV*2/V.h)); add(o.m.position.x*f,o.m.position.y*f,(o.r+30)*S.zu*f); } if(S.case.visible){ const f=1/(1-Math.min(.8,S.case.position.z*FOV*2/V.h)); add(S.case.position.x*f,S.case.position.y*f,110*S.zu*f); } if(a>c)return [0,0,0,0]; return [a+V.w/2,V.h/2-d,c-a,d-b]; }
