# strip.py out.jpg from to step [w h scale cols]: the whole way as small pictures, in motion, to find a bad moment
import asyncio,sys,time,cv2,numpy as np
from playwright.async_api import async_playwright
async def main():
    out,a,b,st=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]),float(sys.argv[4]); w,h,sc=(int(sys.argv[5]),int(sys.argv[6]),sys.argv[7]) if len(sys.argv)>7 else (920,481,'.42'); cols=int(sys.argv[8]) if len(sys.argv)>8 else 8; I=[]
    async with async_playwright() as p:
        B=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-background-networking','--no-proxy-server'])
        pg=await B.new_page(viewport={'width':w,'height':h}); pg.on('console',lambda m:print('LOG',m.type,m.text[:900]) if m.type in('error','warning') and 'GPU stall' not in m.text and '404' not in m.text else None); pg.on('pageerror',lambda e:print('PAGEERR',str(e)[:600])); await pg.goto('http://127.0.0.1:8110/index.html?dev')
        for _ in range(3000):
            t=await pg.title()
            if t in('ready all','fail'): break
            await pg.wait_for_timeout(250)
        print(t); await pg.evaluate('M.scale=%s'%sc); s=a; await pg.evaluate('__go(%f,1)'%a)
        while s<=b+1e-6:
            await pg.evaluate('__ride(%f,%f,2)'%(s-st*.25,s))
            for _ in range(60):
                if await pg.evaluate('E.busy+E.up.length+E.wait.length')==0: break
                await pg.evaluate('__ride(%f,%f,1)'%(s-.004,s))
            f=await pg.screenshot(type='jpeg',quality=84); i=cv2.imdecode(np.frombuffer(f,np.uint8),1); i=cv2.resize(i,(378,round(378*h/w)),interpolation=cv2.INTER_AREA); cv2.putText(i,'%.2f'%s,(5,13),0,.42,(0,0,0),3,cv2.LINE_AA); cv2.putText(i,'%.2f'%s,(5,13),0,.42,(90,255,255),1,cv2.LINE_AA); I.append(i); s+=st
        await B.close()
    while len(I)%cols: I.append(np.zeros_like(I[0]))
    cv2.imwrite(out,np.vstack([np.hstack(I[i:i+cols]) for i in range(0,len(I),cols)]),[1,86]); print(len(I))
asyncio.run(main())
