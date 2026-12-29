import sys,http.server,threading,os,json
from playwright.sync_api import sync_playwright
os.chdir('/home/claude/f/site')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':1512,'height':827}); g.on('pageerror',lambda e:print('!',e)); g.goto(f'http://127.0.0.1:{port}/dev.html'); g.wait_for_function('document.documentElement.classList.contains("on")',timeout=60000); g.wait_for_timeout(3000)
    q=lambda s:json.dumps(g.evaluate(s))
    d=g.evaluate('(()=>{const m=L.disc,p=L.point(...m);return [p[0]*L.w,p[1]*L.h]})()'); print('disc at',d,q('st.X'))
    g.mouse.move(d[0]+60,d[1]+60); g.wait_for_timeout(400); print('cursor',q('document.documentElement.className'))
    g.mouse.down(); 
    for i in range(12): g.mouse.move(d[0]+60+i*28,d[1]+60); g.wait_for_timeout(120)
    print('held',q('[st.hand,st.X,st.Xt]')); g.mouse.up(); g.wait_for_timeout(1500); print('after',q('[st.hand,st.X,S.y]'))
    g.evaluate('go(200,900)'); g.wait_for_timeout(6000); print('orbit zone',q('[F.inZone("orbit",S.y/(innerHeight/100)),F.where(S.y/(innerHeight/100))]'))
    g.mouse.move(700,400); g.mouse.down()
    for i in range(10): g.mouse.move(700+i*40,400); g.wait_for_timeout(120)
    print('orb',q('[st.hand,st.orb]')); g.screenshot(path='/home/claude/f/r/orb.jpg',type='jpeg',quality=88); g.mouse.up(); g.wait_for_timeout(800); print('after',q('[st.hand,st.orb]'))
    b.close()
