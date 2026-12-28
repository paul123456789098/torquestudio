# the page's own words over a frame: transparent picture of the interface
import sys
from playwright.sync_api import sync_playwright
W,H,out=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; mob=len(sys.argv)>4
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); c=b.new_context(viewport={'width':W,'height':H},device_scale_factor=2,is_mobile=mob,has_touch=mob); g=c.new_page(); g.goto('http://localhost:8110/page.html?still=0&n=1&it=1',wait_until='load'); g.wait_for_timeout(3000)
    g.add_style_tag(content='#gl,#poster{display:none!important}html,body{background:transparent!important}'); g.wait_for_timeout(300); g.screenshot(path=out,omit_background=True); b.close()
