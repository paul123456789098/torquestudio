import sys,http.server,threading,os
from playwright.sync_api import sync_playwright
os.chdir('/home/claude/f/site')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':1512,'height':827}); g.on('pageerror',lambda e:print('!',e)); g.add_init_script('delete window.VideoDecoder'); g.goto(f'http://127.0.0.1:{port}/dev.html'); g.wait_for_timeout(1500); g.screenshot(path='/home/claude/f/r/plain.jpg',type='jpeg',quality=80,full_page=True); print(g.evaluate('[document.documentElement.className,document.documentElement.scrollHeight]')); b.close()
