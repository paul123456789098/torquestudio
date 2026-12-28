import asyncio,sys
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); pg=await b.new_page(viewport={'width':1512,'height':int(sys.argv[3])}); await pg.goto(sys.argv[1]); await pg.wait_for_timeout(900); await pg.screenshot(path=sys.argv[2],type='jpeg',quality=86); await b.close()
asyncio.run(main())
