#!/usr/bin/env python3
"""Smoothness patches for /design-for-igaming/ and /design-for-saas/ (one code base, two bundles). Run once from the repo root, on a clean main.
The bundles use different short names, so every place is found by a pattern; each pattern must match exactly once, or the script stops.
Rule behind most of them: once the hero 3D runs, the graphics card is always busy, and every call that needs an answer from it (create a context,
ask about a shader, unpack a picture) stops the page. So such work is done before the 3D starts, or in small steps while nobody scrolls.

The page (index.html)
  P1  one small WebGL context instead of four. Two were made at load only to read the card's name and thrown away (one of them while the page was still
      being parsed), and each team portrait made its own in the middle of a scroll (113-348 ms each on an M5). Now one context is made after the first
      paint: it tells the card's name, then stays and cuts out both portraits. Chrome only (as on the home page: OffscreenCanvas -> bitmaprenderer);
      other browsers keep one context per portrait and one probe instead of two.
  P2  the hero's context and the context of the four icons are made while app.js is still on its way, one per idle moment, with the very attributes
      three.js asks for; three.js then finds them ready.
  P3  the portraits' part of P1.
  P4  the live site in the concept window. On SaaS it was meant to wait for a pause, but the first and every automatic change of concept counted as a
      visitor's choice, so the site (its scripts: 200-270 ms a task on an M5) started in the middle of the scroll as soon as the window came near.
      Automatic changes now wait like the code always intended (window 60% in view, 0.7 s without scrolling), and a site that is still loading
      when the visitor scrolls on is dropped and started again at the next pause. A site picked by a click starts at once, as before.
  P5  iGaming: contexts and shaders of the reel and of the foil were made while the page was being parsed, with four waits for the shader compiler.
      Now after the first paint, in idle steps, without waits.
  P6  iGaming: the six 1920x1080 covers of the reel are unpacked off the main thread (texSubImage3D of an <img> unpacks the AVIF again, on it).
  P7  iGaming: the foil was drawn on every scroll event while in view, with nothing changed in it. Now only when it changed.
  P8  the first reading of the layout: three scripts asked for it one after another while the page was being built. Now once, before the next paint.
  P9  the search for glass plates walks the whole page once: in pieces of 6 ms.
  P10 the place of the hero text is set on the hero, not on <html>: a change of the word restyles some 20 elements instead of the whole page.
The 3D (app.js)
  A0  shaders of shadows and of the environment maps were built at the moment of drawing, and the page stood until the compiler finished. Now a frame can be run
      in a "shaders only" mode, so they are started ahead and waited for without holding the page.
  A1  the icons of "How it works" are built from the start, in some 35 small idle steps (context, two environment maps, four objects, shaders, one
      shader table at a time, the first frame of each icon), instead of all at once on the way to the section. Also fixes a race: while the icons were
      being built, the light level and the environment maps of the letter's next look were swapped for the icons'.
  A2  iGaming: pictures of the 3D scenes are unpacked off the main thread (createImageBitmap of an <img> is not; of a file it is).
  A3  looks of the letter: environment maps, compiling and shader tables in separate steps; then a rehearsal: one mesh a frame is drawn into a single
      pixel, under the real frame of the same moment, so its geometry, textures and shadow shader are on the card before the word changes. The
      letters' own shader is compiled ahead too (for iGaming's glass die also its second version).
  A4  iGaming: the scratch card's 2048 px mask is painted and sent again only if somebody scratched it.
  A5  the shape of the letter is drawn first without colour. Its parts were drawn in the order the materials were made, so hidden parts were shaded in full
      (the metal shader sums some 20 octaves of noise per pixel) and then covered.
  A6  SaaS: the next page of the word SITE is made while the pointer is over the letter, not inside the click.
Nothing here changes what is drawn; see reports/niche.md for the proof."""
import hashlib, os, re

ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')
PAGES = ('design-for-igaming', 'design-for-saas')


class File:
    def __init__(self, rel):
        self.rel, self.path = rel, os.path.join(ROOT, rel)
        self.s = open(self.path, encoding='utf-8', newline='').read()

    def rep(self, old, new, tag):
        n = self.s.count(old)
        assert n == 1, f'{self.rel} {tag}: found {n} times'
        self.s = self.s.replace(old, new)

    def find(self, pat, tag):
        m = list(re.finditer(pat, self.s, re.S))
        assert len(m) == 1, f'{self.rel} {tag}: pattern found {len(m)} times'
        return m[0]

    def sub(self, pat, new, tag):
        """replace the one match of a pattern; new is a string or a function of the match"""
        m = self.find(pat, tag)
        self.s = self.s[:m.start()] + (new(m) if callable(new) else new) + self.s[m.end():]

    def save(self):
        open(self.path, 'w', encoding='utf-8', newline='').write(self.s)
        print('  patched', self.rel, len(self.s))


# ---------------------------------------------------------------- the page
SERVICE = r"""var SW=/swiftshader|llvmpipe|softpipe|software|basic render/i,FR=location.hash==='#tqsw',V,R;
/* one small WebGL context for the whole page, made right after the first paint, while the graphics card is free. It tells what graphics the computer has (two contexts were made and thrown away for that) and later cuts both team portraits out of their dark background (each portrait made a context of its own in the middle of a scroll) */
function vc(){if(V!==undefined)return V;V=null;try{if((window.chrome||/Chrome\//.test(navigator.userAgent))&&window.ImageBitmapRenderingContext&&window.OffscreenCanvas&&OffscreenCanvas.prototype.transferToImageBitmap){var c=new OffscreenCanvas(600,600),g=c.getContext('webgl',{failIfMajorPerformanceCaveat:true,premultipliedAlpha:false,alpha:true,antialias:false});if(g)V={c:c,g:g}}}catch(e){}return V}
function vp(){var v=vc();if(!v||v.p)return v;var g=v.g,p=v.p=g.createProgram();[[g.VERTEX_SHADER,'attribute vec2 p;varying vec2 u;void main(){u=vec2(p.x*.5+.5,.5-p.y*.5);gl_Position=vec4(p,0.,1.);}'],[g.FRAGMENT_SHADER,'precision mediump float;varying vec2 u;uniform sampler2D t;void main(){vec4 c=texture2D(t,u);float l=max(max(c.r,c.g),c.b);gl_FragColor=vec4(c.rgb,smoothstep(.09,.26,l));}']].forEach(function(q){var s=g.createShader(q[0]);g.shaderSource(s,q[1]);g.compileShader(s);g.attachShader(p,s)});g.bindAttribLocation(p,0,'p');g.linkProgram(p);
v.use=function(){if(v.on)return;v.on=1;g.useProgram(p);g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.vertexAttribPointer(0,2,g.FLOAT,false,0,0);g.clearColor(0,0,0,0);g.viewport(0,0,600,600)};
var x=g.getExtension('KHR_parallel_shader_compile'),n=0;if(x)(function f(){if(v.on)return;if(n++<200&&!g.getProgramParameter(p,x.COMPLETION_STATUS_KHR))return setTimeout(f,30);v.use()})();return v}
window.__TQV=vp;
/* the graphics card's name; null: no hardware WebGL. A page inside the switcher asks the page around it */
window.__TQR=function(){if(R!==undefined)return R;try{if(FR&&parent!==window&&parent.__TQR)return R=parent.__TQR()}catch(e){}R=null;try{var v=FR?null:vc(),g=v?v.g:document.createElement('canvas').getContext('webgl',{failIfMajorPerformanceCaveat:true});if(!g)return R;var x=g.getExtension('WEBGL_debug_renderer_info');R=x?String(g.getParameter(x.UNMASKED_RENDERER_WEBGL)):'';if(!v||SW.test(R)){var l=g.getExtension('WEBGL_lose_context');l&&l.loseContext();if(v)V=null}else vp()}catch(e){R=false}return R};
/* pictures for the 3D can be unpacked off the main thread */
window.__TQBM=!!(window.createImageBitmap&&window.fetch&&(window.chrome||/Chrome\//.test(navigator.userAgent)));
/* after the first paint */
window.__TQA=function(f){requestAnimationFrame(function(){requestAnimationFrame(function(){setTimeout(f,0)})})};
/* the page's drawing contexts are made ahead, one per idle moment, before the 3D starts and keeps the graphics card busy */
var Q=window.__TQQ=window.__TQQ||[],qb=0,QS=-1e9;addEventListener('scroll',function(){QS=performance.now()},{passive:true});
function pump(){if(qb)return;qb=1;(function n(w){if(!Q.length){qb=0;return}var B=0;try{B=top.__TQB}catch(e){}if(B||performance.now()-QS<140&&w<10)return setTimeout(function(){n(B?w:w+1)},120);(window.requestIdleCallback||function(f){setTimeout(f,1)})(function(){var f=Q.shift(),r=0;try{r=f&&f()}catch(e){}if(r===1)Q.push(f);setTimeout(function(){n(0)},r===1?30:0)},{timeout:400})})(0)}
function gl2(c,st){return c.getContext('webgl2',{alpha:true,depth:true,stencil:st,antialias:true,premultipliedAlpha:true,preserveDrawingBuffer:false,powerPreference:'high-performance',failIfMajorPerformanceCaveat:false})}
__TQA(pump);
"""


def page(d):
    f = File(d + '/index.html')
    # P1 one service context instead of two thrown-away ones
    f.sub(r"function gpu\(\)\{if\(window\.__TQGPU!=null\)return!!window\.__TQGPU;try\{.*?\}catch\(e\)\{return false\}\}",
          "function gpu(){if(window.__TQGPU!=null)return!!window.__TQGPU;var r=__TQR();return typeof r==='string'&&!SW.test(r)}", 'P1 gpu')
    # P2 the letter's and the icons' contexts are made while app.js is still on its way
    f.sub(r"(\(function\(\)\{var B=\{\"lut\")", lambda m: m.group(1).replace('(function(){', '(function(){' + SERVICE), 'P1 service')
    f.rep("go=1;E.forEach(function(e){removeEventListener(e,trig,true)});",
          "go=1;E.forEach(function(e){removeEventListener(e,trig,true)});Q.unshift(function(){gl2(document.getElementById('gl'),true)});if(!FR)Q.push(function(){var c=document.createElement('canvas');if(gl2(c,false))window.__TQIC=c});pump();", 'P2 ahead')
    f.rep(".map(function(u){var i=new Image();i.src=u;return i})", ".map(function(u){if(window.__TQBM){W[u]=fetch(u).then(function(r){if(!r.ok)throw 0;return r.blob()});W[u].catch(function(){});return 0}var i=new Image();i.src=u;return i})", 'A2 preload')
    # P1 glass check: after the first paint, from the same context
    f.sub(r'try\{var c=document\.createElement\("canvas"\),g=c\.getContext\("webgl",\{failIfMajorPerformanceCaveat:!0\}\),r="";if\(g\)\{.*?\}\s*if\(!g\)return flat\("no hardware webgl"\);if\((/[^/]+/i)\.test\(r\)\)return flat\("software "\+r\.slice\(0,40\)\)\}catch\(e\)\{\}\s*tag\("full"\);',
          lambda m: '__TQA(function(){\nvar r=__TQR();if(r===null)return flat("no hardware webgl");r=r||"";if(' + m.group(1) + '.test(r))return flat("software "+r.slice(0,40));\ntag("full");', 'P1 glass check')
    f.rep('setTimeout(sample,2500),setTimeout(sample,1e4),setTimeout(sample,25e3)}();', 'setTimeout(sample,2500),setTimeout(sample,1e4),setTimeout(sample,25e3)})}();', 'P1 glass check end')
    # P3 portraits
    f.sub(r"var g=c\.getContext\('webgl',\{premultipliedAlpha:false,alpha:true,antialias:false\}\);if\(!g\)return;(function sh\(t,x\)\{.*?)(g\.bindTexture\(g\.TEXTURE_2D,)g\.createTexture\(\)(\);.*?)g\.clearColor\(0,0,0,0\);",
          lambda m: "var S=window.__TQV&&__TQV(),br=S&&c.getContext('bitmaprenderer'),g=br?S.g:c.getContext('webgl',{premultipliedAlpha:false,alpha:true,antialias:false});if(!g)return;if(br)S.use();else{" + m.group(1) + "g.clearColor(0,0,0,0)}\n var tx=g.createTexture();" + m.group(2) + "tx" + m.group(3), 'P3 portrait context')
    f.rep("try{g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,v)}catch(e){return}g.viewport(0,0,c.width,c.height);g.clear(g.COLOR_BUFFER_BIT);g.drawArrays(g.TRIANGLES,0,3);c.dataset.ok=1}",
          "if(br)g.bindTexture(g.TEXTURE_2D,tx);try{g.texImage2D(g.TEXTURE_2D,0,g.RGBA,g.RGBA,g.UNSIGNED_BYTE,v)}catch(e){return}if(!br)g.viewport(0,0,c.width,c.height);g.clear(g.COLOR_BUFFER_BIT);g.drawArrays(g.TRIANGLES,0,3);if(br)br.transferFromImageBitmap(S.c.transferToImageBitmap());c.dataset.ok=1}", 'P3 portrait draw')
    # P4 the live site in the concept window: by itself it only starts at rest, and gives way while it is still loading
    f.rep("function site(on){WN=!!on&&!!W[tgt][3];WU=WN?1:0;", "function site(on,au){WN=!!on&&!!W[tgt][3];WU=WN&&!au?1:0;", 'P4 site')
    f.rep("function pick(i,inst){", "var AL=0;function pick(i,inst){var au=AL;", 'P4 pick')
    f.rep("site(a[1]==='w');wv.classList.remove('sw')", "site(a[1]==='w',au);wv.classList.remove('sw')", 'P4 done')
    f.rep("var b=tabs.children[(tgt+1)%N];land(tgt+1);", "var b=tabs.children[(tgt+1)%N];AL=1;land(tgt+1);AL=0;", 'P4 tabs')
    f.sub(r"\nland\(0\);", "\nAL=1;land(0);AL=0;", 'P4 first')
    f.rep("addEventListener(n,function(){WQ=performance.now()},{passive:true})", "addEventListener(n,function(){WQ=performance.now();if(WS&&!WS.__in&&!WU&&n==='scroll'){WS.remove();WS=null;clearTimeout(WT);WT=setTimeout(wsync,720)}},{passive:true})", 'P4 gives way')
    f.rep("f.onload=function(){window.TQPV&&TQPV.gate(f);", "f.onload=function(){f.__in=1;window.TQPV&&TQPV.gate(f);", 'P4 loaded')
    # P8 the first reading of the layout: three scripts asked for it one after another while the page was still being built, and each question laid the page out again. Now once, before the first paint after the scripts
    f.rep("scr()})();", "requestAnimationFrame(scr)})();", 'P8 sections')
    f.rep('o(),addEventListener("resize",o),document.fonts', 'requestAnimationFrame(o),addEventListener("resize",o),document.fonts', 'P8 price switch')
    f.rep('knob();addEventListener("resize",knob);', 'requestAnimationFrame(knob);addEventListener("resize",knob);', 'P8 contact switch')
    # P9 the search for glass plates walks the whole page: in pieces of 6 ms
    f.sub(r'function a\(\)\{for\(var t=document\.querySelectorAll\("body \*"\),e=0;e<t\.length;e\+\+\)\{var n=t\[e\];(n\.__lgChk\|\|\(.*?LGX\.apply\(n,i\)\)\))\}\}',
          lambda m: 'function a(){var t=document.querySelectorAll("body *"),e=0;!function k(){for(var m=performance.now();e<t.length;e++){var n=t[e];if(n.__lgChk)continue;' + m.group(1) + ';if(performance.now()-m>6){e++;return void setTimeout(k,0)}}}()}', 'P9 glass search')
    # P10 the place of the hero text was written on <html>, and a variable there is inherited by every element of the page: each change of the word restyled all of them. Only the hero reads it
    f.sub(r'(stE=document\.querySelector\([^)]*\),pv=null,)RS=document\.documentElement\.style', lambda m: m.group(1) + 'RS=stE.style', 'P10 hero variables')
    if 'var RL=(function(){' in f.s:
        reel(f)
    return f


def reel(f):
    """iGaming only: the reel and the foil"""
    # P5 their contexts and shaders are made after the first paint, one step per idle moment, and nobody waits for the compiler
    f.rep("c=$('rc'),g=c.getContext('webgl2',{antialias:false,alpha:true}),o=[0,0,0]", "c=$('rc'),g=null,pr,go=0,o=[0,0,0]", 'P5 reel context')
    f.rep("g.compileShader(x);if(!g.getShaderParameter(x,g.COMPILE_STATUS))console.error(g.getShaderInfoLog(x));return x}\nvar pr=g.createProgram();", "g.compileShader(x);return x}\nfunction g1(){if(g)return;g=c.getContext('webgl2',{antialias:false,alpha:true});pr=g.createProgram();", 'P5 reel shaders')
    f.rep("g.linkProgram(pr);g.useProgram(pr);['o','v','b','r','n','q']", "g.linkProgram(pr)}\nvar gn=0;function g2(now){if(go)return;g1();var x=g.getExtension('KHR_parallel_shader_compile');if(!now&&x&&gn++<200&&!g.getProgramParameter(pr,x.COMPLETION_STATUS_KHR))return 1;go=1;g.useProgram(pr);['o','v','b','r','n','q']", 'P5 reel link')
    f.rep("if(af)g.texParameteri(g.TEXTURE_2D_ARRAY,af.TEXTURE_MAX_ANISOTROPY_EXT,4);\nvar ld=0;function load(){if(ld)return;ld=1;", "if(af)g.texParameteri(g.TEXTURE_2D_ARRAY,af.TEXTURE_MAX_ANISOTROPY_EXT,4)}\n(window.__TQQ=window.__TQQ||[]).push(g1,function(){__TQQ.push(function(){return g2()})});\nvar ld=0;function load(){if(ld)return;ld=1;g2(1);", 'P5 reel ready')
    f.rep("G=fc.getContext('webgl2',{alpha:true,antialias:false,premultipliedAlpha:true}),mk=", "G=null,gp,rdy=0,asked=0,dk='',mk=", 'P5 foil context')
    f.rep("G.compileShader(x);if(!G.getShaderParameter(x,G.COMPILE_STATUS))console.error(G.getShaderInfoLog(x));return x}\nvar gp=G.createProgram();", "G.compileShader(x);return x}\nfunction g1(){if(G)return;G=fc.getContext('webgl2',{alpha:true,antialias:false,premultipliedAlpha:true});gp=G.createProgram();", 'P5 foil shaders')
    f.rep("G.linkProgram(gp);G.useProgram(gp);['m','k','r','l','d']", "G.linkProgram(gp)}\nvar gn=0;function g2(){if(rdy)return;g1();var x=G.getExtension('KHR_parallel_shader_compile');if(x&&gn++<200&&!G.getProgramParameter(gp,x.COMPLETION_STATUS_KHR))return 1;rdy=1;G.useProgram(gp);['m','k','r','l','d']", 'P5 foil link')
    f.sub(r"(G\.texParameteri\(G\.TEXTURE_2D,G\.TEXTURE_WRAP_T,G\.CLAMP_TO_EDGE\)\}\));\nfunction ink\(\)", lambda m: m.group(1) + ";if(asked){fsize();scr()}}\n__TQQ.push(g1,g2);\nfunction ink()", 'P5 foil ready')
    f.rep("function fsize(){var d=Math.min(1.5,devicePixelRatio||1),w=Math.round(fc.clientWidth*d)", "function fsize(){if(!rdy){asked=1;return}var d=Math.min(1.5,devicePixelRatio||1),w=Math.round(fc.clientWidth*d)", 'P5 foil size')
    # P6 the covers are unpacked outside the main thread (texSubImage3D of an <img> unpacks the whole AVIF again on the main thread)
    f.rep("var m=new Image();m.src=w;return m.decode().then(function(){return new Promise(function(r){calm(function(){g.texSubImage3D(g.TEXTURE_2D_ARRAY,0,0,0,i,1920,1080,1,g.RGBA,g.UNSIGNED_BYTE,m);r()})})})",
          "var o=function(){var m=new Image();m.src=w;return m.decode().then(function(){return m})};return (window.__TQBM?fetch(w).then(function(r){if(!r.ok)throw 0;return r.blob()}).then(function(b){return createImageBitmap(b,{premultiplyAlpha:'none'})}).catch(o):o()).then(function(m){return new Promise(function(r){calm(function(){g.texSubImage3D(g.TEXTURE_2D_ARRAY,0,0,0,i,1920,1080,1,g.RGBA,g.UNSIGNED_BYTE,m);m.close&&m.close();r()})})})", 'P6 covers')
    # P7 the foil is drawn when it changed, not on every scroll event
    f.rep("dirty=false}\n G.viewport(0,0,fc.width,fc.height);", "dirty=false;dk=''}\n var k=[fc.width,fc.height,fc.clientWidth,lx,ly].join();if(k!==dk){dk=k;G.viewport(0,0,fc.width,fc.height);", 'P7 foil draw')
    f.rep("G.uniform1f(FU.d,fc.width/fc.clientWidth);G.drawArrays(G.TRIANGLES,0,3);if(fv&&", "G.uniform1f(FU.d,fc.width/fc.clientWidth);G.drawArrays(G.TRIANGLES,0,3)}if(fv&&", 'P7 foil draw end')
    f.rep("if(!document.hidden&&fv)fk()});\nfunction foil", "if(!document.hidden&&fv){dk='';fk()}});\nfunction foil", 'P7 foil back in view')
    f.rep("function fk(){if(!fr&&!document.hidden)", "function fk(){if(rdy&&!fr&&!document.hidden)", 'P5 foil not ready yet')


# ---------------------------------------------------------------- the 3D bundle
W = r'\w+'
IDLE = ("let __n=0,__w=0,__o=()=>new Promise(k=>{let q=()=>{let B=0,T=window.TQ;try{B=window.top.__TQB}catch{}"
        "if(B||!%(vis)s&&T&&(T.off||performance.now()<(T.quiet||0))&&(!__n||__w++<16))return setTimeout(q,150);"
        "(!%(vis)s&&window.requestIdleCallback||setTimeout)(()=>k(),{timeout:300})};q()});")


def app(d):
    f = File(d + '/app.js')
    compile_only(f)
    icons(f)
    textures(f)
    looks(f, d)
    prepass(f)
    next_page(f)
    return f


def compile_only(f):
    """A0 a renderer with __co set goes through a frame as usual, picks and starts to build every shader the frame needs, and draws nothing. The page can then wait for
    the shader compiler without standing still. Needed for shadow shaders and for the environment maps, which three.js only builds at the moment of drawing"""
    me = f.find(r'\.onBeforeCompile\([\w$]+,([\w$]+)\),[\w$]+=[\w$]+\.acquireProgram\(', 'A0 renderer').group(1)
    f.sub(r'([\w$]+\.onUpdateProgram\([\w$]+,([\w$]+),[\w$]+\)\);)(let [\w$]+=!1,[\w$]+=!1,[\w$]+=!1,[\w$]+=\2\.getUniforms\(\))', lambda m: '%sif(%s.__co)return %s;%s' % (m.group(1), me, m.group(2), m.group(3)), 'A0 shader chosen')
    f.sub(r'(this\.renderBufferDirect=function\(([\w$]+),([\w$]+),([\w$]+),([\w$]+),([\w$]+),[\w$]+\)\{\3===null&&\(\3=[\w$]+\);let [\w$]+=[^;]*?=[\w$]+\(\2,\3,\4,\5,\6\);)', lambda m: m.group(1) + 'if(%s.__co)return;' % me, 'A0 no drawing')
    f.sub(r'return n\.add\(s\),([\w$]+\[t\]=[\w$]+\.fromScene\(n,0,\.1,100,\{size:512\}\)\.texture)', lambda m: 'if(n.add(s),__pm)return __pm(n);return ' + m.group(1), 'A0 environment scene')


def icons(f):
    """A1 the four icons of "How it works": built from the start, one small step per idle moment, on a context made before the 3D started"""
    vis = f.find(r'(\w+)=e\.some\(Boolean\)\?1:0', 'A1 visible').group(1)
    f.sub(r'(let e=i\.map\(\(\)=>0\),t=0,n=async a=>\{if\(t\)return;)t=a\?2:1;let (\w+)=async \w+=>\{if\(t===2\)\{.*?await \w+\(\w+\)\}\},(\w+=await \w+\("icons"\);)await \2\("ic"\);for\(let w=0;.*?setTimeout\(N,150\)\);let (\w+),(\w+);try\{\4=document\.createElement\("canvas"\),',
          lambda m: IDLE % {'vis': vis} + m.group(1) + 't=1;let ' + m.group(3) + 'await __o();let ' + m.group(4) + ',' + m.group(5) + ';try{' + m.group(4) + '=window.__TQIC||document.createElement("canvas"),window.__TQIC=null,', 'A1 start')
    # the shared builder of materials reads three globals (environment maps, their cache, the light level). They used to stay swapped, and the light level was never put back
    pm = f.find(r'let u=(\w+),d=(\w+);\1=new (\w+)\((\w+)\),\2=\{\},(\w+)=1;', 'A1 globals')
    env, cache, gen, h, lev = pm.groups()
    mk = f.find(r'\.envMap=(\w+)\(' + lev + r',\w+\.metal\?1:0\)', 'A1 env').group(1)
    f.rep(pm.group(0), 'let __F=new %s(%s),__J={},__g=q=>{let a=%s,b=%s,c=%s;%s=__F,%s=__J,%s=1;try{return q()}finally{%s=a,%s=b,%s=c}};await __o(),await __pe(__F,__o),await __o(),__g(()=>%s(1,1)),await __o(),__g(()=>%s(1,0));'
          % (gen, h, env, cache, lev, env, cache, lev, env, cache, lev, mk, mk), 'A1 globals')
    f.sub(r',b=\((\w+),(\w+)\)=>\{(let \w+=new \w+,\w+=new \w+,\w+=new \w+\(new \w+\(3\.2,3\.05,2\.86\),1\.1\);.*?"pointercancel",\w+\))\};', lambda m: ',b=(%s,%s)=>__g(()=>{%s});' % m.groups(), 'A1 builder')
    for k in range(5):
        f.sub(r'await \w+\("i%d"\)' % k, 'await __o()', 'A1 step %d' % k)
    f.rep(';%s=u,%s=d;let ' % (env, cache), ';let ', 'A1 globals back')
    f.sub(r'Promise\.all\((\w+)\.map\((\w+)=>' + h + r'\.compileAsync\(\2\.sc,(\w+)\)\.catch\(\(\)=>\{\}\)\)\)\.then\(async\(\)=>\{for\(.*?\);try\{(\w+)\.copy\((\w+)\.value\),.*?' + h + r'\.setViewport\(u\*(\w+),.*?\}catch\{\}(\w+)=1\}\)',
          lambda m: ('(async()=>{{for(let j of {T}){{await __o();try{{await {h}.compileAsync(j.sc,{c})}}catch{{}}}}for(let p of[...({h}.info.programs||[])]){{await __o();try{{p.getUniforms(),p.getAttributes()}}catch{{}}}}'
                     'for(let j=0;j<{T}.length;j++){{await __o();try{{{G}.copy({V}.value),{V}.value.set(0,0,0),{h}.setViewport(j*{P},0,{P},{P}),{h}.setScissor(j*{P},0,{P},{P}),{h}.render({T}[j].sc,{c})}}catch{{}}{V}.value.copy({G})}}{A}=1}})()').format(
                         T=m.group(1), h=h, c=m.group(3), G=m.group(4), V=m.group(5), P=m.group(6), A=m.group(7)), 'A1 compile and first frame')
    f.sub(r'let r=new IntersectionObserver\(a=>\{a\.some\(o=>o\.isIntersecting\)&&\(r\.disconnect\(\),\(function o\(\)\{(if\(location\.hash==="#tqsw"&&!\(window\.TQ&&window\.TQ\.seen\)\)return setTimeout\(o,500\);n\(\))\}\)\(\)\)\},\{rootMargin:"1800px 0px"\}\);',
          lambda m: ('let __h=0,__s=()=>{(function o(){' + m.group(1) + '})()},r=new IntersectionObserver(a=>{a.some(o=>o.isIntersecting)&&(r.disconnect(),__n=1,__s())},{rootMargin:"1800px 0px"});'
                     '(function q(){let C=navigator.connection,T=window.TQ;if(C&&C.saveData||__n)return;T&&T.hot&&(T.warm>1||(__h=__h||performance.now())<performance.now()-4e3)?__s():setTimeout(q,200)})();'), 'A1 trigger')


def textures(f):
    """A2 pictures of the 3D scenes: createImageBitmap(<img>) and texSubImage2D(<img>) unpack the file on the main thread, createImageBitmap(<blob>) does it on another one"""
    if not re.search(r'flip:!0', f.s):
        return  # the SaaS scenes have no pictures
    f.sub(r'(\w+)=i=>new Promise\(\(e,t\)=>\{(let n=new Image;n\.onload=.*?createImageBitmap\(n,.*?\.then\(a=>\{(\w+)\[i\]=a,s\(\)\},r\):r\(\)\},n\.onerror=t,n\.src=)(\w+\.tex\[i\]\.replace\(/\^url:/,""\))\}\)',
          lambda m: ('{f}=i=>new Promise((e,t)=>{{let U={src},O=()=>{{{old}U}};window.__TQBM&&i!=="scratch"?(window.__TQPRE&&window.__TQPRE[U]||fetch(U).then(r=>{{if(!r.ok)throw 0;return r.blob()}})).then(b=>createImageBitmap(b,{{premultiplyAlpha:"none",colorSpaceConversion:"none",imageOrientation:i==="reel"?"flipY":"none"}}))'
                     '.then(a=>{{{bm}[i]=a,{el}[i]=a,e()}}).catch(O):O()}})').format(f=m.group(1), src=m.group(4), old=m.group(2), bm=m.group(3), el=re.search(r'\{(\w+)\[i\]=n,e\(\)\}', m.group(2)).group(1)), 'A2 loader')
    f.sub(r'return (\w)\.flipY=!!e\.flip,', lambda m: 'return %s.flipY=!!e.flip&&!(window.ImageBitmap&&%s.image instanceof ImageBitmap),' % (m.group(1), m.group(1)), 'A2 flip')


# which environment maps each look asks for (light level, metal or not): read from the running page
ENVS = {
    'design-for-igaming': '{slots:[[.8,1],[.8,0]],live:[[1.15,1],[1.15,0]],poker:[[.85,1],[.85,0]],jackpot:[[.85,1],[.85,0]],lottery:[[.62,1],[.62,0]],sport:[[2.3,0],[2.3,1]]}',
    'design-for-saas': '{feature:[[.95,0],[.95,1]],site:[[1,1],[1,0]],pitch:[[.95,0],[.95,1]],chart:[[1,1],[1,0]],chat:[[.95,0],[.95,1]],stack:[[1,1],[1,0]]}',
}


def builders(f):
    """(name, code) of every look"""
    m = list(re.finditer(r'\b(\w+)\.(\w+)=async\(\)=>\{', f.s))
    m = [x for x in m if x.group(1) == m[0].group(1)]
    end = f.s.index('querySelectorAll("canvas.ri")')
    return [(x.group(2), f.s[x.end():(m[i + 1].start() if i + 1 < len(m) else end)]) for i, x in enumerate(m)]


def looks(f, d):
    """A3 every look of the letter is prepared in small steps and rehearsed before it is shown"""
    m = f.find(r'\{let i=(\w+)\[0\]\.g,e=i\.visible,t=(\w+)\.visible;i\.visible=!0,\2\.visible=!0;try\{await (\w+)\.compileAsync\((\w+),(\w+)\)\}catch\{\}', 'A3 first compile')
    LK, RIG, R, SC, CAM = m.groups()
    WORD = f.find(r'window\.TQ\.dbg=\{bg:\w+,word:(\w+),', 'A3 word').group(1)
    MESH, LET = f.find(r'=new (\w+)\(\w+,(\w+)\(\)\);\w+\.renderOrder=-5', 'A3 letter').groups()
    PLANE = f.find(r'\w+=new ' + MESH + r'\(new (\w+)\(2,2\),new \w+\(\{depthTest:!1,depthWrite:!1,uniforms:', 'A3 plane').group(1)
    DS = f.find(r'await (\w+)\("compiled"\),', 'A3 pause').group(1)
    TR = f.find(r'get tr\(\)\{return (\w+)\}', 'A3 change').group(1)
    WAIT = f.find(r'\.stub\)\{\w+\(i\),(\w+)=\[i,e\];return\}', 'A3 wanted').group(1)
    ENV = f.find(r'\.envMap=(\w+)\(\w+,\w+\.metal\?1:0\)', 'A3 env').group(1)
    ggx, integ = f.find(r'_applyPMREM\(e\)\{this\._ggxMaterial===null&&\(this\._ggxMaterial=(\w+)\(\),this\._integrationMaterial=(\w+)\(\)\);', 'A3 env shaders').groups()
    GEN = f.find(r'(\w+)=new \w+\(' + R + r'\),\w+=\{\};function ' + ENV + r'\(i,e\)', 'A3 env maker').group(1)
    # helpers: the idle waiter of the warm-up made common, the list of distinct meshes, one unseen frame with one mesh in it
    idle = f.find(r'\(async\(\)=>\{let i=(\(\)=>new Promise\(s=>\{let r=\(\)=>\{.*?r\(\)\}\)),e=async s=>', 'A3 idle').group(1)
    helpers = ('var __id=' + idle + ',__y=()=>new Promise(r=>{let c=new MessageChannel;c.port1.onmessage=()=>{c.port1.close(),r()},c.port2.postMessage(0)}),__rq=[],'
               '__ml=g=>{let K=new Set,L=[];g.traverse(m=>{if(!m.isMesh||!m.material)return;let k=[].concat(m.material).map(t=>t.type+(t.customProgramCacheKey?t.customProgramCacheKey():"")+t.side+t.transparent+!!t.map+(t.colorWrite?m.geometry.id:"")).join()+!!m.isInstancedMesh+m.castShadow;K.has(k)||(K.add(k),L.push(m))});return L},'
               '__rr=(a,m,w)=>{let S=[],v=(o,x)=>{S.push(o,o.visible),o.visible=x},c=m.frustumCulled;%(LK)s.forEach(z=>v(z.g,!1)),v(%(RIG)s,!0),v(a.g,!0),a.g.traverse(z=>{z!==m&&z.isMesh&&v(z,!1)});for(let p=m;p&&p!==a.g;p=p.parent)v(p,!0);m.frustumCulled=!1;'
               '%(R)s.shadowMap.needsUpdate=!0,%(R)s.setScissorTest(!0),%(R)s.setScissor(0,0,1,1),%(R)s.__co=w;try{%(R)s.render(%(SC)s,%(CAM)s)}catch{}%(R)s.__co=0,%(R)s.setScissorTest(!1),%(R)s.shadowMap.needsUpdate=!0,m.frustumCulled=c;for(let j=S.length-2;j>=0;j-=2)S[j].visible=S[j+1]},'
               '__rn=()=>{let q;if(%(WAIT)s){for(;q=__rq.shift();)q[2]&&q[2]();return}if(%(TR)s<1||performance.now()<(window.TQ.quiet||0))return;q=__rq.shift(),__rr(q[0],q[1],q[3]),q[2]&&q[2]()},'
               '__rs=(a,w)=>new Promise(r=>{let L=window.__MANUAL===1?[]:__ml(a.g);L.length?L.forEach((m,j)=>__rq.push([a,m,j===L.length-1?r:0,w])):r()}),'
               '__rd=async R=>{for(let k=0;k<600&&[...(R.info.programs||[])].some(p=>p.isReady&&!p.isReady());k++)await new Promise(r=>setTimeout(r,16))},'
               '__pm=0,__pe=async(G,y)=>{let R=G._renderer,r=R.getRenderTarget();try{G._setSize(512),R.setRenderTarget(G._getSourceTarget(!0)),__pm=n=>{R.compile(n,G._cubeCamera.children[0])},%(ENV)s(9,9)}catch{}__pm=0;'
               'try{G._ggxMaterial===null&&(G._ggxMaterial=%(GGX)s(),G._integrationMaterial=%(INT)s()),G._compileMaterial(G._ggxMaterial),G._compileMaterial(G._integrationMaterial)}catch{}R.setRenderTarget(r);await __rd(R);'
               'for(let p of[...(R.info.programs||[])]){y&&await y();try{p.getUniforms(),p.getAttributes()}catch{}}},__P0=__pe(%(GEN)s),'
               '__E=' + ENVS[d] + ';') % dict(LK=LK, RIG=RIG, R=R, SC=SC, CAM=CAM, WAIT=WAIT, TR=TR, ENV=ENV, GGX=ggx, INT=integ, GEN=GEN)
    f.rep('(async()=>{let i=' + idle + ',e=async s=>', '(async()=>{let i=__id,e=async s=>', 'A3 idle')
    # the environment maps of a look: one per idle moment, before its parts are built
    gm = f.find(r'(\w+)=async\(i,e\)=>\{let t=(\w+)\[i\];await Promise\.all\(', 'A3 build')
    f.sub(r'(=async\(i,e\)=>\{let t=\w+\[i\];await Promise\.all\(.*?\.map\(\w+\)\);)(let n=)', lambda q: q.group(1) + 'await __P0;for(let k of __E[t]||[])await(window.TQ.hot?__id():__y()),' + ENV + '(k[0],k[1]);' + q.group(2), 'A3 env maps')
    f.sub(r'(\(async\(\)=>\{await \w+\.ready;let __W=new Set)', lambda q: helpers + q.group(1), 'A3 helpers')
    # first look: compiled mesh by mesh, with the letters' shader; tables one by one; then one unseen frame per mesh (the canvas is still transparent)
    names = f.find(r'let t=(\w+)\[i\];await Promise\.all\(', 'A3 names').group(1)
    coloured = [n for n, body in builders(f) if 'setColorAt(' in body]
    order = f.find(r'\b' + names + r'=\[("\w+"(?:,"\w+")+)\]', 'A3 order').group(1).replace('"', '').split(',')
    f.rep(m.group(0), m.group(0).replace('try{await', (LK + '[0].update(0,0,{x:0,y:0,vx:0,vy:0,over:0,local:null,drag:!1,face:1});' if order[0] in coloured else '') + 'let l=new ' + MESH + '(new ' + PLANE + '(1,1),' + LET + '());' + WORD + '.add(l);for(let q of __ml(' + SC + ')){await __y();try{' + R + '.compile(q,' + CAM + ',' + SC + ')}catch{}}try{await') + WORD + '.remove(l);', 'A3 first compile')
    f.sub(r'await __pw\(\),(await ' + DS + r'\("compiled"\),\w+\(\),' + RIG + r'\.updateMatrixWorld\(!0\),)(\w+=!0,)', lambda q: 'await(async()=>{for(let q of __ml(' + LK + '[0].g)){await __y();__rr(' + LK + '[0],q,1)}await __rd(' + R + ')})(),await __pw(__y),' + q.group(1) + 'await(async()=>{for(let q of __ml(' + LK + '[0].g)){await __y();__rr(' + LK + '[0],q)}})(),' + q.group(2), 'A3 first look')
    # later looks
    q = f.find(r'async a=>\{try\{await ' + R + r'\.compileAsync\(a\.g,' + CAM + ',' + SC + r'\)\}catch\{\}await __pw\(i\);await e\(a\)\}', 'A3 later looks')
    QS = f.find(r'\.visible=s\.g\.visible,(\w+)\.remove\(s\.g\)', 'A3 letter group').group(1)
    fd = re.search(r'if\(' + LK + r'\[(\d)\]\.g\.visible&&\w+\.length&&!\w+\)\{let e=' + R + r'\.getClearAlpha\(\);' + CAM + r'\.layers\.set\(1\),' + R + r'\.setRenderTarget\((\w+)\)', f.s)
    glass = ''
    if fd:  # the glass die looks at the word through a picture of its own: the letters need one more shader for that picture
        glass = ('if(r===%s){let l=new %s(new %s(1,1),%s()),w,o=%s.getRenderTarget();await i();%s.layers.set(1),%s.setRenderTarget(%s);try{w=%s.compileAsync(l,%s,%s)}catch{}%s.setRenderTarget(o),%s.layers.set(0);await w;await __pw(i)}'
                 % (fd.group(1), MESH, PLANE, LET, R, CAM, R, fd.group(2), R, CAM, SC, R, CAM))
    # a look whose bars take their colours in update() gets them now: the colours change the shader
    first = ''.join('%s[r]==="%s"&&a.update(0,0,{x:0,y:0,vx:0,vy:0,over:0,local:null,drag:!1,face:1});' % (names, n) for n in coloured if n != order[0])
    f.rep(q.group(0), 'async a=>{' + first + 'for(let m of __ml(a.g)){if(' + WAIT + ')break;await i();try{' + R + '.compile(m,' + CAM + ',' + SC + ')}catch{}}' + q.group(0)[len('async a=>{'):-1] + ';' + glass
          + 'a.g.visible=!1,' + QS + '.add(a.g);await __rs(a,1);await __rd(' + R + ');await __pw(i);await __rs(a,0);' + QS + '.remove(a.g),a.g.visible=!0}', 'A3 later looks')
    f.sub(r'\}(' + R + r'\.render\(' + SC + ',' + CAM + r'\),o&&o\.post&&o\.post\()', lambda q: '}__rq.length&&__rn(),' + q.group(1), 'A3 rehearsal in the frame')
    # the scratch card is painted again only if somebody scratched it
    if 'vo.scratch' in f.s or re.search(r'\w+=\(\)=>\{r\.drawImage\(\w+\.scratch,', f.s):
        f.sub(r'(\w+)=\(\)=>\{(r\.drawImage\(\w+\.scratch,0,0,n,n\),a\.needsUpdate=!0)\}', lambda q: '__sd=1,%s=()=>{__sd&&(__sd=0,%s)}' % q.groups(), 'A4 scratch card')
        f.sub(r'(r\.stroke\(\)\);)(a\.needsUpdate=!0)\}', lambda q: q.group(1) + '__sd=1,' + q.group(2) + '}', 'A4 scratched')
        f.sub(r'(click\(\)\{r\.fillStyle="#000",r\.fillRect\(0,0,n,n\),)', lambda q: q.group(1) + '__sd=1,', 'A4 cleared')


def prepass(f):
    """A5 the letter's own shape first, without colour: the parts behind the front ones are then not shaded at all"""
    mesh, _ = f.find(r'=new (\w+)\(\w+,(\w+)\(\)\);\w+\.renderOrder=-5', 'A5 mesh').groups()
    basic = f.find(r'(\w+)=class extends \w+\{constructor\(e\)\{super\(\),this\.isMeshBasicMaterial=!0', 'A5 basic').group(1)
    inst = f.find(r'(\w+)=class extends \w+\{constructor\(e,t,n\)\{super\(e,t\),this\.isInstancedMesh=!0', 'A5 instanced').group(1)
    f.sub(r'(\w)\.__u=t\.u,', lambda m: '%s.__u=t.u,%s.__o=t,' % (m.group(1), m.group(1)), 'A5 mark')
    # a bent shape (the cards) is bent by the same lines of the shader; copies share the places and the count of the originals
    f.sub(r'(,(\w+)=i=>)(\(i\.ck=\w+,i\.plane=new \w+\(new \w+\(0,1,0\),50\),i\.g\.traverse\(e=>\{if\(e\.material\)for\(let t of\[\]\.concat\(e\.material\)\)t\.clippingPlanes=\[i\.plane\],t\.clipShadows=!0\}\),i\))',
          lambda m: (',__pp=g=>{let L=[],M={};g.traverse(m=>{let t=m.material;m.isMesh&&t&&!t.length&&!m.geometry.isInstancedBufferGeometry&&t.isMeshPhysicalMaterial&&!t.transparent&&t.depthWrite&&L.push(m)});'
                     'for(let m of L){let t=m.material,o=t.__o||{},b=/transformed/.test(o.vb||"")?o:0,k=b?t.uuid:t.side,h=M[k],q;'
                     'h||(h=M[k]=new BASIC({colorWrite:!1,side:t.side,polygonOffset:!0,polygonOffsetFactor:1,polygonOffsetUnits:4}),b&&(h.onBeforeCompile=s=>{Object.assign(s.uniforms,b.u||{});s.vertexShader=(b.vp||"")+"\\n"+s.vertexShader.replace("#include <begin_vertex>",(b.vn?"vec3 objectNormal=vec3(normal);"+b.vn:"")+b.vb)},h.customProgramCacheKey=()=>"shape"+(b.vp||"")+(b.vn||"")+b.vb));'
                     'm.isInstancedMesh?(q=new INST(m.geometry,h,1),q.instanceMatrix=m.instanceMatrix,Object.defineProperty(q,"count",{get:()=>m.count,set(){}})):q=new MESH(m.geometry,h);'
                     'q.renderOrder=-8,q.frustumCulled=m.frustumCulled,m.add(q)}}').replace('BASIC', basic).replace('INST', inst).replace('MESH', mesh)
                    + m.group(1) + '(__pp(i.g),' + m.group(3)[1:], 'A5 letter')


def next_page(f):
    """A6 SaaS, the word SITE: a click turns to the next page, a 4096 px picture. It was meant to be made ahead (on "tq:ready", which has long passed when this look
    is built), so it was painted and sent inside the click's own frame. Now it is made in idle moments as soon as the pointer comes over the letter"""
    m = re.search(r';return document\.addEventListener\("tq:ready",\(\)=>\{let A=window\.requestIdleCallback.*?\[1,2\]\.forEach\(R=>A\(\(\)=>\{try\{(\w+)\.initTexture\((\w+)\(R\)\)\}catch\{\}\},\{timeout:6e3\+R\*1500\}\)\)\}\),(\{.*?,update\(A,R,D\)\{)', f.s, re.S)
    if not m:
        return
    I = re.search(r',(\w)=\(\1\+1\)%3,', m.group(3)).group(1)
    f.rep(m.group(0), ';let __nx={0:1};return' + m.group(3) + 'if(D.local&&!__nx[(%s+1)%%3]){let z=(%s+1)%%3;__nx[z]=1,__id().then(()=>(%s(z),__id())).then(()=>{try{%s.initTexture(%s(z))}catch{}})}' % (I, I, m.group(2), m.group(1), m.group(2)), 'A6 next page')


def bump(page_file, js_file):
    """the page names its script with ?v=<hash>: give it the new file's hash so no browser keeps the old one"""
    h = hashlib.sha1(js_file.s.encode('utf-8')).hexdigest()[:8]
    old = set(re.findall(r'app\.js\?v=[0-9a-f]+', page_file.s))
    assert len(old) == 1, old
    page_file.s = page_file.s.replace(old.pop(), 'app.js?v=' + h)


if __name__ == '__main__':
    for d in PAGES:
        a, p = app(d), page(d)
        bump(p, a)
        a.save()
        p.save()
