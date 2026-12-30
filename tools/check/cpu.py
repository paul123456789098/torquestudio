# main-thread time of one frame at several places, graphics excluded
import asyncio, sys, json
from playwright.async_api import async_playwright
async def main(url):
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=await b.new_page(viewport=dict(width=900,height=490)); g.set_default_timeout(900000)
        await g.add_init_script('window.__still=1'); await g.goto(url,wait_until='load'); await g.evaluate('app.boot'); o={}
        for y in [0,.4,1.65,2.75,3.76,6.05,7.7,8.9,10.9,14.3,15.3,18.3]:
            o[y]=await g.evaluate('''async y=>{scrollTo(0,y*app.L.vh);for(let i=0;i<6;i++)app.flow.live(.5,scrollY,0);app.frame(0);const gl=app.G.gl,px=new Uint8Array(4);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);const T=[];for(let k=0;k<7;k++){const t=performance.now();app.S.step(.008);app.pins.live(.008,scrollY);app.flow.live(.008,scrollY,0);app.frame(0);T.push(performance.now()-t);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);}T.sort((a,b)=>a-b);return +T[1].toFixed(2)}''',y)
        print(json.dumps(o)); await b.close()
asyncio.run(main(sys.argv[1]))
