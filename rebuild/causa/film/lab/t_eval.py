import sys,http.server,threading,os,json
from playwright.sync_api import sync_playwright
os.chdir('/home/claude/f/site')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
v,js=float(sys.argv[1]),sys.argv[2:]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':1512,'height':827}); g.on('console',lambda m:print('·',m.text[:600]) if 'Driver Message' not in m.text and 'favicon' not in m.text else None); g.on('pageerror',lambda e:print('!',e)); g.goto(f'http://127.0.0.1:{port}/dev.html'); g.wait_for_function('document.documentElement.dataset.ready',timeout=60000); g.wait_for_function('document.documentElement.classList.contains("on")',timeout=60000)
    g.evaluate('v=>go(v,900)',v); g.wait_for_timeout(1500)
    for j in js: print(json.dumps(g.evaluate(j)))
    b.close()
