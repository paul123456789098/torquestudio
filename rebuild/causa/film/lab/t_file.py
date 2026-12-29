# the finished file, opened from the disk: t_file.py file "v1,v2" out% [w h dpr]
import sys
from playwright.sync_api import sync_playwright
f,vs,out=sys.argv[1],[float(v) for v in sys.argv[2].split(',')],sys.argv[3]; w,h,d=(int(sys.argv[4]),int(sys.argv[5]),float(sys.argv[6])) if len(sys.argv)>6 else (1512,827,1)
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':w,'height':h},device_scale_factor=d); g.on('console',lambda m:print('·',m.type,m.text[:300]) if 'Driver Message' not in m.text else None); g.on('pageerror',lambda e:print('!',e)); g.on('request',lambda r:print('>',r.url[:120]) if not r.url.startswith(('data:','blob:','file:')) else None); g.goto('file://'+f); g.wait_for_function('document.documentElement.dataset.ready',timeout=60000); g.wait_for_function('document.documentElement.classList.contains("on")',timeout=60000)
    print('height',g.evaluate('document.documentElement.scrollHeight'))
    for i,v in enumerate(vs): g.evaluate('v=>scrollTo({top:v*innerHeight/100,behavior:"instant"})',v); g.wait_for_timeout(5000); g.screenshot(path=out.replace('%','%02d'%i),type='jpeg',quality=90,timeout=180000)
    b.close()
