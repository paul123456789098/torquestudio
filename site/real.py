# the finished file as it lives by itself, on its own clock: go to a place, wait, take a picture
# real.py /abs/file.html W H prefix list.json [seconds]
import asyncio,sys,json
from playwright.async_api import async_playwright
F,W,H,pre,L=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],json.load(open(sys.argv[5])); SEC=float(sys.argv[6]) if len(sys.argv)>6 else 7
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']); kw=dict(viewport={'width':W,'height':H})
        if W<820: kw.update(is_mobile=True,has_touch=True)
        pg=await (await b.new_context(**kw)).new_page(); pg.on('pageerror',lambda e: print('ERR',str(e)[:300])); pg.on('console',lambda m: print('LOG',m.text[:200]) if m.type=='error' else None); await pg.goto(('file://'+F) if F.startswith('/') else F)
        for _ in range(400):
            if await pg.evaluate('window.ready||window.err||0'): break
            await pg.wait_for_timeout(100)
        await pg.evaluate('O.gate.end()'); n=0
        for s in L:
            if 'js' in s: await pg.evaluate(s['js'])
            if 'y' in s: await pg.evaluate('''v=>{const m=/^([a-z]+)([+-][0-9.]+)?$/.exec(v); O.go(m?(m[1]==='max'?1e7:O[m[1]].y0)+parseFloat(m[2]||0):+v,true)}''',str(s['y']))
            await pg.wait_for_timeout(int(1000*(s.get('t') or SEC)))
            if s.get('o'): await pg.screenshot(path=pre+s['o']+'.jpg',type='jpeg',quality=90); n+=1
        print('frames a second here',await pg.evaluate('new Promise(r=>{let n=0,t=performance.now(); const f=()=>{n++; performance.now()-t>3000?r((n/3).toFixed(1)):requestAnimationFrame(f)}; f()})')); await b.close()
asyncio.run(main())
