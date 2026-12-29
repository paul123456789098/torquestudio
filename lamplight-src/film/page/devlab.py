# develops frames: light layers of a render -> finished picture, through the page's own shader (headless browser)
import sys,os,json,threading,http.server,numpy as np,subprocess
sys.path[:0]=['/home/claude/work/film','/home/claude/film']
import enc
R='/home/claude/work/film'; IN={}; OUT={}
class H(http.server.BaseHTTPRequestHandler):
    def log_message(s,*a): pass
    def do_GET(s):
        p=s.path.split('?')[0]; d=None
        if p.startswith('/in/'): d=IN.pop(p[4:],None)
        elif p=='/': d=b'<body><script type="module" src="/bake.js"></script>'
        elif os.path.exists(R+('/dev' if p=='/bake.js' else '')+p): d=open(R+('/dev' if p=='/bake.js' else '')+p,'rb').read()
        s.send_response(200 if d is not None else 404); s.send_header('Content-Type','text/html' if p=='/' else 'text/javascript' if p.endswith('.js') else 'image/avif' if p.endswith('.avif') else 'application/octet-stream'); s.end_headers(); s.wfile.write(d or b'')
    def do_POST(s): OUT[s.path[5:]]=s.rfile.read(int(s.headers['Content-Length'])); s.send_response(200); s.end_headers()
class Lab:
    def __init__(s,port=8155):
        r=subprocess.run(['npx','esbuild','src/bake.js','--bundle','--format=esm','--outfile=dev/bake.js','--log-level=warning'],cwd=R,capture_output=True,text=True); 
        if r.stderr: print(r.stderr[:3000])
        s.sv=http.server.ThreadingHTTPServer(('127.0.0.1',port),H); threading.Thread(target=s.sv.serve_forever,daemon=True).start()
        from playwright.sync_api import sync_playwright
        s.pw=sync_playwright().start(); s.b=s.pw.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']); s.g=s.b.new_page(); s.log=[]; s.g.on('console',lambda m:(s.log.append(m.text[:3000]),print('console',m.text[:3000]))); s.g.on('pageerror',lambda e:print('PAGEERROR',str(e)[:3000])); s.g.goto('http://127.0.0.1:%d/'%port); s.g.wait_for_function('window.ready',timeout=60000)
    def dev(s,n,layers,z,meta,beams=(),white=None,skin=None,out=(1920,1080),mist=0,gain=None,leak=1):
        half=lambda x:np.dstack([enc.E(x),np.ones(x.shape[:2],np.float32)]).astype(np.float16).tobytes(); h,w=layers[0][1].shape[:2]
        for k,x in layers: IN[n+'.'+k]=half(x)
        if white is not None: IN[n+'.white']=half(white)
        if skin is not None: IN[n+'.skin']=half(skin)
        IN[n+'.z']=(1/np.maximum(z,1e-3)).astype(np.float32).tobytes()
        try: e=s.g.evaluate('o=>bake(o)',dict(n=n,w=w,h=h,zw=z.shape[1],zh=z.shape[0],layers=[k for k,_ in layers],white=white is not None,skin=skin is not None,cam=meta,beams=list(beams),ow=out[0],oh=out[1],mist=mist,gain=gain or [],leak=leak))
        except Exception as x: print(str(x)[:300]); s.close(); raise SystemExit(1)
        if e: print('gl error',e)
        a=np.frombuffer(OUT.pop(n),np.float16).reshape(out[1],out[0],4)[::-1,:,:3].astype(np.float32); return a
    def close(s): s.b.close(); s.pw.stop(); s.sv.shutdown()
