# builds the page: dev (files beside it) or one file with everything inside
import re,sys,json,base64,subprocess,os,glob
R=os.path.dirname(os.path.abspath(__file__)); prod='prod' in sys.argv
Q=[('Who is Lamplight?','A small team of designers, mathematicians and developers who grew up on arcade cabinets and still believe a game should feel good in your hands.'),('What do you make?','Online slots for regulated markets. Original maths, original art, built in-house from the first sketch to the final certificate.'),('Why a lamp?','Old streets were lit one lamp at a time. We make games the same way: one at a time, and each one finished before the next is lit.'),('How many games a year?','Around eight. Enough to keep a lobby fresh, few enough that every title gets proper attention.'),('Do you offer exclusives?','Yes. Partners can take early-access windows or branded versions of a title. Ask us what is on the roadmap.'),('How does integration work?','Through the aggregators you already use, or directly through our game server. Most partners go live within a few weeks.'),('Is everything certified?','Every game is tested by independent labs against the requirements of each market before it launches there.'),('One more question?','Ask it. Send us a line and someone from the studio will answer, usually the same day.')]
b64=lambda f:base64.b64encode(open(f,'rb').read()).decode()
r=subprocess.run(['npx','esbuild','src/main.js','--bundle','--format=esm','--target=chrome111,safari16.4,firefox115','--log-level=warning']+(['--minify'] if prod else []),capture_output=True,text=True,cwd=R); print(r.stderr[:3000]); js=r.stdout
if prod: js=re.sub(r'\s*//# sourceMappingURL.*','',js)
h=open(R+'/src/page.html').read(); font=lambda f,w,n:"@font-face{font-family:%s;font-weight:%d;font-display:block;src:url(data:font/woff2;base64,%s) format('woff2')}"%(f,w,b64(R+'/fonts/'+n))
h=h.replace('/*fonts*/',''.join(font(*a) for a in (('Kanit',600,'kanit-600.woff2'),('Kanit',700,'kanit-700.woff2'),('Prompt',400,'prompt-400.woff2'),('Prompt',500,'prompt-500.woff2'))))
I='/home/claude/torquestudio/lamplight/img/'; h=h.replace('<!--logo-->','<img alt="Lamplight Gaming" width="131" height="46" src="data:image/webp;base64,%s">'%b64(I+'logo-white.f65ed542.webp')); h=h.replace('<!--icon-->','<link rel="icon" href="data:image/png;base64,%s">'%b64(I+'favicon.44823519.png'))
h=h.replace('<!--faq-->',''.join('<button class="w" type="button" aria-expanded="%s"><span><b>%s</b><em>%s</em></span></button>'%('true' if i==0 else 'false',q,a) for i,(q,a) in enumerate(Q)))
if os.path.exists(R+'/raw/first.avif'): h=h.replace('<!--first-->','<img id="first" alt="" src="data:image/avif;base64,%s">'%b64(R+'/raw/first.avif'))
files=''
if prod:
    order=['A.json','A_prac.avif','A_amb.avif','A_wd.avif','A_wi.avif','A.mesh','lantern.json','lantern.bin','P.json']+['P_%s.avif'%k for k in('prac','amb','wd','wi')]+['det_iron.webp','det_rain.webp','stone.webp','cage.webp']+sorted(os.path.basename(f) for f in glob.glob(R+'/raw/g_*.webp'))+['coin.webp','mark.webp','tk1.webp','tk2.webp']
    for k in 'BCDEFJGHI': order+=[k+'.json']+sorted(os.path.basename(f) for f in glob.glob(R+'/raw/%s_*.avif'%k))+[k+'.mesh']
    files=''.join('<script type="text/plain" id="f:%s">%s</script>\n'%(f,b64(R+'/raw/'+f)) for f in order if os.path.exists(R+'/raw/'+f))
if 'bench' in sys.argv: h=h.replace('<script type="module">/*main*/','<script>'+open(R+'/tools/bench.js').read()+'</script>\n<script type="module">/*main*/')
h=h.replace('<!--files-->',files).replace('/*main*/',js.replace('</script','<\\/script')); out=R+(('/dist/lamplight_bench.html' if 'bench' in sys.argv else '/dist/lamplight.html') if prod else '/index.dev.html'); os.makedirs(R+'/dist',exist_ok=True); open(out,'w').write(h); print(out,len(h)//1024,'KB')
