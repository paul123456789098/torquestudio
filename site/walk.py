# the whole page on one sheet: walk.py W H D out.jpg cols cellwidth
import asyncio,sys,io
from PIL import Image
from playwright.async_api import async_playwright
W,H,D,out,C,CW=int(sys.argv[1]),int(sys.argv[2]),float(sys.argv[3]),sys.argv[4],int(sys.argv[5]),int(sys.argv[6]); CALM=len(sys.argv)>7 and sys.argv[7]=='calm'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-gl=angle','--use-angle=swiftshader','--no-sandbox','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); kw=dict(viewport={'width':W,'height':H},device_scale_factor=D)
        if W<1000 and H>W: kw.update(is_mobile=True,has_touch=True)
        if CALM: kw.update(reduced_motion='reduce')
        pg=await (await b.new_context(**kw)).new_page(); pg.on('pageerror',lambda e: print('ERR',str(e)[:300])); await pg.goto('http://localhost:8130/site/dev.html?manual')
        for _ in range(400):
            if await pg.evaluate('window.ready||window.err||0'): break
            await pg.wait_for_timeout(100)
        await pg.evaluate('()=>{window.T=0; window.step=(n,dt)=>{for(let i=0;i<n;i++){T+=dt*1000; O.tick(T)}}; O.gate.end(); O.st.lv=0; O.st.pace=()=>{}}')
        P=await pg.evaluate('''()=>{const g=O.gate,T=g.T,d=O.drop,U=d.T,f=O.face,t=O.twin,k=O.keep,a=O.fall,l=O.list,e=O.end,mx=document.documentElement.scrollHeight-innerHeight; const L=[['gate',0],['gate',T.v*.55],['gate',T.v],['gate',T.c],['gate',T.first],['gate',T.first+T.step*1.5],['gate',T.first+T.step*3],['gate',T.last],['drop',U.r*.55],['drop',U.h-5],['drop',U.h+(U.i-U.h)*.28],['drop',U.h+(U.i-U.h)*.5],['drop',U.i],['drop',(U.i+U.e)/2],['face',f.len*.5],['face',f.len],['twin',-innerHeight*.1],['twin',t.len||0],['keep',-innerHeight*.12],['keep',innerHeight*.3],['fall',a.len*.2],['fall',a.len*.6],['fall',a.len],['list',0],['end',0]].map(([n,v])=>[n+'+'+Math.round(v),Math.min(O[n].y0+v,mx)]); L.push(['max',mx]); return L}''')
        I=[]
        for n,y in P:
            await pg.evaluate('async y=>{O.S.mx=innerWidth*.6;O.S.my=innerHeight*.5;O.go(y,true);for(let i=0;i<8;i++){step(1,.05);await new Promise(r=>setTimeout(r,30))}}',y); await pg.wait_for_timeout(50); I.append(Image.open(io.BytesIO(await pg.screenshot())).convert('RGB'))
        ch=round(CW*H/W); R=(len(I)+C-1)//C; o=Image.new('RGB',(C*(CW+8)-8,R*(ch+8)-8),(255,0,90))
        for i,im in enumerate(I): o.paste(im.resize((CW,ch),Image.LANCZOS),((i%C)*(CW+8),(i//C)*(ch+8)))
        o.save(out,quality=88); print(o.size,' '.join(n for n,_ in P)); await b.close()
asyncio.run(main())
