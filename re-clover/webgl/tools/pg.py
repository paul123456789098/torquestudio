# pg.py outprefix w h dpr samples  s1 s2 ... ; s may be number or id+offset(vh) e.g. about+0.5
import sys,asyncio,json
from playwright.async_api import async_playwright
async def main(out,w,h,dpr,n,ss):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']); c=await b.new_context(viewport={'width':w,'height':h},device_scale_factor=dpr); pg=await c.new_page()
        pg.on('console',lambda m:print('C',m.type,m.text[:900]) if 'GPU stall' not in m.text and 'GL Driver' not in m.text else None); pg.on('pageerror',lambda e:print('ERR',str(e)[:900]))
        q=''
        await pg.goto('http://localhost:8011/site/index.html?test'+q)
        try: await pg.wait_for_function("document.title=='ready'",timeout=240000)
        except Exception as e: print('timeout'); await b.close(); return
        S=await pg.evaluate('__sec()')
        for i,s in enumerate(ss):
            o='{}'
            if '@' in s: s,o=s.split('@',1)
            if s=='max': y=S['max']
            elif s[0].isalpha(): k,_,f=s.replace('+-','-').replace('-','+-').partition('+'); y=S['sec'][k]['t']+float(f or 0)*S['VH']
            else: y=float(s)
            y=max(0,min(S['max'],round(y))); await pg.evaluate(f'scrollTo(0,{y})'); await pg.wait_for_timeout(120)
            r=await pg.evaluate(f'__draw({y},{n},{o})'); await pg.wait_for_timeout(450); print(s,y,r); await pg.screenshot(path=f'{out}{i}.jpg',type='jpeg',quality=88)
        if '--st' in sys.argv: open('/tmp/st.json','w').write(json.dumps(await pg.evaluate('(()=>{const s=__st();return {g:s.G,p:s.p}})()')))
        if '--info' in sys.argv: print(json.dumps({k:[round(v['t']),round(v['h'])] for k,v in S['sec'].items()}))
        await b.close()
a=[x for x in sys.argv[1:] if not x.startswith('--')]
asyncio.run(main(a[0],int(a[1]),int(a[2]),float(a[3]),int(a[4]),a[5:]))
