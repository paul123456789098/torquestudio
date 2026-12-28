# the picture shown before the live one is ready: the same first screen, without the document
import asyncio,cv2,os
from playwright.async_api import async_playwright
async def main():
    async with async_playwright() as p:
        b=await p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files','--disable-background-networking'])
        pg=await b.new_page(viewport={'width':2000,'height':1100},device_scale_factor=1.5); await pg.add_init_script('window.__hold=1;window.__k=1'); await pg.goto('file:///home/claude/w/app/dist/dev.html'); await pg.wait_for_function('window.__ready===1',timeout=120000)
        await pg.add_style_tag(content='main{visibility:hidden!important}main *{visibility:hidden!important}'); await pg.evaluate('__settle(0,20)'); await pg.screenshot(path='/home/claude/w/first.png',timeout=280000); await b.close()
asyncio.run(main()); a=cv2.imread('/home/claude/w/first.png'); print(a.shape); cv2.imwrite('/home/claude/w/app/assets/first.webp',a,[cv2.IMWRITE_WEBP_QUALITY,80]); print(os.path.getsize('/home/claude/w/app/assets/first.webp')//1024,'KB')
