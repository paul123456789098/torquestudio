# pm.py prefix w h dpr samples s1 s2 ... : phone screenshots at scroll positions (id+vh or number)
import sys,asyncio,json
from playwright.async_api import async_playwright
async def main(out,w,h,dpr,n,ss):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']); c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=dpr,is_mobile=True,has_touch=True); pg=await c.new_page()
        pg.on('console',lambda m:print('C',m.type,m.text[:900]) if 'GPU stall' not in m.text and 'GL Driver' not in m.text and '404' not in m.text else None); pg.on('pageerror',lambda e:print('ERR',str(e)[:900]))
        sv=[x for x in sys.argv if x.startswith('--svh=')]
        if sv: # what a phone browser shows while its bars are open
            q=float(sv[0][6:])
            async def rt(route):
                r=await route.fetch(); t=await r.text(); import re as _r
                t=_r.sub(r'(\d+)svh',lambda m_:f'{float(m_.group(1))*q/100}px',t); await route.fulfill(response=r,body=t)
            await pg.route('**/index.html*',rt)
        await pg.goto('http://localhost:8011/site/index.html?test')
        try: await pg.wait_for_function("document.title=='ready'",timeout=240000)
        except Exception as e: print('timeout'); await b.close(); return
        S=await pg.evaluate('__sec()')
        if ss and ss[0]=='all':
            k=int(ss[1]); ss=[str(int(i*S['max']/(k-1))) for i in range(k)]
        for i,s in enumerate(ss):
            o='{}'
            if '@' in s: s,o=s.split('@',1)
            if s=='max': y=S['max']
            elif s[0].isalpha(): k,_,f=s.replace('+-','-').replace('-','+-').partition('+'); y=S['sec'][k]['t']+float(f or 0)*S['VH']
            else: y=float(s)
            y=max(0,min(S['max'],round(y))); await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(100)
            r=await pg.evaluate(f'__draw({y},{n},{o})'); await pg.wait_for_timeout(300); print(s,y,r); await pg.screenshot(path=f'{out}{i}.jpg',type='jpeg',quality=88)
        if '--info' in sys.argv: print('VH',S['VH'],'max',S['max'],json.dumps({k:[round(v['t']),round(v['h'])] for k,v in S['sec'].items()})); print(json.dumps({k:[round(v['x']),round(v['y']),round(v['w']),round(v['h'])] for k,v in S['an'].items() if 'x' in v}))
        print('width',await pg.evaluate('document.documentElement.scrollWidth')); await b.close()
a=[x for x in sys.argv[1:] if not x.startswith('--')]
asyncio.run(main(a[0],int(a[1]),int(a[2]),float(a[3]),int(a[4]),a[5:]))
