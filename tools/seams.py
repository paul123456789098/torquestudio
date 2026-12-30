# the picture one pixel before and after every change of scene: nothing may jump
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import asyncio, cv2, numpy as np
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=await b.new_page(viewport=dict(width=1512,height=827)); g.set_default_timeout(600000)
        g.on('pageerror',lambda e: print('E',str(e)[:600])); await g.add_init_script('window.__still=1'); await g.goto('http://localhost:8802/dist/dev.html'); await g.evaluate('app.boot'); L=await g.evaluate('({f:app.L.f.map(v=>v[0]),p:app.L.p.map(v=>v[0]),t1:app.pins.t1,vh:innerHeight,Y:app.pins.Y})'); p2,p3=L['p'][1],L['p'][2]; f1,f2,f3=L['f']; T=lambda t:p2+(f2-p2)*t
        S=[('hero start',1),('rig off',f1*.8),('flat 1',f1),('wheel hidden',f1+L['vh']*.1),('tilt',p2),('pull starts',T(.38)),('cards under',T(.38+.32*.05)),('pull ends',T(.70)),('flat 2',f2),('chase',p3),('flat 3',f3)]; O=[]
        for n,s in S:
            I=[]
            for d in (-1,1): 
                await g.evaluate('async y=>{scrollTo(0,y);for(let i=0;i<8;i++)app.flow.live(.5,scrollY,0);app.frame(0);await new Promise(r=>requestAnimationFrame(r));}',s+d); I.append(cv2.imdecode(np.frombuffer(await g.screenshot(type='png'),np.uint8),1))
            d=cv2.absdiff(I[0],I[1]).max(-1); y=await g.evaluate('scrollY'); print('%-14s s=%7.0f mean %.2f  over40 %.3f%%'%(n,y,d.mean(),(d>40).mean()*100)); O.append((n,I,d))
        w=[n for n in O if (n[2]>40).mean()>.004 or n[2].mean()>2.5]
        for i,(n,I,d) in enumerate(w[:8]): cv2.imwrite(TMP+'/seam%d.jpg'%i,np.hstack([cv2.resize(I[0],(756,413)),cv2.resize(I[1],(756,413)),cv2.applyColorMap(np.clip(cv2.resize(d,(756,413))*3.,0,255).astype(np.uint8),cv2.COLORMAP_INFERNO)])); print('look',i,n)
        await b.close()
asyncio.run(main())
