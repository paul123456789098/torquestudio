# pictures taken from the page itself: the poster for the first moment and the stills for phones
import asyncio,sys,os,cv2,io,json
from PIL import Image
from playwright.async_api import async_playwright
O='/home/claude/og/out/stills/'; os.makedirs(O,exist_ok=True); W,H=1200,827
S={'hero':(0,.47),'trib':(1.02,.40),'z1':(3.75,.5),'z2':(5.45,.42),'z3':(6.45,.42),'z4':(9.75,.45),'z5':(10.95,.52),'z6':(11.45,.45),'m1':(12.35,.365),'m2':(13.55,.365),'m3':(14.5,.365),'m4':(15.45,.365),'m5':(16.4,.365),'m6':(17.35,.365),'y1':(19.3,.45),'y3':(20.2,.45),'y10':(21.36,.464),'last':(22.4,.5)}
async def main(only):
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        async def page(w,h,d):
            pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=d); await pg.goto('http://127.0.0.1:8102/index.html?dev&rest=0&freeze&sh=1536')
            for _ in range(1500):
                if 'full' in await pg.evaluate('document.documentElement.className'): break
                await pg.wait_for_timeout(200)
            return pg
        async def shoot(pg,x,n):
            await pg.evaluate(f"(async()=>{{ scrollTo(0,{x}*innerHeight); await new Promise(r=>setTimeout(r,40)); const S=OG.S,E=OG.E; S.p=scrollY/innerHeight; const st=OG.state(S.p,[0,0],S); S.st=st; S.two=st.sec==='work'&&st.list.length===1; OG.dom(st); E.s=1; OG.render(st); for(let i=0;i<9;i++){{ OG.render(st); if(i>6&&E.settled) break; }} }})()")
            h=lambda b_,i:(lambda f,r:r)(0,0)
            for i in range(1,n+1):
                await pg.evaluate(f"(()=>{{ const hal=(b,i)=>{{ let f=1,r=0; while(i>0){{ f/=b; r+=f*(i%b); i=Math.floor(i/b); }} return r; }}; const E=OG.E; if({i}===1) E.acc=0; OG.render(OG.S.st,{{acc:1,jx:hal(2,{i})-.5,jy:hal(3,{i})-.5}}); }})()")
            d=await pg.evaluate("document.querySelector('#gl').toDataURL('image/png')"); import base64; import numpy as np; return cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),1)[...,:3]
        if not only or 'poster' in only:
            pg=await page(1985,827,1.5); a=await shoot(pg,0,12); cv2.imwrite(O+'poster.png',a); print('poster',a.shape); await pg.close()
        names=[k for k in S if not only or k in only]
        if names:
            pg=await page(1512,827,1)
            for k in names:
                x,c=S[k]; a=await shoot(pg,x,10); h=a.shape[0]; w=int(h*4/3); x0=int((a.shape[1]-w)*min(1,max(0,(c*a.shape[1]-w/2)/(a.shape[1]-w)))); cv2.imwrite(O+k+'.png',a[:,x0:x0+w]); print(k,x)
            await pg.close()
        await b.close()
asyncio.run(main(sys.argv[1:]))
