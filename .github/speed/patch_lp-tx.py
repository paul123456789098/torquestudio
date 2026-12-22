#!/usr/bin/env python3
"""Speed patches for the TxODDS concept, lp/site/tx/ (run once on a clean main, from the repo root).

Nothing here changes what is drawn. What was wrong, by size of the waste, and what each patch does:

SCENE, EVERY FRAME
  1 the 2048x2048 shadow map was filled and blurred twice (12 samples a pixel) in full, while the camera sees 3-24% of it:
    on a phone that was 70% of all pixels worked on. Now only the part a visible point can read is filled ("look").
  2 473 pins and 240 balls (1.1 million triangles, shadow included) were drawn wherever the camera stood. Now only those that
    can be seen or throw a shadow into view.
  3 the 21 dividers and 2 funnel bars were 23 draws, twice. Now 2; corners of all bars are stored once instead of 4-6 times.
    The frame bars stay separate: their faces lie in one plane where they cross, and one mesh would change the corners.
  4 ambient occlusion (desktop) ran 9 passes over the whole screen and is then blended out behind the glass, which covers
    almost everything. Now its passes run over the visible frame bars only, and not at all when none is in view. A second
    full-size mask that is always empty became one texel; the composer's second full-size buffer is no longer needed.
START
  5 32 shaders were compiled and linked inside the first frame. Now a "dry" frame hands them all to the driver at once, the
    driver compiles in its own threads, the uniform tables are read one program at a time, and the first real draws (which
    make the driver finish a program) go two at a time, before the canvas is shown.
  6 the headline waited for all that, and for the whole script. Now it only waits for its fonts.
  7 the recording of the balls (worker) does about a third less work for the same numbers, bit for bit.
LOAD
  8 six fonts (base64) and 920 KB of script sat in the page, fonts in front of the text. Now files: the page itself is 13 KB
    with gzip, the script compiles off the main thread, the faces of the first screen are preloaded. No jump: the menu and
    the headline appear when their faces are there. The 64 KB noise table of the occlusion pass is a file only desktops get.
PAGE
  9 the logo rows read layout and moved in every frame, even far off screen; the chapter texts were rewritten in every frame;
    the menu colour, the events rail and the word-by-word paragraph read layout or touched 110 elements on every scroll step.
 10 when a slow device lowers the sharpness, the canvas was resized (emptied) right after drawing: one black frame, up to four times.
"""
import base64, hashlib, re
D = 'lp/site/tx/'
APP_V = '1'  # raise it whenever app.js changes
html = open(D + 'index.html', encoding='utf-8', newline='').read()
assert 'app.js?v=' not in html, 'already patched'


def cut(s, a, b):
    """the text from a (included) to b (not included); both must be unique"""
    assert s.count(a) == 1, (s.count(a), a[:90]); i = s.index(a); j = s.index(b, i); return s[i:j]


def lean(s):
    """the readable blocks below without their comments and line breaks"""
    return re.sub(r'\n\s*', '\n', re.sub(r'/\*.*?\*/', '', s, flags=re.S)).strip('\n')


# ------------------------------------------------------------------ the script moves to a file of its own
at = html.rindex('<script>'); end = html.index('</script>', at); app = html[at + 8:end]
assert len(app) > 900000


def js(old, new, md5=None):
    global app
    assert app.count(old) == 1, (app.count(old), old[:90])
    if md5: assert hashlib.md5(old.encode()).hexdigest()[:8] == md5, ('this block has changed on main', old[:60], hashlib.md5(old.encode()).hexdigest()[:8])
    app = app.replace(old, new)


# ------------------------------------------------------------------ renderer: a "dry" draw only asks for the shader; a "wet" one draws only with shaders never used before, a few at a time (see warm)
js('let Pn=ke.currentProgram;Et===!0&&(Pn=Lt(Q,F,O));let qs=!1', 'let Pn=ke.currentProgram;Et===!0&&(Pn=Lt(Q,F,O));if(y.tqDry){let xn=y.info.programs.length;xn>y.tqK&&(y.tqN--,y.tqK=xn);return null}let qs=!1')
js('function rn(E,F,W,Q,O){', 'function rn(E,F,W,Q,O){if(y.tqDry&&y.tqN<=0)return null;')
js('_e=rn(E,F,W,Q,O);De.setMaterial(Q,ce);', '_e=rn(E,F,W,Q,O);if(_e===null||y.tqWet&&(_e.tqUsed||y.tqN--<=0||!(_e.tqUsed=++y.tqU)))return;De.setMaterial(Q,ce);')
js('function w(_){if(--_.usedTimes===0){let x=u.indexOf(_);', 'function w(_){if(--_.usedTimes===0&&!n.tqDry){let x=u.indexOf(_);')

# ------------------------------------------------------------------ shadow map: emptied in full (free on every card), filled only inside the rectangle that "look" sets; the first blur needs no depth buffer
js('function T_(n,e,t){', 'var tqCut=(n,w)=>{w.tqR&&(n.state.scissor(w.tqR),n.state.setScissorTest(!0))};function T_(n,e,t){')
js('n.setRenderTarget(z.map),n.clear();let P=z.getViewportCount();', 'n.setRenderTarget(z.map),n.clear(),tqCut(n,z);let P=z.getViewportCount();')
js('w.mapPass===null&&(w.mapPass=new tt(r.x,r.y))', 'w.mapPass===null&&(w.mapPass=new tt(r.x,r.y,{depthBuffer:!1}))')
js('n.setRenderTarget(w.mapPass),n.clear(),n.renderBufferDirect(', 'n.setRenderTarget(w.mapPass),n.clear(),tqCut(n,w),n.renderBufferDirect(')
js('n.setRenderTarget(w.map),n.clear(),n.renderBufferDirect(', 'n.setRenderTarget(w.map),n.clear(),tqCut(n,w),n.renderBufferDirect(')

# ------------------------------------------------------------------ ambient occlusion: every pass through tqGo (rectangles), see "look" below
for quad, target, k in [('depthDownsampleQuad', 'this.depthDownsampleTarget', 2), ('effectShaderQuad', 'this.writeTargetInternal', 1), ('poissonBlurQuad', 'this.writeTargetInternal', 1),
                        ('accumulationQuad', 'this.accumulationRenderTarget', 1), ('effectCompositerQuad', 'this.outputTargetInternal', 0), ('copyQuad', 't', 0)]:
    js('this.%s.render(e)' % quad, 'this.tqGo(e,%s,this.%s,%d)' % (target, quad, k))
js('e.setRenderTarget(this.renderToScreen?null:i),', '')
js('renderTransparency(e){', 'renderTransparency(e){if(this.tqMask)return this.tqMask(e);')
js('this.transparencyRenderTargetDWTrue.setSize(this.width,this.height)', 'this.transparencyRenderTargetDWTrue.setSize(1,1)')
js('vec4 sceneTexel = texture2D(sceneDiffuse, vUv);', 'vec4 sceneTexel = texture2D(sceneDiffuse, vUv);\n        if (transparencyAware && texture2D(transparencyDWFalse, vUv).a == 1.0) { gl_FragColor = sceneTexel; return; }')

# ------------------------------------------------------------------ its noise table (64 KB, a fifth of the script) becomes a file that only the desktop asks for: phones have no occlusion pass
m = re.search(r'eE="([A-Za-z0-9+/=]{80000,})",tE=Uint8Array\.from\(atob\(eE\),n=>n\.charCodeAt\(0\)\)', app)
noise = base64.b64decode(m.group(1)); assert len(noise) == 65536
NOISE = 'x/' + hashlib.md5(noise).hexdigest()[:12] + '.bin'; open(D + NOISE, 'wb').write(noise)
js(m.group(0), 'tE=new Uint8Array(65536)')

# ------------------------------------------------------------------ the scene
js('var se={W:6.6,', lean(r'''/* --- speed helpers (see .github/speed/patch_lp-tx.py) --- */
/* let the browser breathe between two pieces of work; a message, because chained timers are clamped to 4 ms */
var tqMc=new MessageChannel,tqMq=[];tqMc.port1.onmessage=()=>tqMq.shift()();var tqTick=()=>new Promise(r=>{tqMq.push(r);tqMc.port2.postMessage(0)});
/* the faces of the first screen (the fourth is the menu's, which phones do not show); the headline starts to rise only when they are there, so nothing jumps */
var tqFonts=Promise.race([Promise.all(["400 18px Barlow","600 17px Barlow","600 40px 'Barlow Semi Condensed'",...innerWidth>1100?["500 15px Barlow"]:[]].map(f=>document.fonts.load(f))).catch(()=>{}),new Promise(r=>setTimeout(r,1500))]);
/* the scene is built after the headline has been painted */
var tqPaint=tqFonts.then(()=>new Promise(r=>{requestAnimationFrame(()=>requestAnimationFrame(()=>setTimeout(r,0)));setTimeout(r,400)}));
/* rounded boxes of one material as one mesh (without a material: only the geometry): same corners, same triangle order, shared corners stored once. L: [geometry, its "segments", position, turn about z] */
var tqIx={},tqBoxes=(L,mat)=>{let O=tqIx,n0=L.map(q=>6*(q[1]*2+2)**2),V=n0.reduce((a,b)=>a+b),I=new Uint16Array(L.reduce((a,q)=>a+q[0].attributes.position.count,0)),P=new Float32Array(V*3),N=new Float32Array(V*3),U=new Float32Array(V*2),v=0,w=0;
  L.forEach(([g,seg,at,rz=0],i)=>{let q=seg*2+1,ix=O[q]||(O[q]=new Qn(1,1,1,q,q,q).index.array),A=g.attributes,c=Math.cos(rz),s=Math.sin(rz),p=A.position.array,m=A.normal.array,t=A.uv.array;
    for(let k=0,b=0,d=0;k<ix.length;k++,b+=3,d+=2){let j=ix[k]+v,a=j*3;I[w++]=j;P[a]=c*p[b]-s*p[b+1]+at[0];P[a+1]=s*p[b]+c*p[b+1]+at[1];P[a+2]=p[b+2]+at[2];N[a]=c*m[b]-s*m[b+1];N[a+1]=s*m[b]+c*m[b+1];N[a+2]=m[b+2];U[j*2]=t[d];U[j*2+1]=t[d+1]}v+=n0[i]});
  let G=new Ji;G.setAttribute("position",new oi(P,3));G.setAttribute("normal",new oi(N,3));G.setAttribute("uv",new oi(U,2));G.setIndex(new oi(I,1));if(!mat)return G;let M=new It(G,mat);M.castShadow=M.receiveShadow=!0;return M};
/* the part of a box that is inside the camera's view: every corner of it on screen (x, y, distance) and in the shadow map (u, v). M: board to clip space, L: board to shadow texels */
var tqClip=(()=>{let A=new Float64Array(96),B=new Float64Array(96),V=new Float64Array(48),F=[0,1,3,2,4,5,7,6,0,1,5,4,2,3,7,6,0,2,6,4,1,3,7,5];return(b,M,L,out)=>{
  for(let i=0;i<8;i++){let x=b[i&1],y=b[2+(i>>1&1)],z=b[4+(i>>2)],o=i*6;for(let r=0;r<4;r++)V[o+r]=M[r]*x+M[4+r]*y+M[8+r]*z+M[12+r];V[o+4]=L[0]*x+L[4]*y+L[8]*z+L[12];V[o+5]=L[1]*x+L[5]*y+L[9]*z+L[13]}
  for(let f=0;f<24;f+=4){let P=A,Q=B,n=4;for(let k=0;k<4;k++)for(let r=0,o=F[f+k]*6;r<6;r++)P[k*6+r]=V[o+r];
    for(let c=0;c<6&&n;c++){let a=c>>1,s=c&1?-1:1,m=0;for(let i=0;i<n;i++){let p=i*6,q=(i+1)%n*6,d=P[p+3]+s*P[p+a],e=P[q+3]+s*P[q+a];if(d>=0){for(let r=0;r<6;r++)Q[m*6+r]=P[p+r];m++}if(d>=0!==e>=0){let t=d/(d-e);for(let r=0;r<6;r++)Q[m*6+r]=P[p+r]+(P[q+r]-P[p+r])*t;m++}}let T=P;P=Q;Q=T;n=m}
    for(let i=0;i<n;i++){let o=i*6,w=P[o+3];out(P[o]/w,P[o+1]/w,w,P[o+4],P[o+5])}}}})();
/* convex outline of a flat list u,v,u,v... as half-planes nx,ny,d (outside is positive) */
var tqHull=q=>{let p=[];for(let i=0;i<q.length;i+=2)p.push([q[i],q[i+1]]);p.sort((a,b)=>a[0]-b[0]||a[1]-b[1]);let half=l=>{let h=[];for(let c of l){for(;h.length>1;){let a=h[h.length-2],b=h[h.length-1];if((b[0]-a[0])*(c[1]-a[1])-(b[1]-a[1])*(c[0]-a[0])<=1e-9)h.pop();else break}h.push(c)}h.pop();return h},h=half(p).concat(half(p.reverse())),E=[];
  h.forEach((a,i)=>{let b=h[(i+1)%h.length],x=b[1]-a[1],y=a[0]-b[0],l=Math.hypot(x,y);l>1e-6&&E.push(x/l,y/l,(x*a[0]+y*a[1])/l)});return E};
var tqIn=(E,u,v,r)=>{for(let i=0;i<E.length;i+=3)if(E[i]*u+E[i+1]*v-E[i+2]>r)return!1;return!0};
''') + '\nvar se={W:6.6,')
js('t.outputColorSpace=je;let i=new Xr', 't.outputColorSpace=je,t.debug.checkShaderErrors=!1;await tqTick();let i=new Xr')
js('let l=r.fromScene(s,.015);', 'await tqTick();t.tqDry=!0;t.tqN=1e9;t.tqK=0;let l=r.fromScene(s,.015);t.tqDry=!1;await tqTick();')
# the four frame bars and the strip stay separate meshes: their front faces lie in one plane where they cross, and which of the two wins there depends on each mesh's own matrix (stripes in the corners); one mesh would change that. Only their corners are stored once
js('let ge=new It(ee,d.frame);', 'let ge=new It(tqBoxes([[ee,8,[0,0,0]]]),d.frame);')
js('let w=new It(new Ws(se.W,se.floor-se.bot,.22,4,.02),d.frame);', 'let w=new It(tqBoxes([[new Ws(se.W,se.floor-se.bot,.22,4,.02),4,[0,0,0]]]),d.frame);')
js(cut(app, 'Fe=new It(new Ws(ot,.07,se.depth*2,3,.02),d.divider);', 'let b=e.sim,'), 'Fe=[new Ws(ot,.07,se.depth*2,3,.02),3,[(he+ge)/2,(fe+L)/2+.035,0],Math.atan2(L-fe,ge-he)];return Fe};u.add(tqBoxes([T(-1),T(1)],d.divider));', 'a3241017')
js(cut(app, 'for(let ee=1;ee<b.nb;ee++){let he=new It(V,', 'let k=new po(se.ballR,26,16)'), 'let DV=[];for(let ee=1;ee<b.nb;ee++)DV.push([V,2,[-g+ee*se.dx,(se.binTop+se.floor)/2,0]]);u.add(tqBoxes(DV,e.coralDiv?d.coralDiv:d.divider));', '6dddd8ac')
js('let Ae=new e0(t,{', 'await tqTick();let Ae=new e0(t,{')
js(cut(app, 'let ue=new Set(e.coral||[])', 'function Pe(ee,he){'), lean(r'''/* What the camera sees decides how much is worked on. The shadow map is only filled (depth, two blurs) where a visible point can read it, and only the pins and balls that can be seen or throw a shadow into view are drawn. */
let PM=R.instanceMatrix.array.slice(),PA=R.instanceMatrix.array,XA=X.instanceMatrix.array,YM=new at,ZM=new at,LM=null,EG=null,SL=0,IX=[],BY=0;
R.frustumCulled=!1;R.instanceMatrix.setUsage(Bp);for(let L=0;L<b.N;L++)XA.set([1,0,0,0,0,1,0,0,0,0,1,0,0,0,0,1],L*16);
let up=(o,n)=>{let q=o.instanceMatrix;o.count=n;o.visible=n>0;q.clearUpdateRanges();q.addUpdateRange(0,n*16);q.needsUpdate=!0};
/* ambient occlusion is invisible behind the glass (the pass itself blends it out there), so it only runs over the frame around the glass, and over balls still above it */
let BR=[[-g-.03,g+.03,se.bot-.03,7.8,-.19,.15],[-g-S,-g,se.bot-S,se.top+S,-.47,.35],[g,g+S,se.bot-S,se.top+S,-.47,.35],[-g-S,g+S,se.top,se.top+S,-.47,.35],[-g-S,g+S,se.bot-S,se.bot,-.47,.35]],SEE=BR.map(()=>[0,0,0,0]),
scan=(q,o,put)=>{let a=9,b=9,x=-9,y=-9,near=1e9;tqClip(q,YM.elements,ZM.elements,(X,Y,w,s2,t2)=>{X<a&&(a=X);X>x&&(x=X);Y<b&&(b=Y);Y>y&&(y=Y);w<near&&(near=w);put&&put.push(s2,t2)});o[0]=a;o[1]=b;o[2]=x;o[3]=y;return near},
occ=near=>{let W=ze.width,H=ze.height,w2=W>>1,h2=H>>1,L=[[],[],[]],cut=(l,a,b,c,d,w,h)=>{a=Math.max(0,Math.floor(a));b=Math.max(0,Math.floor(b));c=Math.min(w,Math.ceil(c));d=Math.min(h,Math.ceil(d));c>a&&d>b&&l.push([a,b,c-a,d-b])},all=SEE.slice(1),E=c.projectionMatrix.elements,
  pad=near>.75?.36*E[5]*h2/2*(1+1/Math.min(E[0],E[5]))/(near-.36)+4:1e5;
  if(BY>se.top-.1){let o=[0,0,0,0];scan([-g-.1,g+.1,se.top-.1,BY+.1,-.08,.08],o);all.push(o)}
  for(let[a,b,x,y]of all){if(x<=a||y<=b)continue;
    a=(a+1)/2*W-3;x=(x+1)/2*W+3;b=(b+1)/2*H-3;y=(y+1)/2*H+3;cut(L[0],a,b,x,y,W,H);cut(L[1],a/2-20,b/2-20,x/2+20,y/2+20,w2,h2);cut(L[2],a/2-20-pad,b/2-20-pad,x/2+20+pad,y/2+20+pad,w2,h2)}
  [[W,H],[w2,h2],[w2,h2]].forEach(([w,h],i)=>{let l=L[i];l.length>1&&l.reduce((s,q)=>s+q[2]*q[3],0)>=w*h&&(L[i]=[[0,0,w,h]])});ze.enabled=L[0].length>0;ze.tqL=L};
function look(sh,ee,he){c.updateMatrixWorld();u.updateMatrixWorld();if(!LM){let s2=P.shadow.camera,k=P.shadow.mapSize.x/2;LM=new at().makeScale(k,k,1);LM.elements[12]=LM.elements[13]=k;LM.multiply(s2.projectionMatrix).multiply(s2.matrixWorldInverse)}
  YM.multiplyMatrices(c.projectionMatrix,c.matrixWorldInverse).multiply(u.matrixWorld);ZM.multiplyMatrices(LM,u.matrixWorld);
  let q=[],near=1e9;BR.forEach((m,L)=>{near=Math.min(near,scan(m,SEE[L],q))});
  let fresh=!sh;if(!sh&&EG)for(let L=0;L<q.length;L+=2)if(!tqIn(EG,q[L],q[L+1],SL)){sh=!0;break}
  if(sh||!EG){let Z=ZM.elements,T=P.shadow.mapSize.x,k=T/18,a=1e9,b2=1e9,x=-1e9,y=-1e9;EG=tqHull(q);SL=fresh?48:0;
    for(let L=0;L<q.length;L+=2)a=Math.min(a,q[L]),x=Math.max(x,q[L]),b2=Math.min(b2,q[L+1]),y=Math.max(y,q[L+1]);
    a=Math.max(0,Math.floor(a-SL-12));b2=Math.max(0,Math.floor(b2-SL-12));x=Math.min(T,Math.ceil(x+SL+12));y=Math.min(T,Math.ceil(y+SL+12));
    (P.shadow.tqR||(P.shadow.tqR=new Ht)).set(a,b2,Math.max(1,x-a),Math.max(1,y-b2));
    let n=0,r=SL+12+.13*k;for(let L=0;L<_;L++){let X=PM[L*16+12],Y=PM[L*16+13];if(tqIn(EG,Z[0]*X+Z[4]*Y+Z[12],Z[1]*X+Z[5]*Y+Z[13],r)){PA[n*16+12]=X;PA[n*16+13]=Y;n++}}up(R,n);
    IX.length=0;BY=-9;r=SL+12+se.ballR*k;for(let L=0;L<b.N;L++){let X=ee[L],Y=he[L];Y>BY&&(BY=Y);tqIn(EG,Z[0]*X+Z[4]*Y+Z[12],Z[1]*X+Z[5]*Y+Z[13],r)&&IX.push(L)}
    t.shadowMap.needsUpdate=!0}
  for(let L=0;L<IX.length;L++)XA[L*16+12]=ee[IX[L]],XA[L*16+13]=he[IX[L]];up(X,IX.length);e.ao&&occ(near)}
/* passes of the occlusion chain, each over the rectangles that need it: 0 full size, 1 half size, 2 half size and as far as the samples reach */
ze.needsSwap=!1;ze.copyQuad.material.depthTest=!1;ze.tqGo=(r2,T,Q,k)=>{r2.setRenderTarget(T);/* emptied in full: free on every card, and phone and Apple chips then need not read the old contents back */Q!==ze.copyQuad&&r2.clear(!0,!0,!0);for(let q of ze.tqL?ze.tqL[k]:[0])q&&(T.scissor.set(...q),T.scissorTest=!0,r2.setRenderTarget(T)),Q.render(r2);T.scissorTest=!1};
/* the pass wants to know where glass covers a pixel: only its alpha (1) is read, so the pane is drawn flat instead of with the full glass shader. The second mask, for see-through things that write depth, is always empty here: one texel, cleared once */
let GM=new _s({color:0,depthWrite:!1}),GC=new Ye;ze.tqMask=r2=>{let a=r2.getClearAlpha(),F=ze.transparencyRenderTargetDWFalse,T=ze.transparencyRenderTargetDWTrue,D=ze.depthCopyPass,m=z.material;r2.getClearColor(GC);r2.setClearColor(0,0);if(!ze.tqC)ze.tqC=!t.tqDry,r2.setRenderTarget(T),r2.clear(!0,!0,!0);
  D.material.uniforms.depthTexture.value=ze.depthTexture;z.material=GM;ze.tqGo(r2,F,{render(){D.render(r2);r2.render(z,c)}},0);z.material=m;r2.setClearColor(GC,a)};
/* Start without a freeze.
   1 the prefilter and one frame run "dry": every shader is handed to the driver at once, with the very keys the real frames use, nothing is drawn; the driver compiles in its own threads. Where it has none for this (Firefox), three programs at a time.
   2 the uniform tables are read one program at a time.
   3 the driver finishes a program only at its first real draw, and the browser cannot show anything meanwhile: so two new programs are drawn at a time (behind the still invisible canvas), and the next two wait until the card is done. */
let warm=async()=>{let F=[...u.children],V=F.map(q=>q.frustumCulled),A=Ae.passes,on=A.map(q=>q.enabled),par=t.extensions.has("KHR_parallel_shader_compile"),I=t.info.programs,read=async n=>{for(let q of I.slice(n))await tqTick(),q.getUniforms(),q.getAttributes()},
  one=(k,how,n)=>{t[how]=!0;t.tqN=n;t.tqK=I.length;try{F.forEach(q=>{q.frustumCulled=!1});A.forEach((q,j)=>{q.enabled=j===k});t.shadowMap.needsUpdate=!0;Ae.render()}finally{t[how]=!1;F.forEach((q,j)=>{q.frustumCulled=V[j]});A.forEach((q,j)=>{q.enabled=on[j]})}},
  card=()=>new Promise(r2=>{let L=t.getContext(),f=L.fenceSync(L.SYNC_GPU_COMMANDS_COMPLETE,0),n=0,k=()=>{!f||L.getSyncParameter(f,L.SYNC_STATUS)===L.SIGNALED||L.isContextLost()||n++>2e3?(f&&L.deleteSync(f),r2()):setTimeout(k,4)};L.flush();setTimeout(k,4)});
  par||await read(0);
  /* pass by pass; the first one twice, because the shadow shader's key only settles once the lights have been counted */
  for(let k of[0,0,1,2])if(on[k])for(let n=-1;n!==I.length;){n=I.length;await tqTick();one(k,"tqDry",par?1e9:3);if(par)break;await read(n)}
  t.initTexture(h);for(;I.some(q=>!q.isReady());)await new Promise(q=>setTimeout(q,8));if(par)await read(0);
  /* the noise table: waited for 2.5 s at most; if it comes later, the scene is drawn once more with it */
  e.noise&&await Promise.race([e.noise.then(q=>{ze.bluenoise.image.data.set(new Uint8Array(q));ze.bluenoise.needsUpdate=!0;window.__world&&(window.__world.dirty=!0)}).catch(q=>console.error("noise",q)),new Promise(q=>setTimeout(q,2500))]);
  await tqTick();/* the generator remembers its last blur axis: put the first one back */r._blurMaterial.uniforms.poleAxis.value=new G(0,1,0);let q=r.fromScene(s,.015);i.environment=q.texture;l.dispose();await card();
  t.tqU=0;for(let k of[0,1,2])if(on[k])for(let n=-1;n!==t.tqU;){n=t.tqU;one(k,"tqWet",2);n!==t.tqU&&await card()}};
''') + '\n', '5331622a')
js('sync:be,resize:Pe', 'look,warm,resize:Pe')
js(cut(app, '(async()=>{let n=document.querySelector(".world__cv")', 'document.querySelectorAll("[data-split]:not(.h-hero)'), lean(r'''(async()=>{let n=document.querySelector(".world__cv"),e=Pr()||matchMedia("(pointer:coarse)").matches,t=md(240),i,nz=e?null:fetch("@@NOISE@@").then(I=>I.ok?I.arrayBuffer():Promise.reject(I.status));nz&&nz.catch(()=>{});try{if(window.__recMs)throw 0;let I=new Worker(URL.createObjectURL(new Blob([T0],{type:"text/javascript"})));i=w0(240,40,30),I.onmessage=({data:B})=>{i.push(B.start,B.count,B.buf),i.n>=i.F&&I.terminate()},I.postMessage({N:240,T:40,fps:30,sub:8})}catch{i=A0(t,40,30,8),i.work(12)}
nr.st=Ze.create({trigger:C0,start:"top top",end:"bottom bottom",onUpdate:I=>{nr.p=I.progress*(Pr()?L0:1),Qs>=0&&!Pr()&&(Qs=-1)}});
/* the texts do not wait for the scene, and are only touched when the scroll position has changed */
let tp=-1,tm;tqFonts.then(()=>wr.ticker.add(()=>{let N=nr.p,I=Pr();(N!==tp||I!==tm)&&(tp=N,tm=I,pE(N));N>=ls-.03&&sl(I||Qs>=0?Math.max(0,Qs):mE(N))}));
let g=0,v=0;addEventListener("pointermove",I=>{g=I.clientX/innerWidth-.5,v=I.clientY/innerHeight-.5});
await tqPaint;let r;try{r=await M0(n,{sim:t,dof:!e,ao:!e,noise:nz,coralDiv:!0,dpr:e?1.5:2,aoHalf:!0})}catch(I){console.error(I);return}e&&(r.ao.enabled=!1);let s=new Float32Array(t.N),a=new Float32Array(t.N),o=0,l=0;function c(){o=n.clientWidth,l=n.clientHeight,r.resize(o,l)}c();let u=innerWidth;addEventListener("resize",()=>{e&&innerWidth===u||(u=innerWidth,(n.clientWidth!==o||n.clientHeight!==l)&&(c(),x=!0))});
let f=R0(0,o/l),h={pos:f.pos.clone(),tgt:f.tgt.clone(),obj:f.obj.clone(),fov:f.fov,ry:f.ry,fr:f.fr,t:0},d=0,m=0,p=0,S=!0,M=16,y=Math.min(devicePixelRatio,e?1.5:2);new IntersectionObserver(([I])=>{S=I.isIntersecting},{rootMargin:"100px"}).observe(C0);let C=new G,w=new G(0,1,0),T=new G,b=!0,_,x=!0,zk="",zn=0,zy=0,R={t:-1,x:0,y:0,z:0,tx:0,ty:0,tz:0,fov:0,ry:0};
try{await r.warm()}catch(I){console.error(I)}
_=performance.now();wr.ticker.add(()=>{let I=performance.now(),B=Math.min(.05,(I-_)/1e3);if(_=I,!i.work(window.__recMs||(e?4:6))&&i.n<2)return;let N=nr.p,V=N;N>=ls-.03&&(Pr()||Qs>=0)&&(V=ls+Math.max(0,Qs)*qa);if(!S&&!b)return;/* long at rest and nothing new since: not even the sums */let key=V+"|"+g+"|"+v+"|"+i.n+"|"+(N<.03&&d<12);if(key!==zk||x||window.__jump)zk=key,zn=0;else if(zn>240&&!(N<.03&&d<12))return;d=Math.min(12,d+B*(N<.03?.4:0));let k=Math.min(40,uE(V)+d*(1-V)),X=b||window.__jump;window.__jump=!1,h.t=X?k:h.t+(k-h.t)*Math.min(1,B*6);let q=i.at(h.t,s,a);let z=R0(V,o/l),K=X?1:Math.min(1,B*4.2);b=!1,h.pos.lerp(z.pos,K),h.tgt.lerp(z.tgt,K),h.obj.lerp(z.obj,K),h.fov+=(z.fov-h.fov)*K,h.ry+=(z.ry-h.ry)*K,h.fr+=(z.fr-h.fr)*K,m+=(g-m)*.04,p+=(v-p)*.04;let P=h.pos.distanceTo(h.tgt);C.subVectors(h.tgt,h.pos).cross(w).normalize(),r.camera.position.copy(h.pos).addScaledVector(C,m*P*.035).addScaledVector(w,-p*P*.025),r.camera.fov=h.fov,r.camera.updateProjectionMatrix(),r.camera.lookAt(h.tgt),r.board.rotation.y=h.ry,r.dof&&(r.dof.cocMaterial.worldFocusDistance=r.camera.position.distanceTo(h.obj),r.dof.cocMaterial.worldFocusRange=h.fr*2.2);
/* q is the moment really shown (the recording may still be shorter than asked): nothing new to show, nothing drawn */
let re=r.camera.position,Ae=1e-5,sh=x||Math.abs(q-R.t)>1e-4||Math.abs(h.ry-R.ry)>1e-5;if(sh||Math.abs(re.x-R.x)>Ae||Math.abs(re.y-R.y)>Ae||Math.abs(re.z-R.z)>Ae||Math.abs(h.tgt.x-R.tx)>Ae||Math.abs(h.tgt.y-R.ty)>Ae||Math.abs(h.fov-R.fov)>1e-4)zn=0,/* a new size empties the canvas: so it is set right before drawing, not after (that showed one black frame) */zy&&(zy=0,r.renderer.setPixelRatio(y),c()),r.look(sh,s,a),Object.assign(R,{t:sh?q:R.t,x:re.x,y:re.y,z:re.z,tx:h.tgt.x,ty:h.tgt.y,tz:h.tgt.z,fov:h.fov,ry:sh?h.ry:R.ry}),x=!1,r.render(),window.__frames=(window.__frames||0)+1,M=M*.92+(performance.now()-I)*.08,M>30&&y>1&&(y=Math.max(1,y-.25),M=16,x=!0,zy=1),n.classList.contains("is-on")||requestAnimationFrame(()=>n.classList.add("is-on"));else zn++}),window.__world={S:r,rec:i,cur:h,W:nr,get dirty(){return x},set dirty(I){x=I}}})();
''').replace('@@NOISE@@', NOISE), '019286ed')

# ------------------------------------------------------------------ the recording of the balls (in a worker): same numbers to the last bit, about a third less work
old = cut(app, 'var T0=`', '`;wr.registerPlugin(Ze);'); w = old
for a, b in [
    # neighbours: the ball's own place is kept in locals, rounded to float32 exactly as the array does
    ('for(let t=0;t<i;t++){if(K[t]===-2)continue;let x=Math.floor((c[t]+l+.5)/O),p=Math.floor((r[t]-o.floor+2)/O);for(let s=p-1;s<=p+1;s++)for(let u=x-1;u<=x+1;u++)if(!(u<0||s<0||u>=H||s>=Q))for(let f=J[s*H+u];f>=0;f=K[f]){if(f<=t)continue;let a=c[f]-c[t],w=r[f]-r[t],A=a*a+w*w;if(A<G*G&&A>1e-12){let g=Math.sqrt(A),b=(G-g)/g*.5;c[t]-=a*b,r[t]-=w*b,c[f]+=a*b,r[f]+=w*b}}}',
     'for(let t=0;t<i;t++){if(K[t]===-2)continue;let X=c[t],Y=r[t],x=Math.floor((X+l+.5)/O),p=Math.floor((Y-o.floor+2)/O),x0=x>0?x-1:0,x1=x<H-1?x+1:H-1,s0=p>0?p-1:0,s1=p<Q-1?p+1:Q-1;for(let s=s0;s<=s1;s++)for(let u=s*H+x0,e1=s*H+x1;u<=e1;u++)for(let f=J[u];f>=0;f=K[f]){if(f<=t)continue;let a=c[f]-X,w=r[f]-Y,A=a*a+w*w;if(A<G2&&A>1e-12){let g=Math.sqrt(A),b=(G-g)/g*.5;X=fr(X-a*b),Y=fr(Y-w*b),c[f]+=a*b,r[f]+=w*b}}c[t]=X;r[t]=Y}'),
    # pins: a row or a pin further away than the contact distance cannot touch
    ('for(let f=s;f<=u;f++){let a=f%2*o.dx/2,w=o.pinTop-f*o.dy,A=Math.round', 'for(let f=s;f<=u;f++){let w=PY[f],Y0=r[t]-w;if(Y0>=y||Y0<=-y)continue;let a=f%2*o.dx/2,A=Math.round'),
    ('let F=c[t]-b,Y=r[t]-w,z=F*F+Y*Y;', 'let F=c[t]-b;if(F>=y||F<=-y)continue;let Y=r[t]-w,z=F*F+Y*Y;'),
    # walls: bounds worked out once; of the 21 dividers only the two around the ball can touch it, and none above their top
    ('let p=W.floorOpen?M:h.length;for(let s=0;s<p;s+=4){let u=h[s],f=h[s+1],a=h[s+2],w=h[s+3];r[t]>Math.max(f,w)+q||r[t]<Math.min(f,w)-q||c[t]>Math.max(u,a)+q||c[t]<Math.min(u,a)-q||V(t,u,f,a,w,q)}',
     'for(let s=0,z=0;s<nS;s++,z+=4){if(s===6){if(r[t]>bT){s=nS-2;z=s*4;continue}let k=Math.floor((c[t]+l)/o.dx);s=k<1?6:k>nD?6+nD:5+k;let e=k+1>nD?nD:k+1;for(;s<=5+e;s++){z=s*4;r[t]>U1[s]||r[t]<U0[s]||c[t]>R1[s]||c[t]<R0[s]||V(t,h[z],h[z+1],h[z+2],h[z+3],q)}s=nS-2;z=s*4;continue}r[t]>U1[s]||r[t]<U0[s]||c[t]>R1[s]||c[t]<R0[s]||V(t,h[z],h[z+1],h[z+2],h[z+3],q)}'),
    ('J=new Int32Array(H*Q),K=new Int32Array(i);', 'J=new Int32Array(H*Q),K=new Int32Array(i),fr=Math.fround,G2=G*G,PY=Array.from({length:o.rows},(z,n)=>o.pinTop-n*o.dy),nS=h.length/4,nD=v-1,bT=o.binTop+q,U1=[],U0=[],R1=[],R0=[];for(let s=0;s<nS;s++){let [u,f,a,w]=h.slice(s*4,s*4+4);U1.push(Math.max(f,w)+q);U0.push(Math.min(f,w)-q);R1.push(Math.max(u,a)+q);R0.push(Math.min(u,a)-q)}'),
]:
    assert w.count(a) == 1, (w.count(a), a[:80]); w = w.replace(a, b)
js(old, w)

# ------------------------------------------------------------------ the page: no layout is read in every frame, nothing moves off screen
js('function aE(n){let e=n.textContent.trim();', 'function aE(n){if(n.querySelector(".w"))return;let e=n.textContent.trim();')
js('let e=lE.some(t=>{let i=t.getBoundingClientRect();return i.top<=40&&i.bottom>40});', 'let e=(tqD||(tqD=lE.map(t=>{let i=t.getBoundingClientRect();return[i.top+scrollY,i.bottom+scrollY]}))).some(t=>t[0]-n<=40&&t[1]-n>40);')
js('E0=0,lE=[...document.querySelectorAll("[data-dark]")];', 'E0=0,lE=[...document.querySelectorAll("[data-dark]")],tqD=null;new ResizeObserver(()=>{tqD=null}).observe(document.body);')
js('return i.innerHTML+=i.innerHTML,{row:i,dir:+t.dataset.marq,x:0}})', 'i.innerHTML+=i.innerHTML;let r={row:i,dir:+t.dataset.marq,x:0,w:0,on:!0};new ResizeObserver(()=>{r.w=0}).observe(i);new IntersectionObserver(q=>{r.on=q[q.length-1].isIntersecting},{rootMargin:"10% 0px"}).observe(t);return r})')
js('n.forEach(r=>{let s=r.row.scrollWidth/2;', 'n.forEach(r=>{if(!r.on)return;let s=r.w||(r.w=r.row.scrollWidth/2);')
js('e=n.querySelector("[data-rail]");Ze.create(', 'e=n.querySelector("[data-rail]"),W=0;new ResizeObserver(()=>{W=0}).observe(e);Ze.create(')
js('let i=e.scrollWidth-innerWidth;', 'let i=(W||(W=e.scrollWidth))-innerWidth;')
js('let t=[...n.querySelectorAll(".dw")];', 'let t=[...n.querySelectorAll(".dw")],s0=0;')
js('t.forEach((a,o)=>a.classList.toggle("on",o<s))', 'for(let o=Math.min(s,s0);o<Math.max(s,s0);o++)t[o].classList.toggle("on",o<s);s0=s')

open(D + 'app.js', 'w', encoding='utf-8', newline='').write(app.strip() + '\n')
html = html[:at] + html[end + 9:]

# ------------------------------------------------------------------ fonts: files instead of base64 in the page
faces = []


def face(m):
    b = base64.b64decode(m.group(1)); f = 'x/' + hashlib.md5(b).hexdigest()[:12] + '.woff2'; open(D + f, 'wb').write(b); faces.append(f); return 'url(' + f + ')'


html = re.sub(r'url\(data:font/woff2;base64,([A-Za-z0-9+/=]+)\)', face, html); assert len(faces) == 6
# 0 Barlow 400, 1 Barlow 500, 2 Barlow 600, 3 Semi Condensed 500, 4 Semi Condensed 600, 5 Condensed 600; the first screen needs 0, 1 (desktop menu), 2, 4
pre = ''.join('<link rel="preload" href="%s" as="font" type="font/woff2" crossorigin%s>' % (faces[i], ' media="(min-width:1101px)"' if i == 1 else '') for i in (2, 4, 0, 1))
pre += '<link rel="preload" href="%s" as="fetch" crossorigin fetchpriority="low" media="(min-width:820px) and (not (pointer:coarse))">' % NOISE


def page(old, new):
    global html
    assert html.count(old) == 1, (html.count(old), old[:90]); html = html.replace(old, new)


page('<style>@font-face', pre + '\n<script src="app.js?v=' + APP_V + '" defer fetchpriority="high"></script>\n<style>@font-face')
page('</style>\n<script>try{if(/[?&]diag', '/* the menu shows once its two faces are there, so its pill does not change width */\n.tq-f .nav__links,.tq-f .nav__cta{visibility:hidden}\n</style>\n<script>(function(d){var h=d.documentElement;if(!d.fonts||!window.Promise||innerWidth<=1100)return;h.classList.add("tq-f");var f=function(){h.classList.remove("tq-f")};Promise.race([Promise.all(["500 15px Barlow","600 15px Barlow"].map(function(x){return d.fonts.load(x)})),new Promise(function(r){setTimeout(r,1500)})]).then(f,f)})(document)</script>\n<script>try{if(/[?&]diag')
# ------------------------------------------------------------------ the headline does not wait for the script: the same words, delays, classes and styles the script sets at the top of the page, as soon as the faces are there.
# Not after a reload or with an anchor: then the page may open further down, where this chapter is hidden, and the script decides as before
page("""Get Started</a>
    </div>

    <div class="ch ch--b\"""", """Get Started</a>
    </div>
    <script>(function(d){var n=performance.getEntriesByType&&performance.getEntriesByType("navigation")[0];if(!d.fonts||!window.Promise||location.hash||!n||n.type!=="navigate")return;var c=d.querySelector(".ch--a"),h=c.querySelector("[data-split]"),e=h.textContent.trim();h.setAttribute("aria-label",e);h.innerHTML=e.split(" ").map(function(t,i){return '<span class="w" aria-hidden="true" style="transition-delay:'+(.04*i).toFixed(2)+'s">'+t+"</span>"}).join(" ");var go=function(){if(c.style.opacity!=="")return;h.offsetWidth;c.style.opacity=1;c.style.transform=(innerWidth<820?"":"translateY(-46%)")+" translateY(0px)";c.classList.add("is-live","is-in")};Promise.race([Promise.all(["400 18px Barlow","600 17px Barlow","600 40px 'Barlow Semi Condensed'"].map(function(x){return d.fonts.load(x)})),new Promise(function(r){setTimeout(r,1500)})]).then(go,go)})(document)</script>

    <div class="ch ch--b\"""")
page('<img class="nav__w" src=', '<img class="nav__w" fetchpriority="high" src=')
open(D + 'index.html', 'w', encoding='utf-8', newline='').write(html)
print('ok', len(html), len(app), faces)
