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

# A phone's browser hides its bars while the page scrolls and the screen gets taller (81 px on an iPhone, about 56 on Android).
# A pinned scene of 100svh then ended above the bottom edge: a strip of the page's own colour stood under it. --lx is that difference, 0 on a computer.
LX=':root{--lx:0px}@supports(height:1lvh){@media(max-width:820px){:root{--lx:calc(100lvh - 100svh)}}}'
LXJS='<script id="tq-lx">window.tqLx=function(){var e=tqLx.e;if(!e){e=tqLx.e=document.createElement("b");e.style.cssText="position:fixed;left:0;top:0;width:0;height:var(--lx,0px);visibility:hidden;pointer-events:none";document.body.appendChild(e)}return e.getBoundingClientRect().height||0}</script>'
def lxjs(f):
    s=rd(f); s=re.sub(r'<script id="tq-lx">.*?</script>\n?','',s,flags=re.S); i=s.find('</head>'); wr(f,s[:i]+LXJS+'\n'+s[i:])

def grow(f,sel):
    """a first screen keeps its composition while the browser's bars are open and takes the strip they free over the first 70 px of scroll"""
    s=rd(f); s=re.sub(r'<script id="tq-grow">.*?</script>\n?','',s,flags=re.S); i=s.rfind('</body>'); assert i>0,f
    wr(f,s[:i]+'<script id="tq-grow">(function(){var e=document.querySelector("'+sel+'"),l=-1;if(!e||innerWidth>820)return;function f(){var g=Math.min(1,Math.max(0,scrollY-4)/70);if(g!==l){l=g;e.style.setProperty("--g",g.toFixed(3))}}addEventListener("scroll",f,{passive:true});f()})()</script>\n'+s[i:])

def menu(f,head,links,extra):
    """three projects had a menu button that opened nothing. The panel is built from the links of the computer version's own bar"""
    s=rd(f); s=re.sub(r'<script id="tq-menu">.*?</script>\n?','',s,flags=re.S); i=s.rfind('</body>'); assert i>0,f
    js='''<script id="tq-menu">(function(){var h=document.querySelector("%s"),b=h&&h.querySelector(".burger"),n=h&&h.querySelector("%s"),x=h&&h.querySelector("%s");if(!b||!n)return;
var m=document.createElement("nav"),R=document.documentElement,y=0,on=function(){return R.classList.contains("tq-open")};m.className="tq-menu";m.id="tqMenu";m.setAttribute("aria-label","Menu");
function set(o){R.classList.toggle("tq-open",o);b.setAttribute("aria-expanded",o?"true":"false");m.inert=!o;y=scrollY}
function add(a,c){var k=a.cloneNode(true);[].forEach.call(k.querySelectorAll("span"),function(s){s.remove()});k.className=c;k.addEventListener("click",function(e){var t=k.getAttribute("href")||"";set(false);if(t.charAt(0)==="#"){e.preventDefault();a.click()}});m.appendChild(k)}
[].forEach.call(n.querySelectorAll("a"),function(a){add(a,"")});x&&add(x,"x");h.appendChild(m);b.setAttribute("aria-controls","tqMenu");set(false);
b.addEventListener("click",function(){set(!on())});document.addEventListener("click",function(e){on()&&!h.contains(e.target)&&set(false)});
addEventListener("scroll",function(){on()&&Math.abs(scrollY-y)>60&&set(false)},{passive:true});addEventListener("keydown",function(e){e.key==="Escape"&&on()&&set(false)})})()</script>
'''%(head,links,extra)
    wr(f,s[:i]+js+s[i:])
# the panel hangs under the bar and opens with the same movement everywhere; colours, type and corners come from each project
MENU='''
.tq-menu{position:absolute;z-index:1;left:0;right:0;top:calc(100% + 8px);display:flex;flex-direction:column;opacity:0;visibility:hidden;transform:translateY(-10px);transition:opacity .25s,transform .4s cubic-bezier(.2,.8,.2,1),visibility 0s .3s}
.tq-open .tq-menu{opacity:1;visibility:visible;transform:none;transition:opacity .25s,transform .4s cubic-bezier(.2,.8,.2,1)}
.tq-menu a{display:flex;align-items:center;-webkit-tap-highlight-color:transparent}
.burger i,.burger span,.burger span::before,.burger span::after{transition:transform .35s cubic-bezier(.2,.8,.2,1),top .35s,background .2s,box-shadow .2s,opacity .2s}
'''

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
'''+PILL+FOOT.format(f='.legal .lk a,.ml')+'''}@supports(height:1svh){@media(max-width:880px){.hcta{bottom:calc(100vh - 100svh + 78px)}}@media(max-width:880px) and (max-height:600px){.hcta{bottom:calc(100vh - 100svh + 26px)}}}'''+NARROW+'html.nogl .st,html.nogl #tqGlow{position:absolute!important}')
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
css(P+'spiko/index.html',LX+'''@media(max-width:860px){
.hero-sticky{height:calc(100svh + var(--lx))}
.hero-stage{bottom:calc(16svh + 12px + var(--lx))}.hero-ccy{bottom:calc(3svh + 12px + var(--lx))}
.hero-copy{padding-top:clamp(132px,17.8svh,150px)}.hero-copy .h1{font-size:clamp(40px,min(12vw,6.6svh),64px)}
.hero-stage{top:max(46svh,384px)}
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

lxjs(P+'spiko/index.html')
sub(P+'spiko/index.html','.fromTo("#heroCcy",{y:0},{y:160,','.fromTo("#heroCcy",{y:0},{y:()=>160+tqLx(),')

css(P+'opply/index.html',LX+'''@media(min-width:1101px){.tq-menu{display:none}}@media(max-width:1100px){'''+MENU+'''
.tq-menu{padding:12px 10px 10px;border-radius:34px;background:#120a35;border:1px solid rgba(255,255,255,.1);box-shadow:0 30px 70px -20px rgba(5,2,25,.95)}
.tq-menu a{height:54px;padding:0 18px;border-radius:24px;font-family:Poppins,sans-serif;font-weight:600;font-size:20px;letter-spacing:-.02em;color:#fff}
.tq-menu a:active{background:rgba(255,255,255,.07)}.tq-menu a:first-child{color:var(--teal)}
.tq-menu .x{justify-content:center;height:52px;margin-top:8px;border:1.5px solid rgba(255,255,255,.22);border-radius:999px;font-size:16px;letter-spacing:-.01em}
.tq-open .burger i:nth-child(1){transform:translateY(4px) rotate(45deg)}.tq-open .burger i:nth-child(2){transform:translateY(-4px) rotate(-45deg)}
}@media(max-width:820px){
.hero-stick,.why-stick{height:calc(100svh + var(--lx))}
.hud{bottom:calc(clamp(20px,4vh,40px) + var(--lx))}.feed{bottom:calc(clamp(16px,3.5vh,36px) + 150px + var(--lx))}
.hint{top:auto;bottom:calc(18px + var(--lx))}
.why-copy{--k:clamp(0px,760px - 100svh,200px);padding-top:calc(clamp(100px,14vh,150px) - min(8px,.08*var(--k)));padding-bottom:calc(clamp(30px,6vh,64px) - min(22px,.22*var(--k)) + var(--lx))}
.why-copy .wp{font-size:calc(18px - .02*var(--k));line-height:1.55;margin-top:calc(22px - .08*var(--k))}
.stats{gap:calc(18px - .08*var(--k))}.stat b{font-size:calc(46px - .08*var(--k))}.stat span{margin-top:calc(6px - .04*var(--k))}
.pil-grid{width:calc(100% - var(--pad)*2)}
.pil-stick{height:calc(100svh + var(--lx));padding-bottom:60px}.pil-text{min-height:268px}
#stage.stage{height:clamp(300px,calc(100svh + var(--lx) - 384px),50vh)}
.sc-intel .chart svg{height:clamp(56px,calc(150px - (844px - 100svh - var(--lx))*.91),150px)}
.hint.gone{opacity:0;visibility:hidden}
.lever-vis{height:auto;min-height:300px;padding:26px 16px}
.price{align-items:stretch}.price .card{min-width:0;display:flex;flex-direction:column;justify-content:space-between;gap:4px}
.price .card.saving{gap:10px;justify-self:center}
.price .card b{white-space:nowrap;font-size:26px}.price .ui-label{line-height:1.45}.price .pill-up{margin-left:3px!important;white-space:nowrap}
.terms .card{min-width:0}.terms .top{flex-wrap:wrap;gap:6px 10px}
.cust-head{flex-direction:column;align-items:flex-start;gap:16px}.cust-head .link{white-space:nowrap}
.nav-logo{flex:none}
}
@media(max-width:380px){.nav-in{gap:10px;padding-left:20px}.nav-cta .btn{padding:0 17px;font-size:14px}}''')

# a short screen (an iPhone while Safari's bars are open): the bottle and the things around it stand below the buttons instead of behind them
sub(P+'opply/index.html','Oe=O?nn(11.5,14,ze)','tqS=O?ks((800-U)/136,0,1):0,Oe=O?nn(11.5+4*tqS,14,ze)')
sub(P+'opply/index.html','gt=O?nn(2.75,.35,ze)','gt=O?nn(2.75+.92*tqS,.35,ze)')

lxjs(P+'opply/index.html')
menu(P+'opply/index.html','#nav','.nav-links','.nav-cta .sign')
sub(P+'opply/index.html','a=Math.max(1,r.height);return S.w=s,S.h=a,S.c=s/Math.max(1,r.width),S.a.aspect=s/a,S.a.updateProjectionMatrix(),S.crop&&tqG.c&&S.in&&tqCss(S),[s,a]}',
    'a=Math.max(1,r.height),x=/-stick/.test(n.className)?tqLx():0;return S.w=s,S.h=a,S.c=s/Math.max(1,r.width),S.a.aspect=s/(a-x),x?S.a.setViewOffset(s,a-x,0,0,s,a):S.a.view&&S.a.clearViewOffset(),S.a.updateProjectionMatrix(),S.crop&&tqG.c&&S.in&&tqCss(S),[s,a-x]}')
sub(P+'opply/index.html','Ye.set(xA,{x:0,y:0,yPercent:160})','Ye.set(xA,{x:0,y:0,yPercent:oh()?230:160})')
sub(P+'opply/index.html','yPercent:160-160*Wn((i-.04)/.06)','yPercent:(oh()?230:160)*(1-Wn((i-.04)/.06))')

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

css(P+'vera/index.html',LX+'''@media(min-width:1081px){.tq-menu{display:none}}@media(max-width:1080px){'''+MENU+'''
.nav-cta .burger{display:flex}
#nav .tq-menu{left:16px;right:16px;padding:8px 10px 10px;border-radius:30px;background:#fff;box-shadow:0 30px 80px -20px rgba(15,22,38,.3),0 0 0 1px var(--line) inset}
#nav .tq-menu a{height:56px;padding:0 14px;font-family:var(--serif);font-size:26px;letter-spacing:-.012em;color:var(--ink);border-bottom:1px solid var(--line)}
#nav .tq-menu .x{justify-content:center;height:50px;margin-top:10px;border:0;border-radius:999px;background:rgba(15,22,38,.05);font-family:var(--sans);font-size:15px;font-weight:500;letter-spacing:0}
.tq-open .burger span{background:transparent}.tq-open .burger span::before{top:0;transform:rotate(45deg)}.tq-open .burger span::after{top:0;transform:rotate(-45deg)}
}@media(max-width:760px){
.stage-sticky{height:calc(100svh + var(--lx))}.steps{bottom:var(--lx)}.query{bottom:calc(7vh + var(--lx))}
#eval .eval-grid{grid-template-columns:minmax(0,1fr)}
#eval .models{width:100%;gap:2px;padding:3px}#eval .models button{flex:1 1 auto;padding:0 3px;font-size:clamp(10px,2.95vw,13px)!important;white-space:nowrap}
.bar i{padding:0 9px}.bar i:nth-child(2){padding:0;justify-content:center}
.f-back{align-items:flex-start}
}''')
lxjs(P+'vera/index.html')
menu(P+'vera/index.html','#nav','.nav-links','.nav-cta .btn-ghost')
sub(P+'vera/index.html','this.tqE=!0,this.camera.aspect=e/t,this.mobile=e<760;','this.tqE=!0;let L=tqLx(),h=this.tqh=t-L;this.camera.aspect=e/h,this.mobile=e<760;')
sub(P+'vera/index.html','this.heroOff=this.mobile?.25:.05','this.heroOff=this.mobile?.25+Math.max(0,Math.min(1,(760-h)/96))*.03:.05')
sub(P+'vera/index.html','this.camera.setViewOffset(e,t,-e*(this._offX||0),-t*(this._off||0),e,t)','this.camera.setViewOffset(e,h,-e*(this._offX||0),-h*(this._off||0),e,t)')
sub(P+'vera/index.html','let m=this.cw,g=this.ch;this.camera.setViewOffset(m,g,-m*this._offX,-g*this._off,m,g)','let m=this.cw,g=this.tqh;this.camera.setViewOffset(m,g,-m*this._offX,-g*this._off,m,this.ch)')
# the evidence labels over the books lay on each other and ran off the left edge
sub(P+'vera/index.html','tqSet(u,{autoAlpha:1,x:m.x,y:m.y-8-(1-t)*20,scale:.8+.2*t})','innerWidth<760&&(u.tqX=(u.tqW||(u.tqW=u.offsetWidth))/2+12,m.x=Math.min(Math.max(m.x,u.tqX),innerWidth-u.tqX),m.y-=d?0:40),tqSet(u,{autoAlpha:1,x:m.x,y:m.y-8-(1-t)*20,scale:.8+.2*t})')

css(P+'domain/index.html',LX+'''@media(min-width:1181px){.tq-menu{display:none}}@media(max-width:1180px){.hdr .acts{margin-left:auto}'''+MENU+'''
.hdr .tq-menu{left:16px;right:16px;top:calc(100% + 2px);padding:6px 20px 20px;border-radius:32px;background:#fff;box-shadow:0 40px 90px -30px rgba(0,48,60,.4)}
.hdr .tq-menu a{height:60px;font-family:Ivy,Georgia,serif;font-weight:300;font-size:30px;letter-spacing:-.015em;color:var(--teal);border-bottom:1px solid var(--line)}
.hdr .tq-menu .x{justify-content:center;height:52px;margin-top:18px;padding:0;border:1.5px solid var(--teal);border-radius:999px;font-family:inherit;font-size:16px;font-weight:600;letter-spacing:0}
.burger span{position:relative}.burger span::after{content:"";position:absolute;inset:0;background:var(--teal);opacity:0}
.tq-open .burger span{box-shadow:none;transform:rotate(45deg)}.tq-open .burger span::after{opacity:1;transform:rotate(-90deg)}
}
@media(max-width:820px){#feePoster:not([style*="hidden"])~.fee-val{display:none}.fee-pin,.fee canvas{height:calc(100svh + var(--lx))}.fee-hud{bottom:calc(72px + var(--lx))}}
@media(max-width:640px){.hero-pin{min-height:640px}.hero-copy .inner{padding-top:clamp(76px,12svh,100px)}
.hero canvas,.hero-poster{height:clamp(120px,calc(100svh - 520px),max(220px,calc(100svh - 550px)))}}''')
lxjs(P+'domain/index.html')
menu(P+'domain/index.html','#hdr','.nav','.acts .btn-line')
DM=[os.path.relpath(x,R) for x in glob.glob(os.path.join(R,P+'domain/x/*.js')) if 'function vr(i,t,e,n,s,r=0)' in open(x,encoding='utf-8').read()]
assert len(DM)==1,DM
sub(DM[0],'i.projectionMatrix.elements[9]=2*r,i.projectionMatrixInverse.copy(i.projectionMatrix).invert())}',
    'i.projectionMatrix.elements[9]=2*r,i.projectionMatrixInverse.copy(i.projectionMatrix).invert());if(i.tqE){let P=i.projectionMatrix.elements,q=i.tqE;for(let k=0;k<16;k+=4)P[k+1]=q*P[k+1]+(1-q)*P[k+3];i.projectionMatrixInverse.copy(i.projectionMatrix).invert()}}')
sub(DM[0],'!Z||!N||k===sz||(sz=k,t.setSize(Z,N,!1),V=W,U=!0,A&&K(!0),vr(R,2*Math.atan(18/40),Z/N,V?0:-.2,V,V?.05:0))',
    'if(!Z||!N||k===sz)return;let X=tqLx();sz=k,t.setSize(Z,N,!1),V=W,U=!0,R.tqE=X?(N-X)/N:0,A&&K(!0),vr(R,2*Math.atan(18/40),Z/(N-X),V?0:-.2,V,V?.05:0)')
css(P+'causa/index.html',LX+'''@media(max-width:820px){
.plat__pin,.verbs__pin{height:calc(100svh + var(--lx))}
.hero__stage{height:calc(100svh + var(--lx)*var(--g,0))}.inv{bottom:calc(14px + var(--lx)*var(--g,0))}
.verbs__pin{padding-bottom:var(--lx)}.verbs__stage{height:min(62vh,calc(100svh - 226px))}
}
@media(max-width:480px){
.nav__logo svg{height:22px}.nav .btn--sm{padding:0 13px;font-size:11.5px}
.hero__copy{top:clamp(76px,calc(76px + (100svh - 620px)*.6),102px)}
.hero__copy .h1{max-width:8em;margin-inline:auto;font-size:clamp(26px,min(8.4vw,4.95svh),40px)}
.hero__sub{font-size:min(15px,3.78vw)}
.fd__n{font-size:5.4vw;white-space:nowrap}
}''')
grow(P+'causa/index.html','.hero__stage')
css(P+'lucky/index.html','@media(max-width:820px){.card{aspect-ratio:auto;min-height:55vw;padding-top:74px}.figures__row{row-gap:26px}}')
s=rd(P+'lucky/index.html'); wr(P+'lucky/index.html',re.sub(r'(<i class="s[^"]*">)([♥♠♦♣])\ufe0e?(</i>)','\\1\\2\ufe0e\\3',s))   # the suits stay text on an iPhone, not emoji
css(P+'fspin/index.html',LX+'''@media(max-width:760px){.di p{max-width:86%}.foot-nav{margin-left:-16px}
.stage-sticky{height:calc(100svh + var(--lx))}.stage-flow{margin-top:calc(-100svh - var(--lx))}
.slots-head{flex-direction:row;align-items:center;justify-content:space-between}.slots-head .btn{height:46px;padding:0 22px;font-size:15px;background:#1c0506}
}''')
lxjs(P+'fspin/index.html')
sub(P+'fspin/index.html','function j(){H=e.clientWidth,ie=e.clientHeight,pe=H/ie,n.setSize(H,ie,!1),vt.setSize(H,ie),a.aspect=pe,a.updateProjectionMatrix(),c.uniforms.uA.value=pe,Ie=he()}',
    'function j(){H=e.clientWidth,ie=e.clientHeight;let x=tqLx();pe=H/(ie-x),n.setSize(H,ie,!1),vt.setSize(H,ie),a.aspect=pe,x?a.setViewOffset(H,ie-x,0,0,H,ie):a.view&&a.clearViewOffset(),a.updateProjectionMatrix(),c.uniforms.uA.value=pe,c.uniforms.uE.value=x/(ie-x),Ie=he()}')
sub(P+'fspin/index.html','uniforms:{uT:{value:0},uA:{value:1},uK:{value:1}},vertexShader:"varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.9999,1.); }",fragmentShader:`varying vec2 vUv; uniform float uT; uniform float uA; uniform float uK;',
    'uniforms:{uT:{value:0},uA:{value:1},uK:{value:1},uE:{value:0}},vertexShader:"varying vec2 vUv; void main(){ vUv=uv; gl_Position=vec4(position.xy,0.9999,1.); }",fragmentShader:`varying vec2 vUv; uniform float uT; uniform float uA; uniform float uK; uniform float uE;')
sub(P+'fspin/index.html','vec2 p=vUv-vec2(.5+.06*sin(uT*.13),.52);','vec2 p=vUv; p.y-=(1.-vUv.y)*uE; p-=vec2(.5+.06*sin(uT*.13),.52);')
css(P+'boom/index.html','@media(max-width:760px){.cell-face b{font-size:1.2em}}')
sub(P+'boom/index.html','Je?be.y1-vt*.29:','Je?be.y1-vt*(.29-.055*Math.max(0,Math.min(1,(744-Be)/80))):')
css(P+'clover/index.html','html.nogl body.dark{background:#060a14}@media(max-width:760px){.hero{padding-top:clamp(84px,12.2svh,100px)}.hero .stage{min-height:clamp(140px,22svh,190px)}}')
css('sonde/index.html',LX+'''@media(max-width:820px){.hero-copy{padding-top:clamp(68px,10.3svh,86px)}
.stage{box-shadow:0 var(--lx) 0 var(--bg)}.mor-pin{box-shadow:0 var(--lx) 0 #cdbfae}.nums-pin{position:relative;box-shadow:0 var(--lx) 0 var(--alert)}
.mor,.nums,.prod{position:relative}
}
@media(max-width:380px){.hero-cta{flex-wrap:nowrap;gap:12px}.hero-cta .btn{padding:0 17px;font-size:14.5px;white-space:nowrap}.hero-cta .btn--ghost{padding:0;font-size:min(14.5px,3.8vw)}}''')
css('obra-gris.html',LX+'''@media(max-width:860px){.field canvas{object-fit:cover}}
@media(max-width:1080px){.mobile.glass{background:rgba(11,12,14,.99)!important}}
@media(max-width:820px){.stage{height:calc(100svh + var(--lx))}.scene-copy{bottom:calc(76px + env(safe-area-inset-bottom,0px) + var(--lx))}}''')

css('umbra.html','''@media(max-width:860px){
#deck .m{text-shadow:0 0 10px rgba(10,9,9,.9),0 0 3px rgba(10,9,9,.85)}
:root{--top:6.6rem}
.lat{top:calc(var(--top) + 4.2rem)}
.col:not(.drop) .v{margin-bottom:0;left:.5rem;transform:translateY(calc(100% + .7rem))}
}''')
sub('umbra.html','      setText(v.firstChild, String(val));\n    });','      setText(v.firstChild, String(val));\n      if(innerWidth<=860) put(v,\'opacity\',cl((p3-.2)/.15).toFixed(2));\n    });')
css('lamplight/index.html','@media(max-aspect-ratio:9/10){#p-home{top:calc(96px + var(--tqc-h,0px))}#p-talk{top:calc(88px + var(--tqc-h,0px))}}')
sub('lamplight/js/lamplight.js','Le=Math.min(innerHeight,4096,','Le=Math.min(h.domElement.clientHeight||innerHeight,4096,')
sub('lamplight/js/lamplight.js','innerWidth!==Se||Math.min(innerHeight,4096,','innerWidth!==Se||Math.min(h.domElement.clientHeight||innerHeight,4096,')
s=rd('lamplight/index.html'); wr('lamplight/index.html',re.sub(r'lamplight\.js\?v=\d+','lamplight.js?v=4',s))
# Obra Gris: the site's own top bar is as tall as the first screen while the page is at its top, so the Torque strip never moved it down and covered its upper half
sub('obra-gris.html','if(r.height>240||r.height<8||r.width<innerWidth*.4||r.top>70) continue;',
    'if(!e.matches(".nav,.heroglass,.mobile")&&(r.height>240||r.height<8||r.width<innerWidth*.4||r.top>70)) continue;')
sub('obra-gris.html','shift(); setTimeout(shift,900); setTimeout(shift,2500);','shift(); dispatchEvent(new Event("resize")); setTimeout(shift,900); setTimeout(shift,2500);')

css('obskura.html',LX+'''@media(max-width:640px){
.seq .stage{height:calc(100svh + var(--lx) - var(--bar))}
.open .stage{height:calc(100svh + var(--lx)*var(--g,0) - var(--bar))}.mark{bottom:calc(13svh + env(safe-area-inset-bottom) + var(--lx)*var(--g,0))}
.mnav{padding-top:calc(var(--bar) + 66px)}
.seqcap{bottom:calc(38px + var(--lx))}.seqbar{bottom:calc(58px + env(safe-area-inset-bottom) + var(--lx))}
}''')
grow('obskura.html','.open .stage')
sub('obskura.html',"if(cs.top==='auto') continue; var r=e.getBoundingClientRect();","if(cs.top==='auto') continue; if(e.matches('.pv,.bag,.lb')){ e.__tqc=1; e.style.setProperty('top',H+'px','important'); continue; } var r=e.getBoundingClientRect();")
sub('undergrove.html','@media(max-width:900px) and (max-height:560px){','@media(max-width:900px) and (max-height:560px) and (orientation:landscape){')

# ---- a phone on its side: 844x390 and, with Safari's bars, about 340 px of height. Most pages give it the computer layout, whose texts then rise under the header.
def land(f,text,end='</head>'):
    s=rd(f); s=re.sub(r'<style id="tq-land">.*?</style>\n?','',s,flags=re.S)
    i=s.find(end) if end=='</head>' else s.rfind(end); assert i>0,(f,end)
    s=s[:i]+'<style id="tq-land">'+re.sub(r'\n\s*','\n',text.strip())+'</style>\n'+s[i:]; wr(f,s)
SIDE='@media(orientation:landscape) and (max-height:480px) and (max-width:960px){'
# the closed menu is one screen tall and waits above the top edge; its links are taller than a sideways screen and hung out over the first screen
def shut(sel,opened,t): return f'{sel}{{visibility:hidden;transition:transform {t} var(--ease),visibility 0s {t}}}{opened}{{visibility:visible;transition:transform {t} var(--ease)}}{SIDE}{sel}{{justify-content:flex-start;overflow:auto;padding-top:92px}}}}'
land(P+'tx/index.html',shut('.menu','body.menu-open .menu','.7s')+SIDE+'''.menu a{font-size:26px}
.ch--a{right:auto;width:54vw!important;bottom:18px}.ch--a .h-hero{font-size:28px}.ch--a .lead{margin:8px 0 12px;font-size:14px;line-height:1.4}}''')
land(P+'boom/index.html',shut('.menu','.menu.open','.6s')+SIDE+'.menu a{font-size:26px}}')
land(P+'lucky/index.html',shut('.drawer','.drawer.is-open','.7s')+SIDE+'.drawer a{font-size:24px;padding:2px 0}}')
land(P+'opply/index.html',SIDE+'''.hero-copy{top:94px;transform:none;width:52vw}.hero h1{font-size:32px}.hero-copy p{font-size:14px;line-height:1.4;margin-top:10px}.hero-copy p~*{margin-top:14px}}''')
land(P+'vera/index.html',SIDE+'''.hero-copy{justify-content:flex-start;padding-top:112px}.hero-copy h1{font-size:30px;max-width:none}.hero-copy p.sub{margin-top:2px;font-size:14px}.ask{margin-top:12px}}''','</body>')
land(P+'domain/index.html',SIDE+'''.hero-copy{align-items:flex-start}.hero-copy .inner{padding-top:88px}.hero h1{font-size:34px;max-width:9em}.hero h2{margin-top:8px;font-size:15px}.hero .cta{margin-top:14px}}''')
land('sonde/index.html',SIDE+'''.hero-copy{justify-content:flex-start;padding-top:80px}.h-hero{font-size:30px}.hero-copy p{font-size:14px;margin-top:8px}}''')
land(P+'causa/index.html',SIDE+'''.hero__copy{top:98px;left:calc(20px + 21vw);width:42vw;text-align:left}.hero__copy .h1{font-size:25px;max-width:none}.hero__sub{font-size:14px;line-height:1.35;margin-top:8px}.hero__ctas{justify-content:flex-start;margin-top:12px}.hero__ctas .btn{height:40px;padding:0 14px}
.inv{left:calc(100vw - 166px);width:300px;bottom:10px}}''')
for f in ('design-for-igaming/index.html','design-for-saas/index.html'):
    land(f,SIDE+'.st h1{top:98px!important;bottom:auto!important}}','</body>')

# ---- the first screen of the general page fits a small phone (the 3D letter gives way), and the round sound button lay on the second button of the first screen while Safari's bars are open: at the top of the page it waits above the buttons
s=rd('index.html'); s=re.sub(r'<script id="tq-sndup">.*?</script>\n?','',s,flags=re.S); s=re.sub(r'<style id="tq-sndcss">.*?</style>\n?','',s,flags=re.S)
s=s.replace('</head>','<style id="tq-sndcss">@media(max-width:880px){#sndBtn.snd{translate:0 calc(var(--sd,0px)*-1);transition:color .3s,translate .45s cubic-bezier(.16,.84,.3,1)}.hero .hero-inner{--tqs:min(74vw,380px,max(clamp(128px,calc(100svh - 425px),190px),calc(100svh - 430px - 9vw)))}.hero .hero-inner .hero-hint{top:min(calc(var(--tqs)*.868 - 16px),calc(var(--tqs) - 44px))}.hero .hero-inner .hero-foot{margin-top:clamp(12px,calc(100svh - 545px),20px);gap:clamp(8px,calc(100svh - 547px),12px)}}</style>\n</head>',1)
i=s.rfind('</body>'); wr('index.html',s[:i]+'''<script id="tq-sndup">(function(){var q=matchMedia("(max-width:880px)"),u=null,f=function(){var b=document.getElementById("sndBtn"),c=document.querySelector(".hero-cta");if(!b||!c||!c.lastElementChild)return;var d=0,y=scrollY;if(q.matches&&y<60){var H=innerHeight,k=c.lastElementChild.getBoundingClientRect(),t=k.top+y;if(k.right>document.documentElement.clientWidth-62&&t+k.height>H-62&&t<H-6)d=Math.round(H-14-t+8)}if(d!==u){u=d;b.style.setProperty("--sd",d+"px")}};addEventListener("scroll",f,{passive:true});addEventListener("resize",f);addEventListener("load",f);setTimeout(f,0);setTimeout(f,1600)})()</script>
'''+s[i:])
