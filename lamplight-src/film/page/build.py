# the page: dev (files beside it) or one file with everything inside
import re,sys,json,base64,subprocess,os
R=os.path.dirname(os.path.abspath(__file__)); prod='prod' in sys.argv; RAW='/big/' if 'big' in sys.argv else '/raw/'; RAW='/big/' if 'big' in sys.argv else '/raw/'
Q=[('Who is Lamplight?','A small team of designers, mathematicians and developers who grew up on arcade cabinets and still believe a game should feel good in your hands.'),('What do you make?','Online slots for regulated markets. Original maths, original art, built in-house from the first sketch to the final certificate.'),('Why a lamp?','Old streets were lit one lamp at a time. We make games the same way: one at a time, and each one finished before the next is lit.'),('How many games a year?','Around eight. Enough to keep a lobby fresh, few enough that every title gets proper attention.'),('Do you offer exclusives?','Yes. Partners can take early-access windows or branded versions of a title. Ask us what is on the roadmap.'),('How does integration work?','Through the aggregators you already use, or directly through our game server. Most partners go live within a few weeks.'),('Is everything certified?','Every game is tested by independent labs against the requirements of each market before it launches there.'),('One more question?','Ask it. Send us a line and someone from the studio will answer, usually the same day.')]
b64=lambda f:base64.b64encode(open(f,'rb').read()).decode()
def pack(f):
    import zlib; d=open(R+RAW+f,'rb').read()
    if f=='film.json': c=zlib.compressobj(9,zlib.DEFLATED,-15,9); d=c.compress(d)+c.flush()
    return base64.b64encode(d).decode()
w=subprocess.run(['npx','esbuild','src/work.entry.js','--bundle','--format=iife','--minify','--target=chrome111,safari16.4,firefox115','--log-level=warning'],capture_output=True,text=True,cwd=R); print(w.stderr[:3000],end=''); open(R+'/src/work.gen.js','w').write('export default '+json.dumps(w.stdout)+';\n')
r=subprocess.run(['npx','esbuild','src/main.js','--bundle','--format=esm','--target=chrome111,safari16.4,firefox115','--log-level=warning']+(['--minify'] if prod else []),capture_output=True,text=True,cwd=R); print(r.stderr[:3000],end=''); js=r.stdout
h=open(R+'/src/page.html').read(); font=lambda f,w,n:"@font-face{font-family:%s;font-weight:%d;font-display:block;src:url(data:font/woff2;base64,%s) format('woff2')}"%(f,w,b64(R+'/fonts/'+n))
h=h.replace('/*fonts*/',''.join(font(*a) for a in (('Kanit',600,'kanit-600.woff2'),('Kanit',700,'kanit-700.woff2'),('Prompt',400,'prompt-400.woff2'),('Prompt',500,'prompt-500.woff2'))))
I='/home/claude/torquestudio/lamplight/img/'; h=h.replace('<!--logo-->','<img alt="Lamplight Gaming" width="131" height="46" src="data:image/webp;base64,%s">'%b64(I+'logo-white.f65ed542.webp')); h=h.replace('<!--icon-->','<link rel="icon" href="data:image/png;base64,%s">'%b64(I+'favicon.44823519.png'))
h=h.replace('<!--faq-->',''.join('<div%s><h3>%s</h3><p>%s</p></div>'%('' if i==0 else ' hidden',q,a) for i,(q,a) in enumerate(Q))).replace('<!--windows-->',''.join('<button class="w" type="button" aria-label="%s"></button>'%q for q,_ in Q))
if os.path.exists(R+RAW+'first.avif'): h=h.replace('<!--first-->','<div id="first" aria-hidden="true"><img alt="" src="data:image/avif;base64,%s"></div>'%b64(R+RAW+'first.avif'))
if os.path.exists(R+RAW+'coin.webp'): cw=json.load(open(R+RAW+'film.json')).get('coinw',.06); h=h.replace('<!--coin-->','<div id="coin" aria-hidden="true"><img alt="" style="width:calc(%.4f*max(100vw,177.78vh))" src="data:image/webp;base64,%s"></div>'%(cw*1.028,b64(R+RAW+'coin.webp')))
files=''
if prod:
    F=json.load(open(R+RAW+'film.json')); L=['film.json']+['g_%s.avif'%g for g in('velvet-sevens','cherry-fuse','gold-alley','rooftop-raccoon')]
    for k in 'HVCGRMTFX':
        if k in F['pl']: p=F['pl'][k]; L+=[p['z']['f']]+[q['f'] for q in p['layers']]+([p['over']['z']['f']]+[q['f'] for q in p['over']['layers']] if 'over' in p else [])+[q['f'] for q in p.get('extra',[])]
        for m in F['mv']:
            if m[0]==k: L+=[F['mv'][m][q]['f'] for q in ('c','z','w','k','coins') if q in F['mv'][m]]
    files=''.join('<script type="text/plain" id="f:%s">%s</script>\n'%(f,pack(f)) for f in L)
h=h.replace('<!--files-->',lambda m:files) if False else h.replace('<!--files-->',files)
h=h.replace('/*main*/',js.replace('</script','<\\/script')); out=R+('/dist/big.html' if prod and RAW=='/big/' else '/dist/lamplight.html' if prod else '/index.dev.html'); os.makedirs(R+'/dist',exist_ok=True); open(out,'w').write(h); print(out,round(len(h.encode())/1e6,2),'MB')
