import {Engine,T,S,AGX,COMMON} from './engine.js'; import Lenis from 'lenis'; import {QUADV} from './view.js'; import {sat,damp} from './shoe.js'; import {STRIDE} from './hero.js';
const $=(s,r=document)=>r.querySelector(s);
export async function start(A){ // A.blob(name) -> Blob, A.bytes(name) -> Uint8Array, A.scenes [[Class, selector]]
  const cv=$('#gl'), dbg=A.debug||{}; const D=dbg.d||Math.min(2,Math.max(1,devicePixelRatio||1)); const E=new Engine(cv,{keep:!!dbg.keep,envSize:dbg.env||256}); const M={d:D,q:1};
  const app={E,dbg,steps:0,pulse:0,pa:0,ptr:{px:-1e4,py:-1e4,down:false,type:'none'},t:0,views:[],vel:0,M,flags:{}}; globalThis.UMBRA=app;
  const I=(n,f,o)=>A.blob(f).then(b=>E.image(n,b,o));
  const tex=Promise.all([I('foam','foam.avif'),I('carbon','carbon.avif'),I('mesh','mesh.avif'),I('knit','knit.avif'),I('lace','lace.avif'),I('rubber','rubber.avif'),I('zone','zone.webp',{nomip:true,noflip:true}),I('cell','cell.avif'),...(A.images||[]).map(a=>I(...a))]);
  const [sg,lg,pg]=await Promise.all([A.bytes('shoe.bin').then(b=>E.pack(b)),A.bytes('letters.bin').then(b=>E.pack(b)),A.bytes('plate.bin').then(b=>E.pack(b)),tex]); app.lg=lg; app.sg=sg; app.pg=pg; await (A.ready||document.fonts.ready);
  for(const [C,s] of A.scenes){ const el=$(s); if(!el) continue; const v=new C(E,el,app); v.track=el.closest('.pin'); app.views.push(v); }
  const RAW=(u,f,x={})=>new T.RawShaderMaterial({glslVersion:T.GLSL3,depthTest:false,depthWrite:false,uniforms:u,vertexShader:QUADV,fragmentShader:f,...x});
  const tone=RAW({t:{value:null},use:{value:new T.Vector4(1,1,0,1)}},`${COMMON} uniform sampler2D t; uniform vec4 use; in vec2 u; out vec4 o; ${AGX} void main(){ vec3 c=use.z>.5?texture(t,min(u*use.xy,use.xy-.5/vec2(textureSize(t,0)))).rgb:texelFetch(t,ivec2(gl_FragCoord.xy),0).rgb; o=vec4(srgb(agx(c*use.w))+(ign(gl_FragCoord.xy)-.5)/255.,1.);}`,{defines:{LOOKP:'1.20',LOOKS:'1.14'}});
  const mixin=RAW({t:{value:null},k:{value:1}},`precision highp float; uniform sampler2D t; uniform float k; in vec2 u; out vec4 o; void main(){o=vec4(texelFetch(t,ivec2(gl_FragCoord.xy),0).rgb,k);}`,{transparent:true,blending:T.CustomBlending,blendSrc:T.SrcAlphaFactor,blendDst:T.OneMinusSrcAlphaFactor});
  let rest=0,raf=0,last=0,slow=0,fast=0,base=16; const K=dbg.k??24, QM=dbg.q||(D>1.5?.85:1); M.q=QM; app.light=dbg.keep?1:0;
  const resize=()=>{ const w=document.documentElement.clientWidth,h=innerHeight; if(app.w===w&&app.h===h) return; app.w=w;app.h=h; E.size(w,h,D); for(const v of app.views) v.w=0; wake(); };
  const wake=app.wake=()=>{ rest=0; if(!raf&&!document.hidden) raf=requestAnimationFrame(tick); };
  const calmMotion=matchMedia('(prefers-reduced-motion: reduce)').matches; const lenis=app.lenis=new Lenis({lerp:.12,wheelMultiplier:1,smoothWheel:!calmMotion,autoRaf:false,anchors:true}); let sy=scrollY, walked=0;
  // every stride of the page is one step, up or down
  const step=()=>{ app.steps++; app.pa+=1; app.lastStep=performance.now(); for(const v of app.views) v.onStep&&v.vis>.02&&v.onStep(); app.onStep&&app.onStep(app.steps); };
  addEventListener('scroll',wake,{passive:true}); addEventListener('wheel',wake,{passive:true}); addEventListener('resize',resize); document.addEventListener('visibilitychange',()=>{last=0;wake()});
  const P=app.ptr; const live=f=>{ for(const v of app.views) if(v.vis>0&&f(v)) return true; return false; };
  addEventListener('pointermove',e=>{ P.type=e.pointerType; P.px=e.clientX;P.py=e.clientY; if(app.grab) app.grab.move(e); else if(!e.target.closest||!e.target.closest('a,button,input,label')) live(v=>{v.move&&v.move(e)}); wake(); },{passive:true});
  addEventListener('pointerdown',e=>{ if(e.button) return; P.down=true; P.type=e.pointerType; P.px=e.clientX;P.py=e.clientY; if(e.target.closest('a,button,input,select,label')) return; if(live(v=>v.press&&v.press(e)&&(app.grab=v))){ document.documentElement.classList.add('grab'); e.preventDefault(); } wake(); });
  const up=e=>{ P.down=false; if(app.grab){ app.grab.release&&app.grab.release(e); app.grab=null; document.documentElement.classList.remove('grab'); } else live(v=>{v.release&&v.release(e)}); wake(); }; addEventListener('pointerup',up); addEventListener('pointercancel',up); document.documentElement.addEventListener('pointerleave',()=>{ if(app.grab) return; P.px=P.py=-1e4; live(v=>{v.out&&v.out()}); wake(); });
  const jit=[]; for(let i=1;i<=64;i++){ const f=b=>{let r=0,x=i,k=1/b;while(x){r+=x%b*k;x=Math.floor(x/b);k/=b}return r}; jit.push([f(2)-.5,f(3)-.5,f(5),f(7)]); }
  function frame(dt){ app.t+=dt; const y=dbg.y??scrollY; const dy=y-sy; sy=y; app.vel=damp(app.vel,dy/Math.max(dt,.004),18,dt); walked+=Math.abs(dy); if(walked>STRIDE){ walked%=STRIDE; step(); }
    app.pa*=Math.exp(-dt/.085); app.pulse=damp(app.pulse,app.pa,1/.085,dt); if(app.pulse<.002&&app.pa<.002) app.pulse=0; let moving=Math.abs(dy)>.01||app.pulse>0; const H=E.h,vis=[];
    for(const v of app.views){ const r=v.el.getBoundingClientRect(); const on=r.bottom>-2&&r.top-(v.over||0)<H+2&&r.width>0; const was=v.vis; v.vis=on?Math.max(.0001,Math.min(H,r.bottom)-Math.max(0,r.top))/H:0; if(!on){ if(was&&v.leave) v.leave(); continue; } v.rect=r; if(v.size(r.width,r.height)) moving=true; const q=(v.track||v.el).getBoundingClientRect(); v.p=v.track?sat(-q.top/Math.max(1,q.height-H)):sat((H-q.top)/(H+q.height)); v.py=-q.top; if(v.update(dt,app)) moving=true; vis.push(v); }
    if(app.light<1){ app.li=(app.li||0)+dt/1.15; const k=sat(app.li); app.light=k*k*(3-2*k); moving=true; } app.onFrame&&app.onFrame(app,y,dt); if(moving) rest=0; if(rest&&rest>=K) return false;
    const k=rest,j=k?jit[(k-1)%64]:[0,0,0,0],q=moving&&!dbg.keep?M.q:1; E.dens(D*q); S.uJit.value.set(k?j[2]:0,k?j[3]:0,k,0); const lin=E.lin; E.r.info.reset(); lin.viewport.set(0,0,E.W,E.H); lin.scissor.set(0,0,E.W,E.H); lin.scissorTest=true; E.r.setRenderTarget(lin); E.r.setClearColor(0x000000,1); E.r.clear(true,false,false); vis.sort((a,b)=>(a.layer||0)-(b.layer||0)); for(const v of vis) v.render(lin,v.rect,j[0],j[1]);
    let src=lin; if(k>0){ mixin.uniforms.t.value=lin.texture; mixin.uniforms.k.value=1/k; E.pass(mixin,E.acc,[0,0,E.W,E.H]); src=E.acc; } const u=tone.uniforms; u.t.value=src.texture; u.use.value.set(E.W/lin.width,E.H/lin.height,q<1?1:0,app.light); E.pass(tone,null,[0,0,lin.width,lin.height]); app.tris=E.r.info.render.triangles; rest=moving?0:rest+1; app.rest=rest; app.frames=(app.frames||0)+1; return moving||rest<K; }
  function tick(now){ raf=0; const ms=now-(last||now-base); last=now; const dt=Math.min(.05,ms/1000)||.016; lenis.raf(now); if(ms>4&&ms<40) base=ms<base?base*.9+ms*.1:Math.min(17,base*1.0004); const go=app.probe?app.probe(()=>frame(dt)):frame(dt);
    if(!dbg.d&&ms<120){ slow=slow*.94+(ms>base*1.5?1:0)*.06; fast=ms>base*1.25?0:fast+1; if(slow>.42&&M.q>.5){ M.q=Math.max(.5,M.q-.1); slow=0; fast=0; } else if(fast>220&&M.q<QM){ M.q=Math.min(QM,M.q+.05); fast=60; } }
    if(go||lenis.isScrolling) raf=requestAnimationFrame(tick); else last=0; }
  resize(); app.frame=frame; app.renderAt=(y,n=8)=>{ dbg.y=y; rest=0; for(let i=0;i<n;i++) frame(1/60); }; return app;
}
export {T,S};
