import asyncio,sys
from playwright.async_api import async_playwright
async def m():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']); c=await b.new_context(viewport={'width':1512,'height':827},device_scale_factor=2); pg=await c.new_page()
        pg.on('pageerror',lambda e:print('ERR',str(e)[:600]))
        await pg.goto('http://localhost:8011/site/index.html?test'); await pg.wait_for_function("document.title=='ready'",timeout=240000); S=await pg.evaluate('__sec()'); t=lambda k,f:S['sec'][k]['t']+f*S['VH']
        for n,y in [('hero',0),('val0',t('value',-.35)),('val',t('value',.1)),('stone',t('process',.6)),('agate',t('process',2.2)),('lift',t('process',3)),('ind1',t('industries',.3)),('case',t('cases',.4)),('hop',t('cases',1.2)),('team',t('team',.4)),('cont',t('contact',.3)),('foot',S['max'])]: print(n.ljust(6),await pg.evaluate(f'__prof({y})'))
        await b.close()
asyncio.run(m())
