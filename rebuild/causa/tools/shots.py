import asyncio,sys,os,time
from playwright.async_api import async_playwright
f,out,ys=sys.argv[1],sys.argv[2],[float(y) for y in sys.argv[3].split(',')]; w=int(os.environ.get('W',1512)); h=int(os.environ.get('H',827)); n=int(os.environ.get('N',3)); dsf=float(os.environ.get('DSF','1')); js=os.environ.get('JS','')
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files','--disable-background-networking'])
        pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=dsf); errs=[]
        pg.on('console',lambda m: errs.append(m.text[:900]) if m.type in('error','warning') and 'ReadPixels' not in m.text else None); pg.on('pageerror',lambda e: errs.append('PE '+str(e)[:800]))
        await pg.add_init_script('window.__hold=1'); await pg.goto('file://'+os.path.abspath(f))
        try: await pg.wait_for_function('window.__ready===1',timeout=120000)
        except Exception as e: print('NOT READY',errs[:6]); await b.close(); return
        if os.environ.get('SEC'): print(await pg.evaluate('Object.fromEntries(Object.entries(__sec).map(([k,v])=>[k,Math.round(v.top)]))'))
        for i,y in enumerate(ys):
            if os.environ.get('PRE'): await pg.evaluate(os.environ['PRE'])
            await pg.evaluate(f'__settle({y},{n})'); 
            if js: print(await pg.evaluate(js))
            await pg.evaluate('new Promise(r=>{const t=performance.now();const f=()=>performance.now()-t<800?requestAnimationFrame(f):r();f()})'); await pg.screenshot(path=f'{out}{i:02d}.jpg',type='jpeg',quality=90,timeout=280000)
        print('errs',errs[:5]); await b.close()
asyncio.run(main())
