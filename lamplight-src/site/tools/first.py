# the picture that stands on the first screen until the live one is ready: wide and tall
import sys,base64,io,json
from playwright.sync_api import sync_playwright
from PIL import Image
q=int(sys.argv[1]) if len(sys.argv)>1 else 62
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--test-type'])
    for name,w,h,d in (('first',1627,827,2),('first_tall',414,860,2)):
        g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=d); g.goto('http://localhost:8123/index.dev.html?ac=1&only=x&nofirst'); g.wait_for_function('document.documentElement.classList.contains("live")',timeout=120000); g.wait_for_timeout(1200)
        s=g.evaluate('__ll.still(0,16)'); im=Image.open(io.BytesIO(base64.b64decode(s.split(',')[1]))).convert('RGB'); im.save('/tmp/pv/%s.png'%name); im.save('raw/%s.avif'%name,quality=q,speed=3); import os; print(name,im.size,os.path.getsize('raw/%s.avif'%name)//1024,'KB'); print(g.evaluate('document.querySelector(".a0").style.cssText'))
        g.close()
    b.close()
