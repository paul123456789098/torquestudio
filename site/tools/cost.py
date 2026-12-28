import asyncio,json
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(channel='chrome',args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); pg=await b.new_page(viewport={'width':640,'height':350}); await pg.goto('http://127.0.0.1:8102/index.html?dev&rest=0&freeze&sh=256')
        for _ in range(900):
            if 'full' in await pg.evaluate('document.documentElement.className'): break
            await pg.wait_for_timeout(200)
        r=await pg.evaluate("""async()=>{ const g=document.querySelector('#gl').getContext('webgl2'); let tr=0,dc=0,up=0; const de=g.drawElements.bind(g),di=g.drawArraysInstanced.bind(g),da=g.drawArrays.bind(g); g.drawElements=(m,n,t,o)=>{tr+=n/3;dc++;de(m,n,t,o)}; g.drawArraysInstanced=(m,f,n,k)=>{tr+=n/3*k;dc++;di(m,f,n,k)}; g.drawArrays=(m,f,n)=>{dc++;da(m,f,n)}; const out=[]; for(const p of [0,.5,1,1.8,2.9,3.6,5,5.6,6.6,7.6,8.6,9.6,10.6,11.2,11.6,12.4,13,14,15,17,18.4,19.2,21,22.4,22.9]){ scrollTo(0,p*innerHeight); await new Promise(r=>setTimeout(r,30)); const S=OG.S; S.p=scrollY/innerHeight; const run=(d)=>{ const st=OG.state(S.p+d,S.m,S); S.two=st.sec==='work'&&st.list.length===1; S.st=st; OG.render(st); return st; }; run(0);run(0.0005);run(.001);run(.0015);run(.002); tr=dc=0; const st=run(.0025); const a=[Math.round(tr/1000),dc]; tr=dc=0; run(.0025);run(.0025);run(.0025);run(.0025); tr=dc=0; run(.0025); out.push([p,st.list.map(q=>q.z).join('+'),'moving ktri/draws',...a,'still',Math.round(tr/1000),dc]); } return out; }""")
        for q in r: print(*q)
        await b.close()
asyncio.run(main())
