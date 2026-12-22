#!/usr/bin/env python3
"""Domain Money, /lp/site/domain/: the same picture for less work.

Run on a clean copy of main:  python3 .github/speed/patch_lp-domain.py
Every replacement must match exactly once, otherwise the script stops and nothing is written.

What cost the time, and what changes:
  1. Before the first frame everything ran in one go: noise textures (0.5 s of script), eight 1360x1760 pictures decoded
     and uploaded inside one frame, the light of the room and all shaders, twice (two scenes). Now: noise in a worker, pictures
     decoded in another thread and uploaded one per step, shaders built in the driver's threads, the second scene prepared
     step by step while the first one waits for the network or after its opening move.
  2. The D paperweight was modelled, given a stone texture and two materials, and never put into the scene. That work is gone.
  3. First screen, every frame: the bends and normals of the sheets without temporary objects (same bits), the invisible
     contact shadow is not drawn, the 2048 shadow map is drawn only if a sheet moved.
  4. Towers: 62 separate blocks, 126 draws a frame. Landed blocks are one draw from one buffer; the shadow map is drawn only
     while something falls.
  5. The page's clocks (scroller, scenes, pills, advisors) ran for ever. Each stops when it has nothing to move.
  6. HTML 1.3 MB with fonts and libraries inside. Fonts, libraries and page script are files that load side by side; matter-js
     loads in a quiet moment; phones do not load three pictures they never show.
"""
import hashlib, os, re, sys
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), '..', '..'))
DIR = os.path.join(ROOT, 'lp', 'site', 'domain')
SRC = os.path.join(DIR, 'index.html')
page = open(SRC, encoding='utf-8', newline='').read()
if 'patch_lp-domain' in page:
    sys.exit('already patched: run on a clean copy of main')
OUT = {}

class Text:
    def __init__(self, s): self.s = s
    def r(self, a, b, why=''):
        n = self.s.count(a)
        if n != 1: sys.exit('%s: %d matches for %r' % (why or 'replacement', n, a[:90]))
        self.s = self.s.replace(a, b)
    def cut(self, a, b, new, why=''):
        """from the start of a up to the start of b"""
        if self.s.count(a) != 1 or self.s.count(b) != 1: sys.exit('%s: anchors %d and %d' % (why, self.s.count(a), self.s.count(b)))
        i, j = self.s.index(a), self.s.index(b)
        if i >= j: sys.exit(why + ': order')
        self.s = self.s[:i] + new + self.s[j:]

def put(data, ext):
    if isinstance(data, str): data = data.encode('utf-8')
    name = 'x/%s.%s' % (hashlib.md5(data).hexdigest()[:12], ext); OUT[name] = data; return name

p = Text(page)

# ---------------------------------------------------------------- new code for the scenes (library names are the minified ones of the bundle)
SCENE = r'''/* ---- Domain Money scenes. Everything below used to run in one go before the first frame; now it runs in small steps, and only what changed is drawn ---- */
var tqQ=[],tqCh=new MessageChannel;tqCh.port1.onmessage=()=>tqQ.shift()();
var tqTick=()=>new Promise(r=>{tqQ.push(r);tqCh.port2.postMessage(0)}),tqWait=ms=>new Promise(r=>setTimeout(r,ms)),
  tqIdle=()=>new Promise(r=>window.requestIdleCallback?requestIdleCallback(r,{timeout:300}):setTimeout(r,16));
/* the first screen goes first: the second scene prepares while the first one waits for the network, or after its opening move */
var tqOpen,tqBuilt,tqHero={built:new Promise(r=>tqBuilt=r),open:0,calm:new Promise(r=>tqOpen=()=>{tqHero.open=1;setTimeout(r,2600)})};

/* the grain of the table and of the travertine: the same numbers as before, worked out in another thread, columns once and rows once per row */
function tqGrain(post){
  let rnd=i=>()=>{i|=0,i=i+1831565813|0;let t=Math.imul(i^i>>>15,1|i);return t=t+Math.imul(t^t>>>7,61|t)^t,((t^t>>>14)>>>0)/4294967296},
    table=s=>{let t=rnd(s),e=new Float32Array(65536);for(let i=0;i<65536;i++)e[i]=t();return e},
    mix=(i,t,e)=>i+(t-i)*e,
    noise=(e,xs,oct)=>{let n=xs.length,C=[];for(let c=0,f=1;c<oct;c++,f*=2){let a=new Uint8Array(n),b=new Uint8Array(n),h=new Float64Array(n);for(let i=0;i<n;i++){let v=xs[i]*f,k=Math.floor(v),q=v-k;a[i]=k&255;b[i]=k+1&255;h[i]=q*q*(3-2*q)}C.push([a,b,h,f])}
      return(y,out)=>{out.fill(0);let w=.5,o=0;for(let[a,b,h,f]of C){let v=y*f,k=Math.floor(v),l=v-k,d=l*l*(3-2*l),r0=(k&255)<<8,r1=(k+1&255)<<8;for(let i=0;i<n;i++){let p=e[r0|a[i]],q=e[r1|a[i]],z=h[i];p+=(e[r0|b[i]]-p)*z;q+=(e[r1|b[i]]-q)*z;out[i]+=(p+(q-p)*d)*w}o+=w;w*=.5}for(let i=0;i<n;i++)out[i]/=o}},
    cols=(n,f)=>Float64Array.from({length:n},(z,i)=>f(i)),row=n=>new Float64Array(n);
  {let i=table(3),t=512,A=noise(i,cols(t,r=>r/t*8),5),B=noise(i,cols(t,r=>r*.9),1),D=noise(i,cols(t,r=>r*2.1+50),1),a=row(t),b=row(t),d=row(t),n=new Uint8ClampedArray(t*t*4);
    for(let s=0,l=0;s<t;s++){A(s/t*8,a);B(s*.9,b);D(s*2.1,d);for(let r=0;r<t;r++,l+=4){let o=b[r]*.5+d[r]*.5,c=.5+(a[r]-.5)*.55+(o-.5)*.06;n[l]=222+c*14;n[l+1]=214+c*13;n[l+2]=201+c*12;n[l+3]=255}}post("floor",n.buffer)}
  {let e=1024,A=noise(table(11),cols(e,o=>o/140),4),H=noise(table(29),cols(e,o=>o/18),3),p=row(e),q=row(e),n=new Uint8ClampedArray(e*e*4);
    for(let a=0,u=0;a<e;a++){A(a/40,p);H(a/6,q);for(let o=0;o<e;o++,u+=4){let c=p[o]*3,l=Math.sin(a/e*Math.PI*2*9+c*2.4)*.5+.5,h=q[o],d=l*.65+h*.35;n[u]=mix(203,246,d);n[u+1]=mix(188,238,d);n[u+2]=mix(164,224,d);n[u+3]=255}}post("brick",n.buffer)}
}
var tqTex=(()=>{let P={},R={},k=["floor","brick"];for(let n of k)P[n]=new Promise(r=>R[n]=r);let done=(n,b)=>R[n](b),self=()=>tqGrain(done);
  try{let u=URL.createObjectURL(new Blob(["("+tqGrain+")((n,b)=>postMessage([n,b],[b]))"],{type:"text/javascript"})),w=new Worker(u);w.onmessage=e=>{done(...e.data);if(e.data[0]==="brick"){w.terminate();URL.revokeObjectURL(u)}};w.onerror=()=>{w.terminate();self()}}catch{self()}
  return P})();
var tqFill=async(t,n)=>{let b=await tqTex[n],c=t.image,x=c.getContext("2d");x.putImageData(new ImageData(new Uint8ClampedArray(b),c.width,c.height),0,0);t.needsUpdate=!0};

/* pictures are decoded in another thread; Safari before 17 and Firefox before 98 keep the old way */
var tqUA=navigator.userAgent,tqBmp=!!window.createImageBitmap&&!(/^((?!chrome|android).)*safari/i.test(tqUA)&&+(/Version\/(\d+)/.exec(tqUA)||[0,0])[1]<17)&&!(+(/Firefox\/(\d+)/.exec(tqUA)||[0,99])[1]<98);
var tqLoad=(u,t)=>new Promise((ok,no)=>{let old=()=>{let i=new Image;i.crossOrigin="anonymous";i.onload=()=>{t.flipY=!0;t.image=i;t.needsUpdate=!0;ok()};i.onerror=no;i.src=u};if(!tqBmp)return old();
  fetch(u).then(r=>{if(!r.ok)throw r.status;return r.arrayBuffer()}).then(b=>createImageBitmap(new Blob([b],{type:/jpg$/.test(u)?"image/jpeg":"image/webp"}),{imageOrientation:"flipY",premultiplyAlpha:"none",colorSpaceConversion:"none"})).then(b=>{t.flipY=!1;t.image=b;t.onUpdate=()=>{t.onUpdate=null;b.close()};t.needsUpdate=!0;ok()}).catch(old)});

/* shaders are built in the driver's own threads and their tables are read one at a time, so no frame waits for one. The light of the room is drawn as soon as its own shaders are there */
var tqWarm=async(r,scene,cam,caster,env,step)=>{let P=new Xn(r),room=new is,one=new cn(1,1),a=r.getRenderTarget(),fog=scene.fog;P._setSize(256);let q=P._allocateTargets();P._allocateTargets=()=>q;scene.environment=q.texture;scene.environmentIntensity=env;
  let back=new Yt(new ln,new Tn({side:ve,depthWrite:!1,depthTest:!1})),blur=new Yt(P._lodPlanes[0],P._blurMaterial),deep=new Yt(caster.geometry,new oo({depthPacking:yh,map:caster.material.map,side:caster.material.side===Ve?Ve:ve})),W=new Set,add=s=>s.forEach(m=>W.add(m)),
    ready=async s=>{for(let k=0;k<800&&[...s].some(m=>{let p=r.properties.get(m).currentProgram;return p&&!p.isReady()});k++)await tqWait(10)};
  r.setRenderTarget(one);for(let m of [room,back,blur])add(r.compile(m,cam));let first=new Set(W);r.setRenderTarget(a);add(r.compile(scene,cam));r.setRenderTarget(one);scene.fog=null;add(r.compile(deep,cam,scene));scene.fog=fog;r.setRenderTarget(a);
  await ready(first);await step();P.fromScene(room,.04);await ready(W);for(let p of [...r.info.programs]){await step();p.getUniforms();p.getAttributes()}
  return()=>{P.dispose();room.dispose();one.dispose();back.geometry.dispose();back.material.dispose();deep.material.dispose()}};
/* one frame on a single hidden pixel with everything in it: buffers and pipeline states do not wait for the moment a thing first appears */
var tqOnce=(r,list,draw)=>{let o=list.map(m=>[m,m.visible,m.frustumCulled]);list.forEach(m=>{m.visible=!0;m.frustumCulled=!1});r.setScissor(0,0,1,1);r.setScissorTest(!0);draw();r.setScissorTest(!1);o.forEach(([m,v,f])=>{m.visible=v;m.frustumCulled=f})};
/* same bend and same normals as BufferGeometry.computeVertexNormals gives, bit for bit, without its objects */
var tqBend=(g,q,X,Y)=>{let P=g.attributes.position.array,N=g.attributes.normal.array,I=g.index.array;for(let e=0;e<P.length;e+=3){let a=q[e],b=q[e+1];P[e+2]=.5*X*a*a+.5*Y*b*b}N.fill(0);
  for(let u=0;u<I.length;u+=3){let a=I[u]*3,b=I[u+1]*3,c=I[u+2]*3,bx=P[b],by=P[b+1],bz=P[b+2],hx=P[c]-bx,hy=P[c+1]-by,hz=P[c+2]-bz,dx=P[a]-bx,dy=P[a+1]-by,dz=P[a+2]-bz,x=hy*dz-hz*dy,y=hz*dx-hx*dz,z=hx*dy-hy*dx;N[a]+=x;N[a+1]+=y;N[a+2]+=z;N[b]+=x;N[b+1]+=y;N[b+2]+=z;N[c]+=x;N[c+1]+=y;N[c+2]+=z}
  for(let e=0;e<N.length;e+=3){let x=N[e],y=N[e+1],z=N[e+2],k=1/(Math.sqrt(x*x+y*y+z*z)||1);N[e]=x*k;N[e+1]=y*k;N[e+2]=z*k}
  g.attributes.position.needsUpdate=!0;g.attributes.normal.needsUpdate=!0};

function mg(i,t,e){return Mr(512,(n,s)=>{n.filter=`blur(${e}px)`,n.fillStyle="#000";let r=s*i,a=s*t;n.fillRect((s-r)/2,(s-a)/2,r,a)})}
var tqBlank=t=>{let c=document.createElement("canvas");c.width=c.height=t;return c};
'''
HERO = r'''/* a scene is asked for a frame only while it is on screen and has something to show; once nothing moves the page's clock is let go, and any change starts it again within the same frame */
var Ll=new Set;globalThis.DM3D_tick=()=>{let a=!1;for(let i of Ll)i()&&(a=!0);return a};
function Dl(i,t){if(globalThis.__DM3D_MANUAL)return()=>{};let r=!1,z=0,go=()=>{z=0;r&&globalThis.DM3D_wake&&globalThis.DM3D_wake()};
  new IntersectionObserver(a=>{r=a[a.length-1].isIntersecting;go()},{rootMargin:"100px"}).observe(i);document.addEventListener("visibilitychange",()=>{document.hidden||go()});
  Ll.add(()=>r&&!document.hidden&&(t()?(z=0,!0):++z<30));return go}
function _g(i,t){let e=Il(i,!0);e.toneMappingExposure=1.12;e.debug.checkShaderErrors=!1;e.shadowMap.autoUpdate=!1;let n=new qn;n.background=new zt("#E9E3DA");let r=new Ze;r.rotation.x=-Math.PI/2,n.add(r);
  let a=new C(-.5855,.4574,.6691),o=we(a.x,a.y,a.z).normalize(),c={uSunDir:{value:o},uSlatU:{value:we(.5266,-.4116,.7431).normalize()},uSlatBase:{value:we(.1-.5855*1.6,-.05+.4574*1.6,.6691*1.6)},uPeriod:{value:.22},uSlatW:{value:.092}},l=we(.13,0,0),h=new Ai(new zt(1,.9,.78),4.2);
  h.position.copy(l).addScaledVector(o,3),h.target.position.copy(l),n.add(h,h.target),h.castShadow=!0,h.shadow.mapSize.set(2048,2048);let d=h.shadow.camera;d.left=d.bottom=-.62,d.right=d.top=.62,d.near=1.5,d.far=4.6,h.shadow.bias=-15e-5,h.shadow.normalBias=6e-4,n.add(new es("#c3d3ea","#cdbba3",.42));
  let u=new Yn(tqBlank(512));u.colorSpace=xe,u.wrapS=u.wrapT=bn,u.repeat.set(5,5),u.anisotropy=8;let m=new Yt(new hn(6,6),_r(new Xe({map:u,roughness:.66}),c));m.receiveShadow=!0,r.add(m);
  let g=new Yt(new hn(.42,.42),new Tn({map:new Yn(mg(.516,.666,3)),transparent:!0,opacity:0,depthWrite:!1}));g.position.set(.13,0,2e-4),g.rotation.z=-8*ye,r.add(g);
  let v=.216,f=.279,p=8,T=[6,3,0,2,4,1,7,5],b=9,w,F=new Promise(M=>w=M),
    /* pictures go to the graphics card one at a time, not all eight in the first frame */
    up=Promise.resolve(),put=M=>up=up.then(tqTick).then(()=>{e.initTexture(M)}),R=M=>{put(M);--b===0&&w()},A=new Ee;A.anisotropy=8,A.wrapS=A.wrapT=bn,A.repeat.set(3,3),tqLoad(t.bump,A).then(()=>{Pt=!0;R(A);go()}).catch(()=>{});
  let U=Zo(7),it=[];for(let M=0;M<p;M++){let _=new hn(v,f,24,30),D=_.attributes.position.array.slice(),Rt=new Ee;Rt.colorSpace=xe,Rt.anisotropy=8;let W=_r(new Xe({color:"#f7f5f1",map:Rt,bumpMap:A,bumpScale:.6,roughness:.82,side:Ve}),c);
    tqLoad(t.docs[T[M]],Rt).then(()=>{W.map||(W.map=Rt,W.needsUpdate=!0),W.color.set("#ffffff"),Pt=!0,R(Rt),go()}).catch(()=>{});
    let q=new Yt(_,W);q.castShadow=!0,q.receiveShadow=!0,/* from the top of the stack down, the table last: what lies underneath is not shaded */q.renderOrder=-1-M,r.add(q);let X=26+M*9,_t=Math.max(0,X-46),et=new C(.13+(U()-.5)*.008,(U()-.5)*.008,4e-4+M*28e-5),ht=(-8+(U()-.5)*5)*ye,bt=M*2*Math.PI/p+(U()-.5)*.4,Q=.27+U()*.08,gt=new C(.13+Math.cos(bt)*Q*1.2-.02,Math.sin(bt)*Q*.85,.05+M*.016+U()*.03),Dt=new C((U()-.5)*24*ye,(U()-.5)*22*ye,(U()-.5)*140*ye);
    it.push({mesh:q,g:_,base:D,land:X,start:_t,fpos:et,frz:ht,ppos:gt,prot:Dt,at:new Float32Array(6),a:NaN,b:NaN,c:new Float64Array(16)})}
  /* what the paper did last time: true if it moved, bent or turned since */
  function x(M,P,H,$,dt,_,D){let k=M.at,ch=!1,s=(j,z)=>{z=Math.fround(z);if(k[j]!==z){k[j]=z;ch=!0}};s(0,P.x);s(1,P.y);s(2,P.z);s(3,H);s(4,$);s(5,dt);if(_!==M.a||D!==M.b){M.a=_;M.b=D;tqBend(M.g,M.base,_/v,D/f);ch=!0}return ch}
  let st=new me(30,1,.05,30),kt=we(-.08,-1.32,1.42),Vt=we(-.02,-.66,.72),Y=we(.13,.02,.24),j=we(.13,0,.01),xt=new C,rt=!1,Pt=!0,Lt=-1,Ut=0,Nt=0,J=!1,E=new pt,ct=new pt,lt=performance.now(),sz="",go=()=>{};
  function tt(){let M=i.clientWidth,_=i.clientHeight,W=innerWidth<=640,k=M+" "+_+" "+W;!M||!_||k===sz||(sz=k,e.setSize(M,_,!1),J=W,Pt=!0,rt&&Et(!0),vr(st,2*Math.atan(18/45),M/_,J?0:-.19,J))}new ResizeObserver(tt).observe(i),tt();
  /* how deep two sheets overlap: their corners are worked out once per sheet, and the first direction that parts them ends the test */
  let hx=v/2+.01,hy=f/2+.01,WX=[-hx,hx,hx,-hx],WY=[-hy,-hy,hy,hy];
  function lay(k,M,_,D){let co=Math.cos(D),si=Math.sin(D);for(let q=0;q<4;q++)k[q]=M+WX[q]*co-WY[q]*si,k[q+4]=_+WX[q]*si+WY[q]*co;k[8]=co;k[9]=si;k[10]=Math.cos(D+Math.PI/2);k[11]=Math.sin(D+Math.PI/2)}
  function ft(a,b){let D=1/0;for(let s=0;s<4;s++){let k=s<2?a:b,o=8+(s&1)*2,vt=k[o],Bt=k[o+1],l0=1/0,h0=-1/0,l1=1/0,h1=-1/0;for(let q=0;q<4;q++){let d0=a[q]*vt+a[q+4]*Bt,d1=b[q]*vt+b[q+4]*Bt;d0<l0&&(l0=d0);d0>h0&&(h0=d0);d1<l1&&(l1=d1);d1>h1&&(h1=d1)}let z=Math.min(h0,h1)-Math.max(l0,l1);if(z<D)D=z;if(D<=0)return D}return D}
  function Et(M){let _=Nt*96<75,D=ct.distanceTo(E)>.001;if(!M&&!Pt&&Nt===Lt&&!_&&!D)return!1;if(!rt&&!M)return!1;Pt=!1,Lt=Nt;let W=globalThis.__DM3D_T??(performance.now()-lt)/1e3,q=Nt*96,X=0,_t=[],et=q+W*2.2,mv=!1;
    for(let bt of it){let Q=.012*Math.sin((et+bt.start*3)*.1),gt=bt.prot.x+.04*Math.sin(et*.09+bt.start),Dt=bt.prot.y,Rt=bt.prot.z+.05*Math.sin(et*.05+bt.start),vt=18*ye*Math.sin(et*.1+bt.start),Bt=10*ye*Math.sin(et*.07+bt.start*2),wt=as((q-bt.start)/(bt.land-bt.start)),Xt=new C(bt.ppos.x,bt.ppos.y,bt.ppos.z+Q),P=Xt.clone().add(bt.fpos).multiplyScalar(.5).add(new C(.05*Math.sin(bt.start),.04,.05)),ut=Xt.clone().lerp(P,wt).lerp(P.clone().lerp(bt.fpos,wt),wt),H=un(gt,0,wt),$=un(Dt,0,wt),dt=un(Rt,bt.frz,wt),yt=4*wt*(1-wt),qt=vt*(1-wt)+20*ye*yt*Math.sin(q*.22+bt.start),ne=Bt*(1-wt)+11*ye*yt*Math.cos(q*.17+bt.start);X+=wt;
      let ue=.177*Math.sin(Math.min(Math.PI/2,Math.abs(H)+Math.abs($)))+.125*Math.abs(qt)*v+.125*Math.abs(ne)*f;lay(bt.c,ut.x,ut.y,dt);for(let Wt of _t){let de=ft(bt.c,Wt.c);if(de<=0)continue;let Te=Math.min(1,de/.08),cs=Te*Te*(3-2*Te),Ii=Wt.z+28e-5+Wt.e+ue+.006*(1-Math.min(wt,Wt.t));ut.z<Ii&&(ut.z+=(Ii-ut.z)*cs)}
      _t.push({c:bt.c,z:ut.z,e:ue,t:wt}),bt.mesh.position.copy(ut),bt.mesh.rotation.set(H,$,dt,"ZYX"),x(bt,ut,H,$,dt,qt,ne)&&(mv=!0)}
    g.material.opacity=.42*Math.min(1,X/2);g.visible=X>0;
    ct.lerp(E,.06),xt.copy(Y).lerp(j,as(Nt*1.05)),st.position.copy(kt).lerp(Vt,as(Nt*1.05)),st.position.x+=ct.x*.035,st.position.y+=ct.y*.02,J&&st.position.lerp(xt,.1+.22*as(Nt*1.05)),st.lookAt(xt),vr(st,2*Math.atan(18/45),st.aspect,J?0:-.19,J);
    /* the shadow map is drawn again only when something that casts a shadow moved: following the mouse moves the camera alone */
    mv&&(e.shadowMap.needsUpdate=!0);e.render(n,st);return!0}
  i.style.visibility="hidden";
  let boot=(async()=>{let end=()=>{};try{put(g.material.map);tqFill(u,"floor").then(()=>put(u)).catch(()=>{});end=await tqWarm(e,n,st,it[0].mesh,.32,tqTick)}catch{}finally{tqBuilt()}await tqTex.floor;return end})(),
    Mt=Promise.all([boot,F]).then(async([end])=>{for(let k;k!==up;){k=up;await up.catch(()=>{})}
      for(let M of it){let W=M.mesh.material;W.map&&!W.map.image&&(W.map=null,W.needsUpdate=!0)}
      Et(!0),end(),i.style.visibility="",rt=!0,go(),tqOpen()});
  setTimeout(()=>w&&w(),4e3),go=Dl(i,Et);addEventListener("pointermove",M=>{M.pointerType==="mouse"&&(E.set(M.clientX/innerWidth*2-1,-(M.clientY/innerHeight*2-1)),go())},{passive:!0});globalThis.__DM3D_MANUAL&&Mt.then(()=>Et(!0));
  /* the pictures' own copies are let go once they are on the card, so a lost context fetches them again */
  i.addEventListener("webglcontextrestored",()=>{for(let M of[A,...it.map(k=>k.mesh.material.map)])M&&tqLoad(M===A?t.bump:t.docs[T[it.findIndex(k=>k.mesh.material.map===M)]],M).then(()=>{Pt=!0;go()}).catch(()=>{})});
  return{ready:Mt,set(M){let _=xr(M,0,1);_!==Nt&&(Nt=_,go());globalThis.__DM3D_MANUAL&&!Ut&&(Ut=1,setTimeout(()=>{Ut=0,Et(!0)},250))},resize:tt,renderer:e,render:()=>Et(!0)}}
'''
TOWERS = r'''function xg(i){let t=Il(i);t.toneMappingExposure=1;t.debug.checkShaderErrors=!1;t.shadowMap.autoUpdate=!1;let e=new zt("#00303C"),n=new qn;n.background=e.clone(),n.fog=new ir(e.clone(),3.6,7.2);let r=new Ze;r.rotation.x=-Math.PI/2,n.add(r);
  let a=new Ai(new zt(1,.93,.84),3.4);a.position.copy(we(-3,-1,2.3)),n.add(a,a.target),a.castShadow=!0,a.shadow.mapSize.set(2048,2048);let o=a.shadow.camera;o.left=o.bottom=-1.2,o.right=o.top=1.2,o.near=.5,o.far=8,a.shadow.bias=-5e-4,a.shadow.normalBias=.003,a.shadow.radius=4;
  let c=new Ai(new zt(.62,.84,1),2.2);c.position.copy(we(1.6,2.2,2)),n.add(c),n.add(new es("#a9c7d0","#06333f",.38));let l=new Yt(new hn(30,30),new Xe({color:"#012a35",roughness:.42,metalness:0,envMapIntensity:.5}));l.position.z=8e-4,l.receiveShadow=!0,l.renderOrder=1,r.add(l);
  let h=new Yn(tqBlank(1024));h.colorSpace=xe,h.wrapS=h.wrapT=bn,h.anisotropy=8;let d=gg(new Xe({map:h,roughness:.55,envMapIntensity:.6,fog:!1}),2.2),u=new wi({color:"#FF7A2E",emissive:"#FF6B1A",emissiveIntensity:.35,roughness:.08,clearcoat:1,clearcoatRoughness:.05,transparent:!0,opacity:.88,envMapIntensity:1.4,fog:!1,depthWrite:!1}),
    m=Z=>{let N=5e5,ot=[N];for(let nt=0;nt<30;nt++)N=N*(1+Z)+5e4,ot.push(N);return ot},g=m(.07),v=m(.06);g=g.map(Z=>5e5+(Z-5e5)*815e4/(g[30]-5e5)),v=v.map(Z=>5e5+(Z-5e5)*65e5/(v[30]-5e5));
  /* sixty two blocks in one buffer, both towers year by year. A block that has landed never moves again, so all of those are one draw; only the few still falling are drawn on their own, from the same buffer */
  let f=1.25/865e4,p=.26,T=-.2,b=.2,w=[],VN=900,B=new An,PA=new Float32Array(62*VN*3),NA=new Float32Array(62*VN*3),pa=new Ue(PA,3),na=new Ue(NA,3);B.setAttribute("position",pa),B.setAttribute("normal",na);let L=new Yt(B,d);L.castShadow=L.receiveShadow=!0,L.frustumCulled=!1,r.add(L);
  {let sum=[0,0];for(let nt=0;nt<=30;nt++)[[g,T],[v,b]].forEach(([Z,N],s)=>{let st=(Z[nt]-(nt?Z[nt-1]:0))*f;w.push({x:N,h:st,fz:sum[s]+st/2,land:nt*2,y:nt,turn:(nt*37%7-3)*.25*ye});sum[s]+=st})}
  let block=k=>{let q=w[k],G0=new rs(p,p,q.h,2,Math.min(.004,q.h*.3)),P=G0.attributes.position.array,N=G0.attributes.normal.array,co=Math.cos(q.turn),si=Math.sin(q.turn);for(let j=0,z=k*VN*3;j<P.length;j+=3,z+=3)PA[z]=co*P[j]-si*P[j+1]+q.x,PA[z+1]=si*P[j]+co*P[j+1],PA[z+2]=P[j+2]+q.fz,NA[z]=co*N[j]-si*N[j+1],NA[z+1]=si*N[j]+co*N[j+1],NA[z+2]=N[j+2];
    G0.computeBoundingSphere();let G1=new An;G1.setAttribute("position",pa),G1.setAttribute("normal",na),G1.setDrawRange(k*VN,VN),G1.boundingSphere=G0.boundingSphere;let C0=G1.boundingSphere.center,x0=C0.x;C0.x=co*x0-si*C0.y+q.x,C0.y=si*x0+co*C0.y,C0.z+=q.fz;let o=q.o=new Yt(G1,d);o.castShadow=o.receiveShadow=!0,o.visible=!1,r.add(o)};
  let F=new Yt(new rs(p*.985,p*.985,1,2,.004),u);r.add(F);let R=new me(30,1,.05,40),A=!1,U=!0,it=-1,x=0,S=0,V=!1,sz="",go=()=>{},last=-1;
  function z(){let Z=i.clientWidth,N=i.clientHeight,W=innerWidth<=980,k=Z+" "+N+" "+W;!Z||!N||k===sz||(sz=k,t.setSize(Z,N,!1),V=W,U=!0,A&&K(!0),vr(R,2*Math.atan(18/40),Z/N,V?0:-.2,V,V?.05:0))}new ResizeObserver(z).observe(i),z();
  let G={a:new C,b:new C};
  function K(Z){if(!Z&&!U&&S===it)return!1;U=!1,it=S;let N=S*72,down=0,mv=!1;
    if(A)for(let rt of w){if(!rt.y||N>=rt.land){down++;rt.o.visible=!1;continue}let on=N>=rt.land-6;if(on){let Ut=xr((N-(rt.land-6))/6,0,1);rt.o.position.z=rt.fz+(V?22:3.6)*(1-Ut*Ut)-rt.fz;mv=!0}else rt.o.visible&&(mv=!0);rt.o.visible=on}
    down!==last&&(last=down,mv=!0,B.setDrawRange(0,down*VN));
    let ot=Math.min(30,N/2),nt=Math.floor(ot),st=ot-nt,kt=Math.min(30,nt+1),Vt=g[nt]+(g[kt]-g[nt])*st,Y=v[nt]+(v[kt]-v[nt])*st,j=Math.max(5e-4,(Vt-Y)*f);F.scale.z=j,F.position.set(b,0,Y*f+j/2+.001);let xt=Vt*f;
    R.position.copy(we(-1+.25*N/72,-3.3+.2*N/72,.55+xt*.5)),V&&R.position.multiplyScalar(.85+.3*N/72),R.lookAt(we(0,0,.1+xt*.52)),vr(R,2*Math.atan(18/40),R.aspect,V?0:-.2,V,V?.05:0),G.a.copy(we(T,0,g[30]*f)),G.b.copy(we(b,0,g[30]*f));
    if(!A)return!1;mv&&(t.shadowMap.needsUpdate=!0);t.render(n,R);return!0}
  i.style.visibility="hidden";K(!0);
  /* near: the visitor is almost here, so no more waiting for a quiet moment */
  let near=0,NR=new Promise(k=>{let q=new IntersectionObserver(s=>{s[s.length-1].isIntersecting&&(near=1,q.disconnect(),k())},{rootMargin:"100% 0px"});q.observe(i)}),step=()=>near||!tqHero.open?tqTick():tqIdle(),calm=()=>near||!tqHero.open?0:Promise.race([tqHero.calm,NR]);
  let boot=(async()=>{await Promise.race([tqHero.built,NR,tqWait(6e3)]);for(let k=0;k<w.length;k++){k%6||await step();block(k)}await calm();
    let end=()=>{};try{end=await tqWarm(t,n,R,L,.22,step)}catch{}
    await tqFill(h,"brick");let q=h.image.getContext("2d"),k=Zo(5);for(let s=0;s<2600;s++){s%200||await step();let o=k()*1024,c=k()*1024,l=1+k()*7,h=.6+k()*1.6;q.fillStyle=`rgba(128,104,76,${.3+k()*.4})`,q.beginPath(),q.ellipse(o,c,l,h,0,0,Math.PI*2),q.fill()}h.needsUpdate=!0;
    await step();t.initTexture(h);await step();A=!0;try{B.setDrawRange(0,62*VN);tqOnce(t,w.map(s=>s.o),()=>{t.shadowMap.needsUpdate=!0;t.render(n,R)})}catch{}last=-1;K(!0);end();i.style.visibility="";go()})();
  go=Dl(i,K);function O(Z){let N=G[Z].clone().project(R);return{x:(N.x*.5+.5)*i.clientWidth,y:(-N.y*.5+.5)*i.clientHeight}}globalThis.__DM3D_MANUAL&&boot.then(()=>K(!0));
  return{ready:boot,set(Z){let N=xr(Z,0,1);N!==S&&(S=N,go());globalThis.__DM3D_MANUAL&&!x&&(x=1,setTimeout(()=>{x=0,K(!0)},250))},resize:z,project:O,renderer:t,render:()=>K(!0)}}
'''

# ---------------------------------------------------------------- fonts: seven files, asked for ahead of the text that uses them
fonts = []
def font(m):
    data = __import__('base64').b64decode(m.group(1)); name = put(data, 'woff2'); fonts.append(name)
    return 'url(%s) format("woff2")' % name
css_end = p.s.index('</style>')
head, n = re.subn(r'url\(data:font/woff2;base64,([A-Za-z0-9+/=]+)\) format\([\'"]woff2[\'"]\)', font, p.s[:css_end])
if n != 7: sys.exit('fonts: %d' % n)
if head.count('font-display:swap') != 7: sys.exit('font-display')
# the text waits for its own font, as it did when the fonts were inside the page; nothing is shown in a substitute
p.s = head.replace('font-display:swap', 'font-display:block') + p.s[css_end:]
IVY300, _, _, PX400, PX500, PX600, _ = fonts

# ---------------------------------------------------------------- scripts: out of the page, side by side
def script(start, end, why):
    i = p.s.index(start); j = p.s.index(end, i)
    if p.s.count(start) != 1: sys.exit(why)
    code = p.s[i + len('<script>'):j]; p.s = p.s[:i] + p.s[j + len('</script>'):].lstrip('\n'); return code
gsap = script('<script>/*!\n * GSAP 3.15.0', '</script>', 'gsap')
trig = Text(script('<script>/*!\n * ScrollTrigger 3.15.0', '</script>', 'ScrollTrigger'))
# the library's empty endless loop works around an old repaint bug of Firefox; Safari keeps it too
trig.r('return lt&&requestAnimationFrame(_rafBugFix)', 'return lt&&!/Chrom(e|ium)\\//.test(navigator.userAgent)&&requestAnimationFrame(_rafBugFix)', 'empty loop')
lenis = script('<script>(function(){var e=`1.3.27`;', '</script>', 'lenis')
matter = script('<script>/*!\n * matter-js 0.20.0', '</script>', 'matter')
flags = script('<script>window.__DM3D_EXTERNAL_TICK = 1;', '</script>', 'flags')
scene = Text(script('<script>var DM3D=(()=>{', '</script>', 'scene'))
app = Text(script("<script>\n(() => {\nconst RM = matchMedia(", '</script>', 'app'))

# ---------------------------------------------------------------- the two scenes
scene.cut('function dg(){let i=yr(3)', 'function _r(i,t){return i.onBeforeCompile', SCENE, 'textures')
scene.cut('var Ll=new Set;globalThis.DM3D_tick', 'return Gl(vg);})();', HERO + TOWERS, 'scenes')
scene.cut('function yr(i){let t=Zo(i)', '/* ---- Domain Money scenes.', '', 'old noise')

# ---------------------------------------------------------------- the page script
app.r("""  gsap.ticker.add(t => lenis.raf(t * 1000));
  gsap.ticker.lagSmoothing(0);
}
// 3D renders in the same tick, right after Lenis + ScrollTrigger have moved: no stale-frame judder
gsap.ticker.add(() => window.DM3D_tick && window.DM3D_tick());
""", """  gsap.ticker.lagSmoothing(0);
}
// one clock for the scroller and the 3D: it renders in the same tick, right after Lenis + ScrollTrigger have moved.
// It leaves the ticker when neither has anything to move, then the ticker falls asleep by itself; the next movement starts with one ordinary frame
let clockOn = false, lenisOn = !!lenis, idle = 0, fresh = false, step = 1000 / 60;
const clock = (s, d, f, manual) => {
  if (manual === 2) return;
  if (lenisOn) {
    const t = s * 1000;
    if (fresh) { lenis.time = t - step; fresh = false; } else if (lenis.time) step = Math.min(50, Math.max(4, t - lenis.time));
    lenis.raf(t);
    if (lenis.animate.isRunning) idle = 0; else if (++idle > 60) lenisOn = false;
  }
  const busy = window.DM3D_tick && window.DM3D_tick();
  if (!busy && !lenisOn) { gsap.ticker.remove(clock); clockOn = false; }
};
const wake = window.DM3D_wake = () => { if (!clockOn) { clockOn = true; gsap.ticker.add(clock); } };
if (lenis) {
  const anim = lenis.animate, go = anim.fromTo;
  anim.fromTo = function (...a) { go.apply(anim, a); idle = 0; if (!lenisOn) lenisOn = fresh = true; wake(); };
}
wake();
// calls back when an element comes on screen and when it leaves
const onView = (el, f, margin) => el && new IntersectionObserver(es => f(es[es.length - 1].isIntersecting), { rootMargin: margin || '0px' }).observe(el);
// all seven fonts, or three seconds: only what measures text waits for them
const faces = []; if (document.fonts) document.fonts.forEach(f => faces.push(f));
const fontsIn = faces.every(f => f.status === 'loaded') ? null : Promise.race([Promise.all(faces.map(f => f.load())).catch(() => {}), new Promise(r => setTimeout(r, 3000))]);
""", 'clock')

app.r("""const hidePoster = id => requestAnimationFrame(() => requestAnimationFrame(() => { const p = document.getElementById(id); if (p) p.style.visibility = 'hidden'; }));
""", '', 'unused')
# the scene is no longer built in one go, so the picture and the title that stand in for it stay until it is there: no empty screen in between
app.r("""  document.getElementById('heroPoster').style.visibility = 'hidden';
""", """  hero.ready.then(() => { document.getElementById('heroPoster').style.visibility = 'hidden'; });
""", 'poster')
app.r("""  const tl = gsap.timeline({ paused: true });
  gsap.set('#heroH1 .w', { opacity: 0 });
  (hero ? hero.ready : Promise.resolve()).then(() => tl.play());
  tl.fromTo('#heroH1 .w',""", """  (hero ? hero.ready : Promise.resolve()).then(() => { gsap.set('#heroH1 .w', { opacity: 0 }); gsap.timeline().fromTo('#heroH1 .w',""", 'title 1')
app.r("""stagger: 0.1 }, '-=0.8');
  // copy drifts""", """stagger: 0.1 }, '-=0.8'); });
  // copy drifts""", 'title 2')
app.r("""  ScrollTrigger.create({
    trigger: '#hero', start: 'top top', end: 'bottom bottom',
    onUpdate: s => {
      st.prog = s.progress; apply();
      document.getElementById('heroBar').style.transform = `scaleX(${s.progress})`;
      document.getElementById('heroHint').classList.toggle('on', s.progress < 0.04);
    }
  });
  setTimeout(() => document.getElementById('heroHint').classList.add('on'), 2400);
""", """  const heroBar = document.getElementById('heroBar'), hint = document.getElementById('heroHint');
  let hintT = 0;
  // the arrow stops bobbing once it has faded out
  const setHint = on => { if (on === hint.classList.contains('on')) return; hint.classList.toggle('on', on); clearTimeout(hintT); if (on) hint.classList.remove('still'); else hintT = setTimeout(() => hint.classList.add('still'), 700); };
  ScrollTrigger.create({
    trigger: '#hero', start: 'top top', end: 'bottom bottom',
    onUpdate: s => {
      st.prog = s.progress; apply();
      heroBar.style.transform = `scaleX(${s.progress})`;
      setHint(s.progress < 0.04);
    }
  });
  setTimeout(() => setHint(true), 2400);
""", 'hero hint')
app.r("""/* ---------- FEE: card expands to the screen edges, towers grow ---------- */
""", """// endless css motion rests while it is off screen
document.querySelectorAll('.marq, .hero-pin').forEach(el => onView(el, on => el.classList.toggle('away', !on), '100px'));

/* ---------- FEE: card expands to the screen edges, towers grow ---------- */
""", 'css motion')
app.r("""  const upd = p => {
    fee.set(p);
    const year = Math.min(30, Math.round(p * 30));
    bar.style.transform = `scaleX(${p})`; dot.style.left = (p * 100) + '%';
    yr.textContent = year === 0 ? 'Today' : `Year ${year}`;
    const end = p > 0.985;
    if (end) requestAnimationFrame(placeVals);
    vA.classList.toggle('on', end); vB.classList.toggle('on', end); gap.classList.toggle('on', end);
  };
""", """  let was = -1, wasYear = 0, wasEnd = false;
  const upd = p => {
    if (p === was) return; was = p;
    fee.set(p);
    const year = Math.min(30, Math.round(p * 30));
    bar.style.transform = `scaleX(${p})`; dot.style.left = (p * 100) + '%';
    if (year !== wasYear) { wasYear = year; yr.textContent = year === 0 ? 'Today' : `Year ${year}`; }
    const end = p > 0.985;
    if (end) requestAnimationFrame(placeVals);
    if (end !== wasEnd) { wasEnd = end; vA.classList.toggle('on', end); vB.classList.toggle('on', end); gap.classList.toggle('on', end); }
  };
""", 'fee labels')

app.r("""if (!RM && wide.matches) {
  const tl = gsap.timeline({ scrollTrigger: { trigger: deck,""", """function dealDeck() {
if (!RM && wide.matches) {
  const tl = gsap.timeline({ scrollTrigger: { trigger: deck,""", 'deck 1')
app.r("""  cards.forEach((c, i) => {
    const r = c.getBoundingClientRect(), d = deck.getBoundingClientRect();
    const cx""", """  const d = deck.getBoundingClientRect(), rects = cards.map(c => c.getBoundingClientRect());
  cards.forEach((c, i) => {
    const r = rects[i];
    const cx""", 'deck 2')
app.r("""scrollTrigger: { trigger: c, start: 'top 90%' } }));
}
""", """scrollTrigger: { trigger: c, start: 'top 90%' } }));
}
}
// the cards are gathered into the deck by their measured places, so the text has to be in its own font first
if (fontsIn) fontsIn.then(() => { dealDeck(); ScrollTrigger.refresh(); }); else dealDeck();
""", 'deck 3')

app.r("""let physicsStarted = false;
function startPhysics() {
  if (physicsStarted) return; physicsStarted = true;
""", """let physicsStarted = false, engine = null;
// the physics library loads in a quiet moment, or when the jar is two screens away
const loadEngine = () => engine || (engine = new Promise(r => { const s = document.createElement('script'); s.src = '%s'; s.onload = r; s.onerror = () => { engine = null; }; document.head.appendChild(s); }));
if (!RM) {
  const quiet = () => window.requestIdleCallback ? requestIdleCallback(loadEngine, { timeout: 4000 }) : loadEngine();
  (hero ? hero.ready : Promise.resolve()).then(() => setTimeout(quiet, 3500));
  onView(jar, on => on && loadEngine(), '200%% 0px');
}
function startPhysics() {
  if (physicsStarted) return; physicsStarted = true;
  if (window.Matter) runPhysics(); else loadEngine().then(runPhysics);
}
function runPhysics() {
""" % put(matter, 'js'), 'physics library')
app.r("""  const bodies = pillEls.map((el, i) => {
    const w = el.offsetWidth, h = el.offsetHeight;
""", """  const sizes = pillEls.map(el => [el.offsetWidth, el.offsetHeight]);
  const bodies = pillEls.map((el, i) => {
    const [w, h] = sizes[i];
""", 'pill sizes')
app.r("""  if (!isTouch) {
    const mouse = Mouse.create(jar);
""", """  let grip = null;
  if (!isTouch) {
    const mouse = Mouse.create(jar);
""", 'grip 1')
app.r("""    Composite.add(eng.world, MouseConstraint.create(eng, { mouse, constraint: { stiffness: 0.18, render: { visible: false } } }));
""", """    grip = MouseConstraint.create(eng, { mouse, constraint: { stiffness: 0.18, render: { visible: false } } });
    Composite.add(eng.world, grip);
""", 'grip 2')
app.cut("""  let visible = true;
  new IntersectionObserver(es => es.forEach(e => visible = e.isIntersecting)).observe(jar);
""", """if (RM) {
  jar.style.height = 'auto';""", """  // one frame, one step; a frame longer than the engine's longest good step (1/60 s) is taken in two.
  // When no pill has moved by a sixth of a pixel in two seconds the loop stops until somebody touches the jar
  const MAX = 1000 / 60;
  let visible = true, resting = false, queued = 0, resumed = false, last = performance.now(), since = last;
  const mark = () => bodies.forEach(o => { o.mx = o.b.position.x; o.my = o.b.position.y; o.ma = o.b.angle; });
  const loop = now => {
    queued = 0;
    if (!visible || resting) return;
    const dt = resumed ? MAX : Math.min(32, now - last), parts = dt > 17.5 ? 2 : 1;
    resumed = false; last = now;
    for (let k = 0; k < parts; k++) Engine.update(eng, Math.min(MAX, dt / parts));
    let moved = false;
    for (const o of bodies) {
      const b = o.b, x = b.position.x, y = b.position.y, a = b.angle;
      if (x !== o.x || y !== o.y || a !== o.a) { o.x = x; o.y = y; o.a = a; o.el.style.transform = `translate(${x - o.w / 2}px,${y - o.h / 2}px) rotate(${a}rad)`; }
      if (!(Math.abs(x - o.mx) < .17 && Math.abs(y - o.my) < .17 && Math.abs(a - o.ma) * o.w < .34)) moved = true;
    }
    if (moved || (grip && (grip.body || grip.mouse.button === 0))) { mark(); since = now; }
    else if (now - since > 2000) { resting = true; return; }
    queued = requestAnimationFrame(loop);
  };
  const rouse = () => { resting = false; since = performance.now(); mark(); if (visible && !queued) { resumed = true; queued = requestAnimationFrame(loop); } };
  ['pointerdown', 'mousedown', 'touchstart'].forEach(e => jar.addEventListener(e, () => { if (resting) rouse(); }, { capture: true, passive: true }));
  onView(jar, on => { visible = on; if (on && !queued && !resting) { resumed = true; queued = requestAnimationFrame(loop); } });
  mark(); queued = requestAnimationFrame(loop);
}
""", 'physics loop')

app.cut("""  let inView = false; new IntersectionObserver(es => es.forEach(e => inView = e.isIntersecting)).observe(rail);
""", """  rail.addEventListener('pointerdown', e => { drag = true;""", """  let inView = false, queued = false, shown = null;
  const tick = () => {
    queued = false;
    if (!inView) return;
    if (!drag) { x += RM ? 0 : v; v += (-0.35 - v) * 0.02; }
    if (x < -half) x += half; if (x > 0) x -= half;
    if (x !== shown) { shown = x; track.style.transform = `translate3d(${x}px,0,0)`; }
    queued = true; requestAnimationFrame(tick);
  };
  onView(rail, on => { inView = on; if (on && !queued) { queued = true; requestAnimationFrame(tick); } });
""", 'advisors')

app.r("""document.fonts && document.fonts.ready.then(() => ScrollTrigger.refresh());
""", """document.fonts && document.fonts.ready.then(() => ScrollTrigger.refresh());
document.documentElement.classList.remove('wf');
""", 'header')
# on a phone the address bar changes the height many times; the slides depend on the width alone
app.r("""  fit(); (document.fonts && document.fonts.ready.then(fit)); addEventListener('resize', fit);
""", """  let width = innerWidth;
  fit(); (document.fonts && document.fonts.ready.then(fit)); addEventListener('resize', () => { if (innerWidth !== width) { width = innerWidth; fit(); } });
""", 'slider height')

LIB = put(gsap.rstrip() + '\n' + trig.s.strip() + '\n' + re.sub(r'\n//# sourceMappingURL=\S+', '', lenis).strip() + '\n', 'js')
SCN = put(flags.strip() + '\n' + scene.s, 'js')
APP = put(app.s.lstrip(), 'js')
assets = __import__('json').loads(re.search(r'<script id="assets3d" type="application/json">(.*?)</script>', p.s).group(1))

# ---------------------------------------------------------------- the page
p.r('</style>\n<script>try{', """
/* patch_lp-domain: css motion rests off screen; the header is shown once, in its own font; phones never show the three step pictures */
.marq.away .track,.hero-pin.away .ring svg,.hint.still .ring svg{animation-play-state:paused}
.wf .hdr{visibility:hidden}
.stage .slide picture{display:contents}.stage .slide source{display:none}
</style>
<script>(function(d){var c=d.documentElement.classList,f=[];if(!d.fonts||!window.Promise)return;d.fonts.forEach(function(x){f.push(x)});if(!f.length)return;c.add('wf');var go=function(){c.remove('wf')};Promise.all(f.filter(function(x){return/Proxima/.test(x.family)&&x.weight!=='700'}).map(function(x){return x.load()})).then(go,go);setTimeout(go,3000)})(document)</script>
<script>try{""", 'styles')
POSTER = re.search(r'<img class="hero-poster" id="heroPoster" src="([^"]+)"', p.s).group(1)
links = '<link rel="preload" as="image" href="%s" fetchpriority="high">\n' % POSTER
links += ''.join('<link rel="preload" as="font" type="font/woff2" href="%s" crossorigin>\n' % f for f in (PX600, PX500, PX400, IVY300))
links += ''.join('<script defer src="%s"></script>\n' % f for f in (LIB, SCN, APP))
links += ''.join('<link rel="preload" as="fetch" href="%s" crossorigin fetchpriority="low">\n' % f for f in [assets['bump']] + assets['docs'])
p.r('<style>\n@font-face' if '<style>\n@font-face' in p.s else '<style>', links + ('<style>\n@font-face' if '<style>\n@font-face' in p.s else '<style>'), 'links')

# the second copy of the logo strip (47 KB) is made from the first
i = p.s.index('<div class="marq"><div class="track">') + len('<div class="marq"><div class="track">')
j = p.s.index('</svg>\n', i) + len('</svg>\n'); k = p.s.index('</div></div>', j)
if p.s[i:j].replace('_f1', '_f2') != p.s[j:k]: sys.exit('logo strip')
p.s = p.s[:j] + "<script>(function(s){var a=s.previousElementSibling;s.insertAdjacentHTML('afterend',a.outerHTML.replace(/_f1/g,'_f2'));s.remove()})(document.currentScript)</script>\n" + p.s[k:]

# the frame with the three steps is not shown below 981 px, its pictures are not asked for there
for f in ('x/e4a0771642c8.webp', 'x/92cf7c9b983d.webp', 'x/c9dce6395b9b.webp'):
    m = re.search(r'<img src="%s"[^>]*>' % re.escape(f), p.s)
    p.r(m.group(0), '<picture><source media="(max-width:980px)" srcset="data:image/gif;base64,R0lGODlhAQABAAAAACH5BAEKAAEALAAAAAABAAEAAAICTAEAOw==">%s</picture>' % m.group(0), 'step picture')

for name, data in OUT.items():
    with open(os.path.join(DIR, name), 'wb') as f: f.write(data)
with open(SRC, 'w', encoding='utf-8', newline='') as f: f.write(p.s)
print('index.html %d KB -> %d KB' % (len(page) // 1024, len(p.s) // 1024)); [print(n, len(d) // 1024, 'KB') for n, d in OUT.items()]
