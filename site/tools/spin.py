import asyncio,cv2,numpy as np
from playwright.async_api import async_playwright
O='/home/claude/og/out/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':1000,'height':547}); pg.on('console',lambda m:print('LOG',m.type,m.text[:600]) if m.type=='error' and '404' not in m.text else None); pg.on('pageerror',lambda e:print('ERR',str(e)[:600]))
        await pg.goto('http://127.0.0.1:8102/index.html?dev&rest=0&sh=768&nl=8')
        for _ in range(900):
            if 'full' in await pg.evaluate('document.documentElement.className'): break
            await pg.wait_for_timeout(200)
        im=[]
        async def go(x): await pg.evaluate(f"scrollTo(0,{x}*innerHeight)"); await pg.wait_for_timeout(2500)
        async def shot(t): f=O+'tt.png'; await pg.screenshot(path=f,timeout=170000); a=cv2.imread(f); cv2.putText(a,t,(12,530),0,.7,(0,0,255),2); im.append(a)
        print('stops',await pg.evaluate("(()=>{ const r=[]; for(let k=0;k<6;k++){ let best=9,bp=0; for(let p=OG.P0.work;p<=OG.P0.workEnd;p+=.005){ const s=OG.state(p,[0,0],OG.S); if(Math.abs(s.k-k)<best-1e-6){ best=Math.abs(s.k-k); bp=p; } } r.push(bp.toFixed(3)); } return r.join() })()"))
        for i,x in enumerate((13.55,15.4)):
            await go(x); print('k',await pg.evaluate('OG.S.st.k')); await pg.mouse.move(520,300); await pg.wait_for_timeout(600); print('cls',await pg.evaluate('document.documentElement.className')); await shot('at rest')
            await pg.mouse.down()
            for j in range(10): await pg.mouse.move(520+22*j,300); await pg.wait_for_timeout(50)
            await pg.mouse.up(); print('v',await pg.evaluate('OG.S.spin.map(q=>+q.v.toFixed(0)).join()')); await pg.wait_for_timeout(4000); print('spun',await pg.evaluate('OG.S.spin.map(q=>+q.a.toFixed(1)).join()')); await shot('after a push')
            await pg.evaluate(f"document.querySelectorAll('.turn')[{1 if i==0 else 3}].focus({{preventScroll:true}})"); await pg.keyboard.press('ArrowLeft'); await pg.wait_for_timeout(2500); print('keys',await pg.evaluate('OG.S.spin.map(q=>+q.a.toFixed(1)).join()'),'y',await pg.evaluate('scrollY/innerHeight')); await shot('key')
        await pg.set_viewport_size({'width':700,'height':800}); await pg.wait_for_timeout(1500); print('narrow',await pg.evaluate('document.documentElement.className')); await pg.screenshot(path=O+'narrow.png',full_page=False); await pg.set_viewport_size({'width':1000,'height':547}); await pg.wait_for_timeout(2500); print('wide again',await pg.evaluate('document.documentElement.className'),await pg.evaluate('scrollY/innerHeight')); await shot('wide again')
        while len(im)%3: im.append(np.zeros_like(im[0]))
        cv2.imwrite(O+'touch.jpg',np.vstack([np.hstack(im[i:i+3]) for i in range(0,len(im),3)]),[1,86]); await b.close()
asyncio.run(main())
