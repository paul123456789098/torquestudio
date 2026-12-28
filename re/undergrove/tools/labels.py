# draws the five labels in a headless browser and saves them as assets/label1..5.webp. run next to a static server on :8103 with the project folder as root
import asyncio,base64,os,sys; from playwright.async_api import async_playwright
P=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome'); g=await b.new_page(); g.on('console',lambda m:print(m.text)); g.on('pageerror',lambda e:print('ERR',e)); await g.goto('http://localhost:8103/tools/labels.html')
        for k in range(5):
            if len(sys.argv)>1 and str(k+1) not in sys.argv[1]: continue
            await g.evaluate(f'window.Q={.86 if k==0 else .84}'); d=await g.evaluate(f'draw({k},{4096 if k==0 else 2560})'); a=base64.b64decode(d.split(',')[1]); open(f'{P}/assets/label{k+1}.webp','wb').write(a); print(k+1,len(a)//1024,'KB')
        await b.close()
asyncio.run(main())
