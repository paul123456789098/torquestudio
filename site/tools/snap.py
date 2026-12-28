# screenshots of the page at given scroll positions (in screens). usage: snap.py out_prefix w h p1,p2,... [query] [cols]
import asyncio,sys,os,cv2,numpy as np,time
from playwright.async_api import async_playwright
pre,w,h,ps=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4]; q=sys.argv[5] if len(sys.argv)>5 else 'sh=1024'; cols=int(sys.argv[6]) if len(sys.argv)>6 else 2; O='/home/claude/og/out/'
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        import os; pg=await b.new_page(viewport={'width':w,'height':h},device_scale_factor=float(os.environ.get('DPR','1'))); pg.on('console',lambda m:print('LOG',m.text[:900]) if m.type in('error','warning') and 'GPU stall' not in m.text and '404' not in m.text else None); pg.on('pageerror',lambda e:print('ERR',str(e)[:500]))
        t=time.time(); await pg.goto(f'http://127.0.0.1:8102/index.html?dev&rest=0&freeze&{q}')
        for _ in range(900):
            c=await pg.evaluate('document.documentElement.className')
            if 'full' in c or 'plain' in c: break
            await pg.wait_for_timeout(200)
        print('loaded',c,round(time.time()-t,1),'s'); im=[]
        print(await pg.evaluate('JSON.stringify(OG.P0)'))
        for i,x in enumerate(ps.split(',')):
            t=time.time(); await pg.evaluate(f"(async()=>{{ const y=({x})*innerHeight; scrollTo(0,y); await new Promise(r=>setTimeout(r,60)); const S=OG.S; S.p=scrollY/innerHeight; const st=OG.state(S.p,S.m,S); S.two=st.sec==='work'&&st.list.length===1; S.st=st; OG.dom(st); for(let k=0;k<9;k++){{ OG.render(st); if(k>0&&OG.E.settled) break; }} const H=(b,i)=>{{ let f=1,r=0; while(i>0){{ f/=b; r+=f*(i%b); i=Math.floor(i/b); }} return r; }}; const R={os.environ.get('REST','0')}; OG.E.acc=0; for(let i=1;i<=R;i++) OG.render(st,{{acc:1,jx:H(2,i)-.5,jy:H(3,i)-.5}}); }})()"); await pg.wait_for_timeout(150); f=f'{O}{pre}_{i}.png'; await pg.screenshot(path=f,timeout=170000); im.append(cv2.imread(f)); print(i,x,round(time.time()-t,1),'s')
        while len(im)%cols: im.append(np.zeros_like(im[0]))
        r=[np.hstack(im[k:k+cols]) for k in range(0,len(im),cols)]; cv2.imwrite(f'{O}{pre}.jpg',np.vstack(r),[1,88]); await b.close()
asyncio.run(main())
