# one html file: page, fonts, code and every frame in parts that arrive in the order they are needed
import json,base64,subprocess,io,os,sys
from PIL import Image
R='/home/claude/og/film/web/'; OUT=sys.argv[1] if len(sys.argv)>1 else R+'dist/obra-gris.html'; os.makedirs(os.path.dirname(OUT),exist_ok=True)
b=open(R+'dev/assets.bin','rb').read(); n=int.from_bytes(b[:4],'little'); ix=json.loads(b[4:4+n]); D=b[4+n:]
def part(k):
    p=k.split(':'); s=p[1] if len(p)>1 else ''
    if k in('mesh:hall','sdf:hall','plant:hall1','plant:hall2') or (p[0]=='mesh' and s[0]=='w' and s!='well') or p[0]=='hall_a' or k[:6]=='hall_i': return 0
    if p[0]=='hall_d': return 1
    if k=='mesh:slit' or p[0]=='slit' or k[:10]=='plant:slit': return 2
    if k in('mesh:well','plant:well_g') or p[0] in('well_d','well_u','well_v'): return 3
    if p[0] in('well','well_w','well_x'): return 3 if p[0]=='well' and float(s)<.45 else 4
    if k in('mesh:court','plant:court_t') or p[0]=='court' and s not in('o','t'): return 5
    if p[0] in('bay','mask'): return 6 if int(s)<9 else 7
    if k in('mesh:lantern','sdf:lantern','glass') or k[:3]=='bay': return 8
    return 9
# no piece is larger than about a megabyte: opening one must not hold the picture
idx={}; C={}
for k,e in ix.items():
    if isinstance(e,dict) and 'o' in e and 'n' in e: C.setdefault(part(k),[]).append((k,e))
    else: idx[k]=e
parts=[]
for c in sorted(C):
    parts.append(bytearray())
    for k,e in C[c]:
        if len(parts[-1]) and len(parts[-1])+e['n']>1.25e6: parts.append(bytearray())
        p=parts[-1]; p+=b'\0'*((-len(p))%4); idx[k]={**{a:v for a,v in e.items() if a not in('o','n')},'o':len(p),'n':e['n'],'c':len(parts)-1}; p+=D[e['o']:e['o']+e['n']]
NP=len(parts)
print('parts KB',[len(p)//1024 for p in parts],'raw MB',round(sum(map(len,parts))/1e6,2))
sh=lambda c: subprocess.check_call(c,shell=True,cwd=R)
sh('npx esbuild src/main.js --bundle --minify --format=iife --target=es2022 --legal-comments=none --outfile=/tmp/og2_app.js --log-level=warning'); sh('npx esbuild src/page.css --minify --outfile=/tmp/og2_page.css --log-level=warning')
js=open('/tmp/og2_app.js',encoding='utf8').read().replace('</script','<\\/script'); css=open('/tmp/og2_page.css',encoding='utf8').read(); b64=lambda x:base64.b64encode(bytes(x)).decode()
fonts=''.join('@font-face{font-family:"%s";font-weight:%s;font-display:block;src:url(data:font/woff2;base64,%s) format("woff2")}'%(n_,w,b64(open(R+'fonts/'+f,'rb').read())) for n_,w,f in (('Special Gothic','400 700','sg.woff2'),('Special Gothic Expanded One','400','sge.woff2'),('Special Gothic Condensed One','400','sgc.woff2')))
page=subprocess.check_output(['node',R+'tools/page.mjs']).decode(); still=R+'dev/poster.png'; img=''
if os.path.exists(still): o=io.BytesIO(); Image.open(still).convert('RGB').save(o,'WEBP',quality=80,method=6); img='<img id="still" alt="" src="data:image/webp;base64,'+b64(o.getvalue())+'">'; print('poster KB',len(o.getvalue())//1024)
desc='Obra Gris: an architecture firm brand concept by Torque Studio, a design subscription studio in Barcelona. A film you control: one day in a concrete house of twenty-four rooms, and the sun is the only lamp. Fictional brand, real design work.'
title='Obra Gris · Architecture Firm brand concept by Torque Studio'
icon="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 32 32'%3E%3Crect width='32' height='32' fill='%23b3a898'/%3E%3Cpath d='M14.6 4.6C9.6 5.6 7 10 7 16s2.6 10.4 7.6 11.4v-5.2c-1.500-.8-2.300-3-2.300-6.200s.8-5.400 2.300-6.200zM17.400 4.600C22.400 5.600 25 10 25 16s-2.600 10.400-7.600 11.400v-5.200c1.500-.8 2.300-3 2.300-6.200s-.8-5.400-2.300-6.200z' fill='%236fa6dd'/%3E%3C/svg%3E"
head=f'''<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1, viewport-fit=cover">
<meta name="theme-color" content="#a99f92">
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
loader='''<script>(function(){var W={},R={},P=function(i){return W[i]||(W[i]=new Promise(function(r){R[i]=r}))};window.__p=function(i){P(i);var e=document.getElementById('p'+i),s=e.textContent;e.remove();var d=Uint8Array.fromBase64?Promise.resolve(Uint8Array.fromBase64(s).buffer):fetch('data:application/octet-stream;base64,'+s).then(function(r){return r.arrayBuffer()});R[i](d)};window.__src=function(){var ix=JSON.parse(document.getElementById('ix').textContent);return Promise.resolve({ix:ix,get:function(k){var e=ix[k];return P(e.c).then(function(b){return new Uint8Array(b,e.o,e.n)})}})}})()</script>
'''
out=[head,strip,img,page,'\n<script type="application/json" id="ix">',json.dumps(idx,separators=(',',':'),ensure_ascii=True),'</script>\n',loader,'<script>',js,'</script>\n']
for i in range(NP): out.append(f'<script type="text/plain" id="p{i}">{b64(parts[i])}</script><script>__p({i})</script>\n')
out.append('</body>\n</html>\n'); h=''.join(out); open(OUT,'w',encoding='utf8').write(h); print('FILE',OUT,round(len(h.encode())/1e6,2),'MB','js KB',len(js)//1024,'fonts KB',len(fonts)//1024); assert '\u2014' not in page+strip, 'long dash'
