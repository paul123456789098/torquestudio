# phone.py out.mp4 [fps] : the page on a phone, scrolled by a calm thumb, frame by frame
import asyncio,sys,io,subprocess,math
from playwright.async_api import async_playwright
OUT=sys.argv[1]; FPS=float(sys.argv[2]) if len(sys.argv)>2 else 30
ez=lambda t:t*t*t*(t*(t*6-15)+10)
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader']); c=await b.new_context(viewport={'width':390,'height':780},device_scale_factor=2,is_mobile=True,has_touch=True); pg=await c.new_page(); pg.on('pageerror',lambda e:print('ERR',str(e)[:400]))
        await pg.goto('http://localhost:8012/site/index.html'); await pg.wait_for_function("document.title=='ready'",timeout=90000); S=await pg.evaluate('__film.sec()'); mx=await pg.evaluate('document.documentElement.scrollHeight-innerHeight'); vh=780; T=lambda k,a=0:S[k]['t']+a*vh
        # place, seconds to get there, seconds to stay
        P=[(0,0,1.7),(T('about',.02),1.5,.7),(T('about')+S['about']['h']-vh*1.05,1.7,.4),(T('value',-.18),1.3,.9),(T('value')+S['value']['h']-vh,1.7,.3)]
        h=S['process']['h']-vh; P+=[(S['process']['t']+h*.10,1.2,.2),(S['process']['t']+h*.98,9.0,.9)]
        h=S['industries']['h']-vh; P+=[(S['industries']['t']+h*.25,1.5,.6),(S['industries']['t']+h*.5,1.0,.6),(S['industries']['t']+h*.75,1.0,.6),(S['industries']['t']+h*1.0,1.0,.7)]
        P+=[(T('services',.1),1.2,.5),(S['services']['t']+S['services']['h']-vh*1.1,1.4,.2)]; h=S['cases']['h']-vh; P+=[(S['cases']['t']+h*(i/5),1.0,.55) for i in range(0,6)]
        P+=[(T('team',.05),1.2,.6),(T('blog',-.05),2.0,.5),(T('contact',-.02),1.4,1.0),(mx,1.7,1.6)]
        Y=[]; y=0
        for q,go,stay in P:
            q=max(0,min(mx,q)); n=int(round(go*FPS)); Y+=[y+(q-y)*ez((i+1)/n) for i in range(n)]; y=q; Y+=[y]*int(round(stay*FPS))
        print(len(Y),'frames',round(len(Y)/FPS,1),'s',flush=True); ff=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-','-vf','scale=780:1560:flags=lanczos,format=yuv420p','-c:v','libx264','-preset','slow','-crf','19','-movflags','+faststart',OUT],stdin=subprocess.PIPE)
        foc=.2; vel=0; t=0; py=0
        await pg.evaluate('self.__hold=1')
        for i,y in enumerate(Y):
            dt=1/FPS; t+=dt; tg=4 if t>.45 else .2
            for _ in range(4): a=(tg-foc)*5.2*5.2-2*.82*5.2*vel; vel+=a*dt/4; foc+=vel*dt/4
            o='{t:%.4f,intro:9,foc:%.4f,vy:%.1f}'%(t,foc,(y-py)*FPS); py=y
            for k in range(60):
                await pg.evaluate(f'__film.set({y:.2f},{o});__film.draw()')
                if await pg.evaluate('__film.exact()&&__film.film.idle'): break
                await pg.wait_for_timeout(12)
            await pg.evaluate(f'__film.set({y:.2f},{o});__film.draw()'); ff.stdin.write(await pg.screenshot(type='jpeg',quality=93))
            if i%60==0: print(i,round(y),flush=True)
        ff.stdin.close(); ff.wait(); await b.close()
asyncio.run(main())
