import asyncio,sys,os,time,random
from playwright.async_api import async_playwright
f=sys.argv[1]; w=int(os.environ.get('W',760)); h=int(os.environ.get('H',416)); T=float(os.environ.get('T',150))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--disable-background-networking'])
        pg=await b.new_page(viewport={'width':w,'height':h}); errs=[]; req=[]
        pg.on('console',lambda m: errs.append((m.type,m.text[:300])) if 'ReadPixels' not in m.text else None); pg.on('pageerror',lambda e: errs.append(('PE',str(e)[:900]))); pg.on('request',lambda r: req.append(r.url[:90]) if not r.url.startswith('data:') and not r.url.startswith('blob:') else None)
        await pg.goto('file://'+os.path.abspath(f)); await pg.wait_for_function('window.__ready===1',timeout=120000)
        t=time.time(); random.seed(int(os.environ.get('SEED',4))); n=0
        while time.time()-t<T:
            r=random.random()
            if r<.55: await pg.mouse.move(random.random()*w,random.random()*h); await pg.mouse.wheel(0,random.choice([120,300,700,1500,-200,-900]))
            elif r<.65: await pg.keyboard.press(random.choice(['PageDown','PageUp','Space','End','Home','ArrowDown']))
            elif r<.8:
                x,y=random.random()*w,random.random()*h; await pg.mouse.move(x,y); await pg.mouse.down(); await pg.mouse.move(x+random.uniform(-200,200),y+random.uniform(-60,60),steps=4); await pg.mouse.up()
            elif r<.86: await pg.set_viewport_size({'width':random.choice([w,w+140,w-90]),'height':random.choice([h,h+60])})
            else: await pg.wait_for_timeout(random.randint(100,1500))
            n+=1; await pg.wait_for_timeout(random.randint(20,500))
        print('actions',n,'scroll',await pg.evaluate('[scrollY,document.documentElement.scrollHeight]')); print('requests',req); print('messages',errs[:10]); await b.close()
asyncio.run(main())
