import http.server,threading,os,json
from playwright.sync_api import sync_playwright
os.chdir('/home/claude/f/site')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':390,'height':844}); g.goto(f'http://127.0.0.1:{port}/dev_pt.html'); g.wait_for_function('document.documentElement.dataset.ready',timeout=60000)
    r=g.evaluate("(()=>{const o={};for(const[n,k]of [['avenue',36.6],['domino',22],['bowl',8],['sun',16],['sun',59],['gates',12],['gates',44],['sand',16],['sand',36],['dusk',7],['dusk',18],['dusk',29],['dusk',37],['dusk',45],['dusk',59],['dusk',65],['dusk',71],['dusk',77],['dusk',83],['dusk',93],['dusk',107],['final',4],['final',8]])o[n+':'+k]=+F.vhOf(n,k).toFixed(1);for(const k in Z)o['Z.'+k]=Z[k];o.len=document.documentElement.scrollHeight/8.44-100;return o})()"); print(json.dumps(r)); open('/home/claude/f/places.json','w').write(json.dumps(r)); b.close()
