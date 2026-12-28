#!/usr/bin/env python3
"""iGaming and SaaS pages, the 3D letter of the first screen: less work for the video card per frame, the same picture (28.12.2026). Run once from the repo root, after patch_light_niche.py:
     python3 .github/speed/patch_box.py
Measured on the owner's Mac (M5, window 1512x827 at 2x, 120 Hz): with everything else switched off, one plain colour drawn over the whole canvas WITH four-sample smoothing of edges already
makes Chrome drop frames (91-104 a second, 23-50 long frames in 10 s); the same without smoothing, or with it in a third of the window, does not (120, none). Heavy arithmetic does not matter.
  B1  the canvas itself has no smoothing, no depth and no stencil. The letter is drawn with the same four samples into a buffer of its own that is only as large as the letter
      and is copied into place in the last pass, so the pixels come out as before
  B2  the word next to it has such a buffer as well; it is drawn again only while the word or the letter's shadow on it changes, at rest and in a scroll the ready picture is used
  B4  the soft glow behind them is worked out at a quarter of the size (it has nothing finer) and gets its grain in the last pass
  B3  on fast screens (over 100 Hz) the letter turns 60 times a second instead of 120; while the page scrolls it keeps the full rate, because it has to move with the text
Only in Chrome and its relatives, windows wider than 880 px. ?aa=old brings the former way back (for comparison)."""
import hashlib, os, re, sys

ROOT = os.path.realpath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))
NAMES = {
    'design-for-igaming': dict(R='at', SC='Wi', CAM='fn', WG='xi', LG='At', BG='Kl', ME='Rt', PG='as', SM='en', US='Ys', ST='So', CR='_d', RT='gn', SN='Ls', HF='tn', LF='ht', QN='Qn', WN='_n', LK='Ye',
                               WD='sn', SH='Xr', YO='$s()', V4='it', V2='nn', M4='Le', LOOP='a0', OL='Ol'),
    'design-for-saas': dict(R='vt', SC='cs', CAM='Xn', WG='gi', LG='Pt', BG='ql', ME='Rt', PG='Ci', SM='fn', US='ks', ST='go', CR='pd', RT='dn', SN='ys', HF='Yt', LF='ht', QN='qn', WN='mn', LK='Ye',
                            WD='on', SH='Gr', YO='qs()', V4='it', V2=None, M4=None, LOOP='t0', OL='Ll'),
}
GRAIN = 'gl_FragColor.rgb+=(h(gl_FragCoord.xy)-.5)/255.;'
JS = r'''var __bq=null,__bs=1e9;function __bk(){let o=x=>{let r=new <RT>(64,64,Object.assign({depthBuffer:!1,stencilBuffer:!1,generateMipmaps:!1,minFilter:<LF>,magFilter:<LF>},x));r.isXRRenderTarget=!0;r.texture.colorSpace="srgb";return r},f=<BG>.material,g=o({type:<HF>}),B=d=>{let b=o({samples:4,depthBuffer:d,resolveDepthBuffer:!1});b.texture.internalFormat="RGBA8";return{b,z:{value:new <V4>},w:0,h:0,X:null,Y:0,n:0,mw:0,mh:0}},L=B(!0),T=B(!1),O={value:new <V2>},C={value:0},s=m=>{let c=new <SN>,e=new <ME>(new <PG>(2,2),m);e.frustumCulled=!1;c.add(e);return c},k={toneMapped:!1,depthTest:!1,depthWrite:!1,vertexShader:f.vertexShader},
H="varying vec2 v;uniform sampler2D uB;uniform float uA;float h(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}vec4 bg(vec2 q){vec4 c=vec4(texture2D(uB,v*.5+.5).rgb+(h(q)-.5)/255.,1.);float l=max(c.r,max(c.g,c.b));c.a=mix(clamp(l*2.4,0.,1.),1.,uA);c.rgb=clamp(c.rgb,0.,c.a);return c;}",
c=new <SM>({...k,uniforms:{uB:{value:g.texture},uA:<US>.uA,uO:O},fragmentShader:H+"uniform vec2 uO;void main(){gl_FragColor=bg(gl_FragCoord.xy+uO);}"}),
e=new <SM>({...k,blending:0,uniforms:{uB:{value:g.texture},uA:<US>.uA,uL:{value:L.b.texture},uW:{value:T.b.texture},uP:L.z,uQ:T.z,uC:C,uR:<CR>.uR,uRad:<CR>.uRad},fragmentShader:H+"uniform sampler2D uL,uW;uniform vec4 uP,uQ,uR;uniform float uRad,uC;bool in4(vec2 q,vec4 z){return q.x>0.&&q.y>0.&&q.x<z.z&&q.y<z.w;}void main(){vec2 p=gl_FragCoord.xy,q=p-uP.xy,w=p-uQ.xy,c=(uR.xy+uR.zw)*.5,s=(uR.zw-uR.xy)*.5,d=abs(p-c)-s+uRad;bool i=uC<.5||length(max(d,0.))+min(max(d.x,d.y),0.)-uRad<0.;if(i&&in4(q,uP)){gl_FragColor=texelFetch(uL,ivec2(q),0);return;}gl_FragColor=bg(p);if(i&&in4(w,uQ)){vec4 t=texture2D(uW,w/uQ.zw);gl_FragColor=t+gl_FragColor*(1.-t.a);}}"});
return{g,L,T,c,f,O:O.value,C,m:new <M4>,i:new <M4>,gs:s(new <SM>({depthTest:!1,depthWrite:!1,uniforms:<US>,vertexShader:f.vertexShader,fragmentShader:f.fragmentShader.replace("''' + GRAIN + r'''","")})),es:s(e),S:null}}
/* where the letter with its parts stands on the canvas: x0,y0,x1,y1, y from below */
function __bo(q,W,H){let E=q.m.multiplyMatrices(<CAM>.projectionMatrix,<CAM>.matrixWorldInverse).elements,a=1e9,b=1e9,c=-1e9,d=-1e9,p=(M,B,s)=>{for(let i=0;i<8;i++){let x=i&1?B.max.x+s:B.min.x-s,y=i&2?B.max.y+s:B.min.y-s,z=i&4?B.max.z+s:B.min.z-s,X=M[0]*x+M[4]*y+M[8]*z+M[12],Y=M[1]*x+M[5]*y+M[9]*z+M[13],Z=M[2]*x+M[6]*y+M[10]*z+M[14],w=E[3]*X+E[7]*Y+E[11]*Z+E[15],u=(E[0]*X+E[4]*Y+E[8]*Z+E[12])/w,v=(E[1]*X+E[5]*Y+E[9]*Z+E[13])/w;u<a&&(a=u);u>c&&(c=u);v<b&&(b=v);v>d&&(d=v)}};
if(<LG>.visible)for(let k of <LK>){if(!k.g.visible)continue;let L=k.__l;if(!L||L.g!==k.g){L=k.__l=[];L.g=k.g;k.g.traverse(m=>{m.isMesh&&m.material&&[].concat(m.material).some(t=>t.colorWrite)&&L.push(m)})}for(let m of L){let t=m,g=m.geometry,B,s;for(;t&&t!==k.g&&t.visible;t=t.parent);if(t!==k.g)continue;B=g.boundingBox||(g.computeBoundingBox(),g.boundingBox);s=g.isInstancedBufferGeometry||(m.material.__o||0).vb?.16:.03;if(m.isInstancedMesh)for(let i=0;i<m.count;i++)p(q.i.fromArray(m.instanceMatrix.array,i*16).premultiply(m.matrixWorld).elements,B,s);else p(m.matrixWorld.elements,B,s)}}
return __bp(a,b,c,d,W,H)}
function __bp(a,b,c,d,W,H){return c<a?null:[Math.max(0,Math.floor((a+1)*W/2)-2),Math.max(0,Math.floor((b+1)*H/2)-2),Math.min(W,Math.ceil((c+1)*W/2)+2),Math.min(H,Math.ceil((d+1)*H/2)+2)]}
/* a buffer as large as what is drawn in it (it grows at once and shrinks only after ten seconds), standing where the fine grain of the soft shadows falls as it does in the window */
function __bf(o,z,W,H,k){let f=v=>Math.ceil(v/32+.5)*32,w=z[2]-z[0],h=z[3]-z[1],s=(a,b)=>{o.w=k?a:Math.min(W,a);o.h=k?b:Math.min(H,b);o.b.setSize(o.w,o.h);o.X=null};o.mw=Math.max(o.mw,w);o.mh=Math.max(o.mh,h);o.n++;if(w>o.w||h>o.h)s(Math.max(o.w,f(w)),Math.max(o.h,f(h)));else if(o.n>600){f(o.mw)*f(o.mh)<.7*o.w*o.h&&s(f(o.mw),f(o.mh));o.n=0;o.mw=w;o.mh=h}
if(o.X===null||z[0]<o.X||z[2]>o.X+o.w||z[1]<o.Y||z[3]>o.Y+o.h){let e=9,i=z[2]-o.w,j=z[0],l=z[3]-o.h,m=z[1];k||(i=Math.max(0,i),j=Math.min(j,W-o.w),l=Math.max(0,l),m=Math.min(m,H-o.h));o.X=i;o.Y=l;i+=i&1;l+=l&1;for(let x=i;x<=j;x+=2)for(let y=l;y<=m;y+=2){let t=Math.abs((.06711056*x+.00583715*y)%1);t=Math.min(t,1-t);if(t<e){e=t;o.X=x;o.Y=y}}}
o.b.viewport.set(-o.X,-o.Y,W,H)}
function __sg(){let S=[<UW>.uP.value.x,<UW>.uP.value.y-<SH>,<UW>.uYw.value];for(let w of <WD>)for(let c of w.g.children)S.push(c.visible?c.children[0].material.uniforms.uA.value:0,c.position.y);return S}
function __ne(a,b){return!b||a.length!==b.length||a.some((v,i)=>Math.abs(v-b[i])>1e-4)}
function __bx(){let q=__bq||(__bq=__bk()),D=<R>.domElement,W=D.width,H=D.height,s=<ST>.visible,y=<YO>+<SH>,L=q.L,T=q.T,z=null,M=<R>.shadowMap;__bs=window.__shift?window.__shift():0;if(q.W!==W||q.H!==H){q.W=W;q.H=H;q.g.setSize(Math.ceil(W/4),Math.ceil(H/4));L.w=L.h=L.mw=L.mh=T.w=T.h=T.mw=T.mh=0;q.S=null}
<R>.setRenderTarget(q.g);<R>.render(q.gs,<CAM>);<ST>.visible=!1;
/* the word stands still most of the time: it is drawn again only when something in it changes, a scroll just moves it */
if(<WG>.visible&&<WD>.length){let S=__sg(),e=q.S?(y-q.y)*H/<QN>:0;if(__ne(S,q.S)||q.p===y&&Math.abs(e-Math.round(e))>.01){let a=1e9,b=1e9,c=-1e9,d=-1e9,v=y*2/<QN>,n=M.needsUpdate,g=<LG>.visible,A=<R>.getClearAlpha();for(let w of <WD>){a=Math.min(a,(w.lx-.05)*2/<WN>);c=Math.max(c,(w.rx+.05)*2/<WN>);b=Math.min(b,v-1.5/<QN>);d=Math.max(d,v+(1.12+2*Math.abs(w.dy||0))/<QN>)}
q.y=y;e=0;b=[(a+1)*W/2-2,(b+1)*H/2-2,(c+1)*W/2+2,(d+1)*H/2+2].map(Math.round);q.V=b[2]>0&&b[3]>0&&b[0]<W&&b[1]<H;q.S=q.V?S:null;if(q.V){__bf(T,b,W,H,1);M.needsUpdate=!1;<LG>.visible=<BG>.visible=!1;<R>.setClearColor(0,0);<R>.setRenderTarget(T.b);<R>.render(<SC>,<CAM>);<R>.setClearColor(0,A);<LG>.visible=g;<BG>.visible=!0;M.needsUpdate=n}}
q.V?T.z.value.set(T.X,T.Y+e,T.w,T.h):T.z.value.set(0,0,0,0)}else T.z.value.set(0,0,0,0),q.S=null;q.p=y;
if(<LG>.visible){z=__bo(q,W,H);if(z&&s){let r=<CR>.uR.value;z=[Math.max(z[0],Math.floor(r.x)),Math.max(z[1],Math.floor(r.y)),Math.min(z[2],Math.ceil(r.z)),Math.min(z[3],Math.ceil(r.w))]}}
if(z&&z[2]>z[0]&&z[3]>z[1]){__bf(L,z,W,H);q.O.set(L.X,L.Y);L.z.value.set(L.X,L.Y,L.w,L.h);<BG>.material=q.c;<R>.setRenderTarget(L.b);<R>.render(<SC>,<CAM>);<BG>.material=q.f}else L.z.value.set(0,0,0,0);
<ST>.visible=s;q.C.value=s?1:0;<R>.setRenderTarget(null);<R>.render(q.es,<CAM>)}
/* a shader is made ready in the same kind of buffer it will be used with */
function __bw(i){let q=__bq||(__bq=__bk()),b=q.L.b;if(i){b.scissorTest=!0;b.scissor.set(0,0,1,1);b.viewport.set(0,0,b.width,b.height);<R>.setRenderTarget(b)}else{<R>.setRenderTarget(null);b.scissorTest=!1}}
'''


class File:
    def __init__(self, rel):
        self.rel, self.path = rel, os.path.join(ROOT, rel)
        self.s = open(self.path, encoding='utf-8', newline='').read()

    def rep(self, old, new, tag, count=1):
        n = self.s.count(old)
        assert n == count, f'{self.rel} {tag}: anchor found {n} times'
        self.s = self.s.replace(old, new)

    def save(self):
        open(self.path, 'w', encoding='utf-8', newline='').write(self.s)


for page, N in NAMES.items():
    a = File(page + '/app.js')
    N = dict(N)
    # two classes have no other fixed place to read their short names from
    if not N['V2']:
        N['V2'] = re.search(r'uS:\{value:new (\w+)\(1,0\)\}', a.s).group(1)
    N['UW'] = re.search(r'(\w+)=\{uP:\{value:new \w+\},uYw:\{value:0\},uA:\{value:1\}\}', a.s).group(1)
    if not N['M4']:
        N['M4'] = re.search(r'\bAm=new (\w+),', a.s).group(1)
    assert a.s.count(GRAIN) == 1, (page, 'grain')
    js = re.sub(r'<(\w+)>', lambda m: N[m.group(1)], JS)
    R, SC, CAM = N['R'], N['SC'], N['CAM']
    a.s, n = re.subn(r'(canvas:\w+,)antialias:!0,(alpha:location\.hash==="#tqsw"\|\|window\.top===window&&innerWidth>880,)stencil:!0,', r'\1antialias:!window.__TQC,depth:!window.__TQC,\2stencil:!window.__TQC,', a.s)
    assert n == 1, (page, 'context', n)
    a.rep(f'__rn(),{R}.render({SC},{CAM}),o&&o.post', f'__rn(),window.__TQC?__bx():{R}.render({SC},{CAM}),o&&o.post', 'B1 frame')
    a.rep(f'try{{{R}.render({SC},{CAM})}}catch{{}}{R}.__co=0', f'window.__TQC&&__bw(1);try{{{R}.render({SC},{CAM})}}catch{{}}window.__TQC&&__bw(0);{R}.__co=0', 'B1 getting ready')
    lp, ol = N['LOOP'], N['OL']
    m = re.search(r'(\w+)=requestAnimationFrame\(' + lp + r'\);if\(window\.__tapHold>i\)', a.s)
    a.rep(m.group(0), m.group(0).replace(');if(', f');if(window.__TQC&&i-{ol}<9.5&&i>{ol}&&(window.__shift?window.__shift():0)===__bs)return;if(', 1), 'B3 rate')
    a.rep(f'var {ol}=0,', js + f'var {ol}=0,', 'B1 code')
    if page == 'design-for-igaming':
        # the picture of the word seen through the dice never needed a depth buffer
        a.rep('Fd=new gn(16,16,{samples:4})', 'Fd=new gn(16,16,window.__TQC?{samples:4,depthBuffer:!1}:{samples:4})', 'B1 word in glass')
        # and it is the same picture until the word or the shadow on it changes
        a.rep('if(Ye[2].g.visible&&sn.length&&!bo){let e=at.getClearAlpha();', 'if(Ye[2].g.visible&&sn.length&&!bo&&__fd()){let e=at.getClearAlpha();', 'B2 word in glass')
        # the grass thins itself out on a slow computer by the time between frames; the faster frames of a scroll are not its measure
        a.rep('P>.004&&P<.05&&!window.__MANUAL', 'P>(window.__TQC?.0125:.004)&&P<.05&&!window.__MANUAL', 'B3 grass')
        a.rep('function __ne(a,b)', 'var __fs=null;function __fd(){if(!window.__TQC)return 1;let S=__sg();S.push(Xr,Fd.width,Fd.height);if(!__ne(S,__fs))return 0;__fs=S;return 1}\nfunction __ne(a,b)', 'B2 code')
    a.save()
    ver = hashlib.sha256(a.s.encode()).hexdigest()[:8]
    h = File(page + '/index.html')
    h.s, n = re.subn(r'app\.js\?v=[0-9a-f]+', 'app.js?v=' + ver, h.s)
    assert n == 2, (page, 'version', n)
    h.rep("function gl2(c,st){return c.getContext('webgl2',{alpha:true,depth:true,stencil:st,antialias:true,",
          "/* the letter has a buffer of its own for smooth edges: .github/speed/patch_box.py */window.__TQC=innerWidth>880&&!!(window.chrome||/Chrome\\//.test(navigator.userAgent))&&!/[?&]aa=old\\b/.test(location.search);\n"
          "function gl2(c,st){var t=st&&window.__TQC;return c.getContext('webgl2',{alpha:true,depth:!t,stencil:st&&!t,antialias:!t,", 'B1 context')
    h.save()
    print(page, 'app.js?v=' + ver)
