import asyncio,sys,time
from playwright.async_api import async_playwright
# shot.py out.jpg w h scale s[:mx:my] ...   several stops go to one sheet
async def main():
    out,w,h,sc=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; ss=sys.argv[5:]; ims=[]
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-background-networking','--no-proxy-server'])
        pg=await b.new_page(viewport={'width':w,'height':h}); pg.on('console',lambda m:print('LOG',m.type,m.text[:1500]) if m.type in('error','warning') and 'GPU stall' not in m.text else None); pg.on('pageerror',lambda e:print('PAGEERR',str(e)[:600]))
        t=time.time(); await pg.goto('http://127.0.0.1:8110/index.html?dev'); want='ready all' if any(float(s.split(':')[0])>2.6 for s in ss) else 'ready'
        for _ in range(1600):
            ti=await pg.title()
            if ti.startswith(want) or ti=='fail': break
            await pg.wait_for_timeout(250)
        print(ti,'%.0fs'%(time.time()-t)); await pg.evaluate('M.scale=%s'%sc)
        for i,s in enumerate(ss):
            q=(s.split(':')+['0','0'])[:3]; t=time.time(); r=await pg.evaluate('__go(%s,3,%s,%s)'%tuple(q)); f='/tmp/s%d.jpg'%i; await pg.screenshot(path=f,type='jpeg',quality=92); ims.append(f); print(s,r,'%.1fs'%(time.time()-t))
        await b.close()
    import cv2,numpy as np; a=[cv2.imread(f) for f in ims]; n=1 if len(a)==1 else 2 if len(a)<7 else 3
    while len(a)%n: a.append(np.zeros_like(a[0]))
    cv2.imwrite(out,np.vstack([np.hstack(a[i:i+n]) for i in range(0,len(a),n)]),[1,88])
asyncio.run(main())
