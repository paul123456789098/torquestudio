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
    return '''/* a picture goes to the video card in strips of 2 MB, a few of them a frame. Sent whole, one of 2048 x 2048 is more than the browser's transfer buffer holds and the page stands still until the card has taken it: 30 to 60 ms on a fast laptop, up to 200 when the card is busy. In strips the same pixels take 7 ms in all, 1 ms a strip */
var tqLeft=0,tqCap=0,tqGate=null,tqPay=async n=>{for(;!tqCap||tqLeft<n&&tqLeft!==tqCap;)await(tqGate||(tqGate=new Promise(z=>{let f=()=>{f&&(f=null,tqGate=null,tqLeft=tqCap=%s,z())};requestAnimationFrame(()=>f&&f());setTimeout(()=>f&&f(),150)})));tqLeft-=n};
var tqCard=async(r,t)=>{let b=t.image,w=b&&b.width||0,h=b&&b.height||0,g=r.getContext(),k=Math.max(16,Math.floor(524288/w)),S=t.source;
  if(h<=k||!window.ImageBitmap||!(b instanceof ImageBitmap)||!g.texStorage2D||t.format!==1023||t.type!==1009||Math.max(w,h)>r.capabilities.maxTextureSize){await tqPay(w*h*4);r.initTexture(t);return}
  await tqPay(w*k*4);let v=r.properties.get(S).__version,c=r.info.memory.textures,u=t.onUpdate;t.onUpdate=null;S.dataReady=!1;r.initTexture(t);S.dataReady=!0;
  if(v!==S.version||c!==r.info.memory.textures)for(let y=0;y<h;y+=k){let m=Math.min(k,h-y),q;y&&await tqPay(w*m*4);if(!(q=r.properties.get(t).__webglTexture))break;
    r.state.bindTexture(g.TEXTURE_2D,q);g.pixelStorei(g.UNPACK_SKIP_ROWS,y);g.texSubImage2D(g.TEXTURE_2D,0,0,y,w,m,g.RGBA,g.UNSIGNED_BYTE,b);g.pixelStorei(g.UNPACK_SKIP_ROWS,0);y+k>=h&&t.generateMipmaps&&g.generateMipmap(g.TEXTURE_2D);r.state.unbindTexture()}
  t.onUpdate=u;u&&u(t)};
'''%mb

# ---- Lamplight: 25 pictures of 2048 x 2048 and larger. Behind the loader four strips a frame, afterwards one ----
L='lamplight/js/lamplight.js'
LAMP=strips('tqFree?6.6e6:2.2e6')+'''/* a picture that arrives late is laid out beside the texture that is on screen and changes places with it when it is complete */
var tqTx={},tqLine=Promise.resolve(),tqUp=(t,s)=>tqLine=tqLine.catch(()=>{}).then(async()=>{let r=tqR;if(!r){t.image=s;t.needsUpdate=!0;return}let n=t.clone();n.source=new t.source.constructor(s);n.needsUpdate=!0;await tqCard(r,n);t.source=n.source;t.version++;tqV++;r.initTexture(t);n.dispose()});
var tqSend=async L=>{for(let t of L){let i=t.image;if(!i||i.complete===!1||!i.width||!t.version||tqR.properties.get(t).__version===t.version)continue;await tqCard(tqR,t)}};
'''
s=rd(L)
if 'tqPump' in s: block(L,'/* one picture, one download, one texture on the card;','var tqSeen=',LAMP)
else: block(L,'/* a picture goes to the video card in strips','var tqSeen=',LAMP)
# three more pictures were decoded and sent by the frame that first showed them (19 to 24 ms each)
sub(L,'let i=UE.load(Cm[r]);return i.colorSpace=','let i=Ad(Cm[r],{flip:!0});return i.colorSpace=')
sub(L,'let Ie=new ri().load(Cm.deco);Ie.flipY=!1,Ie.colorSpace=Ct','let Ie=Ad(Cm.deco);Ie.colorSpace=Ct')
# the shader of the pass through the window was built last of all, after the slot machine and the wheel: whoever scrolled before that stood still for 75 to 240 ms at the first window
sub(L,'tqWarm(tqQuads([ye.material]),PE,null,null).catch(()=>{})})','tqWarm(tqQuads([ye.material]),PE,null,null).catch(()=>{}),tqWarm(tqQuads([q.material]),PE,null,A.renderTarget1).catch(()=>{})})')
s=rd('lamplight/index.html'); wr('lamplight/index.html',re.sub(r'lamplight\.js\?v=\d+','lamplight.js?v=5',s))
