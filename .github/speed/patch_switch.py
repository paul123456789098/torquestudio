#!/usr/bin/env python3
"""lp/switch.js, the file all three Torque pages share: the capsule (All, iGaming, SaaS) and the sound button.
Run on a clean main it gives this branch. Every replacement must match exactly once.

S1  The sound button's running rim and bars. The rim turned by changing an angle inside a gradient and the bars by changing their height,
    so on iGaming and SaaS every screen refresh, at any depth of the page and on phones too, recalculated styles, laid the button out and painted it again
    with its blur. Now the rim is a square turning behind the same mask (the home page's own button is already built this way)
    and every bar is two halves that slide apart, so its ends stay round: the page only moves finished pictures.
S2  The drop in the capsule is drawn by its own thread (Chrome). Creating a graphics context, compiling its shader and asking about it holds a thread
    while the graphics card is busy with the letter: on a real M5 the question alone stopped the page for 132-293 ms. The page itself no longer waits.
    Where a thread cannot draw (Safari, Firefox, no graphics) everything goes the old way.
"""
import hashlib, re, sys, pathlib
R = pathlib.Path(__file__).resolve().parents[2]
F = R/'lp/switch.js'
s = F.read_text(encoding='utf8')

def rep(old, new, tag):
    global s
    n = s.count(old)
    if n != 1: sys.exit(f'{tag}: {n} matches, expected 1')
    s = s.replace(old, new)

# ---- S1
rep("""@property --sa{syntax:"<angle>";initial-value:0deg;inherits:false}@keyframes snbspin{to{--sa:360deg}}@keyframes snbglow{0%,to{opacity:.55}50%{opacity:1}}@keyframes sb{0%,to{height:3px}50%{height:13px}}""",
    """@keyframes snbspin{to{transform:translate(-50%,-50%) rotate(360deg)}}@keyframes snbglow{0%,to{opacity:.55}50%{opacity:1}}@keyframes sb{0%,to{transform:translateY(5px)}50%{transform:none}}@keyframes sbb{0%,to{transform:translateY(-5px)}50%{transform:none}}""", 'S1 keyframes')
rep("""'.tq-snd:before{content:"";position:absolute;inset:0;z-index:0;border-radius:inherit;padding:1.5px;background:conic-gradient(from var(--sa),#ff5a12,#ffc46a,#ff3d00,#ffb060,#ff7a1f,#ff5a12);-webkit-mask:""",
    """'.tq-snd .rim i{position:absolute;left:50%;top:50%;width:160%;aspect-ratio:1/1;background:conic-gradient(from 0deg,#ff5a12,#ffc46a,#ff3d00,#ffb060,#ff7a1f,#ff5a12);transform:translate(-50%,-50%);animation:snbspin 4.5s linear infinite;will-change:transform}'+
 '.tq-snd .rim{position:absolute;inset:0;z-index:0;border-radius:inherit;padding:1.5px;overflow:hidden;-webkit-mask:""", 'S1 rim')
rep("""mask-composite:exclude;animation:snbspin 4.5s linear infinite;filter:drop-shadow(0 0 6px rgba(255,110,30,.6));pointer-events:none}'""",
    """mask-composite:exclude;filter:drop-shadow(0 0 6px rgba(255,110,30,.6));pointer-events:none}'""", 'S1 rim end')
rep(""".tq-snd.on .bars i{animation:sb .9s ease-in-out infinite}""", """.tq-snd .bars b{display:none}.tq-snd.on .bars i{position:relative;height:13px;background:none}.tq-snd.on .bars b{display:block;position:absolute;left:0;top:0;width:2px;height:7px;overflow:hidden}.tq-snd.on .bars b+b{top:7px;height:6px}'+
 '.tq-snd.on .bars b:before{content:"";position:absolute;left:0;top:0;width:2px;height:13px;border-radius:1px;background:currentColor;transform:translateY(5px);animation:sb .9s ease-in-out infinite;will-change:transform}.tq-snd.on .bars b+b:before{top:auto;bottom:0;transform:translateY(-5px);animation-name:sbb}""", 'S1 bars')
for n, d in ((2, '.15'), (3, '.3'), (4, '.45')):
    rep(f""".tq-snd.on .bars i:nth-child({n}){{animation-delay:{d}s}}""", f""".tq-snd.on .bars i:nth-child({n}) b:before{{animation-delay:{d}s}}""", 'S1 bar delay')
rep("""'.tq-snd.on:before{animation-duration:6.5s;filter:""", """'.tq-snd.on .rim i{animation-duration:6.5s}.tq-snd.on .rim{filter:""", 'S1 on')
rep(""".tq-snd.on .bars i{animation:none;height:8px}""", """.tq-snd.on .bars i{height:8px;background:currentColor}.tq-snd.on .bars b{display:none}""", 'S1 phone bars')
rep("""{.tq-snd:before,.tq-snd:after,.tq-snd.on .bars i{animation:none}}""", """{.tq-snd .rim i,.tq-snd:after,.tq-snd.on .bars b:before{animation:none}}""", 'S1 less motion')
rep("""b.innerHTML='<span class="bars" aria-hidden="true"><i></i><i></i><i></i><i></i></span>""", """b.innerHTML='<span class="rim" aria-hidden="true"><i></i></span><span class="bars" aria-hidden="true">'+'<i><b></b><b></b></i>'.repeat(4)+'</span>""", 'S1 markup')

# ---- S2
rep("""if(!TCH)try{g=cv.getContext('webgl',{premultipliedAlpha:true,alpha:true,antialias:false})}catch(e){}""",
    """var GO={premultipliedAlpha:true,alpha:true,antialias:false},DT=null;function g2d(){try{g=cv.getContext('webgl',GO)}catch(e){g=null}}
/* Chrome: the drop lives in its own thread. The page counts where the drop is and sends the numbers, the thread draws; the page never waits for the graphics card */
function drawer(FS,GO){var c,g,U={},s,q=0;function sh(t,x){var o=g.createShader(t);g.shaderSource(o,x);g.compileShader(o);return o}
 function paint(){q=0;var w=s[0]*s[2]|0,h=s[1]*s[2]|0;if(c.width!==w)c.width=w;if(c.height!==h)c.height=h;g.viewport(0,0,w,h);g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT);
  g.uniform2f(U.r,s[0],s[1]);g.uniform1f(U.d,s[2]);g.uniform1f(U.t,s[3]);g.uniform1f(U.e,s[4]);g.uniform1f(U.ws,s[5]);g.uniform4f(U.b,s[6],s[7],s[8],s[9]);g.uniform4f(U.hv,s[10],s[11],s[12],s[13]);g.uniform4fv(U.dA,s.subarray(14,38));g.uniform1fv(U.an,s.subarray(38,44));g.drawArrays(g.TRIANGLES,0,3)}
 onmessage=function(e){if(c){s=e.data;if(!q){q=1;requestAnimationFrame(paint)}return}c=e.data;g=c.getContext('webgl',GO);if(!g)return postMessage(0);
  var pr=g.createProgram();g.attachShader(pr,sh(g.VERTEX_SHADER,'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}'));g.attachShader(pr,sh(g.FRAGMENT_SHADER,FS));g.bindAttribLocation(pr,0,'p');g.linkProgram(pr);if(!g.getProgramParameter(pr,g.LINK_STATUS))return postMessage(0);
  g.useProgram(pr);g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.vertexAttribPointer(0,2,g.FLOAT,false,0,0);
  ['r','t','d','e','ws','b','hv','dA','an'].forEach(function(n){U[n]=g.getUniformLocation(pr,n)});g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA);postMessage(1)}}
var THR=!TCH&&(window.chrome||/Chrome\\//.test(navigator.userAgent))&&window.Worker&&window.OffscreenCanvas&&cv.transferControlToOffscreen;
function thread(){var c;try{DT=new Worker(URL.createObjectURL(new Blob(['('+drawer+')('+JSON.stringify(FS)+','+JSON.stringify(GO)+')'],{type:'text/javascript'})));DT.onerror=noDT;DT.onmessage=function(e){if(e.data)GR=true;else noDT()};
 c=cv.transferControlToOffscreen();DT.postMessage(c,[c]);g=DT}catch(e){noDT()}}
/* the thread cannot draw here: a fresh canvas and the old way */
function noDT(){THR=0;GR=false;if(DT)DT.terminate();DT=null;var n=doc.createElement('canvas');sw.replaceChild(n,cv);cv=n;g2d();glInit();if(ok)lay();wake()}
if(!TCH&&!THR)g2d();""", 'S2 thread')
rep("""function glInit(){if(!g)return;var pr=""",
    """function glInit(){if(THR)return thread();if(!g)return;var pr=""", 'S2 start')
rep("""R0=H/2-5;cv.width=W*D;cv.height=H*D;L=""", """R0=H/2-5;if(!DT){cv.width=W*D;cv.height=H*D}L=""", 'S2 size')
rep(""" g.viewport(0,0,cv.width,cv.height);g.clearColor(0,0,0,0);""",
    """ if(DT){var m=new Float32Array(44);m.set([W,H,D,t%1000,E,B.ws,B.lo,B.hi,B.R*(1+.025*Math.sin(t*1.7)),q,ed+h_*(6+hk*15),hk*6.6,ed-h_*4,hk*4.2]);m.set(dA,14);m.set(AN,38);DT.postMessage(m)}else{g.viewport(0,0,cv.width,cv.height);g.clearColor(0,0,0,0);""", 'S2 numbers')
rep("""ed-h_*4,hk*4.2);g.drawArrays(g.TRIANGLES,0,3);""", """ed-h_*4,hk*4.2);g.drawArrays(g.TRIANGLES,0,3)}""", 'S2 numbers end')

F.write_text(s, encoding='utf8')

# ---- the pages ask for the new file by its version
v = hashlib.md5(s.encode('utf8')).hexdigest()[:8]
for p in ('index.html', 'design-for-igaming/index.html', 'design-for-saas/index.html'):
    f = R/p; h = f.read_text(encoding='utf8')
    old = re.search(r'lp/switch\.js\?v=([0-9a-f]{8})', h).group(1); n = h.count(old); h2 = h.replace(old, v)   # the link and the "v" the capsule passes to the pages it opens
    if n != 2: sys.exit(f'{p}: version {old} found {n} times, expected 2')
    f.write_text(h2, encoding='utf8')
print('switch.js', v, len(s))
