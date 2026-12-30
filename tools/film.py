# film.py name W H from to speed frames cols [--d=1] : the page scrolled at a steady speed (screens a second), clock stepped, only the wanted frames are drawn
import os; ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import asyncio, sys, numpy as np, cv2
from playwright.async_api import async_playwright
OUT=TMP+'/'
async def main(name,W,H,a,b,v,n,cols,d=1.,pre=1.5,tw=0):
    async with async_playwright() as p:
        br=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        g=await br.new_page(viewport=dict(width=W,height=H),device_scale_factor=d); g.set_default_timeout(900000)
        g.on('pageerror',lambda e: print('E',str(e)[:600])); await g.add_init_script('window.__still=1'); await g.goto('http://localhost:8802/dist/dev.html',wait_until='load'); await g.evaluate('app.boot')
        # settle everything that has already happened above the start
        await g.evaluate('''([a,v,pre])=>{const vh=innerHeight;for(let i=0;i<180;i++){const s=(a-pre*v*(1-i/180))*vh;scrollTo(0,Math.max(0,s));app.t+=1/60;app.pins.live(1/60,scrollY);app.flow.live(1/60,scrollY,v*vh);}}''',[a,v,pre])
        T=(b-a)/v; ims=[]
        for k in range(n):
            t0=T*k/(n-1); t1=T*(k-1)/(n-1) if k else 0
            await g.evaluate('''([a,v,t1,t0])=>{const vh=innerHeight;const N=Math.max(1,Math.round((t0-t1)*60));for(let i=1;i<=N;i++){const t=t1+(t0-t1)*i/N;scrollTo(0,(a+v*t)*vh);const dt=(t0-t1)/N;app.t+=dt;app.pins.live(dt,scrollY);app.flow.live(dt,scrollY,v*vh);}app.frame(0);}''',[a,v,t1,t0])
            f=OUT+f'{name}_{k}.jpg'; await g.screenshot(path=f,type='jpeg',quality=88); ims.append(cv2.imread(f))
        await br.close()
        w=tw or 1512//cols; h=int(w*H/W); ims=[cv2.resize(i,(w,h),interpolation=cv2.INTER_AREA) for i in ims]
        while len(ims)%cols: ims.append(np.zeros_like(ims[0]))
        cv2.imwrite(OUT+name+'.jpg',np.vstack([np.hstack(ims[i:i+cols]) for i in range(0,len(ims),cols)]),[1,88])
a=sys.argv; o=dict(x[2:].split('=') for x in a if x.startswith('--')); a=[x for x in a if not x.startswith('--')]
asyncio.run(main(a[1],int(a[2]),int(a[3]),float(a[4]),float(a[5]),float(a[6]),int(a[7]),int(a[8]),float(o.get('d',1)),float(o.get('pre',1.5)),int(o.get('tw',0))))
