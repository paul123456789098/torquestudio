import {THREE,R,V,Cam,tex,bytes,clamp,lerp,inv,ss,region,screenRT,pass,fsPass,rawMat,rectOf,NEUTRAL,DEFOCUS,TAU,mobile} from './core.js';
import {glb,envFrom,jar,jarMats,P,brand} from './jar.js';
import {drawName,barName,C} from './print.js';
/* slopes of the Blender camera that shot the plates */
const TX=18/52, PX=2*TX/3328, GP=[-TX,-910*PX,2*TX,1820*PX], BP=[-1864*PX,-1050*PX,3728*PX,2880*PX];
export const JX=[.42,1.32,2.22], HY=1.16, HINT=8;
const S={ready:false,glow:0,occ:new Float32Array(3).fill(1),step:0}; export default S;
const camV=new THREE.PerspectiveCamera(30,1,.05,200); camV.position.set(-.16,1.72,9.25); camV.lookAt(-.16,1.07,0); camV.updateMatrixWorld(true); const VIEW=camV.matrixWorldInverse.clone();
export const cam=new Cam(); const base=camV.position.clone(), look=new THREE.Vector3(-.16,1.07,0);
const VS=`varying vec2 vUv;varying vec3 vP;varying vec3 vW;uniform mat4 uView;void main(){vUv=uv;vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;vP=(uView*w).xyz;gl_Position=projectionMatrix*viewMatrix*w;}`;
const v4=a=>`vec4(${a.map(x=>x.toFixed(6)).join(',')})`;
export const scene=new THREE.Scene(), live=new THREE.Scene();
let rtS,rtJ,names={},jars=[],bgM,gm={},key='',tl; export const jarList=jars;
const glowU={value:0};
export async function load(){
  const [A,B,G,AG,GG,geo,lay,bj,env,envL,logos]=await Promise.all([tex('bgA.avif',{mips:false,aniso:1}),tex('bgB.avif',{mips:false,aniso:1}),tex('goods.avif',{mips:false,aniso:1,pre:true}),tex('bgG.avif',{mips:false,aniso:1}),tex('goodsG.avif',{mips:false,aniso:1,pre:true}),glb('goods.glb'),...['layout.json','bg.json'].map(n=>bytes(n).then(u=>JSON.parse(new TextDecoder().decode(u)))),envFrom('pano.exr'),envFrom('pano2.exr'),tex('logos.webp',{})]);
  S.env=env; S.envL=envL; S.lay=lay; for(const x of[A,AG])x.wrapS=THREE.MirroredRepeatWrapping; const r=bj.b, BR=[r[0]/bj.W,1-(r[1]+r[3])/bj.H,r[2]/bj.W,r[3]/bj.H];
  bgM=new THREE.ShaderMaterial({side:THREE.DoubleSide,vertexShader:VS,uniforms:{uView:{value:VIEW},A:{value:A},B:{value:B},AG:{value:AG},occ:{value:S.occ},glow:glowU},fragmentShader:NEUTRAL+`
   varying vec3 vP;varying vec3 vW;uniform sampler2D A,B,AG;uniform float occ[3];uniform float glow;
   void main(){ vec2 s=vP.xy/-vP.z; vec4 b=${v4(BP)}; vec2 u=(s-b.xy)/b.zw; vec3 a=texture2D(A,u).rgb; float k=0.;
    ${JX.map((x,i)=>`{ vec2 d=vec2(vW.x-${x.toFixed(2)},(vW.z-${(i==1?HY:.62).toFixed(2)})*.8); k=max(k,exp(-dot(d,d)*2.6)*smoothstep(1.6,.2,vW.y)*(1.-occ[${i}])); }`).join('')}
    if(k>.001){ vec4 q=${v4(BR)}; vec2 e=(u-q.xy)/q.zw; if(e.x>0.&&e.y>0.&&e.x<1.&&e.y<1.)a=mix(a,texture2D(B,e).rgb,clamp(k*1.35,0.,1.)*smoothstep(0.,.06,min(e.x,min(e.y,min(1.-e.x,1.-e.y))))); }
    if(glow>.002){ vec3 g=s2l(texture2D(AG,u).rgb)*glow; a=l2s(min(s2l(a)+g,1.)); } gl_FragColor=vec4(a,1.); }`,toneMapped:false});
  const quad=(...p)=>{ const [a,b,c,d]=p,g=new THREE.BufferGeometry(); g.setAttribute('position',new THREE.BufferAttribute(new Float32Array([...a,...b,...c,...a,...c,...d]),3)); g.setAttribute('uv',new THREE.BufferAttribute(new Float32Array(12),2)); const m=new THREE.Mesh(g,bgM); m.frustumCulled=false; m.renderOrder=scene.children.length; scene.add(m); };
  const a=-14,b=14,z=1.58,q=-2.35,t=-1.42,h=lay.ris||.55,e=-.86;
  quad([a,0,z],[b,0,z],[b,0,q],[a,0,q]); quad([a,0,q],[b,0,q],[b,3.9,q],[a,3.9,q]); quad([a,3.9,q],[b,3.9,q],[b,3.9,z],[a,3.9,z]); quad([e,0,t],[b,0,t],[b,h,t],[e,h,t]); quad([e,h,t],[b,h,t],[b,h,q],[e,h,q]); quad([a,-3,z+.06],[b,-3,z+.06],[b,0,z],[a,0,z]); quad([a,3.5,z+.1],[b,3.5,z+.1],[b,3.96,z],[a,3.96,z]); quad([a,3.95,z],[b,3.95,z],[b,9,z],[a,9,z]);
  /* packs that stay on the shelf; the brand name is printed on them live */
  const ink=new THREE.Color(C.ink), mk=(w,h,fn)=>{ const c=document.createElement('canvas'); c.width=w;c.height=h; const x=c.getContext('2d'),t=new THREE.CanvasTexture(c); t.anisotropy=8; return {t,d(){ x.setTransform(1,0,0,1,0,0); x.fillStyle='#000'; x.fillRect(0,0,w,h); fn(x); t.needsUpdate=true; }}; };
  names={pouch:mk(700,995,c=>{c.scale(.5,.5);drawName(c,brand.name,150,430,1100,560,'#fff',{align:'center',lines:2,valign:'middle'})}),carton:mk(675,950,c=>{c.scale(.5,.5);drawName(c,brand.name,120,120,1110,600,'#fff',{align:'left',lines:2,valign:'top'})}),bar:mk(400,900,c=>{c.scale(.5,.5);barName(c,brand.name,'#fff')})};
  const paper={pouch:C.lilac,carton:C.amber,bar:C.peri};
  for(const k in names){ names[k].d(); const p=new THREE.Color(paper[k]); gm[k]=new THREE.ShaderMaterial({vertexShader:VS,transparent:true,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor,uniforms:{uView:{value:VIEW},G:{value:G},GG:{value:GG},glow:glowU,N:{value:names[k].t},rt:{value:new THREE.Vector3(ink.r/p.r,ink.g/p.g,ink.b/p.b)}},fragmentShader:NEUTRAL+`
   varying vec2 vUv;varying vec3 vP;uniform sampler2D G,GG,N;uniform vec3 rt;uniform float glow;void main(){ vec2 s=vP.xy/-vP.z; vec4 b=${v4(GP)}; vec2 u=(s-b.xy)/b.zw; vec4 g=texture2D(G,u); if(g.a<.004)discard; float n=texture2D(N,vUv).r; vec3 c=s2l(min(g.rgb/max(g.a,.001),1.)); if(glow>.002){ vec4 h=texture2D(GG,u); c=min(c+s2l(min(h.rgb/max(h.a,.02),1.))*glow,1.); } c=mix(c,c*rt,n); gl_FragColor=vec4(l2s(c)*g.a,g.a); }`,toneMapped:false}); }
  lay.goods.forEach(([k,x,y,z,r,s],i)=>{ const m=new THREE.Mesh(geo[k],gm[k.replace(/\d/,'')]); m.position.set(x,z,-y); m.rotation.y=r; m.scale.setScalar(s); m.renderOrder=20+i; m.frustumCulled=false; scene.add(m); });
  /* electronic shelf labels carry the customers' logos, one asks for your brand */
  const hc=document.createElement('canvas'); hc.width=600;hc.height=260; { const c=hc.getContext('2d'); c.fillStyle='#000'; c.fillRect(0,0,600,260); c.fillStyle='#fff'; c.font='700 72px Poppins, sans-serif'; c.textBaseline='alphabetic'; c.fillText('Type your',40,112); c.fillText('brand',40,198); c.fillRect(282,136,12,74); } const ht=new THREE.CanvasTexture(hc); ht.anisotropy=8;
  const tg=new THREE.PlaneGeometry(.585,.2536); S.tags=[]; lay.tags.forEach(([x,y,z],i)=>{ const hint=i==HINT; const m=new THREE.Mesh(tg,new THREE.ShaderMaterial({transparent:true,blending:THREE.CustomBlending,blendSrc:THREE.DstColorFactor,blendDst:THREE.SrcColorFactor,depthTest:false,uniforms:{L:{value:hint?ht:logos},id:{value:i%18},f:{value:0},one:{value:hint?1:0}},vertexShader:'varying vec2 vUv;void main(){vUv=uv;gl_Position=projectionMatrix*modelViewMatrix*vec4(position,1.);}',fragmentShader:`varying vec2 vUv;uniform sampler2D L;uniform float id,f,one;void main(){ vec2 c=vec2(mod(id,6.),2.-floor(id/6.)); vec2 e=clamp(vUv,.02,.98); float a=texture2D(L,one>.5?e:(c+e)/vec2(6.,3.)).r; a=mix(a,1.-a,f); vec2 q=min(vUv,1.-vUv)*vec2(2.307,1.); float g=mix(1.,1.62,smoothstep(.0,.05,min(q.x,q.y))); gl_FragColor=vec4(vec3(.5*g*(1.-a*.95)),1.); }`})); m.position.set(x,z+.006,-y+.031); m.rotation.x=.192; m.renderOrder=60+i; m.frustumCulled=false; scene.add(m); S.tags.push(m); });
  const M=[jarMats(env,1,envL),jarMats(env,.74,envL),jarMats(env,.46,envL)]; S.M=M;
  for(const [li,d,x,y,r] of lay.jars){ if(li==1&&d==0){ S.home=new THREE.Vector3(x,0,-y); continue; } const j=jar(M[d],1); j.position.set(x,0,-y); j.spin.rotation.y=r; j.li=li; j.d=d; live.add(j); jars.push(j); }
  tl=new THREE.PointLight('#1fe9ee',0,6,1.4); tl.position.set(1.6,.35,-1.32); live.add(tl);
  rtS=screenRT(0,{depth:true,mips:true}); rtJ=screenRT(4); S.rt=rtS; S.ready=true; }
/* price rail: labels refresh now and then the way electronic paper does, in four hard steps */
let fl=null; export function rail(t,on){ if(!S.tags)return false; if(!fl){ if(!on||t<(S.next||0))return false; const seen=S.tags.map((m,i)=>i).filter(i=>i>=4&&i<=10&&i!==HINT); const i=seen[Math.floor(Math.random()*seen.length)]; const used=new Set(S.tags.map(m=>m.material.uniforms.id.value)); let id=0; for(let k=0;k<30;k++){ id=Math.floor(Math.random()*18); if(!used.has(id))break; } fl={u:S.tags[i].material.uniforms,t,id,k:0}; } const e=t-fl.t,k=e<.11?1:e<.22?2:e<.33?3:4; if(k===fl.k)return false; fl.k=k; if(k==1)fl.u.f.value=1; if(k==2){ fl.u.id.value=fl.id; } if(k==3)fl.u.f.value=.0; if(k==4){ fl.u.id.value=fl.id; fl.u.f.value=0; fl=null; S.next=t+2.4+Math.random()*1.6; } S.step++; return true; }
export const railBusy=()=>!!fl;
export function rename(){ for(const k in names)names[k].d(); S.step++; }
/* the window's view of the bay: everything from the pack tops to the price rail, whole */
export function frame(ox=0,oy=0){ if(V.poster){ cam.frustum(-1745*PX,1745*PX,873*PX,-1134*PX); cam.position.copy(base); cam.lookAt(look); cam.updateMatrixWorld(true); return cam; } const a=V.w/V.h; let W=3211*PX,H=W/a,y=-982*PX; if(H<1756*PX){ H=1756*PX; W=H*a; if(W>4300*PX){ W=4300*PX; H=W/a; } } else y-=Math.min(120*PX,(H-1756*PX)*.3); let l=-W/2; if(mobile){ y=-982*PX; H=2780*PX; W=H*a; l=815*PX-W/2; } cam.frustum(l,l+W,y+H,y); S.fr=[l,y,W,H];
  cam.position.set(base.x+ox,base.y+oy,base.z); cam.lookAt(look.x+ox*.35,look.y+oy*.35,look.z); cam.updateMatrixWorld(true); return cam; }
const BOX=[],BOXE=[]; for(const x of[-.05,2.68])for(const y of[0,1.0])for(const z of[-1.5,1.1]){ BOX.push(new THREE.Vector3(x,y,z)); BOXE.push(new THREE.Vector3(x,y,z>0?1.64:z)); }
/* everything that stands still, kept as a picture until something changes */
export function still(){ if(V.quiet)return false;
  const k=[V.w,V.h,V.dpr,cam.position.x.toFixed(4),cam.position.y.toFixed(4),cam.f.map(v=>v.toFixed(4)),brand.version,S.step,[...S.occ].map(v=>v.toFixed(3)),S.glow.toFixed(3)].join(); if(k===key)return false; key=k; glowU.value=S.glow; tl.intensity=S.glow*5;
  const W=Math.round(V.w*V.dpr),H=Math.round(V.h*V.dpr); if(rtS.width!==W||rtS.height!==H)rtS.setSize(W,H);
  rtS.viewport.set(0,0,W,H); rtS.scissorTest=false; R.setRenderTarget(rtS); R.clear(true,true,false); R.render(scene,cam); region(rtJ,live,cam,rectOf(BOX,cam,6),rtS,true); R.setRenderTarget(null); return true; }
const BD=rawMat(NEUTRAL+DEFOCUS+`varying vec2 vUv;uniform sampler2D t;uniform float lod,dim,fa,asp;uniform vec3 flat_;uniform vec4 spot;uniform vec2 sh;void main(){ vec2 u=vUv+sh; vec3 c=defocus(t,u,lod).rgb*dim; if(fa>.001){ vec2 p=(vUv-.5)*vec2(asp,1.)-spot.xy; c=mix(c,l2s(flat_*(1.-spot.z*dot(p,p))),fa); } c+=(fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))-.5)/255.; gl_FragColor=vec4(c,1.); }`,{t:{value:null},lod:{value:0},dim:{value:1},fa:{value:0},asp:{value:1},flat_:{value:new THREE.Color('#33118F')},spot:{value:null},sh:{value:new THREE.Vector2()}});
export function backdrop({lod=0,dim=1,fa=0,spot=null}={}){ const u=BD.uniforms; u.t.value=rtS.texture; u.lod.value=lod; u.dim.value=dim; u.fa.value=fa; u.asp.value=V.w/V.h; if(spot)u.spot.value=spot; else if(!u.spot.value)u.spot.value=new THREE.Vector4(); pass(BD,null); }
/* last screen: the same bay from the upper rail down, with the light switched on behind the goods */
const RAIL=1785; let rtE,keyE='',front=null; export const E={h:0};
export function layoutEnd(){ frame(0,0); const [l,b,W]=S.fr; E.h=Math.round((RAIL*PX-b)/W*V.w); E.f=[l,l+W,RAIL*PX,b]; return E.h; }
export function endStill(j){ if(V.quiet)return false; const k=[V.w,V.dpr,E.h,brand.version,S.step,S.glow.toFixed(3)].join(); if(k===keyE)return false; keyE=k; const h0=V.h,o1=S.occ[1]; V.h=E.h; S.occ[1]=1; glowU.value=S.glow; tl.intensity=S.glow*6; frame(0,0); cam.frustum(...E.f); if(!front){ front=jar(S.M[0],0); front.position.copy(S.home); live.add(front); } front.visible=true; if(!rtE)rtE=screenRT(0,{depth:true}); const W=Math.round(V.w*V.dpr),H=Math.round(E.h*V.dpr); if(rtE.width!==W||rtE.height!==H)rtE.setSize(W,H); rtE.viewport.set(0,0,W,H); rtE.scissorTest=false; R.setRenderTarget(rtE); R.clear(true,true,false); R.render(scene,cam); region(rtJ,live,cam,rectOf(BOXE,cam,6),rtE,true); front.visible=false; V.h=h0; S.occ[1]=o1; key=''; R.setRenderTarget(null); return true; }
const CP=rawMat('varying vec2 vUv;uniform sampler2D t;void main(){ vec3 c=texture2D(t,vUv).rgb; c+=(fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))-.5)/255.; gl_FragColor=vec4(c,1.); }',{t:{value:null}});
export function drawEnd(y){ if(V.quiet)return; CP.uniforms.t.value=rtE.texture; fsPass(CP,[0,y,V.w,E.h]); }
