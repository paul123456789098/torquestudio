# shot.py outprefix w h dpr  place place ...   place: number | id+share-of-window[@json]   writes jpg files and prints what was drawn
import sys,asyncio,json,re
from playwright.async_api import async_playwright
async def main(out,w,h,dpr,P):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']); c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=dpr); pg=await c.new_page()
        pg.on('console',lambda m:print('C',m.type,m.text[:900]) if 'GPU stall' not in m.text and 'GL Driver' not in m.text else None); pg.on('pageerror',lambda e:print('ERR',str(e)[:1200]))
        await pg.goto('http://localhost:8012/site/index.html'+__import__('os').environ.get('QS',''))
        try: await pg.wait_for_function("document.title=='ready'",timeout=90000)
        except Exception as e: print('timeout',await pg.evaluate('document.documentElement.className'))
        S=await pg.evaluate('window.__film?__film.sec():{}'); 
        for i,s in enumerate(P):
            o='{}'
            if '@' in s: s,o=s.split('@',1)
            m=re.match(r'([a-z]+)([+-][\d.]+)?$',s); y=(S[m[1]]['t']+float(m[2] or 0)*h) if m and s!='max' else (1e9 if s=='max' else float(s)); mx=await pg.evaluate('document.documentElement.scrollHeight-innerHeight'); y=max(0,min(mx,round(y)))
            ok=await pg.evaluate(f'__film.sure({y},{{t:3,intro:9,foc:4,px:.5,py:.5,...{o}}})'); await pg.wait_for_timeout(420); await pg.evaluate(f'self.__hold=1;__film.set({y},{{t:3,intro:9,foc:4,px:.5,py:.5,...{o}}});__film.draw()'); await pg.screenshot(path=f'{out}{i}.jpg',type='jpeg',quality=88); await pg.evaluate('self.__hold=0'); print(s,y,ok,await pg.evaluate('JSON.stringify(__film.film.stats)'))
        await b.close()
asyncio.run(main(sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),float(sys.argv[4]),sys.argv[5:]))
