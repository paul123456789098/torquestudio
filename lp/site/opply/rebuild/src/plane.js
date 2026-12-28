import {THREE,R,V,Cam,tex,clamp,lerp,screenRT,pass,rawMat,NEUTRAL,mobile} from './core.js';
/* The page as a real surface. The camera looks straight at it, one world unit is one css pixel,
   z=0 is the paper, things lie on it and stand out towards the visitor. */
export const F=.17;                       // half height of the view / distance
export const cam=new Cam(), objs=new THREE.Scene(), flat=new THREE.Scene();
export const LIGHT=new THREE.Vector3(-.46,.80,1.30).normalize();
export let sun=null, env=null, D=1000;
const K=`const vec2 OPK[24]=vec2[24](${Array.from({length:24},(_,i)=>{const r=Math.sqrt((i+.5)/24),a=i*2.399963;return `vec2(${(Math.cos(a)*r).toFixed(4)},${(Math.sin(a)*r).toFixed(4)})`}).join(',')});`;
/* own shadow lookup for things standing on the page: fixed taps, width follows the height of what casts it */
{ const c=THREE.ShaderChunk, a=c.shadowmap_pars_fragment, j=a.lastIndexOf('float getShadow( sampler2D shadowMap'), e=a.indexOf('#endif\n\t#if NUM_SUN_LIGHT_SHADOWS',j); if(j<0||e<0)throw Error('shadow chunk');
  /* the soft box is already in the room picture, so the sun adds only a trace of its own highlight */
  c.lights_physical_pars_fragment=c.lights_physical_pars_fragment.replace('clearcoatSpecularDirect += ccIrradiance','clearcoatSpecularDirect += .0*ccIrradiance').replace('reflectedLight.directSpecular += irradiance * specularBRDF','reflectedLight.directSpecular += .16*irradiance * specularBRDF');
  c.shadowmap_pars_fragment=a.slice(0,j)+K+`
  float getShadow( sampler2D m, vec2 size, float intensity, float bias, float radius, vec4 q ){ q.xyz/=q.w; float z=q.z+bias; if(any(greaterThan(abs(q.xy-.5),vec2(.5)))||z>1.)return 1.; vec2 t=1./size; float sr=radius*9.,s=0.,n=0.;
   for(int i=0;i<12;i++){ float d=texture2D(m,q.xy+OPK[i*2]*t*sr).r; if(d<z){s+=d;n+=1.;} } if(n<.5)return 1.; float pen=clamp((z-s/n)*radius*260.,1.1,sr); s=0.; for(int i=0;i<20;i++)s+=step(z,texture2D(m,q.xy+OPK[i]*t*pen).r); return mix(1.,s/20.,intensity); }
  `+a.slice(e); }
let rt,rm,rb,MASK,BLUR,pmrem;
/* photographic studio painted straight into light: soft boxes above, strips at the sides, coloured flags */
export function studio(o={}){
  const m=rawMat(`varying vec2 vUv;uniform float vi,te,dk;
   float box(vec3 d,vec3 c,vec2 s,float e){ float L=length(c); vec3 n=c/L,u=normalize(cross(vec3(.02,1.,.01),n)),v=cross(n,u); float t=dot(d,n); if(t<=.02)return 0.; vec3 p=d/t; vec2 q=abs(vec2(dot(p,u),dot(p,v)))*L-s; return smoothstep(e,-e,q.x)*smoothstep(e,-e,q.y); }
   void main(){ float ph=(vUv.x-.5)*6.2831853,th=(vUv.y-.5)*3.1415927; vec3 d=vec3(cos(th)*cos(ph),sin(th),cos(th)*sin(ph));
    float up=d.z*.5+.5; vec3 c=mix(vec3(.05,.035,.09),vec3(.235,.215,.275),smoothstep(0.,1.,up))*dk;
    c+=vec3(1.,.95,.985)*9.5*box(d,vec3(-1.15,2.0,2.6),vec2(1.35,.80),.10);      // key, same place as the sun
    c+=vec3(1.,.96,1.)*3.4*box(d,vec3(1.7,1.5,2.2),vec2(.22,1.5),.05);             // tall strip to the right
    c+=vec3(.95,.93,1.)*1.6*box(d,vec3(.2,-1.9,2.6),vec2(1.9,.34),.12);            // low bounce card
    c+=vec3(.46,.12,1.)*4.2*vi*box(d,vec3(-2.6,-.3,.75),vec2(.55,1.7),.18);        // violet from the left
    c+=vec3(.05,.86,.90)*4.2*te*box(d,vec3(2.7,-.2,.70),vec2(.50,1.6),.18);        // turquoise from the right
    gl_FragColor=vec4(c,1.); }`,{vi:{value:o.vi??1},te:{value:o.te??1},dk:{value:o.dk??1}});
  const t=new THREE.WebGLRenderTarget(2048,1024,{type:THREE.HalfFloatType,depthBuffer:false,wrapS:THREE.RepeatWrapping}); t.texture.mapping=THREE.EquirectangularReflectionMapping; pass(m,t); pmrem=pmrem||new THREE.PMREMGenerator(R); const e=pmrem.fromEquirectangular(t.texture).texture; t.dispose(); R.setRenderTarget(null); return e; }
export function camera(){ const h=V.h/2,w=V.w/2; D=h/F; cam.frustum(-w/D,w/D,F,-F,D*.10,D*1.5); cam.position.set(0,0,D); cam.quaternion.identity(); cam.updateMatrixWorld(true); 
  const c=sun.shadow.camera,H=V.h,e=Math.hypot(V.w,V.h)*.54; if(c.right!==e||c.userData.h!==H){ c.userData.h=H; c.left=-e;c.right=e;c.top=e;c.bottom=-e;c.near=.2*H;c.far=3.4*H;c.updateProjectionMatrix(); S.ext=2*e;S.rng=3.2*H; } sun.target.position.set(0,0,0); sun.position.copy(LIGHT).multiplyScalar(1.8*H); }
export const S={ext:1,rng:1,lit:{value:1},amb:{value:new THREE.Color(.40,.36,.55)},spot:{value:new THREE.Vector4(-.25,.55,.16,0)}};
export async function init(){
  R.shadowMap.type=THREE.BasicShadowMap; sun=new THREE.DirectionalLight('#fff6fb',2.15); sun.castShadow=true; sun.shadow.mapSize.set(2048,2048); sun.shadow.bias=-.0012; sun.shadow.normalBias=1.4; sun.shadow.radius=2.2; objs.add(sun,sun.target); objs.add(S.hemi=new THREE.HemisphereLight('#efe8ff','#a99bff',.34)); S.hemi.position.set(0,.2,1);
  env=studio(); rt=screenRT(4); rm=new THREE.WebGLRenderTarget(4,4,{depthBuffer:false}); rb=new THREE.WebGLRenderTarget(4,4,{depthBuffer:false}); S.pn=await tex('paper_n.webp',{rep:true,aniso:8});
  MASK=rawMat(K+`varying vec2 vUv;uniform sampler2D sm;uniform mat4 M;uniform vec4 vw;uniform vec3 g;
   void main(){ vec3 P=vec3((vUv-.5)*vw.xy,0.); vec3 q=(M*vec4(P,1.)).xyz; float z=q.z-g.z; float a=6.2831853*fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715)))); mat2 r=mat2(cos(a),sin(a),-sin(a),cos(a)); float t=1./2048.;
    float s=0.,n=0.,sr=.030; for(int i=0;i<16;i++){ float d=texture2D(sm,q.xy+r*OPK[i]*1.22*sr).r; if(d<z){s+=d;n+=1.;} }
    float lit=1.; if(n>.5){ float pen=clamp((z-s/n)*g.x,1.3*t,sr); lit=0.; for(int i=0;i<24;i++)lit+=step(z,texture2D(sm,q.xy+r*OPK[i]*pen).r); lit/=24.; }
    float oc=0.; for(int j=0;j<3;j++){ float R=(j==0?.0085:j==1?.024:.058)*vw.y; for(int i=0;i<8;i++){ float b=a+float(i)*.7853982+float(j)*.5; vec3 Q=(M*vec4(P+vec3(cos(b)*R,sin(b)*R,R*.62),1.)).xyz; oc+=(texture2D(sm,Q.xy).r<Q.z-.0004)?(j==0?.42:j==1?.34:.24):0.; } }
    gl_FragColor=vec4(lit,1.-oc/8.,0.,1.); }`,{sm:{value:null},M:{value:null},vw:{value:new THREE.Vector4()},g:{value:new THREE.Vector3()}});
  BLUR=rawMat(`varying vec2 vUv;uniform sampler2D t;uniform vec2 px;void main(){ vec2 c=vec2(0.); for(int y=-2;y<=2;y++)for(int x=-2;x<=2;x++)c+=texture2D(t,vUv+vec2(x,y)*px).rg; gl_FragColor=vec4(c/25.,0.,1.); }`,{t:{value:null},px:{value:new THREE.Vector2()}});
}
/* printed or plain sheet lying on the page */
const VS='varying vec2 vUv;varying vec3 vW;void main(){vUv=uv;vec4 w=modelMatrix*vec4(position,1.);vW=w.xyz;gl_Position=projectionMatrix*viewMatrix*w;}';
const common={msk:{value:null},res:{value:new THREE.Vector4()},pn:{value:null},off:{value:new THREE.Vector3(0,0,1/460)},amb:S.amb,lit:S.lit,spot:S.spot};
export const paperOff=common.off;
export function sheetMat({map=null,color='#ffffff',relief=.30,gloss=0,frag='',post='',u={},alpha=false}={}){
  const m=new THREE.ShaderMaterial({vertexShader:VS,transparent:alpha,depthTest:false,depthWrite:false,toneMapped:false,uniforms:{...common,map:{value:map},col:{value:new THREE.Color(color)},rel:{value:relief},gls:{value:gloss},...u},defines:map?{MAP:1}:{},fragmentShader:NEUTRAL+`
   varying vec2 vUv;varying vec3 vW;uniform sampler2D map,msk,pn;uniform vec3 col,amb,off;uniform vec4 res,spot;uniform float rel,gls,lit;${Object.keys(u).map(k=>u[k].decl||'').join('')}
   void main(){ vec2 s=gl_FragCoord.xy/res.zw; vec2 k=texture2D(msk,s).rg; k.y=mix(1.,k.y,lit); vec3 c=col;float al=1.;
    #ifdef MAP
     c*=texture2D(map,vUv).rgb;
    #endif
    ${frag}
    vec3 n=texture2D(pn,(vW.xy+off.xy)*off.z).xyz*2.-1.; float r=1.+dot(n.xy,vec2(-.62,.78))*rel;
    vec2 p=(s-.5)*vec2(res.z/res.w,1.)-spot.xy; float fall=1.-spot.z*dot(p,p); 
    vec3 L=amb*(.55+.45*k.y)+(1.-amb)*mix(1.,k.x,lit)*r; c*=L*fall*(.80+.20*k.y); ${post} gl_FragColor=vec4(l2s(c)+(fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))-.5)/255.,al); }`}); return m; }
export function sheet(o={},geo=null){ const m=new THREE.Mesh(geo||new THREE.PlaneGeometry(1,1),sheetMat(o)); m.frustumCulled=false; flat.add(m); return m; }
export const put=(m,x,y,w,h)=>{ m.scale.set(w,h,1); m.position.set(x+w/2-V.w/2,V.h/2-y-h/2,0); }; // css rectangle from the top left of the window
/* rectangles that need the four sample buffer; overlapping ones are merged */
function merge(rs){ rs=rs.filter(r=>r&&r[2]>1&&r[3]>1&&r[0]<V.w&&r[1]<V.h&&r[0]+r[2]>0&&r[1]+r[3]>0).map(r=>[Math.max(0,r[0]),Math.max(0,r[1]),Math.min(V.w,r[0]+r[2]),Math.min(V.h,r[1]+r[3])]); let go=true; while(go){ go=false; for(let i=0;i<rs.length&&!go;i++)for(let j=i+1;j<rs.length&&!go;j++){ const a=rs[i],b=rs[j]; const u=[Math.min(a[0],b[0]),Math.min(a[1],b[1]),Math.max(a[2],b[2]),Math.max(a[3],b[3])]; const A=r=>(r[2]-r[0])*(r[3]-r[1]); const over=a[0]<b[2]&&b[0]<a[2]&&a[1]<b[3]&&b[1]<a[3]; if(over||A(u)<(A(a)+A(b))*1.12||rs.length>5){ rs.splice(j,1); rs[i]=u; go=true; } } } return rs; }
/* things first (they also fill the shadow map), then the paper under them, then things on top */
export function render(rects,{clip=null}={}){
  if(V.quiet)return;
  objs.updateMatrixWorld(true); flat.updateMatrixWorld(true); const W=Math.round(V.w*V.dpr),H=Math.round(V.h*V.dpr); const rs=merge(rects); const ar=rs.reduce((a,r)=>a+(r[2]-r[0])*(r[3]-r[1]),0)/(V.w*V.h); const p=(V.dpr>1.5&&ar>.72?V.dpr*.8:V.dpr)*(V.still?1:V.q); if(!rs.length)rs.push([0,0,4,4]);
  // pack the rectangles one above another in a single buffer
  let bw=0,bh=0; const pk=rs.map(r=>{ const x=Math.floor(r[0]),y=Math.floor(r[1]),w=Math.ceil(r[2])-x,h=Math.ceil(r[3])-y; const q={x,y,w,h,W:Math.round(w*p),H:Math.round(h*p),o:bh}; bw=Math.max(bw,q.W); bh+=q.H; return q; });
  if(rt.width<bw||rt.height<bh)rt.setSize(Math.max(rt.width,bw),Math.max(rt.height,bh)); R.shadowMap.needsUpdate=true;
  rt.scissorTest=false; rt.viewport.set(0,0,rt.width,rt.height); R.setRenderTarget(rt); R.setClearColor(0,0); R.clear(true,true,false);
  for(const q of pk){ rt.viewport.set(0,q.o,q.W,q.H); rt.scissor.set(0,q.o,q.W,q.H); rt.scissorTest=true; V.rx=Math.round(q.x*p); V.ry=Math.round((V.h-q.y-q.h)*p)-q.o; cam.sub(q.x,q.y,q.w,q.h); R.setRenderTarget(rt); R.render(objs,cam); } cam.full();
  const mw=Math.round(V.w*Math.min(1,V.dpr*.5)),mh=Math.round(V.h*Math.min(1,V.dpr*.5)); if(rm.width!==mw||rm.height!==mh){ rm.setSize(mw,mh); rb.setSize(mw,mh); }
  const u=MASK.uniforms; u.sm.value=sun.shadow.map.depthTexture; u.M.value=sun.shadow.matrix; u.vw.value.set(V.w,V.h,0,0); u.g.value.set(.17*S.rng/S.ext,0,.0011); pass(MASK,rm); BLUR.uniforms.t.value=rm.texture; BLUR.uniforms.px.value.set(1/mw,1/mh); pass(BLUR,rb);
  common.msk.value=rb.texture; common.pn.value=S.pn; common.res.value.set(0,0,W,H);
  R.setRenderTarget(null); if(clip){ R.setScissorTest(true); R.setScissor(clip[0],V.h-clip[1]-clip[3],clip[2],clip[3]); } R.setViewport(0,0,V.w,V.h); R.render(flat,cam);
  for(const q of pk)BLITR(q); if(clip)R.setScissorTest(false); R.setViewport(0,0,V.w,V.h); }
function BLITR(q){ OUT.uniforms.t.value=rt.texture; OUT.uniforms.r.value.set(0,q.o/rt.height,q.W/rt.width,q.H/rt.height); pass(OUT,null,[q.x,q.y,q.w,q.h]); }
const OUT=rawMat('varying vec2 vUv;uniform sampler2D t;uniform vec4 r;void main(){ vec2 e=.5/vec2(textureSize(t,0)); gl_FragColor=texture2D(t,clamp(r.xy+vUv*r.zw,r.xy+e,r.xy+r.zw-e)); }',{t:{value:null},r:{value:new THREE.Vector4()}},{transparent:true,blending:THREE.CustomBlending,blendSrc:THREE.OneFactor,blendDst:THREE.OneMinusSrcAlphaFactor});
/* window rectangle of a ball at a world point: enough for every object here */
export function ball(x,y,z,r){ const f=1/(1-Math.min(.85,(z+r)/D)); const X=x*f+V.w/2,Y=V.h/2-y*f,q=r*f+10; return [X-q,Y-q,2*q,2*q]; }
