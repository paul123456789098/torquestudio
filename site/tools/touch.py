# real events: mouse sun, spinning a model, keys, typing, resize
import asyncio,cv2,numpy as np,time
from playwright.async_api import async_playwright
O='/home/claude/og/out/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':1000,'height':547}); pg.on('console',lambda m:print('LOG',m.type,m.text[:600]) if m.type=='error' and '404' not in m.text else None); pg.on('pageerror',lambda e:print('ERR',str(e)[:600]))
        await pg.goto('http://127.0.0.1:8102/index.html?dev&rest=0&sh=512&nl=8')
        for _ in range(900):
            if 'full' in await pg.evaluate('document.documentElement.className'): break
            await pg.wait_for_timeout(200)
        im=[]
        async def go(x): await pg.evaluate(f"scrollTo(0,{x}*innerHeight)"); await pg.wait_for_timeout(2500)
        async def shot(t): f=O+'tt.png'; await pg.screenshot(path=f,timeout=170000); a=cv2.imread(f); cv2.putText(a,t,(12,530),0,.7,(0,0,255),2); im.append(a)
        await pg.mouse.move(60,300); await pg.wait_for_timeout(4000); await shot('sun left'); await pg.mouse.move(940,300); await pg.wait_for_timeout(4000); await shot('sun right')
        await go(13.0); print('spin',await pg.evaluate('OG.S.spin.map(q=>+q.a.toFixed(1)).join()'),'k',await pg.evaluate('OG.S.st.k'))
        await pg.mouse.move(500,330); await pg.wait_for_timeout(300); print('cls',await pg.evaluate('document.documentElement.className')); await shot('hover')
        await pg.mouse.down(); 
        for i in range(8): await pg.mouse.move(500+18*i,330); await pg.wait_for_timeout(40)
        await pg.mouse.up(); await pg.wait_for_timeout(3000); print('spun',await pg.evaluate('OG.S.spin.map(q=>+q.a.toFixed(1)).join()')); await shot('spun')
        await pg.evaluate("document.querySelectorAll('.turn')[1].focus({preventScroll:true})"); print('y',await pg.evaluate('scrollY/innerHeight')); await pg.keyboard.press('ArrowLeft'); await pg.wait_for_timeout(1500); print('keys',await pg.evaluate('OG.S.spin.map(q=>+q.a.toFixed(1)).join()'),'y',await pg.evaluate('scrollY/innerHeight'))
        await go(22.9); await shot('contact'); await pg.mouse.click(500,170); await pg.wait_for_timeout(1500); await shot('focus'); await pg.keyboard.type('a garden',delay=60); await pg.wait_for_timeout(2500); await shot('typed'); print('mail',await pg.evaluate("document.querySelector('#mail').href"))
        await pg.keyboard.press('Tab'); await pg.wait_for_timeout(600); print('focus on',await pg.evaluate('document.activeElement.id+document.activeElement.textContent.slice(0,40)'))
        await pg.set_viewport_size({'width':1180,'height':610}); await pg.wait_for_timeout(4000); print('after resize p',await pg.evaluate('scrollY/innerHeight')); a=O+'tt.png'; await pg.screenshot(path=a,timeout=170000); im.append(cv2.resize(cv2.imread(a),(1000,517))[:547])
        await pg.set_viewport_size({'width':700,'height':800}); await pg.wait_for_timeout(1500); print('narrow',await pg.evaluate('document.documentElement.className')); await pg.set_viewport_size({'width':1000,'height':547}); await pg.wait_for_timeout(2500); print('wide again',await pg.evaluate('document.documentElement.className'))
        im=[cv2.copyMakeBorder(a,0,547-a.shape[0],0,0,cv2.BORDER_CONSTANT) for a in im]
        while len(im)%3: im.append(np.zeros_like(im[0]))
        cv2.imwrite(O+'touch.jpg',np.vstack([np.hstack(im[i:i+3]) for i in range(0,len(im),3)]),[1,86]); await b.close()
asyncio.run(main())
