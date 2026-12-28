import asyncio,sys,os,time,json
from playwright.async_api import async_playwright
f=sys.argv[1]; w=int(os.environ.get('W',760)); h=int(os.environ.get('H',416))
STEPS=json.loads(sys.argv[2])
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files','--disable-background-networking'])
        pg=await b.new_page(viewport={'width':w,'height':h}); errs=[]
        pg.on('console',lambda m: errs.append(m.text[:700]) if m.type in('error','warning') and 'ReadPixels' not in m.text else None); pg.on('pageerror',lambda e: errs.append('PE '+str(e)[:900]))
        t=time.time(); await pg.goto('file://'+os.path.abspath(f)); await pg.wait_for_function('window.__ready===1',timeout=120000); print('ready %.1f'%(time.time()-t)); k=w/1512
        for i,s in enumerate(STEPS):
            op=s[0]
            if op=='wheel': await pg.mouse.move(w/2,h/2); await pg.mouse.wheel(0,s[1])
            elif op=='wait': await pg.wait_for_timeout(s[1])
            elif op=='to': await pg.evaluate(f'window.scrollTo(0,{s[1]}*__M.k)')
            elif op=='down': await pg.mouse.move(s[1]*k,s[2]*k); await pg.mouse.down()
            elif op=='move': await pg.mouse.move(s[1]*k,s[2]*k,steps=s[3] if len(s)>3 else 6)
            elif op=='up': await pg.mouse.up()
            elif op=='click': await pg.click(s[1])
            elif op=='eval': print(i,await pg.evaluate(s[1]))
            elif op=='shot': await pg.screenshot(path=s[1],type='jpeg',quality=88,timeout=200000)
        print('errs',errs[:6]); await b.close()
asyncio.run(main())
