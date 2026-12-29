# films a pass through the page: pass.py W H D out.mp4 path.json [fps] [url]
# path: list of [seconds, "section+offset"|null, mx, my, js]   the pointer and the page glide between the points
import asyncio,sys,json,subprocess,time
from playwright.async_api import async_playwright
W,H,D=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]); out=sys.argv[4]; P=json.load(open(sys.argv[5])); FPS=int(sys.argv[6]) if len(sys.argv)>6 else 30; URL=sys.argv[7] if len(sys.argv)>7 else 'http://localhost:8130/site/dev.html?manual'; PH=W<820
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--autoplay-policy=no-user-gesture-required']); kw=dict(viewport={'width':W,'height':H},device_scale_factor=D)
        if PH: kw.update(is_mobile=True,has_touch=True)
        pg=await (await b.new_context(**kw)).new_page(); pg.on('pageerror',lambda e: print('ERR',str(e)[:300])); await pg.goto(URL)
        for _ in range(400):
            if await pg.evaluate('window.ready||window.err||0'): break
            await pg.wait_for_timeout(100)
        w,h=int(W*D)//2*2,int(H*D)//2*2; ff=subprocess.Popen(['ffmpeg','-v','error','-y','-f','image2pipe','-c:v','mjpeg','-r',str(FPS),'-i','-','-vf',f'scale={w}:{h}','-c:v','libx264','-preset','slow','-crf','17','-pix_fmt','yuv420p','-movflags','+faststart',out],stdin=subprocess.PIPE)
        await pg.evaluate('()=>{window.T=0; window.step=(n,dt)=>{for(let i=0;i<n;i++){T+=dt*1000; O.tick(T)}}; window.Y=v=>{const m=/^([a-z]+)([+-][0-9.]+)?$/.exec(v); return m?(m[1]==="max"?document.documentElement.scrollHeight-innerHeight:O[m[1]].y0)+parseFloat(m[2]||0):+v}}')
        t0=time.time(); n=0; cur=0.; held=False; real=False; mx,my=W*.7,H*.45; await pg.evaluate('O.go(0,true);step(4,.03)')
        for sec,y,tx,ty,*js in P:
            if js and js[0] in('down','up'):      # the hand takes hold of something, or lets go
                await pg.mouse.move(mx,my); await (pg.mouse.down() if js[0]=='down' else pg.mouse.up()); held=js[0]=='down'
            elif js and js[0] in('real','unreal'): real=js[0]=='real'
            elif js and js[0]: await pg.evaluate(js[0])
            a=cur; z=await pg.evaluate('v=>Y(v)',str(y)) if y is not None else cur; x0,y0=mx,my; N=max(1,int(sec*FPS))
            for i in range(N):
                u=(i+1)/N; e=u*u*(3-2*u) if (len(js)<2 or js[1]!='lin') else u; cur=a+(z-a)*e; 
                if tx is not None and tx>=0: mx=x0+(tx-x0)*(u*u*(3-2*u)); my=y0+(ty-y0)*(u*u*(3-2*u))
                if held or real: await pg.mouse.move(mx,my)
                await pg.evaluate('([y,x,m,o,dt])=>{O.S.mx=x;O.S.my=m;O.S.over=o;O.S.touch=!o; if(y!==null) O.go(y); step(1,dt)}',[cur if y is not None else None,mx,my,not PH and not (tx is not None and tx<0),1/FPS]); await pg.wait_for_timeout(12); ff.stdin.write(await pg.screenshot(type='jpeg',quality=93)); n+=1
        ff.stdin.close(); ff.wait(); await b.close(); print(out,n,'frames',round(time.time()-t0),'s')
asyncio.run(main())
