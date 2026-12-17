#!/usr/bin/env python3
"""Speed patches for the home hero (app.js). Every patch is an exact, unique string replacement.
   P1 fire sim: one sub-step per 60 Hz frame as designed (ceil(F/(1/60)) gave 2 at 60 fps by float rounding),
      and at most 2 sub-steps when frames are slow (no spiral: slower frame -> more passes -> slower frame).
   P2 liquid sim: at most 3 sub-steps a frame (what a 60 Hz frame needs); a slow frame no longer asks for up to 8.
   P3 sharpness: the quality governor only ever lowered the pixel ratio (2 -> 1, for the whole visit).
      It now raises it back, 0.25 at a time, after 6 s of fast frames (12 s right after a step down).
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
rep('a.setPixelRatio(Math.min(Ee?2:innerWidth<=880?1.25:1.5,window.devicePixelRatio||1)),a.toneMapping=Rr',
    'a.setPixelRatio(Math.min(Ee?2:innerWidth<=880?1.25:1.5,window.devicePixelRatio||1)),a.__pr0=a.getPixelRatio(),a.toneMapping=Rr', 'P3 remember start ratio')
rep('if(xa=t,window.__tqManual==null&&e>0&&(At.ema+=(e-At.ema)*.05,At.t+=e,At.t>1.5&&At.ema>.024)){var o=a.getPixelRatio(),mn=innerWidth<=880?1.5:1;o>mn+.01&&(a.setPixelRatio(Math.max(mn,o-.25)),At.t=0,At.ema=.016)}',
    'if(xa=t,window.__tqManual==null&&e>0&&(At.ema+=(e-At.ema)*.05,At.t+=e,At.u=At.ema<.0185?(At.u||0)+e:0,At.t>1.5&&At.ema>.024)){var o=a.getPixelRatio(),mn=innerWidth<=880?1.5:1;o>mn+.01&&(a.setPixelRatio(Math.max(mn,o-.25)),At.t=0,At.u=-6,At.ema=.016)}else if(window.__tqManual==null&&At.u>6&&a.__pr0&&a.getPixelRatio()<a.__pr0-.01){a.setPixelRatio(Math.min(a.__pr0,a.getPixelRatio()+.25)),At.u=0,At.t=0}', 'P3 governor recovers')
rep('window.__LIQ={u:R,cap:dt,src:er,drops:$e,sim:function(){return N}}',
    'window.__LIQ={u:R,cap:dt,src:er,drops:$e,sim:function(){return N},pre:function(){N||hr();try{var c0=a.getRenderTarget(),rt=new yt(4,4,{type:wt});a.setRenderTarget(rt);a.compileAsync?a.compileAsync(N.sc,N.cam).catch(function(){}):a.compile(N.sc,N.cam);a.setRenderTarget(c0)}catch(e){}}}', 'P4 export prebuild')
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
    'o.t.forEach(function(x){try{a.initTexture(x)}catch{}}),i==="fire"&&!m&&(ga(t,!1),function(){try{if(a.compileAsync){var c0=a.getRenderTarget(),rt=new yt(4,4,{type:wt});a.setRenderTarget(rt);a.compileAsync(C,z).catch(function(){});a.setRenderTarget(c0);a.compileAsync(C,z).catch(function(){})}}catch(e){}}()),Na(o),l})', 'P7 fire controller before warming')
# P8 start the background compiles right after the letter is ready.
rep(',c.indexOf("liquid")>=0&&setTimeout(',
    ',setTimeout(function(){try{_.pre();mt.pre()}catch(e){}},200),window.__tqFx=_,window.__tqBl=mt,c.indexOf("liquid")>=0&&setTimeout(', 'P8 schedule precompile')

open(dst, 'w', encoding='utf-8').write(s)
print('ok', len(s))
