# live lantern beside the path-traced one, without grading: cmp.py [station] [ref] [x0,x1,y0,y1] [out]
import sys,base64,io
from playwright.sync_api import sync_playwright
from PIL import Image
S=float(sys.argv[1]); ref=sys.argv[2]; x0,x1,y0,y1=[float(v) for v in sys.argv[3].split(',')]; out=sys.argv[4]; only=sys.argv[5] if len(sys.argv)>5 else 'x'
with sync_playwright() as p:
    b=p.chromium.launch(args=['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--test-type']); log=[]
    g=b.new_page(viewport={'width':1512,'height':827},device_scale_factor=1); g.on('console',lambda m:log.append(m.text[:900])); g.goto('http://localhost:8123/index.dev.html?ac=1&raw&only='+only); g.wait_for_function('document.documentElement.classList.contains("live")',timeout=120000)
    if only!='x': g.wait_for_function('Object.keys(__ll.P).length>=%d'%(1+len(only)),timeout=60000)
    g.wait_for_timeout(500); g.evaluate('s=>{window.__s=s; __ll.st.s=s}',S); g.wait_for_timeout(300)
    im=Image.open(io.BytesIO(base64.b64decode(g.evaluate('s=>__ll.still(s,12)',S).split(',')[1]))).convert('RGB'); [print(l) for l in log if 'GL_CLOSE' not in l][:5]; b.close()
a=Image.open(ref).convert('RGB'); W,H=im.size; c=im.crop((round(x0*W),round((1-y1)*H),round(x1*W),round((1-y0)*H))).resize(a.size,Image.LANCZOS); o=Image.new('RGB',(a.width*2+8,a.height)); o.paste(a,(0,0)); o.paste(c,(a.width+8,0)); o.save(out,quality=95); print(o.size)
