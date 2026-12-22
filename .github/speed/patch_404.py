#!/usr/bin/env python3
"""Speed patches for the 404 page (404.html, 404.js). Run once from the repo root on a clean main:
     python3 .github/speed/patch_404.py
Every patch is an exact replacement with exactly one match (checked); 404.js gets a new ?v= from its content.
What was found and how it was measured: .github/speed/reports/404.md

The page (404.html)
  G1  the glass of the top bar. It was a live backdrop filter over two moving canvases, so the browser put the whole window together by itself and blurred
      the bar again on every frame of the screen. Behind it there are only the background and, after a scroll or a spin, the digits: the same filter with
      the same numbers is now drawn by the same engine (canvas filter) into a small picture under the bar, when one of these two has changed.
      Live glass stays where the picture has no proof or no use: other browsers, no video card, reduced motion, and while text of the page is under the bar.
  G2  the background is drawn again at once after a change of the window (the canvas is cleared by it; with reduced motion it stayed black)
  G4  the bright spot of the background does not go to the corner after a pointer that is not there (Chrome reports one at 0,0 when an element changes its size)
  G3  the three fonts of the first screen are asked for together with the style sheet
The digits (404.js)
  D1  the canvas of the digits is as big as the digits with their whole swing, not as the window (a spin by hand opens it to the window, as before).
      The camera is cut to the same place (setViewOffset), so every pixel is computed as it was, and it stands on the screen where it stood.
  D2  the digits start after the first paint of the page. Shaders are linked by the driver in the background, all at once, and the page does not stand and wait for them; the brushed-metal picture is
      painted in slices in the meantime; textures go to the card before the first frame
  D3  the swing goes by the number of screen frames that have passed: a missed frame no longer slows it down. At a full frame rate the steps are the same
  D4  reduced motion: a frame is drawn when something has changed (a spin, a scroll, a new size), not 60-120 times a second
  D5  no stencil buffer (nothing uses it), no checks of shader logs, buffers used only to prepare the light are given back
  X   parts of three.js that this page never runs are cut out (see CUTS)
Address switches for comparison on a real video card: ?pic=off (live glass), ?box=off (canvas of the whole window), ?pic=on (the picture even without a video card).
Where the address cannot be changed (a page run from a branch by a harness): window.__q404 = '?pic=off' before the page starts."""
import hashlib, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')


def lean(t):
    """the bundle gets the code without comments and line breaks; both stay here"""
    return re.sub(r'/\*.*?\*/', '', t, flags=re.S).replace('\n', '')


class File:
    def __init__(self, rel):
        self.rel, self.path = rel, os.path.join(ROOT, rel)
        self.s = open(self.path, encoding='utf-8', newline='').read()

    def rep(self, old, new, tag):
        n = self.s.count(old)
        assert n == 1, f'{self.rel} {tag}: anchor found {n} times'
        self.s = self.s.replace(old, new)

    def save(self):
        open(self.path, 'w', encoding='utf-8', newline='').write(self.s)
        print('  patched', self.rel, len(self.s))


h = File('404.html')
a = File('404.js')

# ---------------------------------------------------------------- the page
GLASS = r'''<script>
/* the glass of the top bar as a picture: the filter of .nav (blur 20px, saturate 1.3) drawn into a small canvas under the bar, only when something behind it has changed.
   What is behind: the background (__fl, 24 times a second) and the digits when they reach the bar (__dg, called by 404.js after each of their frames).
   Live glass comes back while text of the page is under the bar. ?pic=off: always live. .github/speed/patch_404.py */
(function(){
  var W=window,D=document,Q=location.search+(W.__q404||''),R=D.documentElement,nav=D.querySelector('.nav'),f=D.getElementById('fluid');
  if(!W.__fl||!(W.chrome||/Chrome\//.test(navigator.userAgent))||!('filter' in CanvasRenderingContext2D.prototype)||/[?&]pic=off\b/.test(Q)||matchMedia('(prefers-reduced-motion: reduce)').matches) return;
  if(!/[?&]pic=on\b/.test(Q)&&/swiftshader|llvmpipe|softpipe|software|basic render/i.test(W.__fl.card)) return;   /* no video card: copying a picture is dearer there than the filter */
  var p3=matchMedia('(color-gamut:p3)'),box=D.createElement('i'),S,T,K,G,w,h,s,m,nx,ny,sw,sh,on=0,hit=0,txt=[].slice.call(D.querySelectorAll('main>*:not(.stage),footer>*'));
  box.className='nav-pic'; box.setAttribute('aria-hidden','true'); nav.parentNode.insertBefore(box,nav);
  function cv(x,y,al){var c=D.createElement('canvas');c.width=x;c.height=y;return c.getContext('2d',{alpha:!!al,colorSpace:p3.matches?'display-p3':'srgb'});}
  function size(){
    var r=nav.getBoundingClientRect(); w=r.width; h=r.height; nx=r.left; ny=r.top;
    s=Math.min(1,Math.max(.25,Math.sqrt(17e3/(w*h)))); sw=Math.ceil(w*s); sh=Math.ceil(h*s); m=Math.ceil(60*s);
    G=0; S=cv(sw,sh); T=cv(sw+2*m,sh+2*m); K&&K.canvas.remove(); K=cv(sw,sh,1);
    K.filter='blur('+(10*(sw/w+sh/h)).toFixed(3)+'px) saturate(1.3)'; box.appendChild(K.canvas);
  }
  /* the piece of background behind the bar */
  function back(){ var kx=f.width/R.clientWidth,ky=f.height/innerHeight; S.drawImage(f,nx*kx,ny*ky,w*kx,h*ky,0,0,sw,sh); }
  /* its own edges mirrored around it, as the browser does behind glass, then the filter */
  function paint(){
    for(var J=Math.ceil(m/sh),i=-1;i<=1;i++) for(var j=-J;j<=J;j++){ T.setTransform(i&1?-1:1,0,0,j&1?-1:1,m+(i+(i&1))*sw,m+(j+(j&1))*sh); T.drawImage(S.canvas,0,0); }
    T.setTransform(1,0,0,1,0,0); K.drawImage(T.canvas,-m,-m);
  }
  function text(){ return txt.some(function(e){var r=e.getBoundingClientRect();return r.top<ny+h&&r.bottom>ny&&r.width;}); }
  function look(){ var v=!text(); if(v===!!on) return; on=v?1:0; if(on){ W.__fl.draw(); back(); paint(); } R.classList.toggle('np',!!on); }
  W.__fl.on=function(){ if(on){ back(); hit||paint(); } };
  /* c: the canvas of the digits; x,y,cw,ch: its place in the window; t,b: from where to where the digits are now */
  W.__dg=function(c,x,y,cw,ch,t,b){
    var o=hit; hit=t<ny+h&&b>ny; if(!on||!hit&&!o) return;
    if(hit){ var k=sw/w,q=sh/h,g=G||(G=cv(sw,sh)),z=S;
      g.drawImage(S.canvas,0,0); g.imageSmoothingQuality='medium'; g.drawImage(c,(x-nx)*k,(y-ny)*q,cw*k,ch*q); S=g; paint(); S=z; }
    else paint();
  };
  size(); look();
  addEventListener('scroll',look,{passive:true}); addEventListener('load',look);
  addEventListener('resize',function(){ size(); on=0; look(); on||R.classList.remove('np'); });
  p3.addEventListener&&p3.addEventListener('change',function(){ size(); on=0; look(); });
})();
</script>
'''
h.rep('.nav-name{display:block;', '.nav-pic{display:none;position:fixed;left:16px;right:16px;top:14px;height:72px;z-index:50;border-radius:100px;overflow:hidden;pointer-events:none}.nav-pic canvas{position:absolute;left:0;top:0;width:100%;height:100%}.np .nav-pic{display:block}.np .nav{-webkit-backdrop-filter:none;backdrop-filter:none}\n.nav-name{display:block;', 'G1 css')
h.rep('.nav{left:12px;right:12px;top:10px;height:64px;padding:0 8px 0 18px}', '.nav{left:12px;right:12px;top:10px;height:64px;padding:0 8px 0 18px}.nav-pic{left:12px;right:12px;top:10px;height:64px}', 'G1 css phone')
h.rep("  rs(); addEventListener('resize',rs);\n", "  rs();\n", 'G2 a')
h.rep("minDt=isMob?66:41,lastF=0,lastF2=0;\n", "minDt=isMob?66:41,lastF=0,lastF2=0,tt=0;\n"
      "  function draw(){ gl.uniform2f(uR,cv.width,cv.height);gl.uniform1f(uT,tt);gl.uniform2f(uM,muX,muY);gl.drawArrays(gl.TRIANGLES,0,3); }\n"
      "  addEventListener('resize',function(){ rs(); draw(); });\n"
      "  var di=gl.getExtension('WEBGL_debug_renderer_info'),fl=window.__fl={draw:draw,on:null,card:di?String(gl.getParameter(di.UNMASKED_RENDERER_WEBGL)):''};\n", 'G1 hook')
h.rep("addEventListener('pointermove',function(e){ mx=e.clientX;", "addEventListener('pointermove',function(e){ if(!e.clientX&&!e.clientY&&!e.movementX&&!e.movementY) return; mx=e.clientX;", 'G4 pointer')   # Chrome reports a pointer that never was at 0,0 when a canvas changes its size
h.rep("if(rm){ gl.uniform2f(uR,cv.width,cv.height);gl.uniform1f(uT,0.0);gl.uniform2f(uM,0.5,0.5);gl.drawArrays(gl.TRIANGLES,0,3); return; }", "if(rm){ draw(); return; }", 'G2 b')
h.rep("var tt=(now-t0)*0.001, kf=", "tt=(now-t0)*0.001; var kf=", 'G1 time')
h.rep("so the blob keeps up with the mouse */\n    gl.uniform2f(uR,cv.width,cv.height);gl.uniform1f(uT,tt);gl.uniform2f(uM,muX,muY);gl.drawArrays(gl.TRIANGLES,0,3);})(t0);", "so the blob keeps up with the mouse */\n    draw(); fl.on&&fl.on();})(t0);", 'G1 tick')
h.rep('<script type="module" src="/404.js?v=765dd973"></script>', GLASS + '<script type="module" src="/404.js?v=765dd973"></script>', 'G1 script')
h.rep('<link rel="stylesheet" href="/fonts/fonts.css">', ''.join('<link rel="preload" href="/fonts/%s-normal.woff2" as="font" type="font/woff2" crossorigin>\n' % n for n in ('space-grotesk-latin-500', 'inter-latin-400', 'inter-latin-500')) + '<link rel="stylesheet" href="/fonts/fonts.css">', 'G3 fonts')

# ---------------------------------------------------------------- the digits
BOX = r'''
/* where the row of digits is in the window (css px: left, top, right, bottom) when it is turned by rx, ry; o: add to this one */
function bb(rx,ry,o){var cx=Math.cos(rx),sx=Math.sin(rx),c=Math.cos(ry),q=Math.sin(ry),z0=s.position.z,K=z0*J;o=o||[1e9,1e9,-1e9,-1e9];
for(var n=0;n<8;n++){var x=n&1?HB[0]:-HB[0],y=n&2?HB[1]:-HB[1],z=n&4?HB[2]:-HB[2],z1=z*c-x*q,D=1-(y*sx+z1*cx)/z0;if(D<.05)return[-1e9,-1e9,1e9,1e9];
var u=((x*c+z*q+_.position.x)/(D*K*s.aspect)+1)/2*FW,v=(1-(y*cx-z1*sx+_.position.y)/(D*K))/2*FH;o[0]=Math.min(o[0],u);o[1]=Math.min(o[1],v);o[2]=Math.max(o[2],u);o[3]=Math.max(o[3],v)}return o}
/* the canvas covers this part of the window (in pixels of the whole canvas; no arguments: all of it). The pixels are the very ones the whole canvas would have:
   the camera is cut to the same place, ex, ey (css px per pixel of the whole canvas) put them on the screen where they were, and the edges stand on even pixels
   counted from the left and from the bottom: the card works in blocks of 2 x 2, and with the same blocks it gets the same slopes of the relief and the same level of the texture */
function place(l,t,W1,H1){full=l===void 0?1:0;if(full)l=t=0,W1=PW,H1=PH;
if(W1!==bw||H1!==bh)bw=W1,bh=H1,e.setDrawingBufferSize(bw,bh,1),i.style.width=full?"100%":bw+"px",i.style.height=full?"100%":bh+"px";
bx=l;by=t;i.style.transformOrigin="0 0";i.style.transform=full?"":"matrix("+ex+",0,0,"+ey+","+l*ex+","+t*ey+")";s.setViewOffset(PW,PH,l,t,bw,bh);s.aspect=FW/FH;s.updateProjectionMatrix()}
/* the row with its whole swing from this moment on: the sums of the steps of the swing in closed form (.0018/.008 and .0011/.00672, a little more) */
function sweep(){if(gt)return bb(_.rotation.x,_.rotation.y);var o,c=Math.cos(k*.5),q=Math.sin(k*.42);for(var a=0;a<49;a++)o=bb(_.rotation.x+20*O+.17*((a%7)/3-1-q),_.rotation.y+20*P+.23*(c-1+(a/7|0)/3),o);return o}
/* before every frame (cut: the box ends at the top or bottom of the window, so it cannot travel): the canvas follows the digits on a scroll, opens to the window for a spin by hand, closes around the swing after it */
function fit(ts){var o=bb(_.rotation.x,_.rotation.y),z;
if(!Bx||N||!gt&&Math.abs(P)+Math.abs(O)>2e-4)(!full||bw<0)&&place(),tS=gt?0:ts+300;
else{if(full&&ts>=tS){tS=ts+1500;z=sweep();cut=z[1]<16||z[3]>FH-16;var l=Math.max(0,Math.floor((z[0]-16)/ex/gx)*gx),b=PH-Math.max(0,Math.floor((PH-(z[3]+16)/ey)/gy))*gy,W1=Math.ceil((Math.min(PW,(z[2]+16)/ex)-l)/gx)*gx,H1=Math.ceil((b-Math.max(0,(z[1]-16)/ey))/gy)*gy;W1*H1<.8*PW*PH&&(cy=_.position.y,fy=b-H1,place(l,fy,W1,H1))}
else if(!full){var y=fy+Math.floor((cy-_.position.y)/(2*s.position.z*J)*PH/gy)*gy;y!==by&&(cut?(place(),tS=ts+300):place(bx,y,bw,bh))}
if(bw<0||!full&&(bx>0&&o[0]<bx*ex+1||by>0&&o[1]<by*ey+1||bx+bw<PW&&o[2]>(bx+bw)*ex-1||by+bh<PH&&o[3]>(by+bh)*ey-1))place(),tS=ts+1500}return o}
/* something has changed: with reduced motion this is what asks for a frame */
function ch(){gt&&Go&&!rq&&(rq=1,requestAnimationFrame(_t))}
'''

LOOP = r'''St=0,Go=0,rq=0,pv=0,l1=0,l2=0,per=0,dl=[];
function _t(ts){rq=0;gt||requestAnimationFrame(_t);if(document.hidden)return;
/* the pace of this screen: the shortest usual distance between frames */
if(dl.push(ts-l1)>40)dl.sort(function(a,b){return a-b}),per=dl[8],dl=[];l1=ts;
var ph=innerWidth<=880&&!N&&!gt,sk=ph&&(St=St+1&1);if(sk&&bw>=0)return;
/* phones draw every second frame; after a change of size (bw<0, the canvas is empty) the frame between is drawn too, without a step */
if(!N&&!gt&&!sk){var g1=per>4?Math.round((ts-l2)/(ph?2*per:per)):1;for(g1=g1>1&&ts-l2<250?Math.min(g1,6):1;g1--;)P*=.95,O*=.95,_.rotation.y+=P,_.rotation.x+=O,k+=.016,_.rotation.y+=Math.sin(k*.5)*.0018,_.rotation.x+=Math.cos(k*.42)*.0011}l2=ts;
var o=fit(ts),v=o[3]>=0&&o[1]<=FH;(v||pv)&&(e.render(n,s),window.__dg&&window.__dg(i,bx*ex,by*ey,bw*ex,bh*ey,o[1],o[3]));pv=v}
/* the start in short steps: metal, shaders, light, tables of the shaders, textures, first frame */
e.compile(n,s);(function(){var t0=performance.now(),L=[Lg,function(){e.info.programs.forEach(function(g){g.getUniforms(),g.getAttributes()})},function(){e.initTexture(d)},function(){Go=rq=1,requestAnimationFrame(_t)}];
(function go(){if(!Mt()&&(performance.now()-t0>6e3||e.info.programs.every(function(g){return g.isReady()}))){L.shift()();if(!L.length)return}setTimeout(go,0)})()})()
'''

# D2: the text of the page is painted first; in a tab opened in the background nothing starts until it is looked at
a.rep('(function(){var i=document.getElementById("g3d"),t=document.querySelector(".stage");', 'requestAnimationFrame(function(){setTimeout(function(){var i=document.getElementById("g3d"),t=document.querySelector(".stage");', 'D2 start')
a.rep('try{e=new Ii({canvas:i,antialias:!0,alpha:!0})}catch{return}', 'try{e=new Ii({canvas:i,antialias:!0,alpha:!0,stencil:!1})}catch{return}e.debug.checkShaderErrors=!1;var Lg;', 'D5 renderer')
# D2: the shaders that prepare the light are started for the very target they draw into (another target would be another shader); the light itself is made when they are ready
a.rep('n.environment=r.fromEquirectangular(T).texture})()',
      'r._setSize(256);var Rt=r._allocateTargets();e.setRenderTarget(Rt),r.compileEquirectangularShader(),r._compileMaterial(r._blurMaterial),e.setRenderTarget(null),n.environment=Rt.texture,Lg=function(){r.fromEquirectangular(T,Rt),r.dispose(),T.dispose()}})()', 'D2 light')
# D2: brushed metal in slices of 7 ms, the same strokes in the same order
a.rep('for(vt=0;vt<7e3;vt++)T=Math.random()*st,rt=200+Math.random()*1600,', 'Mt=function(){for(var t0=performance.now();vt<7e3;vt++){if(!(vt&63)&&performance.now()-t0>7)return!0;T=Math.random()*st,rt=200+Math.random()*1600,', 'D2 metal start')
a.rep('it.beginPath(),it.moveTo(G-rt,T),it.lineTo(G+rt,T),it.stroke();var H=new Ui(at);', 'it.beginPath(),it.moveTo(G-rt,T),it.lineTo(G+rt,T),it.stroke()}H.needsUpdate=!0};vt=0;var H=new Ui(at);', 'D2 metal end')
a.rep(',d=(function(){var st=2048,at=document.createElement("canvas");', ',Mt,d=(function(){var st=2048,at=document.createElement("canvas");', 'D2 metal name')
# D1, D3, D4
a.rep('function W(st){if(N){', 'function W(st){if(N){ch();', 'D4 spin')
a.rep('t.classList.remove("grabbing")}t.addEventListener("pointerdown",q)', 't.classList.remove("grabbing"),ch()}t.addEventListener("pointerdown",q)', 'D4 end of spin')
a.rep('ft=w*3+R*2;function V(){var st=Math.max(2,innerWidth),at=Math.max(2,innerHeight);e.setSize(st,at,!1),s.aspect=st/at;',
      'ft=w*3+R*2,FW,FH,bx=0,by=0,bw=0,bh=0,fy=0,cy=0,cut=0,full=1,tS=0,PW,PH,ex,ey,gx,gy,pr=e.getPixelRatio(),Bx=!/[?&]box=off\\b/.test(location.search+(window.__q404||"")),HB=(function(){A.computeBoundingBox(),I.computeBoundingBox();var u=A.boundingBox.max,v=I.boundingBox.max;return[X[2]+Math.max(u.x,v.x),Math.max(u.y,v.y),Math.max(u.z,v.z)]})();'
      + lean(BOX) +
      'function gr(k1){for(var g1=2,m=k1*(window.devicePixelRatio||1);g1<=40;g1+=2)if(Math.abs(g1*m-Math.round(g1*m))<1e-4)return g1;return 2}function V(){var st=FW=Math.max(2,innerWidth),at=FH=Math.max(2,innerHeight);PW=Math.floor(st*pr),PH=Math.floor(at*pr);ex=st/PW,ey=at/PH,gx=gr(ex),gy=gr(ey),bw=-1,full=1,tS=0,ch(),s.aspect=st/at;', 'D1 box')
a.rep('_.position.y=(1-it/innerHeight*2)*vt*J}V(),', '_.position.y=(1-it/innerHeight*2)*vt*J,ch()}V(),', 'D4 scroll')
a.rep('St=0;function _t(){requestAnimationFrame(_t),!document.hidden&&(innerWidth<=880&&!N&&(St=St+1&1)||(!N&&!gt&&(P*=.95,O*=.95,_.rotation.y+=P,_.rotation.x+=O,k+=.016,_.rotation.y+=Math.sin(k*.5)*.0018,_.rotation.x+=Math.cos(k*.42)*.0011),e.render(n,s)))}_t()})();',
      lean(LOOP) + '},0)});', 'D3 loop')

# X: what this page never runs. WebXR; every material of three.js but the physical one, with the pieces of shaders only they use; animation tracks.
#    Found by walking the names from the page's own code: nothing left refers to them. The texts of the shaders the card gets are the same to a character (reports/404.md).
a.rep('zt=new ea(_,T);this.xr=zt', 'zt={enabled:!1,isPresenting:!1,getEnvironmentBlendMode(){},addEventListener(){},removeEventListener(){},setAnimationLoop(){},dispose(){}};this.xr=zt', 'X WebXR')
CUTS = [  # first characters cut, first characters kept after them, length, sha1 of the cut text
    ('basic:{uniform', 'standard:{unif', 704, '7a3cdd0c'),  # materials: basic lambert phong
    (',toon:{uniform', '};We.physical=', 1994, '9e199515'),  # materials: toon matcap points dashed depth normal sprite background backgroundCube cube equirect distanceRGBA shadow
    ('bsdfs:bh,iride', 'iridescence_fragment:Eh,bu', 9, 'feeec5e5'),  # shader pieces: bsdfs
    ('envmap_fragment:Gh,e', 'envmap_common_pars_fragment:Wh,e', 19, '69f64455'),  # shader pieces: envmap_fragment
    ('envmap_pars_fragment:Xh,en', 'envmap_physical_pars_fragment:su', 46, 'ed875197'),  # shader pieces: envmap_pars_fragment envmap_pars_vertex
    ('envmap_vertex:', 'fog_vertex:Zh,', 17, 'fdb8cf28'),  # shader pieces: envmap_vertex
    ('gradientmap_pars_fragment:', 'lightmap_pars_fragment:tu,', 50, '6fcbaeec'),  # shader pieces: gradientmap_pars_fragment lightmap_fragment
    ('lights_lambert_fragment:eu', 'lights_pars_begin:iu', 59, '8c0d37f0'),  # shader pieces: lights_lambert_fragment lights_lambert_pars_fragment
    ('lights_toon_fragment:ru,li', 'lights_physical_fragment:l', 108, 'bd7f62c4'),  # shader pieces: lights_toon_fragment lights_toon_pars_fragment lights_phong_fragment lights_phong_pars_fragment
    ('map_particle_fragment:yu,m', 'metalnessmap_fragment:Su,m', 55, '20ad6303'),  # shader pieces: map_particle_fragment map_particle_pars_fragment
    ('shadowmask_pars_fragment:J', 'skinbase_vertex:$u,s', 28, 'c6dc0a2f'),  # shader pieces: shadowmask_pars_fragment
    ('specularmap_fragment:td,sp', 'tonemapping_fragment:nd,to', 53, 'e3c962da'),  # shader pieces: specularmap_fragment specularmap_pars_fragment
    ('background_ver', 'meshphysical_vert:Dd', 440, '8e43d7af'),  # shader pieces: background_vert background_frag backgroundCube_vert backgroundCube_frag cube_vert cube_frag depth_vert depth_frag distanceRGBA_vert distanceRGBA_frag equirect_vert equirect_frag linedashed_vert linedashed_frag meshbasic_vert meshbasic_frag meshlambert_vert meshlambert_frag meshmatcap_vert meshmatcap_frag meshnormal_vert meshnormal_frag meshphong_vert meshphong_frag
    (',meshtoon_vert', '},lt={common:{', 124, 'd32af08b'),  # shader pieces: meshtoon_vert meshtoon_frag points_vert points_frag shadow_vert shadow_frag sprite_vert sprite_frag
    ('na.prototype.i', 'var Os=class e', 33, 'd08f7439'),
    ('He.prototype.T', 'var Dn=class e', 120, '77c5ddef'),
    ('Dn.prototype.ValueTy', 'var ga=class e', 208, '73058c87'),
    ('ga.prototype.V', 'var _a=class e', 35, 'd5a60eb5'),
    ('_a.prototype.V', 'var xa=class e', 36, 'c6314289'),
    ('Vi.prototype.V', 'var Nn=class e', 128, '6af6a9c4'),
    ('Nn.prototype.ValueTy', 'var va=class e', 210, 'be54a857'),
    ('va.prototype.V', 'var ya=class{c', 36, 'b47cc267'),
    ('Ma.DEFAULT_MAT', 'var Hs=class e', 37, '255f9375'),
    ('Kt.Composite=E', 'var vm=new Flo', 935, '4601dd67'),
    ('var _s=2300,xs', 'var bc=3e3,Pn=', 52, '8b3a9201'),
    ('Gh=`#ifdef USE', 'Wh=`#ifdef USE', 1123, 'cc1dcfca'),
    ('Xh=`#ifdef USE', 'Zh=`#ifdef USE', 1205, 'bceb78a1'),
    ('Qh=`#ifdef USE', 'tu=`#ifdef USE', 652, 'f43da89d'),
    ('eu=`LambertMat', 'iu=`uniform bo', 1147, '9dc7a9b5'),
    ('ru=`ToonMateri', 'lu=`PhysicalMa', 2531, '1b4e9cb9'),
    ('yu=`#if define', 'Su=`float meta', 599, 'e6b94b04'),
    ('Ju=`float getS', '$u=`#ifdef USE', 1359, '426f62e8'),
    ('td=`float spec', 'nd=`#if define', 258, 'b55733d1'),
    ('hd=`varying ve', 'Dd=`#define ST', 20152, '30a6f991'),
    ('Od=`#define TO', 'Ft={alphahash_', 7460, '076a0a5d'),
    ('ta=class exten', 'en=class exten', 85, 'f8f5f04c'),
    (',Up={type:"mov', ';function Dp(i', 10593, '8b879676'),
    (',na=class exte', ';var Os=class ', 22, '240bcf7c'),
    ('function ms(i,', 'var ui=class{c', 199, '3c8d6195'),
    ('var ui=class{c', 'var Dn=class e', 6127, 'd20d3669'),
    ('var Dn=class e', 'var ga=class e', 26, '2ab6251b'),
    ('var ga=class e', 'var _a=class e', 26, '52ee19c4'),
    ('var _a=class e', 'var xa=class e', 26, '13aeac47'),
    ('var xa=class e', 'var Nn=class e', 345, '8166fdee'),
    ('var Nn=class e', 'var va=class e', 26, 'd8aa4719'),
    ('var va=class e', 'var ya=class{c', 26, 'f788a9ac'),
    ('var ya=class{c', 'var Hs=class e', 1281, 'e0332150'),
    ('var Pa="\\\\[\\\\]', 'var vm=new Flo', 6816, 'fa81fe6c'),
    ('var vm=new Flo', 'typeof __THREE_DEVTOOLS__!="undefined"&&__THREE_DEVTOOLS__.dispatchEvent(new CustomEvent("re', 27, '9716b142'),
]
for first, after, size, sha in CUTS:
    i = a.s.find(first)
    assert i >= 0 and a.s.count(first) == 1 and a.s.startswith(after, i + size) and hashlib.sha1(a.s[i:i + size].encode()).hexdigest()[:8] == sha, 'X ' + first
    a.s = a.s[:i] + a.s[i + size:]

a.save()
v = hashlib.sha1(open(a.path, 'rb').read()).hexdigest()[:8]
h.rep('/404.js?v=765dd973', '/404.js?v=' + v, 'version')
h.save()
