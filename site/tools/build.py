# one html file: page, fonts, code and every asset in parts that arrive in the order they are needed
import json,base64,subprocess,io,os,sys,re
from PIL import Image
R='/home/claude/og/site/'; S=R+'src/'; ST='/home/claude/og/out/stills/'; EX='.png'
if not os.path.isdir(ST): ST=R+'stills/'; EX='.webp'        # a fresh clone has the compact copies
OUT=sys.argv[1] if len(sys.argv)>1 else R+'dist/obra-gris.html'; os.makedirs(os.path.dirname(OUT),exist_ok=True)
b=open(R+'dev/assets.bin','rb').read(); n=int.from_bytes(b[:4],'little'); ix=json.loads(b[4:4+n]); D=b[4+n:]
TX={3:('earth','lime','rust','pine'),4:('ply','plaster')}; Z={'a1':1,'a2':2,'z1':3,'z2':4,'z3':5,'z4':6,'z5':7,'z6':8,'b1':9,'m1':9,'m2':9,'m3':9,'b2':10,'b3':11,'m4':12,'m5':12,'m6':12}
def part(k):
    p=k.split(':')
    if k in('atlas','sky','trunk','leaves','det'): return 1
    if p[0]=='t': return next((i for i,t in TX.items() if p[1] in t),1)
    if p[0]=='still': return 0
    return Z[p[1]]
def webp(f,q,size=None):
    im=Image.open(f).convert('RGB'); im=im.resize(size,Image.LANCZOS) if size else im; o=io.BytesIO(); im.save(o,'WEBP',quality=q,method=6); return o.getvalue()
parts=[bytearray() for _ in range(13)]; idx={}
def put(k,data,meta):
    c=part(k); p=parts[c]; p+=b'\0'*((-len(p))%4); idx[k]={**meta,'o':len(p),'n':len(data),'c':c}; p+=data
for f in sorted(os.listdir(ST)):
    if f.endswith(EX) and f!='poster'+EX: put('still:'+f[:-len(EX)],webp(ST+f,64,(1000,750)),{})
for k,e in ix.items():
    if isinstance(e,dict) and 'o' in e and 'n' in e: put(k,D[e['o']:e['o']+e['n']],{a:v for a,v in e.items() if a not in('o','n')})
    else: idx[k]=e
raw=sum(map(len,parts)); print('parts KB',[len(p)//1024 for p in parts],'raw MB',round(raw/1e6,2))
subprocess.check_call('npx esbuild src/app.js --bundle --minify --target=es2022 --legal-comments=none --outfile=/tmp/og_app.js --log-level=warning',shell=True,cwd=R)
subprocess.check_call('npx esbuild src/page.css --minify --outfile=/tmp/og_page.css --log-level=warning',shell=True,cwd=R)
js=open('/tmp/og_app.js',encoding='utf8').read().replace('</script','<\\/script'); css=open('/tmp/og_page.css',encoding='utf8').read()
# shader sources: spaces only, line breaks stay
b64=lambda x:base64.b64encode(bytes(x)).decode()
fonts=''.join('@font-face{font-family:"%s";font-weight:%s;font-display:block;src:url(data:font/woff2;base64,%s) format("woff2")}'%(n_,w,b64(open(R+'dev/'+f,'rb').read())) for n_,w,f in (('Special Gothic','400 700','sg.woff2'),('Special Gothic Expanded One','400','sge.woff2')))
poster=webp(ST+'poster'+EX,84); print('poster KB',len(poster)//1024,'fonts KB',len(fonts)//1024,'js KB',len(js)//1024,'css KB',len(css)//1024)
page=open(S+'page.html',encoding='utf8').read().replace('<!--STILL-->','<img alt="" src="data:image/webp;base64,'+b64(poster)+'">')
desc='Obra Gris: an architecture firm brand concept by Torque Studio, a design subscription studio in Barcelona. A building made of sunlight and openings: every headline is a hole in the concrete, and the sun writes it. Fictional brand, real design work.'
title='Obra Gris · Architecture Firm brand concept by Torque Studio'
icon="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%23787f88'/%3E%3Cpath d='M9 8h14l3 16H12z' fill='%23f3dcb8'/%3E%3C/svg%3E"
head=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#8a9099">
<title>{title}</title>
<meta name="description" content="{desc}">
<meta name="robots" content="index, follow, max-image-preview:large">
<meta property="og:type" content="website"><meta property="og:site_name" content="Torque Studio"><meta property="og:title" content="{title}"><meta property="og:description" content="{desc}"><meta property="og:url" content="https://torquestudio.es/obra-gris.html"><meta property="og:image" content="https://torquestudio.es/og-work-architecture-firm.jpg"><meta property="og:image:width" content="1200"><meta property="og:image:height" content="630">
<meta name="twitter:card" content="summary_large_image"><meta name="twitter:title" content="{title}"><meta name="twitter:description" content="{desc}"><meta name="twitter:image" content="https://torquestudio.es/og-work-architecture-firm.jpg">
<link rel="icon" href="{icon}">
<style>{fonts}{css}</style>
</head>
<body>
'''
strip='''<script>if(window.top===window.self){var b=document.createElement('div');b.className='tqc-bar';b.setAttribute('role','note');b.innerHTML='<p><b>Concept by Torque Studio</b> – a fictional brand created to show our work.</p><a href="/#architecture-firm" data-torque-back>← Back to Torque</a>';document.body.prepend(b);(function(){function s(){document.documentElement.style.setProperty('--tqc-h',b.offsetHeight+'px')}s();addEventListener('resize',s)})()}</script>
'''
loader='''<script>(function(){var W={},R={},P=function(i){return W[i]||(W[i]=new Promise(function(r){R[i]=r}))};window.__p=function(i){P(i);var e=document.getElementById('p'+i),s=e.textContent;e.remove();var d=Uint8Array.fromBase64?Promise.resolve(Uint8Array.fromBase64(s).buffer):fetch('data:application/octet-stream;base64,'+s).then(function(r){return r.arrayBuffer()});R[i](d)};window.__src=function(){return Promise.resolve({ix:JSON.parse(document.getElementById('ix').textContent),part:P})}})()</script>
'''
out=[head,strip,page,'\n<script type="application/json" id="ix">',json.dumps(idx,separators=(',',':'),ensure_ascii=True),'</script>\n',loader,'<script>',js,'</script>\n']
for i in [1,2,3,4,5,6,7,8,9,10,11,12,0] if '--stills-last' in sys.argv else [0,1,2,3,4,5,6,7,8,9,10,11,12]: out.append(f'<script type="text/plain" id="p{i}">{b64(parts[i])}</script><script>__p({i})</script>\n')
out.append('</body>\n</html>\n'); h=''.join(out); open(OUT,'w',encoding='utf8').write(h); print('FILE',OUT,round(len(h.encode())/1e6,2),'MB'); assert '\u2014' not in page+strip, 'long dash'
