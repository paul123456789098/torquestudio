# is the poster the same picture as the live frame?
import os; ROOT=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); TMP=os.environ.get('OUT',ROOT+'/out'); os.makedirs(TMP,exist_ok=True)
import asyncio, cv2, numpy as np
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox']); g=await b.new_page(viewport=dict(width=1512,height=827),device_scale_factor=2); g.set_default_timeout(600000)
        await g.route('**/*.js',lambda r:r.abort()); await g.add_init_script('window.__asset=()=>new Promise(()=>{})'); await g.goto('http://localhost:8802/dist/dev.html'); await g.wait_for_timeout(1500); a=cv2.imdecode(np.frombuffer(await g.screenshot(type='jpeg',quality=92),np.uint8),1); cv2.imwrite(TMP+'/pp.jpg',a); await b.close()
    c=cv2.imread(TMP+'/hq0.jpg'); print(a.shape,c.shape); d=cv2.absdiff(a,c); print('mean',d.mean(),'p99',np.percentile(d,99),'max',d.max()); cv2.imwrite(TMP+'/pd2.jpg',np.vstack([cv2.resize(a,(1512,827)),np.clip(cv2.resize(d,(1512,827)).astype(int)*6,0,255).astype(np.uint8)]))
asyncio.run(main())
