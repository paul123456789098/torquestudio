#!/usr/bin/env python3
"""Calls to the video card that held the page, found on a real Mac with lab/stalls.js (23.12.2026).
Run after all the other patches: python3 .github/speed/patch_stalls.py   Safe to run twice.
None of it changes what is drawn: the same pixels are sent, only not in one piece and not under the finger."""
import os,re
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
def rd(f):
    with open(os.path.join(R,f),encoding='utf-8',newline='') as h: return h.read()
def wr(f,s):
    if rd(f)!=s:
        with open(os.path.join(R,f),'w',encoding='utf-8',newline='') as h: h.write(s)
        print('changed',f)
def sub(f,a,b,n=1):
    s=rd(f)
    if b in s and (a not in s or a in b): return
    assert s.count(a)==n,(f,s.count(a),a[:90]); wr(f,s.replace(a,b))
def block(f,start,end,new):
    """everything from the start mark up to the end mark is replaced; runs again on its own result"""
    s=rd(f); i=s.find(start); assert i>=0 and s.count(start)==1,(f,s.count(start),start[:80]); j=s.find(end,i); assert j>i,(f,end[:80]); wr(f,s[:i]+new+s[j:])

# tqPay: how much may go to the card in one frame. tqCard: like renderer.initTexture(t), in strips when the picture is a large ImageBitmap.
def strips(mb):
    return '''/* a picture goes to the video card in strips of 2 MB, a few of them a frame. Sent whole, one of 2048 x 2048 is more than the browser's transfer buffer holds and the page stands still until the card has taken it: 30 to 60 ms on a fast laptop, up to 200 when the card is busy. In strips the same pixels take 7 ms in all, 1 ms a strip. Checked in Chrome's and Safari's engines, byte for byte; Firefox keeps the old way */
var tqWhole=/firefox/i.test(navigator.userAgent),tqLeft=0,tqCap=0,tqTurn=null,tqPay=async n=>{for(;!tqCap||tqLeft<n&&tqLeft!==tqCap;)await(tqTurn||(tqTurn=new Promise(z=>{let f=()=>{f&&(f=null,tqTurn=null,tqLeft=tqCap=%s,z())};requestAnimationFrame(()=>f&&f());setTimeout(()=>f&&f(),150)})));tqLeft-=n};
var tqCard=async(r,t)=>{let b=t.image,w=b&&b.width||0,h=b&&b.height||0,g=r.getContext(),k=Math.max(16,Math.floor(524288/w)),S=t.source;
  if(h<=k||tqWhole||!window.ImageBitmap||!(b instanceof ImageBitmap)||!g.texStorage2D||t.format!==1023||t.type!==1009||Math.max(w,h)>r.capabilities.maxTextureSize){await tqPay(w*h*4);r.initTexture(t);return}
  await tqPay(w*k*4);let v=r.properties.get(S).__version,c=r.info.memory.textures,u=t.onUpdate;t.onUpdate=null;S.dataReady=!1;r.initTexture(t);S.dataReady=!0;
  if(v!==S.version||c!==r.info.memory.textures)for(let y=0;y<h;y+=k){let m=Math.min(k,h-y),q;y&&await tqPay(w*m*4);if(!(q=r.properties.get(t).__webglTexture))break;
    r.state.bindTexture(g.TEXTURE_2D,q);g.pixelStorei(g.UNPACK_SKIP_ROWS,y);g.texSubImage2D(g.TEXTURE_2D,0,0,y,w,m,g.RGBA,g.UNSIGNED_BYTE,b);g.pixelStorei(g.UNPACK_SKIP_ROWS,0);y+k>=h&&t.generateMipmaps&&g.generateMipmap(g.TEXTURE_2D);r.state.unbindTexture()}
  t.onUpdate=u;u&&u(t)};
'''%mb

# ---- Lamplight: 25 pictures of 2048 x 2048 and larger. Behind the loader four strips a frame, afterwards one ----
L='lamplight/js/lamplight.js'
LAMP=strips('tqFree?6.6e6:performance.now()-tqSc<200?2.2e6:4.4e6')+'''/* a picture that arrives late is laid out beside the texture that is on screen and changes places with it when it is complete. tqAll: every picture that was asked for */
var tqTx={},tqAll=[],tqSc=-1e9,tqLine=Promise.resolve(),tqUp=(t,s)=>tqLine=tqLine.catch(()=>{}).then(async()=>{let r=tqR;if(!r){t.image=s;t.needsUpdate=!0;return}let n=t.clone();n.source=new t.source.constructor(s);n.needsUpdate=!0;await tqCard(r,n);t.source=n.source;t.version++;tqV++;r.initTexture(t);n.dispose()});
addEventListener("scroll",()=>{tqSc=performance.now()},{passive:!0});
var tqSend=async L=>{for(let t of L){let i=t.image;if(!i||i.complete===!1||!i.width||!t.version||tqR.properties.get(t).__version===t.version)continue;await tqCard(tqR,t)}};
'''
s=rd(L)
if 'tqPump' in s: block(L,'/* one picture, one download, one texture on the card;','var tqSeen=',LAMP)
else: block(L,'/* a picture goes to the video card in strips','var tqSeen=',LAMP)
# three more pictures were decoded and sent by the frame that first showed them (19 to 24 ms each)
sub(L,'let i=UE.load(Cm[r]);return i.colorSpace=','let i=Ad(Cm[r],{flip:!0});return i.colorSpace=')
sub(L,'let Ie=new ri().load(Cm.deco);Ie.flipY=!1,Ie.colorSpace=Ct','let Ie=Ad(Cm.deco);Ie.colorSpace=Ct')
# the loader opens when every picture asked for so far is on the card (until 24.12 it opened as soon as the model was there: on a slow line the building stood black for 7 s, on a fast one it flashed black),
# and the reflections are taken when all of them are
sub(L,'return}fetch(r).then(s=>s.blob()).then(s=>createImageBitmap(s,','return}tqAll.push(fetch(r).then(s=>s.blob()).then(s=>createImageBitmap(s,')
sub(L,'.then(s=>tqUp(n,s)).catch(()=>mb.load(r,s=>{n.image=s.image,n.flipY=e,n.needsUpdate=!0}))};','.then(s=>tqUp(n,s)).catch(()=>mb.load(r,s=>{n.image=s.image,n.flipY=e,n.needsUpdate=!0})))};')
sub(L,'.then(()=>tqSend(tqTex(I))).catch(ft=>console.error(ft)).then(O)','.then(()=>tqSend(tqTex(I))).then(()=>tqFree?Promise.race([Promise.all(tqAll).then(()=>tqLine),new Promise(z=>setTimeout(z,25e3))]):0).catch(ft=>console.error(ft)).then(O)')
sub(L,'l("warm:start");await Promise.all(tqA);try{','l("warm:start");await Promise.all(tqA);await Promise.race([Promise.all(tqAll),new Promise(z=>setTimeout(z,2e4))]);try{')
# the shader of the pass through the window was built last of all, after the slot machine and the wheel: whoever scrolled before that stood still for 75 to 240 ms at the first window
sub(L,'tqWarm(tqQuads([ye.material]),PE,null,null).catch(()=>{})})','tqWarm(tqQuads([ye.material]),PE,null,null).catch(()=>{}),tqWarm(tqQuads([q.material]),PE,null,A.renderTarget1).catch(()=>{})})')
s=rd('lamplight/index.html'); wr('lamplight/index.html',re.sub(r'lamplight\.js\?v=\d+','lamplight.js?v=6',s))

# ---- the other projects with large pictures: two strips a frame. tqSwap is for a texture that may be on screen before its picture is there ----
HEAD='/* a picture goes to the video card in strips'
SWAP='''/* the same for a texture that may be on screen already: the picture is laid out beside it and changes places with it when it is complete */
var tqSwap=async(r,t)=>{let n=t.clone(),u=t.onUpdate;n.source=new t.source.constructor(t.image);t.version=0;n.needsUpdate=!0;await tqCard(r,n);t.source=n.source;t.version++;r.initTexture(t);n.dispose();u&&u(t)};
'''
def helper(f,before,text):
    """the helper goes in front of the line that uses it; replaced when the script runs again"""
    s=rd(f); s=re.sub(re.escape(HEAD)+r'.*?\n(?=/\*tq-end\*/\n)/\*tq-end\*/\n','',s,flags=re.S)
    assert s.count(before)==1,(f,s.count(before),before[:80]); i=s.find(before); wr(f,s[:i]+text+'/*tq-end*/\n'+s[i:])
TWO=strips('4.4e6')

B='lp/site/boom/index.html'
sub(B,'for(let t of new Set(list))t&&(await step(),r.initTexture(t))};','for(let t of new Set(list))t&&(await step(),await tqCard(r,t))};')
helper(B,'var tqUp=async(r,list,step=tqTick)=>',TWO)

U='lp/site/lucky/index.html'
sub(U,'if(n.version>0){await step();r.initTexture(n)}else n.tq.then(()=>{n.version>0&&r.initTexture(n)})};','if(n.version>0){await step();await tqCard(r,n)}else n.tq.then(()=>n.version>0&&tqSwap(r,n))};')
helper(U,'var tqUp=async(r,L,step)=>',TWO+SWAP)

V='lp/site/vera/index.html'
sub(V,'t.image=i;t.needsUpdate=!0;r.initTexture(t);if(b)','t.image=i;await tqSwap(r,t);if(b)')
helper(V,'var tqUp=async(r,t)=>{if(t.tqG)return t.tqG;',TWO+SWAP)

O='lp/site/opply/index.html'
sub(O,'await step();tqG.r.initTexture(t);t.image.close','await step();await tqCard(tqG.r,t);t.image.close')
helper(O,'var tqUp=(L,step)=>Promise.all(',TWO)

D='lp/site/domain/x/ceb20a6fdb6c.js'
sub(D,'up=up.then(tqTick).then(()=>{e.initTexture(M)})','up=up.then(tqTick).then(()=>tqCard(e,M))')
helper(D,'var tqLoad=(u,t)=>new Promise(',TWO)
sub('lp/site/domain/index.html','src="x/ceb20a6fdb6c.js"','src="x/ceb20a6fdb6c.js?v=2"')

# ---- LuckyStreak: two chip scenes share one canvas and are not equally high. Giving the drawing buffer a new size waits for everything the card still has to do: 20 to 200 ms, twice in a scroll ----
sub(U,'fit(w,h){(cv.width!==w||cv.height!==h)&&n.setSize(w,h,!1)}}})())}','''/* one drawing buffer large enough for both scenes, made before the scroll: the smaller scene is drawn into its lower part, the rest is empty and lies outside the section */
    Z:new Map,css:"",fit(t){let w=1,h=1,k;for(let[a,b]of this.Z.values())w=Math.max(w,a),h=Math.max(h,b);(cv.width!==w||cv.height!==h)&&n.setSize(w,h,!1);k="top:auto;right:auto;width:"+100*w/t.width+"%;height:"+100*h/t.height+"%";k!==this.css&&(this.css=cv.style.cssText=k)}}})())}''')
sub(U,'t.width=Math.floor(x*R),t.height=Math.floor(S*R),a.aspect=x/S,','t.width=Math.floor(x*R),t.height=Math.floor(S*R),T.Z.set(t,[t.width,t.height]),a.aspect=x/S,')
sub(U,'T.fit(t.width,t.height),c.shadow.map||','T.fit(t),c.shadow.map||')
sub(U,'q.globalCompositeOperation="copy",q.drawImage(T.cv,0,0),parked=1','q.globalCompositeOperation="copy",q.drawImage(T.cv,0,t.height-T.cv.height),parked=1')

# ---- Opply: the shared canvas changed its size in the same breath in which the last picture of the scene before it was drawn, and waited for that picture ----
sub(O,'g.on!==S&&(tqLeave(g.on),g.on=S);tqUse(S);tqFit(S);','if(g.on!==S){let o=g.on;tqLeave(o);g.on=S;if(o&&(g.w!==S.w||g.h!==S.h)){for(let k=0;k<6;k++)await tqFrame();if(g.on!==S)return}}tqUse(S);tqFit(S);')

# ---- the general page, Services: while two <video> elements are seen playing at once Chrome lowers the whole page to 30 frames a second (it takes them for a video call).
# At every change of the front object the next film started before the last one was stopped: three or four frames of 33 ms, four times on the way through the section ----
sub('index.html','function(t){t.__freeze=n!==e}','function(t){(t.__freeze=n!==e)&&!t.paused&&t.pause()}')

# ---- CloverStone, the change between light and dark: every frame of it restyles and repaints all text of the sections on screen (200 to 350 elements), 96 times in .8 s on a fast screen.
# The curve falls off quickly: after a third of the time a frame moves a colour by less than one level of 255. The same curve in 31 steps: at least 1/60 s and half a percent each ----
def stairs(x1,y1,x2,y2,n=48,least=.005):
    def f(x):
        if x<=0: return 0.
        if x>=1: return 1.
        lo,hi=0.,1.
        for _ in range(60):
            t=(lo+hi)/2
            if 3*(1-t)**2*t*x1+3*(1-t)*t*t*x2+t**3<x: lo=t
            else: hi=t
        t=(lo+hi)/2; return 3*(1-t)**2*t*y1+3*(1-t)*t*t*y2+t**3
    a=0; out=['0 0%']
    while a<n:
        b=a+1
        while b<n and f(b/n)-f(a/n)<least: b+=1
        v='1' if b>=n else ('%.4f'%f((a+b)/2/n)).lstrip('0'); out+=['%s %.4g%%'%(v,100*a/n),'%s %.4g%%'%(v,100*b/n)]; a=b
    return 'linear('+','.join(out)+')'
C='lp/site/clover/index.html'
s=rd(C); s=re.sub(r'/\*tq-stairs\*/.*?/\*tq-end\*/\n?','',s,flags=re.S)
m=re.search(r'\.tqh,main>section,footer\{color:var\(--ink\);transition:[^}]*\}',s); assert m
wr(C,s[:m.end()]+'/*tq-stairs*/@supports(transition-timing-function:linear(0,1)){body,.tqh,main>section,footer{transition-timing-function:'+stairs(.22,1,.36,1)+'}}/*tq-end*/\n'+s[m.end():])
