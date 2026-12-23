#!/usr/bin/env python3
"""Phone layout faults found by walking every page section by section (23.12.2026).
Run from anywhere: python3 .github/speed/patch_mobile.py   Safe to run twice.
Every rule sits in one <style id="tq-mob"> block per page and, unless said otherwise, only inside a phone media query."""
import os,re,glob,json,hashlib
R=os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','..'))
def rd(f):
    with open(os.path.join(R,f),encoding='utf-8',newline='') as h: return h.read()
def wr(f,s):
    if rd(f)!=s:
        with open(os.path.join(R,f),'w',encoding='utf-8',newline='') as h: h.write(s)
        print('changed',f)
def css(f,text,where='</head>'):
    """one block, replaced when the script runs again"""
    s=rd(f); s=re.sub(r'<style id="tq-mob">.*?</style>\n?','',s,flags=re.S)
    i=s.find(where) if where=='</head>' else s.rfind(where); assert i>0,(f,where)
    text=re.sub(r'\n\s*','\n',text.strip())
    s=s[:i]+'<style id="tq-mob">'+text+'</style>\n'+s[i:]; wr(f,s)
def sub(f,a,b,n=1):
    s=rd(f)
    if b in s and (a not in s or a in b): return
    assert s.count(a)==n,(f,s.count(a),a[:80]); wr(f,s.replace(a,b))

# tables of 3 to 5 columns were cut at the right edge of a phone: there each row becomes a small card, every value under its column's name
TABLE='''
.rd-table{overflow:visible}
.rd-table table,.rd-table tbody,.rd-table tr,.rd-table td{display:block;width:auto;min-width:0}
.rd-table table{font-size:.94rem}
.rd-table thead{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%);white-space:nowrap}
.rd-table tr{padding:18px 20px 20px;border-top:1px solid rgba(255,255,255,.08)}
.rd-table tbody tr:first-child{border-top:0}
.rd-table tr td{padding:0;border:0;background:none!important}
.rd-table td[data-l]{margin-top:12px}
.rd-table td[data-l]::before{content:attr(data-l);display:block;margin-bottom:3px;font-size:.66rem;font-weight:500;letter-spacing:.12em;line-height:1.4;text-transform:uppercase;color:rgba(255,255,255,.5)}
.rd-table td:first-child{font-size:1.04rem;font-weight:500}
.rd-cmp td:nth-child(2)::before,.rd-cmp3 td:nth-child(3)::before,.rd-cmp4 td:nth-child(4)::before,.rd-cmp5 td:nth-child(5)::before{color:#ffb060}
.rd-cmp5 tr{display:grid;grid-template-columns:1fr 1fr;column-gap:18px}
.rd-cmp5 td:first-child{grid-column:1/-1}
'''
NARROW='@media(max-width:380px){.section .svc-plaque.frv-plq,.frv-plq{padding-left:16px!important;padding-right:16px!important}.frv-v1 .frv-bar{padding:10px!important}.frv-v1 .frv-bar .btn{padding:15px 8px;font-size:.9rem}}'

# ---------------------------------------------------------------- the studio's own pages
ROW='''
{p}.cl{{gap:12px;padding:12px 16px 12px 12px}}
{p}.cl-ic{{width:40px;height:40px}}
{p}.cl .v{{font-size:clamp(.8rem,3.7vw,1rem);line-height:1.25;white-space:normal;overflow:visible;text-overflow:clip}}
{p}.c-loc{{text-wrap:balance}}
'''
# "Get in touch" over the text of an article or over a white picture: the button was see-through on phones
PILL='.pv-cta{background:rgba(22,14,8,.86)!important}'
FOOT='{f}{{padding:10px 0;margin:-10px 0}}'   # the same look, a taller tap area
css('index.html','''@media(max-width:880px){'''+ROW.format(p='')+'''
.dlb-ti{white-space:normal;overflow:visible;font-size:.88rem;line-height:1.15}
.frv .c-loc{margin-bottom:10px}
'''+PILL+FOOT.format(f='.foot .soc a')+'''}'''+NARROW+'@media(max-width:700px){'+TABLE+'}')
for f in ('design-for-igaming/index.html','design-for-saas/index.html'):
    css(f,'''@media(max-width:880px){'''+ROW.format(p='#contact ')+'''
.frv .c-loc{text-wrap:balance;margin-bottom:10px}
.legal{font-size:.74rem!important}
'''+PILL+FOOT.format(f='.legal .lk a,.ml')+'''}'''+NARROW+'html.nogl .st,html.nogl #tqGlow{position:absolute!important}')
    # no WebGL (iOS Lockdown Mode, an exhausted browser): the first screen used to stay behind every section
    sub(f,'<style id="tq-mob">','<script id="tq-nogl">addEventListener("error",function(e){/WebGL|createProgram|createShader/.test(e.message||"")&&document.documentElement.classList.add("nogl")})</script><style id="tq-mob">') if 'id="tq-nogl"' not in rd(f) else None
# a section opened by its address (/pricing, /services …) keeps its heading under the top bar while pictures above it are still arriving
sub('index.html','&&!document.body.classList.contains("pv-open")&&window.__goTo(e,!0)},80)',
    '&&!document.body.classList.contains("pv-open")&&window.__goTo(e,!0)&&window.__land(e)},80)')
LAND='window.__land=function(e){var t=0,n=["wheel","touchstart","keydown","pointerdown"],a=function(){t||document.body.classList.contains("pv-open")||window.__goTo(e,!0)},r=window.ResizeObserver&&new ResizeObserver(a),i=function(){t=1;r&&r.disconnect();n.forEach(function(e){removeEventListener(e,i)})};r&&r.observe(document.body);n.forEach(function(e){addEventListener(e,i,{passive:!0})});"complete"===document.readyState||addEventListener("load",function(){[0,120,600].forEach(function(e){setTimeout(a,e)})});[300,900,2e3].forEach(function(e){setTimeout(a,e)});setTimeout(i,6e3)};'
s=rd('index.html'); s=re.sub(r'window\.__land=function\(e\)\{.*?setTimeout\(i,6e3\)\};','',s,flags=re.S); assert s.count('window.__navO=o;')==1
wr('index.html',s.replace('window.__navO=o;',LAND+'window.__navO=o;'))   # the browser scrolls to the address itself once more when the page has loaded, under the bar

# the other light pages
for f in ('legal.html','privacy.html','404.html'):
    css(f,'@media(max-width:880px){'+FOOT.format(f='footer .soc a')+('html,body{height:auto;min-height:100%}' if f=='404.html' else '')+'}')
for f in ('design-subscription-spain.html','es/suscripcion-diseno-espana.html'):
    css(f,'@media(max-width:880px){'+PILL+FOOT.format(f='.sp-foot a')+'}')

# ---------------------------------------------------------------- the blog
def label(html):
    """data-l on every value cell: the name of its column"""
    def one(m):
        t=m.group(0); head=[re.sub(r'<[^>]+>','',h).strip() for h in re.findall(r'<th[^>]*>(.*?)</th>',t,re.S)]
        def row(r):
            n=[-1]
            def cell(c):
                n[0]+=1
                if n[0]==0 or n[0]>=len(head) or not head[n[0]]: return c.group(0)
                a=re.sub(r'\s*data-l="[^"]*"','',c.group(1)); return '<td%s data-l="%s">'%(a,head[n[0]].replace('"','&quot;'))
            return re.sub(r'<td((?:\s[^>]*)?)>',cell,r.group(0))
        return re.sub(r'<tr[^>]*>.*?</tr>',row,t,flags=re.S)
    return re.sub(r'<div class="rd-table[^"]*"[^>]*>\s*<table.*?</table>',one,html,flags=re.S)
for f in sorted(os.path.relpath(x,R) for x in glob.glob(os.path.join(R,'blog','*.html'))):
    wr(f,label(rd(f))); css(f,'@media(max-width:880px){'+PILL+'}@media(max-width:700px){'+TABLE+'}')
# the same articles opened over the home page come from one file
raw=rd('blog/articles.json'); d=json.loads(raw)
def walk(o):
    if isinstance(o,str): return label(o) if 'rd-table' in o else o
    if isinstance(o,list): return [walk(x) for x in o]
    if isinstance(o,dict): return {k:walk(v) for k,v in o.items()}
    return o
new=json.dumps(walk(d),ensure_ascii=False,separators=(',',':'))
if json.loads(raw)!=json.loads(new):
    wr('blog/articles.json',new)
v=hashlib.md5(rd('blog/articles.json').encode()).hexdigest()[:8]
s=rd('index.html'); wr('index.html',re.sub(r'/blog/articles\.json\?v=\w+','/blog/articles.json?v='+v,s))

# ---------------------------------------------------------------- the projects
P='lp/site/'
css(P+'spiko/index.html','''@media(max-width:860px){
.hero-sticky{height:100svh}
.hero-copy{padding-top:clamp(132px,17.8svh,150px)}.hero-copy .h1{font-size:clamp(40px,min(12vw,6.6svh),64px)}
.hero-stage{top:max(46%,384px)}
.dash{grid-template-columns:minmax(0,1fr)}
.dash-main{padding:20px 16px;gap:20px}
.dash-head{gap:6px}.dash-title{gap:7px;font-size:min(20px,4.35vw)}.dash-badge{width:28px;height:28px;flex:none}
.dash-actions{gap:6px}.dash-actions .dbtn{height:32px;padding:0 min(11px,2.3vw);font-size:min(13px,3.2vw)}
.dash-tx .tx{font-size:min(13px,3.3vw)}
.dash-bal{display:block;padding:20px 18px}.bal{font-size:min(30px,5.9vw)}
.txlist{margin-top:22px;padding:6px 14px}
.txlist .tx{grid-template-columns:28px minmax(0,1fr) auto;row-gap:1px;padding:12px 0;font-size:13.5px}
.txlist .tx i{grid-row:1/3}
.txlist .tx span:nth-of-type(1){grid-column:2;grid-row:1;font-weight:500}
.txlist .tx span:nth-of-type(2){grid-column:2;grid-row:2;font-size:12px;color:var(--mute2)}
.txlist .tx span:nth-of-type(3){grid-column:3;grid-row:1/3;align-self:center;white-space:nowrap}
}''')
sub(P+'spiko/index.html','a=document.documentElement.clientWidth,b=innerHeight,d=lv','a=document.documentElement.clientWidth,b=uv.clientHeight||innerHeight,d=lv')

css(P+'opply/index.html','''@media(max-width:820px){
.hint{top:auto;bottom:18px}
.pil-grid{width:calc(100% - var(--pad)*2)}
.hint.gone{opacity:0;visibility:hidden}
.lever-vis{height:auto;min-height:300px;padding:26px 16px}
.price{align-items:stretch}.price .card{min-width:0;display:flex;flex-direction:column;justify-content:space-between;gap:4px}
.price .card.saving{gap:10px;justify-self:center}
.price .card b{white-space:nowrap;font-size:26px}.price .ui-label{line-height:1.45}.price .pill-up{margin-left:3px!important;white-space:nowrap}
.terms .card{min-width:0}.terms .top{flex-wrap:wrap;gap:6px 10px}
.cust-head{flex-direction:column;align-items:flex-start;gap:16px}.cust-head .link{white-space:nowrap}
}''')

# a short screen (an iPhone while Safari's bars are open): the bottle and the things around it stand below the buttons instead of behind them
sub(P+'opply/index.html','Oe=O?nn(11.5,14,ze)','tqS=O?ks((800-U)/136,0,1):0,Oe=O?nn(11.5+4*tqS,14,ze)')
sub(P+'opply/index.html','gt=O?nn(2.75,.35,ze)','gt=O?nn(2.75+.92*tqS,.35,ze)')

css(P+'tx/index.html','''@media(max-width:820px){
.stats li{grid-template-columns:auto 1fr}
.nav::before{content:"";position:absolute;inset:0 0 -18px;z-index:-1;pointer-events:none;opacity:0;transition:opacity .3s;background:linear-gradient(rgba(1,3,14,.94) 62%,rgba(1,3,14,0))}
body.n-light .nav::before{background:linear-gradient(rgba(236,240,243,.96) 62%,rgba(236,240,243,0))}
.nav.is-over::before{opacity:1}
body.menu-open .nav::before{opacity:0}
}''')
# the top bar came back over the text every time the page stopped: the last scroll event of a movement carries the same position
sub(P+'tx/app.js','oE.classList.toggle("is-hidden",n>E0&&n>200&&!document.body.classList.contains("menu-open")),E0=n;let e=(tqD',
    '(n!==E0||innerWidth>820||document.body.classList.contains("menu-open"))&&oE.classList.toggle("is-hidden",n>E0&&n>200&&!document.body.classList.contains("menu-open")),E0=n;let e=(tqD')
sub(P+'tx/app.js','.some(t=>t[0]-n<=40&&t[1]-n>40);document.body.classList.toggle("n-light",!e)',
    '.some(t=>t[0]-n<=40&&t[1]-n>40);document.body.classList.toggle("n-light",!e),oE.classList.toggle("is-over",n>tqD[0][1]-innerHeight)')
s=rd(P+'tx/index.html'); wr(P+'tx/index.html',re.sub(r'src="app\.js\?v=\w+"','src="app.js?v=2"',s))

css(P+'vera/index.html','''@media(max-width:760px){
.models{width:100%}.models button{flex:1 1 auto;padding:0 4px;font-size:clamp(10px,2.95vw,13px)!important;white-space:nowrap}
.bar i{padding:0 9px}.bar i:nth-child(2){padding:0;justify-content:center}
.f-back{align-items:flex-start}
}''')
css(P+'domain/index.html','@media(max-width:1180px){.hdr .acts{margin-left:auto}}')
css(P+'causa/index.html','''@media(max-width:480px){
.nav__logo svg{height:22px}.nav .btn--sm{padding:0 13px;font-size:11.5px}
.hero__copy .h1{max-width:8em;margin-inline:auto}
.fd__n{font-size:5.4vw;white-space:nowrap}
}''')
css(P+'lucky/index.html','@media(max-width:820px){.card{aspect-ratio:auto;min-height:55vw;padding-top:74px}}')
s=rd(P+'lucky/index.html'); wr(P+'lucky/index.html',re.sub(r'(<i class="s[^"]*">)([♥♠♦♣])\ufe0e?(</i>)','\\1\\2\ufe0e\\3',s))   # the suits stay text on an iPhone, not emoji
css(P+'fspin/index.html','@media(max-width:760px){.di p{max-width:86%}.foot-nav{margin-left:-16px}}')
css(P+'boom/index.html','@media(max-width:760px){.cell-face b{font-size:1.2em}}')
css(P+'clover/index.html','html.nogl body.dark{background:#060a14}@media(max-width:760px){.hero{padding-top:clamp(84px,12.2svh,100px)}.hero .stage{min-height:clamp(140px,22svh,190px)}}')
css('sonde/index.html','@media(max-width:820px){.hero-copy{padding-top:clamp(68px,10.3svh,86px)}}')
css('obra-gris.html','@media(max-width:860px){.field canvas{object-fit:cover}}')

css('umbra.html','''@media(max-width:860px){
:root{--top:6.6rem}
.lat{top:calc(var(--top) + 4.2rem)}
.col:not(.drop) .v{margin-bottom:0;left:.5rem;transform:translateY(calc(100% + .7rem))}
}''')
css('lamplight/index.html','@media(max-aspect-ratio:9/10){#p-home{top:calc(96px + var(--tqc-h,0px))}#p-talk{top:calc(88px + var(--tqc-h,0px))}}')
sub('lamplight/js/lamplight.js','Le=Math.min(innerHeight,4096,','Le=Math.min(h.domElement.clientHeight||innerHeight,4096,')
sub('lamplight/js/lamplight.js','innerWidth!==Se||Math.min(innerHeight,4096,','innerWidth!==Se||Math.min(h.domElement.clientHeight||innerHeight,4096,')
s=rd('lamplight/index.html'); wr('lamplight/index.html',re.sub(r'lamplight\.js\?v=\d+','lamplight.js?v=4',s))
# Obra Gris: the site's own top bar is as tall as the first screen while the page is at its top, so the Torque strip never moved it down and covered its upper half
sub('obra-gris.html','if(r.height>240||r.height<8||r.width<innerWidth*.4||r.top>70) continue;',
    'if(!e.matches(".nav,.heroglass,.mobile")&&(r.height>240||r.height<8||r.width<innerWidth*.4||r.top>70)) continue;')
sub('obra-gris.html','shift(); setTimeout(shift,900); setTimeout(shift,2500);','shift(); dispatchEvent(new Event("resize")); setTimeout(shift,900); setTimeout(shift,2500);')
