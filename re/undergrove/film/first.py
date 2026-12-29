# first.py : the first moment as a still picture for the time before the film is there: no words, no grain, no floating lights
import asyncio,io,json; from PIL import Image; import pillow_avif; from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); c=await b.new_context(viewport=dict(width=1600,height=900),device_scale_factor=1); g=await c.new_page(); g.on('pageerror',lambda e:print('ERR',str(e)[:900]))
        async def js(route):
            r=await route.fetch(); x=await r.text(); a="amp: 0.03 *"; print('grain',x.count(a)); x=x.replace(a,"amp: 0 *"); await route.fulfill(response=r,body=x)
        async def thin(route):
            r=await route.fetch(); j=await r.json(); j['live']={k:[] for k in j['live']}; await route.fulfill(response=r,json=j)
        await g.route('**/dev/main.js*',js); await g.route('**/pk/film.json*',thin); await g.goto('http://127.0.0.1:8140/dev/index.html'); await g.wait_for_function("window.FILMDBG&&document.documentElement.classList.contains('on')",timeout=60000); await g.add_style_tag(content='#stage,.nav,.tq-bar,.tq-end,.foot,#first{opacity:0!important}'); await g.wait_for_timeout(9000)
        await g.evaluate("()=>new Promise(r=>{ FILMDBG.wake(4); requestAnimationFrame(()=>requestAnimationFrame(()=>requestAnimationFrame(r))); })"); im=Image.open(io.BytesIO(await g.screenshot(type='png'))).convert('RGB'); await b.close()
    im.save('rv/first.png'); 
    for q in (38,46,54): f=io.BytesIO(); im.save(f,'AVIF',quality=q,speed=3); print(q,len(f.getvalue())//1024,'KB'); 
    f=io.BytesIO(); im.save('page/first.avif',quality=44,speed=2); print('saved',im.size)
asyncio.run(main())
