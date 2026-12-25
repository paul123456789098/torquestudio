#!/usr/bin/env python3
"""iGaming and SaaS pages: what the browser and the video card do for every step of a scroll (25.12.2026). Run once from the repo root, after all other patches:
     python3 .github/speed/patch_light_niche.py
Counted in the lab, first screen of iGaming, window 1512x827 at 2x: the frame (a window-sized box whose height and fill change with every step) was painted anew in 80-97 pieces per step.
  N1  the frame of the first screen is four small still pieces that only move, its dark fill is a plain sheet that only changes its transparency
  N2  the stage is cut by the lower edge of the frame with two opposite shifts instead of a rounded mask redrawn at every step
  N3  no live glass anywhere in the page (one live backdrop filter in the window, even the small sound button, makes Chrome on a Mac put the whole window together
      by itself for every frame, see patch_light.py): the plates and the menu bar carry a small coloured, blurred copy of the page background taken from the 3D canvas
      right after it is drawn, only while such a plate is near; the rim is the same drawn rim
  N4  what goes under the menu bar dissolves in the background instead of showing through it
  N5  hidden rings of the buttons are not laid out until the pointer comes
Only in Chrome and its relatives, windows wider than 880 px. ?frame=old brings the former page back (for comparison)."""
import hashlib, os, re, sys

ROOT = os.path.realpath(sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..'))


class File:
    def __init__(self, rel):
        self.rel, self.path = rel, os.path.join(ROOT, rel)
        self.s = open(self.path, encoding='utf-8', newline='').read()

    def rep(self, old, new, tag, count=1):
        n = self.s.count(old)
        assert n == count, f'{self.rel} {tag}: anchor found {n} times'
        self.s = self.s.replace(old, new)

    def save(self):
        open(self.path, 'w', encoding='utf-8', newline='').write(self.s)


CSS = r'''<style id="spd-nz">/* speed: .github/speed/patch_light_niche.py */
.hfr{position:fixed;left:16px;right:16px;top:14px;height:0;z-index:199;pointer-events:none;will-change:opacity,translate}.hfr>i{position:absolute;overflow:hidden;will-change:transform}.hfr b{position:absolute;box-sizing:border-box;height:300px;border:1px solid transparent;border-radius:48px;box-shadow:0 1px #ffffff38 inset,0 -1px #ffffff0d inset,0 44px 90px -58px #0009}html.lgx-ready .hfr b{box-shadow:inset 1.2px 1.2px 0 -.2px #ffffff4d,inset -1px -1px 0 -.2px #ffffff1c,0 22px 48px -26px #000000a6}
.hfr .t{left:-24px;right:-24px;top:-10px;height:98px}.hfr .t b{left:24px;right:24px;top:10px}.hfr .d{left:-24px;right:-24px;top:-88px;height:158px}.hfr .d b{left:24px;right:24px;bottom:70px}.hfr .l,.hfr .r{top:88px;width:34px;height:100px;transform-origin:0 0}.hfr .l{left:-24px}.hfr .r{right:-24px}.hfr .l b{left:24px;width:300px;top:-100px}.hfr .r b{right:24px;width:300px;top:-100px}
.hfb{position:fixed;left:16px;right:16px;top:14px;border-radius:48px;overflow:hidden;contain:strict;z-index:198;pointer-events:none}.hfb i{position:absolute;left:0;top:0;width:100%;height:100vh;background:#0b0705;opacity:0;will-change:opacity}
.hcv{position:fixed;left:0;top:0;width:100%;height:120px;z-index:196;pointer-events:none;opacity:0;will-change:opacity}
@media(min-width:881px){html.nzf .stw{position:sticky;top:0;height:100vh;overflow:hidden;will-change:transform}html.nzf .stw>.st{position:absolute;left:0;right:0;top:0;clip-path:none!important;will-change:transform}html.nzf #nav:not(.pill){box-shadow:none!important}
html.nz main *,html.nz #nav,html.nz #nav *,html.nz .tq-snd,html.nz .ck,html.nz .tqsw{-webkit-backdrop-filter:none!important;backdrop-filter:none!important}html.nz .ck{background:#150e0af5}html.nz .tq-snd{background:#160d07b8}html.nz .wv .wtag{background:#0b0705d9}
html.nz .btn:not(:hover):not(:focus-visible):before{content:none}
html.nz .pl{position:absolute!important;z-index:-2!important;margin:0!important;padding:0!important;display:block;border-radius:inherit;overflow:hidden;pointer-events:none;background:inherit}html.nz .pl:after{content:"";position:absolute;inset:0;background:inherit;border-radius:inherit}html.lgx-ready .lgx-css>.pl:before,html.lgx-ready .nav.pill>.pl:before{content:"";position:absolute;inset:1px;z-index:1;border-radius:inherit;box-shadow:inset 1.2px 1.2px 0 -.2px #ffffff4d,inset -1px -1px 0 -.2px #ffffff1c}html.lgx-ready .nav.pill>.pl:before{inset:0}.pl canvas{position:absolute;left:0;top:0;display:block;transform-origin:0 0;will-change:transform}
html.nz #nav>.pl{inset:0;opacity:0;transition:opacity var(--t-base) var(--e)}html.nz #nav.pill>.pl{opacity:1}
body.pv-open>.hcv,body.pv-open>.hfr,body.pv-open>.hfb{opacity:0!important;transition:opacity .45s var(--e)}html.tq-hid>body>.hcv,html.tq-hid>body>.hfr,html.tq-hid>body>.hfb{visibility:hidden!important}}
@media(max-width:880px){.hcv,.hfr,.hfb{display:none!important}main .pl,#nav>.pl{display:none!important}}</style>
'''

JS = r'''<script id="spd-nz">/* speed: .github/speed/patch_light_niche.py */
!function(){var W=window,D=document,root=D.documentElement,nav=D.getElementById("nav"),st=D.querySelector(".st"),en=D.getElementById("end");
if(!nav||!st||!(W.chrome||/Chrome\//.test(navigator.userAgent))||!("filter"in CanvasRenderingContext2D.prototype)||/[?&]frame=old\b/.test(location.search)||matchMedia("(prefers-reduced-motion:reduce)").matches)return;
var S={},q=0,on=0,nz=0,FR,T,L,R,B,FB,FI,SW,pill=0,raw,sat,C,PL=null,NP,ver=0,w=0,h=0,pr=0,last=-1e9;
function css(e,k,v){var n=k+(e.__nz||(e.__nz=++q));if(S[n]!==v){S[n]=v;e.style[k]=v}}
function el(t,c,p){var e=D.createElement(t);e.className=c;e.__lgChk=1;e.setAttribute("aria-hidden","true");p.appendChild(e);return e}
function cv(c){var e=D.createElement("canvas");e.className=c;e.__lgChk=1;e.setAttribute("aria-hidden","true");return e.getContext("2d")}
function wide(){return W.innerWidth>880}
/* ---- the frame ---- */
function build(){on=1;FB=el("div","hfb",D.body);FI=el("i","",FB);FR=el("div","hfr",D.body);T=el("i","t",FR);L=el("i","l",FR);R=el("i","r",FR);B=el("i","d",FR);[T,L,R,B].forEach(function(e){el("b","",e)});SW=D.createElement("div");SW.className="stw";st.parentNode.insertBefore(SW,st);SW.appendChild(st);root.classList.add("nzf")}
/* u: height of the frame, k: how far it has closed into the menu bar, p: closed, end: the closing screen */
W.__nzf=function(u,k,p,end){if(!wide())return 0;if(!on)build();var g=p&&!nz?W.__navGlass||"blur(18px) saturate(1.3)":"none",c=Math.min(88,u/2),d=innerHeight-14-u,o;pill=p;
css(nav,"height",(p?u.toFixed(1):72)+"px");nav.classList.toggle("pill",p);css(nav,"webkitBackdropFilter",g);css(nav,"backdropFilter",g);css(nav,"background","");css(FR,"display",p?"none":"block");css(FB,"height",u.toFixed(1)+"px");css(FI,"opacity",k<=0?"0":(.94*k*k).toFixed(3));css(FB,"visibility",k<=0?"hidden":"visible");
if(!p){css(T,"height",(c+10).toFixed(1)+"px");css(B,"top",(-c).toFixed(1)+"px");css(B,"height",(c+70).toFixed(1)+"px");css(B,"transform","translateY("+u.toFixed(1)+"px)");css(L,"transform",o="scaleY("+Math.max(0,(u-176)/100).toFixed(4)+")");css(R,"transform",o)}
css(st,"visibility",p&&!end?"hidden":"");o=p||end?0:d;css(SW,"transform",o?"translateY("+(-o).toFixed(1)+"px)":"none");css(st,"transform",o?"translateY("+o.toFixed(1)+"px)":"none");nz&&later();return 1};
/* ---- the glass ---- the cards of "How it works" had none to see: their parent is a layer of its own, so their filter found nothing behind them */
function plates(){PL=[].map.call(D.querySelectorAll("main .svc-plaque"),function(e){return{e:e,near:0,n:0,x:null,b:null}});var io=new IntersectionObserver(function(l){l.forEach(function(z){PL.forEach(function(o){if(o.e===z.target){o.near=z.isIntersecting?1:0;o.near&&later()}})})},{rootMargin:"400px 0px"});PL.forEach(function(o){io.observe(o.e)});addEventListener("scroll",later,{passive:!0});addEventListener("resize",later);D.addEventListener("transitionend",function(e){PL.some(function(o){return o.near&&o.e===e.target})&&later()});
NP={e:nav,near:1,n:0,fix:1,x:cv(""),b:el("i","pl",nav)};NP.b.appendChild(NP.x.canvas);nav.insertBefore(NP.b,nav.firstChild);nav.style.isolation="isolate"}
function use(){return pill||PL&&PL.some(function(o){return o.near})}
function later(){pr||(pr=requestAnimationFrame(function(){pr=0;hang()}))}
function hang(){if(!nz||!wide()||!ver)return;var l=PL.filter(function(o){return o.near}).map(function(o){if(!o.b){var c=getComputedStyle(o.e);o.b=el("i","pl",o.e);o.b.style.inset="-"+c.borderTopWidth+" -"+c.borderRightWidth+" -"+c.borderBottomWidth+" -"+c.borderLeftWidth;o.x=cv("");o.b.appendChild(o.x.canvas);c.position==="static"&&(o.e.style.position="relative");o.e.style.isolation="isolate"}return[o,o.b.getBoundingClientRect(),o.b.offsetWidth]}),e=en?en.getBoundingClientRect().top:1e9;
l.forEach(function(z){var o=z[0],r=z[1],k=z[2]?r.width/z[2]:1,c=o.x.canvas;if(!r.width)return;fill(o);css(c,"transform",(Math.abs(k-1)>.0005?"scale("+(1/k).toFixed(4)+") ":"")+"translate("+(-r.left).toFixed(1)+"px,"+(-r.top).toFixed(1)+"px)")});
if(pill){fill(NP);css(NP.x.canvas,"transform","translate(-17px,-15px)")}css(C.canvas,"opacity",pill?Math.max(0,Math.min(1,(e-20)/100)).toFixed(2):"0")}
function fill(o){var s=sat.canvas,c=o.x.canvas;if(o.n===ver)return;o.n=ver;if(c.width!==s.width||c.height!==s.height){c.width=s.width;c.height=s.height}o.x.drawImage(s,0,0);css(c,"width",w+"px");css(c,"height",h+"px")}
/* the picture of the background, a quarter of its size; asked for right after the 3D has been drawn */
W.__glc=function(g){if(!wide()||!(g.width>2)||/^(software|no hardware)/.test(W.__tqFlat||""))return;if(!nz){nz=1;raw=cv("");sat=cv("");C=cv("hcv");D.body.appendChild(C.canvas);root.classList.add("nz");nav.__nz&&["webkitBackdropFilter","backdropFilter"].forEach(function(k){css(nav,k,"none")});[].forEach.call(D.querySelectorAll(".lgx-on"),function(t){t.__lgk!=="skip"&&(t.__lgk=null)});W.LGX&&W.LGX.lite();plates()}
if(!use())return;var n=performance.now();if(ver&&n-last<28)return;last=n;var a=Math.ceil(innerWidth/4),b=Math.ceil(innerHeight/4),i,z,t;w=innerWidth;h=innerHeight;if(raw.canvas.width!==a||raw.canvas.height!==b){raw.canvas.width=sat.canvas.width=C.canvas.width=a;raw.canvas.height=sat.canvas.height=b;C.canvas.height=30;css(C.canvas,"height","120px")}
raw.drawImage(g,0,0,a,b);sat.filter="saturate(1.4)";sat.drawImage(raw.canvas,0,0);sat.filter="blur(3.5px) saturate(1.4)";sat.drawImage(raw.canvas,0,0);ver++;
z=C;z.globalCompositeOperation="copy";z.drawImage(raw.canvas,0,0);t=z.createLinearGradient(0,85/4,0,106/4);for(i=0;i<=8;i++){var x=i/8;t.addColorStop(x,"rgba(0,0,0,"+(1-x*x*(3-2*x)).toFixed(3)+")")}z.globalCompositeOperation="destination-in";z.fillStyle=t;z.fillRect(0,0,a,30);hang()};
/* the bright rim the lens used to draw, without the lens; overlays keep theirs */
W.__rimOnly=function(t,u){if(!nz||!wide()||t.closest(".pv,.pvf,.pvl,.mobile,#case,#lb"))return 0;var g=D.getElementById(u),m=g&&g.querySelectorAll("feImage"),i=t.__rim,n;if(!m||m.length<2)return 0;i&&i.remove();n=getComputedStyle(t);i=D.createElement("i");i.className="pic";i.__lgChk=1;i.setAttribute("aria-hidden","true");i.style.cssText="position:absolute;display:block;pointer-events:none;inset:-"+n.borderTopWidth+";z-index:-1;border-radius:inherit;opacity:"+g.lastElementChild.getAttribute("k2")+";background:url("+m[1].getAttribute("href")+") 0 0/100% 100% no-repeat";n.position==="static"&&(t.style.position="relative");t.style.isolation="isolate";t.insertBefore(i,t.firstChild);t.__rim=i;["backdrop-filter","-webkit-backdrop-filter"].forEach(function(p){t.style.setProperty(p,"none","important")});return 1};
/* a narrow window goes back to the layout of a phone */
addEventListener("resize",function(){if(on&&!wide()){S={};[nav,st,SW].forEach(function(e){["height","transform","visibility","background"].forEach(function(k){e.style[k]=""})})}})}();</script>
'''

out = []
for page in ['design-for-igaming', 'design-for-saas']:
    a = File(page + '/app.js')
    a.s, n = re.subn(r'(\w+)\.render\((\w+,\w+)\),(\w+)&&\3\.post&&\3\.post\((\w+,\w+)\)\}', r'\1.render(\2),\3&&\3.post&&\3.post(\4),window.__glc&&window.__glc(\1.domElement)}', a.s)
    assert n == 1, (page, 'render hook', n)
    a.save()
    ver = hashlib.sha256(a.s.encode()).hexdigest()[:8]
    h = File(page + '/index.html')
    h.s, n = re.subn(r"app\.js\?v=[0-9a-f]+", 'app.js?v=' + ver, h.s)
    assert n == 2, (page, 'version', n)
    h.rep('</style>\n</head>', '</style>\n' + CSS + '</head>', 'css')
    h.rep('navK=k;nv.style.height=H+\'px\';var p=k>.995;', 'navK=k;var p=k>.995;if(window.__nzf&&window.__nzf(H,k,p,end)){CLP=end?null:p?[0,0,0,0,0]:[16,14,document.documentElement.clientWidth-16,14+H,Math.min(48,H/2)];return}nv.style.height=H+\'px\';', 'N1 frame')
    j = h.s.rindex('<script>', 0, h.s.index('function navf(y)'))
    h.s = h.s[:j] + JS + h.s[j:]
    h.rep('u||l(u=o[s]="lgx"+ ++a,r,i,n,e),t.style.setProperty(', 'u||l(u=o[s]="lgx"+ ++a,r,i,n,e);if(window.__rimOnly&&window.__rimOnly(t,u))return;t.style.setProperty(', 'N3 lens')
    h.rep('for(;u.length&&t.timeRemaining()>4;){var e=u.shift();', 'for(var _k=0;u.length&&(t.timeRemaining()>4||t.didTimeout&&!_k);_k=1){var e=u.shift();', 'N3 lens queue')
    # a laptop under 20% of battery (Chrome holds every page at 30 frames a second) was taken for a slow computer and lost its glass
    h.rep('function flat(why,keep){if(window.__tqFlat)return;', 'function flat(why,keep){if(window.__tqFlat||/^(frames|slow taps)/.test(why)&&D.classList.contains("nz"))return;', 'N3 battery')
    h.save()
    out.append(page + ' app.js?v=' + ver)
print('\n'.join(out))
