# the file exactly as it is handed over: opened from disk, scrolled with a real wheel
import asyncio,sys,os
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-background-networking'])
        pg=await b.new_page(viewport={'width':1512,'height':827}); errs=[]; req=[]
        pg.on('console',lambda m: errs.append((m.type,m.text[:200]))); pg.on('pageerror',lambda e: errs.append(('PE',str(e)[:400]))); pg.on('request',lambda r: req.append(r.url[:80]) if r.url[:5] not in('data:','blob:') else None)
        await pg.goto('file://'+os.path.abspath(sys.argv[1])); await pg.wait_for_function('window.__ready===1',timeout=120000); await pg.wait_for_timeout(9000); await pg.screenshot(path='/home/claude/w/shots/r00.jpg',type='jpeg',quality=88,timeout=200000)
        for i,y in enumerate((300,1500,4100,7300,10000,12000,15700,19750)):
            cur=await pg.evaluate('scrollY'); d=y-cur; n=max(1,round(d/700))
            for _ in range(n): await pg.mouse.move(700,60); await pg.mouse.wheel(0,d/n); await pg.wait_for_timeout(60)
            await pg.wait_for_timeout(9000); await pg.screenshot(path=f'/home/claude/w/shots/r{i+1:02d}.jpg',type='jpeg',quality=88,timeout=200000)
        print('scroll',await pg.evaluate('[scrollY,document.documentElement.scrollHeight-innerHeight]')); print(req,errs); await b.close()
asyncio.run(main())
