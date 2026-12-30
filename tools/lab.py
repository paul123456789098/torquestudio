# lab.py top | ground | shot name w h  -> uses headless Chromium with software WebGL
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True); os.makedirs(ROOT+'/bakes/page',exist_ok=True)
import asyncio, sys, base64, json, os, math, cv2, numpy as np
from playwright.async_api import async_playwright
OUT=TMP; WEB=ROOT+'/web'
def save(u,p): open(p,'wb').write(base64.b64decode(u.split(',')[1]))
def cam(e=22,D=1.86,t=(0,-.155,.085),f=42): e=math.radians(e); return dict(p=[0,-D*math.cos(e),.05+D*math.sin(e)],t=list(t),f=f)
async def main(cmd,a):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        g=await b.new_page(); g.set_default_timeout(600000)
        g.on('console',lambda m: print('C',m.type,m.text[:1500]) if m.type!='debug' else None); g.on('pageerror',lambda e: print('E',str(e)[:800]))
        await g.goto('http://localhost:8802/lab.html'); await g.evaluate('boot()')
        if cmd=='top':
            save(await g.evaluate('top_(1024,550,1)'),ROOT+'/bakes/page/top.png'); a=cv2.imread(ROOT+'/bakes/page/top.png'); cv2.imwrite(WEB+'/data/tex/top.webp',a,[cv2.IMWRITE_WEBP_QUALITY,88])
            save(await g.evaluate("top_(512,808,3)"),OUT+'/stat3.png'); save(await g.evaluate("top_(512,808,2)"),OUT+'/stat2.png'); a=cv2.imread(OUT+'/stat3.png'); c=cv2.imread(OUT+'/stat2.png')
            y,x=np.mgrid[0:512,0:512]; r=np.hypot(x-255.5,y-255.5)/512*808; m=np.clip((273-r)/2+.5,0,1)[...,None]; o=(a*(1-m)+c*m).astype(np.uint8); cv2.imwrite(WEB+'/data/tex/stat.webp',o,[cv2.IMWRITE_WEBP_QUALITY,90]); cv2.imwrite(ROOT+'/bakes/page/stat.png',o)
        if cmd=='ground':
            save(await g.evaluate('ground_(1024,1412,-.66,-1.2,.66,.62)'),OUT+'/ground.png'); a=cv2.imread(OUT+'/ground.png',cv2.IMREAD_UNCHANGED); cv2.imwrite(WEB+'/data/tex/ground.webp',a[...,:3],[cv2.IMWRITE_WEBP_QUALITY,88])
        if cmd=='shot':
            n,w,h=a[0],int(a[1]),int(a[2]); o=json.loads(a[3]) if len(a)>3 else {}
            save(await g.evaluate('([w,h,c,b,r,o])=>shot(w,h,c,b,r,o)',[w,h,o.get('cam') or cam(),o.get('ball',[-.236,-.250,.1291]),o.get('rot',0),o]),OUT+f'/{n}.png'); im=cv2.imread(OUT+f'/{n}.png'); cv2.imwrite(OUT+f'/{n}.png',im[::-1])
        await b.close()
asyncio.run(main(sys.argv[1],sys.argv[2:]))
