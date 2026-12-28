import asyncio,cv2,numpy as np
from playwright.async_api import async_playwright
O='/home/claude/og/out/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome'); cx=await b.new_context(viewport={'width':390,'height':844},device_scale_factor=2,is_mobile=True,has_touch=True); pg=await cx.new_page(); pg.on('console',lambda m:print('LOG',m.type,m.text[:300])); pg.on('pageerror',lambda e:print('ERR',str(e)[:400])); await pg.goto('file:///home/claude/og/site/dist/obra-gris.html'); await pg.evaluate("Promise.all([...document.images].map(i=>i.decode().catch(e=>console.log('bad',i.src))))"); await pg.wait_for_timeout(1500); print(await pg.evaluate('document.documentElement.className'),await pg.evaluate('[document.documentElement.scrollWidth,document.documentElement.scrollHeight].join()')); await pg.screenshot(path=O+'ph.png',full_page=True); a=cv2.imread(O+'ph.png'); print(a.shape); a=cv2.resize(a,None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); n=7; h=int(np.ceil(a.shape[0]/n)); c=[a[i*h:(i+1)*h] for i in range(n)]; c=[cv2.copyMakeBorder(x,0,h-x.shape[0],0,8,cv2.BORDER_CONSTANT,value=(255,255,255)) for x in c]; cv2.imwrite(O+'ph.jpg',np.hstack(c),[1,86]); await b.close()
asyncio.run(main())
