#!/usr/bin/env python3
"""The ice letter on the home page (look 4), measured on a real Apple M5 at 1920x1080@2: 18-19 ms of the video card a frame, the other five letters 2-4 ms.
The ray through the ice took 20 steps, each with seven procedural noises (56 hashes) and four more hashes for the bubbles. The ice does not change with time,
so the same hash is drawn once into two small textures (the lattice values, not the finished noise: the pattern keeps every detail at any scale) and the steps read them.
Run from the repository root after patch_home_2.py; running it twice changes nothing."""
import hashlib, re, sys
A = 'app.js'; s = open(A, encoding='utf-8').read()
def one(a, b):
    global s
    assert s.count(a) == 1, (s.count(a), a[:90]); s = s.replace(a, b)
if 'uIN' in s: print('already there')
else:
    # 1. the loop reads the lattice
    i = s.index('vec4 iceVol('); j = s.index('`', i); v = s[i:j]; n = v.replace('lqn3(', 'iN(')
    a = 'vec3 fp=vec3(lqh3(ci),lqh3(ci+7.1),lqh3(ci+13.7)); float bd=length(fract(cq)-fp);'; b = 'step(0.82,lqh3(ci+3.3))'
    assert n.count(a) == 1 and n.count(b) == 1
    n = n.replace(a, 'vec4 fp=iB(ci); float bd=length(fract(cq)-fp.xyz);').replace(b, 'step(0.82,fp.w)'); assert 'lqh3' not in n
    s = s[:i] + '''uniform sampler2D uIN; uniform sampler2D uIB;   /* the hash of the lattice, drawn once: slices of 128x64 with their upper neighbour in g; the four hashes of a bubble cell */
float iN(vec3 x){ vec3 i=floor(x), f=x-i; f=f*f*(3.0-2.0*f); vec3 c=i+vec3(64.0,32.0,32.0); float r=floor(c.z*0.125); vec2 g=texture2D(uIN,(vec2((c.z-r*8.0)*128.0,r*64.0)+c.xy+f.xy+0.5)/vec2(1024.0,512.0)).rg; return mix(g.x,g.y,f.z); }
vec4 iB(vec3 c){ c+=vec3(32.0,32.0,10.0); float r=floor(c.z*0.125); return texture2D(uIB,(vec2((c.z-r*8.0)*64.0,r*64.0)+c.xy+0.5)/vec2(512.0,192.0)); }
''' + n + s[j:]
    # 2. the textures
    one('uLqSdf:{value:null}},y=0;', 'uLqSdf:{value:null},uIN:{value:null},uIB:{value:null}},y=0;')
    one('var N=null;function hr(){', '''var N=null,K=null;function icP(){if(K)return K;var g=new Dr;g.setAttribute("position",new ir(new Float32Array([-1,-1,0,3,-1,0,-1,3,0]),3));var m=new Ie({depthTest:!1,depthWrite:!1,blending:ta,uniforms:{uB:{value:0}},vertexShader:"void main(){ gl_Position=vec4(position.xy,0.0,1.0); }",fragmentShader:`uniform float uB;
float lqh3(vec3 p){ p=fract(p*0.3183099+0.1); p*=17.0; return fract(p.x*p.y*p.z*(p.x+p.y+p.z)); }
void main(){ vec2 z=uB<0.5?vec2(128.0,64.0):vec2(64.0), c=floor(gl_FragCoord.xy), t=floor(c/z); vec3 i=vec3(c-t*z,t.y*8.0+t.x);
 if(uB<0.5){ i-=vec3(64.0,32.0,32.0); gl_FragColor=vec4(lqh3(i),lqh3(i+vec3(0,0,1)),0.0,1.0); }
 else { i-=vec3(32.0,32.0,10.0); gl_FragColor=vec4(lqh3(i),lqh3(i+7.1),lqh3(i+13.7),lqh3(i+3.3)); } }`}),q=new Me(g,m);q.frustumCulled=!1;K={sc:new tt,cam:new Ar(-1,1,1,-1,0,1),m:m,t:null};K.sc.add(q);a.domElement.addEventListener("webglcontextrestored",function(){K.t=null});return K}function icB(){icP();if(K.t)return;var c0=a.getRenderTarget();K.t=[[1024,512,Et],[512,192,Mr]].map(function(d,i){var rt=new yt(d[0],d[1],{type:wt,depthBuffer:!1,minFilter:d[2],magFilter:d[2]});K.m.uniforms.uB.value=i;a.setRenderTarget(rt);a.render(K.sc,K.cam);return rt.texture});a.setRenderTarget(c0);R.uIN.value=K.t[0];R.uIB.value=K.t[1]}function hr(){''')
    one('M&&(dt(),N||hr(),R.uLqSdf.value', 'M&&(dt(),N||hr(),K&&K.t||icB(),R.uLqSdf.value')
    one('var pz=a.compileAsync?a.compileAsync(N.sc,N.cam):(a.compile(N.sc,N.cam),Promise.resolve());a.setRenderTarget(c0);pz.then(ok,ok)',
        'icP();var pz=a.compileAsync?Promise.all([a.compileAsync(N.sc,N.cam),a.compileAsync(K.sc,K.cam)]):(a.compile(N.sc,N.cam),Promise.resolve());a.setRenderTarget(c0);pz.then(icB).then(ok,ok)')
    open(A, 'w', encoding='utf-8').write(s); print('app.js changed')
v = hashlib.md5(s.encode()).hexdigest()[:8]; h = open('index.html', encoding='utf-8').read(); k = re.sub(r'(?<![\w/])app\.js\?v=[0-9a-f]+', 'app.js?v=' + v, h)
if k != h: open('index.html', 'w', encoding='utf-8').write(k)
print('version', v, k.count('app.js?v=' + v))
