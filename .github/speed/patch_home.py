#!/usr/bin/env python3
"""Speed patches for the home hero (app.js). Every patch is an exact, unique string replacement.
   P1 fire sim: one sub-step per 60 Hz frame as designed (ceil(F/(1/60)) gave 2 at 60 fps by float rounding),
      and at most 2 sub-steps when frames are slow (no spiral: slower frame -> more passes -> slower frame).
   P2 liquid sim: at most 3 sub-steps a frame (what a 60 Hz frame needs); a slow frame no longer asks for up to 8.
   P3 sharpness and freezes: the quality governor lowered the pixel ratio in 0.25 steps (2 -> 1 in the first 13 s, never back).
      Each step resizes the canvas, and that call alone blocked the page for 140-350 ms on an M5 (4 freezes on the first screen),
      while the heavy looks hardly got faster (their cost is the simulation, not the pixels). Desktop now keeps the starting
      ratio; phones make one step, straight to 1.5, once.
   P4 liquid: the 1.2M-cell grid is built in idle time after start, not in the frame the liquid look begins.
usage: patch_home.py <in app.js> <out app.js>"""
import sys
src, dst = sys.argv[1], sys.argv[2]
s = open(src, encoding='utf-8').read()
def rep(old, new, tag):
    global s
    n = s.count(old)
    assert n == 1, f'{tag}: anchor found {n} times'
    s = s.replace(old, new)
rep('Bt=Math.max(1,Math.ceil(F/(1/60))),Ae=F/Bt',
    'Bt=Math.max(1,Math.ceil((F=Math.min(F,1/30))*60-.05)),Ae=F/Bt', 'P1 fire substeps')
rep('for(var E=Math.max(1,Math.ceil(s/.00625)),M=s/E',
    'for(var E=Math.max(1,Math.ceil((s=Math.min(s,.01875))/.00625)),M=s/E', 'P2 liquid substeps')
rep('if(xa=t,window.__tqManual==null&&e>0&&(At.ema+=(e-At.ema)*.05,At.t+=e,At.t>1.5&&At.ema>.024)){var o=a.getPixelRatio(),mn=innerWidth<=880?1.5:1;o>mn+.01&&(a.setPixelRatio(Math.max(mn,o-.25)),At.t=0,At.ema=.016)}',
    'if(xa=t,window.__tqManual==null&&e>0&&innerWidth<=880&&(At.ema+=(e-At.ema)*.05,At.t+=e,At.t>1.5&&At.ema>.024)){var o=a.getPixelRatio(),mn=1.5;o>mn+.01&&(a.setPixelRatio(mn),At.t=0,At.ema=.016)}', 'P3 governor: desktop keeps its ratio, phones step once')
rep('window.__LIQ={u:R,cap:dt,src:er,drops:$e,sim:function(){return N}}',
    'window.__LIQ={u:R,cap:dt,src:er,drops:$e,sim:function(){return N},pre:function(){var ok=function(){window.__tqLiqOk=1};try{N||hr();var c0=a.getRenderTarget(),rt=new yt(4,4,{type:wt});a.setRenderTarget(rt);var pz=a.compileAsync?a.compileAsync(N.sc,N.cam):(a.compile(N.sc,N.cam),Promise.resolve());a.setRenderTarget(c0);pz.then(ok,ok)}catch(e){ok()}}}', 'P4 export prebuild')
rep('window.__tqDbg={mesh:T,scene:C,renderer:a},pr=!0',
    'window.__tqDbg={mesh:T,scene:C,renderer:a},pr=!0,c.indexOf("liquid")>=0&&setTimeout(function(){var f=function(){try{window.__LIQ.pre()}catch(e){}};window.requestIdleCallback?requestIdleCallback(f,{timeout:4e3}):f()},7e3)', 'P4 schedule prebuild')

# P5 fire sim: compile its 9 pass shaders and the mask shader in the background (KHR_parallel_shader_compile),
#    not synchronously inside the first fire frame (measured: a 1.7 s freeze of the whole page).
rep('return{P:V,CRACK:G,step:Yr,',
    'return{pre:function(){if(!a.compileAsync)return;var P=[],o0=x.material,c0=a.getRenderTarget(),rt=new yt(4,4,{type:wt});a.setRenderTarget(rt);[dt,Te,pt,N,hr,Qt,jt,gr,ut].forEach(function(M){if(M){x.material=M;try{P.push(a.compileAsync(D,R).catch(function(){}))}catch(e){}}});x.material=o0;try{P.push(a.compileAsync(ve,z).catch(function(){}))}catch(e){}a.setRenderTarget(c0);return Promise.all(P)},P:V,CRACK:G,step:Yr,', 'P5 fire sim precompile')
# P6 glow pipeline (fire, crystal, liquid): same for its 4 pass shaders.
rep('return{render:function(L,oe,G,le){',
    'return{pre:function(){if(!a.compileAsync)return;var P=[],o0=r.material,c0=a.getRenderTarget(),rt=new yt(4,4,{type:wt});a.setRenderTarget(rt);[x,D,R].forEach(function(M){r.material=M;try{P.push(a.compileAsync(n,l).catch(function(){}))}catch(e){}});a.setRenderTarget(c0);r.material=y;try{P.push(a.compileAsync(n,l).catch(function(){}))}catch(e){}r.material=o0;return Promise.all(P)},render:function(L,oe,G,le){', 'P6 glow precompile')
# P7 the fire look's flames, sparks and light are created when the fire look has loaded, before the looks are warmed:
#    the light (intensity 0 until the fire shows) changes the lighting setup, so every look warmed before it had to be
#    compiled again at its first appearance (measured: 0.43 s freeze at the crystal look). Zero intensity adds nothing to a pixel.
rep('o.t.forEach(function(x){try{a.initTexture(x)}catch{}}),Na(o),l})',
    'o.t.forEach(function(x){try{a.initTexture(x)}catch{}}),i==="fire"&&!m&&(ga(t,!1),function(){var ok=function(){window.__tqFireOk=1};setTimeout(ok,9e3);try{if(a.compileAsync){var c0=a.getRenderTarget(),rt=new yt(4,4,{type:wt});a.setRenderTarget(rt);var p1=a.compileAsync(C,z);a.setRenderTarget(c0);Promise.all([p1,a.compileAsync(C,z)]).then(ok,ok)}else ok()}catch(e){ok()}}()),Na(o),l})', 'P7 fire controller before warming')
# P8 start the background compiles right after the letter is ready.
rep(',c.indexOf("liquid")>=0&&setTimeout(',
    ',setTimeout(function(){var ok=function(){window.__tqPreOk=1};setTimeout(ok,9e3);try{Promise.all([_.pre(),mt.pre()]).then(ok,ok)}catch(e){ok()}},200),window.__tqLiqWait=function(){if(!window.__tqLiqT){window.__tqLiqT=performance.now()+3e3;try{window.__LIQ.pre()}catch(e){window.__tqLiqOk=1}}return performance.now()<window.__tqLiqT},window.__tqFx=_,window.__tqBl=mt,c.indexOf("liquid")>=0&&setTimeout(', 'P8 schedule precompile')

# P9 a look change starts only when the shaders it needs are compiled (they used to compile inside the frame:
#    getShaderInfoLog / getProgramInfoLog blocked the page for ~2.5 s over the first 24 s on an M5)
rep('n.m&&!n.warmed||(',
    'n.m&&(!n.warmed||(n.kind==="fire"||n.kind==="crystal"||n.kind==="liquid")&&!window.__tqPreOk||n.kind==="fire"&&!window.__tqFireOk||n.kind==="liquid"&&!window.__tqLiqOk&&window.__tqLiqWait())||(', 'P9 gate look change on compiled shaders')
# P10 no shader error logging in production: three.js asked the GPU for both shader logs and the program log of every new
#     program (synchronous calls; each one waits for everything the GPU still has to do, up to 0.25 s per call here).
rep('a=new zr({canvas:j,antialias:!0,alpha:!0})}catch{return}var Ee=',
    'a=new zr({canvas:j,antialias:!0,alpha:!0})}catch{return}a.debug.checkShaderErrors=!1;var Ee=', 'P10 hero renderer')
rep('a=new zr({canvas:j,antialias:!0,alpha:!0})}catch{return}a.setPixelRatio(Math.min(devic',
    'a=new zr({canvas:j,antialias:!0,alpha:!0})}catch{return}a.debug.checkShaderErrors=!1,a.setPixelRatio(Math.min(devic', 'P10 loader renderer')
# P11 the remaining synchronous step of a new program (reading its uniform list) is done in idle moments, one or two programs
#     at a time and only once the background compile has finished, instead of inside the first frame that uses it.
rep(',window.__tqFx=_,window.__tqBl=mt,',
    ',function(){var W=new Set(),n0=0,run=function(){var ps=a.info.programs||[],c2=0;for(var i=0;i<ps.length&&c2<2;i++){var p=ps[i];if(W.has(p))continue;try{if(p.isReady&&!p.isReady())continue;p.getUniforms();p.getAttributes();W.add(p);c2++}catch(e){W.add(p)}}if(++n0<120)setTimeout(function(){window.requestIdleCallback?requestIdleCallback(run,{timeout:1500}):run()},500)};setTimeout(run,500)}(),window.__tqFx=_,window.__tqBl=mt,', 'P11 idle program warm-up')
open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
