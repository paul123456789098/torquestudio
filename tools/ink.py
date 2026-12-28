# is every printed word lit with its own ink, at any window size?
import asyncio
from playwright.async_api import async_playwright
JS='''()=>{const bad=[];for(const n in app.prints){const P=app.prints[n],im=P.ink.image,q=im.getContext('2d'),D=q.getImageData(0,0,im.width,im.height).data,a=im.width,b=im.height;for(const o of P.list){if(o.path)continue;let hit=0,all=0;const x0=o.x,x1=o.r,y0=o.y+o.h*.18,y1=o.y+o.h*.92;for(let y=y0;y<=y1;y+=2)for(let x=x0;x<=x1;x+=4){const u=x/P.w*a-.5,v=y/P.h*b-.5,i=Math.floor(u),j=Math.floor(v),fx=u-i,fy=v-j,g=(X,Y)=>D[(Math.min(b-1,Math.max(0,Y))*a+Math.min(a-1,Math.max(0,X)))*4]/255;const k=(g(i,j)*(1-fx)+g(i+1,j)*fx)*(1-fy)+(g(i,j+1)*(1-fx)+g(i+1,j+1)*fx)*fy;all++;if((k>=.5)!==!!o.cream)hit++;}if(hit/all>.004)bad.push([n,o.s.slice(0,26),o.cream?'cream':'gold',+(hit/all).toFixed(3)]);}}return bad;}'''
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        for W,H in ((1512,827),(1440,810),(1280,680),(1134,620),(1000,640),(1728,1000),(1920,970),(1366,768)):
            g=await b.new_page(viewport=dict(width=W,height=H)); g.set_default_timeout(300000); await g.add_init_script('window.__still=1'); await g.goto('http://localhost:8802/dist/dev.html'); await g.evaluate('app.boot'); r=await g.evaluate(JS); print(W,H,len(r),r[:12]); await g.close()
        await b.close()
asyncio.run(main())
