# the still picture that opens the page against the live one that replaces it
import asyncio,cv2,numpy as np
from playwright.async_api import async_playwright
O='/home/claude/og/out/'; F='/home/claude/og/site/dist/obra-gris.html'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        for (W,H) in ((1512,827),(1280,680)):
            pg=await b.new_page(viewport={'width':W,'height':H}); await pg.goto('file://'+F+'?rest=6',wait_until='commit'); await pg.wait_for_selector('#still *',state='attached'); await pg.wait_for_timeout(500); print('class',repr(await pg.evaluate('document.documentElement.className'))); await pg.screenshot(path=O+'sa.png',timeout=170000)
            for _ in range(900):
                if 'live' in await pg.evaluate('document.documentElement.className'): break
                await pg.wait_for_timeout(100)
            await pg.wait_for_timeout(9000); await pg.screenshot(path=O+'sb.png',timeout=170000); a,c=cv2.imread(O+'sa.png'),cv2.imread(O+'sb.png'); d=cv2.absdiff(a,c); g=cv2.GaussianBlur(d,(0,0),2).max(2); print(W,H,'mean',round(float(d.mean()),2),'blurred max',int(g.max()),'share over 12:',round(float((g>12).mean()),4)); cv2.imwrite(O+f'swap_{W}.png',np.vstack([a,c,cv2.applyColorMap(np.clip(g*6,0,255).astype(np.uint8),cv2.COLORMAP_INFERNO)])); await pg.close()
        await b.close()
asyncio.run(main())
