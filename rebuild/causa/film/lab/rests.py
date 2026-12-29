import sys,http.server,threading,os,json
from playwright.sync_api import sync_playwright
os.chdir('/home/claude/f/site')
class Q(http.server.SimpleHTTPRequestHandler):
    def log_message(s,*a): pass
srv=http.server.ThreadingHTTPServer(('127.0.0.1',0),Q); threading.Thread(target=srv.serve_forever,daemon=True).start(); port=srv.server_address[1]
f=sys.argv[1]
with sync_playwright() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); g=b.new_page(viewport={'width':1512,'height':827},device_scale_factor=1); g.goto(f'http://127.0.0.1:{port}/{f}'); g.wait_for_function('document.documentElement.dataset.ready',timeout=60000)
    r=g.evaluate('''()=>{const o={};const nm=p=>{const q=F.pair(p),s=R.F[q.i].s;return s.name+':'+(p-F.place(s.name,0)).toFixed(1).replace('.0','')}; for(let v=0;v<3780;v+=2){const p=F.where(v),r=F.rest(p),k=nm(r); (o[k]=o[k]||{a:v,b:v,from:nm(p),pull:0}); o[k].b=v; o[k].to=nm(p); o[k].pull=Math.max(o[k].pull,Math.abs(r-p)) } return o}''')
    json.dump(r,open('/home/claude/f/r/rests.json','w'))
    for k,v in r.items(): print(k,v['a'],v['b'],v['from'],v['to'],round(v['pull'],1))
    b.close()
