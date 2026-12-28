# page screenshots at given scroll positions: python3 dev/pg.py prefix "query" y1 y2 ... [--w 1512 --h 827 --n 6]
import asyncio,sys,argparse
from playwright.async_api import async_playwright
a=argparse.ArgumentParser(); a.add_argument('pre'); a.add_argument('q'); a.add_argument('y',nargs='*',type=float); a.add_argument('--w',type=int,default=1512); a.add_argument('--h',type=int,default=827); a.add_argument('--n',type=int,default=6); a.add_argument('--js',default=''); a.add_argument('--el',default=''); a.add_argument('--d',type=float,default=1); A=a.parse_args()
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        pg=await b.new_page(viewport={'width':A.w,'height':A.h},device_scale_factor=A.d); logs=[]
        pg.on('console',lambda m:logs.append(m.text[:1200])); pg.on('pageerror',lambda e:logs.append('ERR '+str(e)[:1500]))
        await pg.add_init_script("window.__raf=window.requestAnimationFrame;window.requestAnimationFrame=f=>0")
        await pg.goto('http://127.0.0.1:8802/web/src/index.html?shot=1&d='+str(A.d)+'&'+A.q)
        try: await pg.wait_for_function('window.READY',timeout=240000,polling=200)
        except Exception as ex: logs.append('TIMEOUT')
        for y in (A.y or [0]):
            y0=await pg.evaluate(f"document.querySelector('#{A.el}').getBoundingClientRect().top+scrollY") if A.el else 0
            n0=int(y); y=y+y0; await pg.evaluate(f"window.scrollTo(0,{y})"); y=await pg.evaluate('scrollY')
            t=await pg.evaluate(f"(()=>{{const t=performance.now(); {A.js}; APP.renderAt({y},{A.n}); return [Math.round(performance.now()-t),APP.tris]}})()")
            await pg.screenshot(path=f"{A.pre}_{n0}.jpg",type='jpeg',quality=90,timeout=120000); print(n0,int(y),t)
        for l in logs[:8]:
            if 'ReadPixels' not in l: print('LOG',l)
        await b.close()
asyncio.run(main())
