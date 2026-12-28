# solid black patches along the whole walk. usage: black.py from,to,step [min_area_px]
import asyncio,cv2,numpy as np,sys,base64
from playwright.async_api import async_playwright
O='/home/claude/og/out/'; a0,a1,st=[float(v) for v in sys.argv[1].split(',')]; MA=int(sys.argv[2]) if len(sys.argv)>2 else 40
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':1008,'height':551}); pg.on('console',lambda m:print('LOG',m.text[:400]) if m.type=='error' and '404' not in m.text else None); await pg.goto('http://127.0.0.1:8102/index.html?dev&rest=0&freeze&sh=256&nl=4')
        for _ in range(900):
            if 'full' in await pg.evaluate('document.documentElement.className'): break
            await pg.wait_for_timeout(200)
        pics=[]
        for x in np.arange(a0,a1+1e-6,st):
            d=await pg.evaluate(f"(()=>{{ const S=OG.S; S.p={x:.4f}; const st=OG.state({x:.4f},[0,0],S); S.two=st.sec==='work'&&st.list.length===1; for(let k=0;k<3;k++) OG.render(st); return document.querySelector('#gl').toDataURL('image/png'); }})()"); a=cv2.imdecode(np.frombuffer(base64.b64decode(d.split(',')[1]),np.uint8),1)
            T=(a.max(2)<=9).astype(np.uint8); n,l,s,c=cv2.connectedComponentsWithStats(T,connectivity=4); L=sorted([tuple(int(v) for v in s[i]) for i in range(1,n) if s[i][4]>=MA],key=lambda t:-t[4])
            if L:
                print(f'{x:.2f}',len(L),L[:4]); q=a.copy()
                for (X,Y,W,H,A) in L[:6]: cv2.rectangle(q,(X-3,Y-3),(X+W+2,Y+H+2),(0,0,255),1)
                cv2.putText(q,f'{x:.2f}',(8,30),0,.9,(0,255,0),2); pics.append(q)
        print('frames with black',len(pics)); pics=pics[::max(1,len(pics)//24)][:24]
        while len(pics)%4: pics.append(np.zeros_like(pics[0]))
        if pics: cv2.imwrite(O+'black.jpg',np.vstack([np.hstack(pics[i:i+4]) for i in range(0,len(pics),4)]),[1,88])
        await b.close()
asyncio.run(main())
