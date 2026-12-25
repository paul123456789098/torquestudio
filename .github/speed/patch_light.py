#!/usr/bin/env python3
"""Home page: what the video card has to do for every frame (25.12.2026). Run once from the repo root, after all other patches:
     python3 .github/speed/patch_light.py
Measured on the owner's own Mac (M5, 120 Hz), page standing still: 41 frames a second at "Why us", 54 at the steps, 30 at 10000 px; first scroll 19-33.
A constant load of 72% of what the card can do holds 120 there for 45 seconds, so it is the page, not the computer.
  T1  the letter stands still while the page moves (one frame of the letter costs 1-3 ms in metal and stone, 9 in fire, 21 in crystal, 31 in ice; the whole frame has 8.3)
  T2  60 pictures a second at most, also while one material turns into another (that was 120, with two letters at once); crystal and ice 30
  T3  fire, crystal and ice are worked out at 1.5 points per pixel instead of 2 and enlarged with the light of the picture
  W1  cards of "Why us": no live glass behind them (behind them there is only the soft background)
  W2  only the front card's icon plays; the blurred ones wait for their turn
  B1  the page background is one plain picture: light, shade at the edges and frame colour are put together in a small canvas when the light moves (24 a second,
      never during a scroll); the noise is a still sheet of dots on top. There were two full-window groups with a blend mode, a colour filter and a mask
  F1  the frame of the first screen is four small still pieces that only move (it was a window-sized box repainted at every step of a scroll)
  F2  the first screen leaves with the lower edge of the frame and dissolves under the menu. It used to turn half transparent as a whole, be cut by the frame
      and be crossed by the switch, and stayed so wherever the scroll stopped
  G1  no live glass anywhere on the page. One live backdrop filter in the window, even the small sound button, makes the browser put the whole window together
      by itself for every frame; with none the system takes the layers as they are: 118-120 frames a second instead of 71-109, four measurements out of four.
      The rim of the glass is the same drawn rim, plates carry a still coloured copy of the background, what goes under the menu bar dissolves in it
  R1  icons of the ring and of the steps: a drawn glow instead of a shadow filter, the depth of the ring by transparency
  H1  the soft shade of the headline around the letter is a gradient inside the words (it was a mask over 1664 x 337 px, repainted with every turn of the letter);
      hidden rings of the buttons are not laid out until the pointer comes, the faint shadow under the partner names is gone
  S1  steps: the title fades by transparency, the plate is not repainted for 0.9 s at every step
  ?frame=old brings the former first screen back (for comparison)"""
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
        print('  patched', self.rel)


h, a = File('index.html'), File('app.js')

# T1 the letter rests while the page moves (and is not drawn at all once it has faded: __tqCut)
a.rep('!(innerWidth>880&&!Se&&(window.pageYOffset||0)>innerHeight*.62*.58)',
      '!(innerWidth>880&&!Se&&((window.pageYOffset||0)>(window.__tqCut||innerHeight*.62*.58)||performance.now()<(window.__scrollQuiet||0)-70))', 'T1')
# T2 pace
a.rep('||se&&Tn>se||re&&re.busy&&re.busy();if(!Tb&&Tn-(ma.l||0)<15)return;',
      '||se&&Tn>se;if(re&&re.busy&&re.busy())Tb=0;if(!Tb&&Tn-(ma.l||0)<(re&&re.slow&&re.slow()?30:15))return;', 'T2 pace')
a.rep('return{cycle:Ea,render:wa,busy:function(){return ke!=="hold"}}',
      'return{cycle:Ea,render:wa,busy:function(){return ke!=="hold"},slow:function(){return ke==="hold"&&T&&T.material&&/^(crystal|liquid)$/.test(T.material.userData.kind||"")}}', 'T2 slow')
# H1 the letter tells the words where it stands
a.rep('we&&function(mx,my){mx!==ma.mx&&', 'we&&function(mx,my){if(window.__wm&&window.__wm(mx,my))return;mx!==ma.mx&&', 'H1')
# T3 size of the light picture
a.rep('render:function(L,oe,G,le){a.getDrawingBufferSize(t),(!e', 'render:function(L,oe,G,le){a.getDrawingBufferSize(t),tqSc(t),(!e', 'T3 main')
a.rep('var o=new W;a.getDrawingBufferSize(o),(!b.rt', 'var o=new W;a.getDrawingBufferSize(o),tqSc(o),(!b.rt', 'T3 back')
a.rep('function Wa(){', 'function tqSc(v){var k=innerWidth>880&&a.getPixelRatio()>1.6?1.5/a.getPixelRatio():1;k<1&&v.set(Math.round(v.x*k),Math.round(v.y*k))}function Wa(){', 'T3 scale')

# W1 cards
LIGHT_CSS = r'''@media(min-width:901px){html .why-slide.glass{-webkit-backdrop-filter:none!important;backdrop-filter:none!important}.why-slide:after{will-change:opacity}}@media(min-width:881px){html.hz main *,html.hz #nav,html.hz #nav *,html.hz #sndBtn,html.hz .ck,html.hz .tqsw{-webkit-backdrop-filter:none!important;backdrop-filter:none!important}html.hz .ck{background:#150e0aeb}
html.hz main :is(.svc-key,.svc-vid-alpha,.svc-poster){filter:none!important}html.hz main .svc-ic{isolation:isolate}html.hz main .svc-ic:not(.why-ic):before{content:"";position:absolute;inset:-7% -9% -19%;z-index:-1;background:radial-gradient(closest-side,rgba(224,135,31,.19),rgba(224,135,31,.13) 42%,rgba(224,135,31,.04) 76%,rgba(224,135,31,0));pointer-events:none}html.hz .rg-glow{filter:none}html.hz main .pic{animation:glin .45s ease both}@keyframes glin{from{opacity:0}}
html.hz .ret-step{transition:none}html.hz .ret-step .ret-ic{filter:none;opacity:.88;transition:opacity .9s var(--e),transform .9s var(--e)}html.hz .ret-step.on .ret-ic{opacity:1}html.hz .ret-step h3{color:#fff;opacity:.55;transition:opacity .9s var(--e),transform .9s var(--e)}html.hz .ret-step.on h3{opacity:1}}
@media(min-width:881px)and (max-width:1439px){html.hz #sndBtn{background:#160d07cc}}'''
h.rep('</style>\n</head>', '</style>\n<style id="spd-light">' + LIGHT_CSS + '</style>\n</head>', 'W1')
# W3 the glass of the front card
h.rep('c.classList.toggle("on",l<.5),c.classList.toggle("back",l>=.5)}var h=', 'c.classList.toggle("on",l<.5),c.classList.toggle("back",l>=.5)}window.__whyGl&&window.__whyGl(a,e);var h=', 'W3')
# W2 icons
h.rep('window.__vcL.forEach(function(o){if(o.vis&&(any=!0,', 'window.__vcL.forEach(function(o){if(o.vis&&o.i>=0&&innerWidth>900&&(o.sl===void 0&&(o.sl=o.c.closest(".why-slide")),o.sl)&&o.sl.classList.contains("back")){any=!0;o.v.paused||(o.v.pause(),o.v.__lastPlay=0);return}if(o.vis&&(any=!0,', 'W2')

# B1, F1, F2: the first screen and the background
HZ_CSS = r"""html.hz .bg>.mesh,html.hz .bg>.vignette{display:none!important}html.hz #fluid{visibility:hidden}html.hz .bg>.grain{mix-blend-mode:normal;opacity:1;background-image:var(--gr,none);display:block}
.bgo{position:absolute;left:0;top:0;width:100%;height:100%;display:block}.bgf{position:absolute;left:16px;right:16px;top:14px;border-radius:48px;overflow:hidden;contain:strict}.bgf canvas{position:absolute;left:-16px;top:-14px;display:block}
.hcv{position:fixed;left:0;top:0;width:100%;height:176px;z-index:196;pointer-events:none;will-change:opacity}
.hfr{position:fixed;left:16px;right:16px;top:14px;height:0;z-index:197;pointer-events:none;will-change:opacity,translate}.hfr>i{position:absolute;overflow:hidden;will-change:transform}.hfr b{position:absolute;box-sizing:border-box;height:300px;border:1px solid transparent;border-radius:48px;box-shadow:0 1px #ffffff38 inset,0 -1px #ffffff0d inset,0 44px 90px -58px #0009}html.lgx-ready .hfr b{box-shadow:inset 1.2px 1.2px 0 -.2px #ffffff4d,inset -1px -1px 0 -.2px #ffffff1c,0 22px 48px -26px #000000a6}
html.hz.wz .hero-title{-webkit-mask-image:none;mask-image:none}html.hz.wz .hero-title .wt{padding:.24em .1em;margin:-.24em -.1em;-webkit-background-clip:text;background-clip:text;-webkit-text-fill-color:transparent}html.hz .btn:not(:hover):not(:focus-visible):before{content:none}html.hz .trust-name{filter:none}html.hz .cstar{filter:none}html.hz .cstar svg{filter:drop-shadow(0 0 5px rgba(255,140,45,.75))}
.why-slide .wgl{position:absolute;inset:0;z-index:-1;border-radius:inherit;overflow:hidden;pointer-events:none}.wgl canvas{position:absolute;left:0;top:0;transform-origin:0 0;display:block;will-change:transform}
.hfr .t{left:-24px;right:-24px;top:-10px;height:98px}.hfr .t b{left:24px;right:24px;top:10px}.hfr .d{left:-24px;right:-24px;top:-88px;height:158px}.hfr .d b{left:24px;right:24px;bottom:70px}.hfr .l,.hfr .r{top:88px;width:34px;height:100px;transform-origin:0 0}.hfr .l{left:-24px}.hfr .r{right:-24px}.hfr .l b{left:24px;width:300px;top:-100px}.hfr .r b{right:24px;width:300px;top:-100px}
html.hz .hero{z-index:195;clip-path:none!important}html.hz #nav:not(.pill){box-shadow:none!important}html.hz .hero-cta,html.hz .hero-sub{will-change:opacity}
@media(max-width:900px){.wgl{display:none!important}}@media(max-width:880px){html.hz.wz .hero-title .wt{padding:0;margin:0;background-image:none!important;-webkit-text-fill-color:currentColor}}@media(max-width:880px){.bgo,.bgf,.hcv,.hfr{display:none!important}html.hz #fluid{visibility:visible}}"""

HZ_JS = r"""/* speed: .github/speed/patch_light.py */
!function(){var W=window,D=document,root=D.documentElement,bg=D.querySelector("body>.bg"),f=D.getElementById("fluid"),nav=D.getElementById("nav"),top=D.getElementById("top"),inner=D.querySelector(".hero-inner"),cta=D.querySelector(".hero-cta"),sub=D.querySelector(".hero-sub"),q=0,on=0,O,F,C,FR,T,B,L,R,sw,w=0,h=0,gain=0,p3=matchMedia("(color-gamut:p3)"),st={};
W.__navS=function(r,u,p){return p};
if(!bg||!f||!nav||!top||!inner||!("filter"in CanvasRenderingContext2D.prototype)||!("roundRect"in CanvasRenderingContext2D.prototype)||/[?&]frame=old\b/.test(location.search)||matchMedia("(prefers-reduced-motion:reduce)").matches)return;
function soft(){return/^(software|no hardware)/.test(W.__tqFlat||"")}
function cv(c,a){var e=D.createElement("canvas");e.className=c;e.__lgChk=1;e.setAttribute("aria-hidden","true");return e.getContext("2d",{alpha:!!a,colorSpace:p3.matches?"display-p3":"srgb"})}
function el(t,c,p){var e=D.createElement(t);e.className=c;e.__lgChk=1;p.appendChild(e);return e}
function css(e,k,v){var n=k+(e.__hz||(e.__hz=++q));if(st[n]!==v){st[n]=v;e.style[k]=v}}
/* the noise of the page as still black dots: the same brightness steps, no blend mode */
function noise(u){var i=new Image;if(!u)return;i.onload=function(){try{var n=160*Math.min(2,Math.max(1,Math.round(W.devicePixelRatio||1))),c=D.createElement("canvas"),x,d,v=new Float32Array(n*n),k,a,M=0,s;c.width=c.height=n;x=c.getContext("2d",{willReadFrequently:!0});x.drawImage(i,0,0,n,n);d=x.getImageData(0,0,n,n);a=d.data;for(k=0;k<v.length;k++){v[k]=.1*.8*a[4*k+3]/255*(2*(a[4*k]+a[4*k+1]+a[4*k+2])/765-1)}s=v.slice().sort();M=Math.max(0,s[Math.floor(.995*(s.length-1))]);for(k=0;k<v.length;k++){a[4*k]=a[4*k+1]=a[4*k+2]=0;a[4*k+3]=Math.round(255*Math.max(0,(M-v[k])/(1+M)))}x.putImageData(d,0,0);root.style.setProperty("--gr","url("+c.toDataURL()+")");gain=M;W.__fluidRe&&on&&fresh()}catch(e){}};i.src=u[1]}
/* light + shade at the edges, the same inside the frame with its colour, and the strip that covers what goes under the menu */
function paint(e){var x=O,a=e.width,b=e.height,c=x.canvas,k=a/w,z,g,y=176;if(c.width!==a||c.height!==b){c.width=F.canvas.width=a;c.height=F.canvas.height=b;C.canvas.width=a;C.canvas.height=Math.ceil(y*k)}
x.globalCompositeOperation="source-over";x.globalAlpha=1;x.drawImage(e,0,0);if(gain){x.globalCompositeOperation="lighter";x.globalAlpha=gain;x.drawImage(e,0,0);x.globalCompositeOperation="source-over";x.globalAlpha=1}
x.setTransform(1.25*a,0,0,.95*b,.5*a,.3*b);g=x.createRadialGradient(0,0,0,0,0,1);g.addColorStop(.36,"rgba(7,5,4,0)");g.addColorStop(.72,"rgba(7,5,4,.5)");g.addColorStop(1,"rgba(7,5,4,.92)");x.fillStyle=g;x.fillRect(-9,-9,18,18);x.setTransform(1,0,0,1,0,0);
F.filter="saturate(1.4)";F.drawImage(c,0,0);F.filter="none";W.__sat=F.canvas;W.__satN=(W.__satN||0)+1;cover();WC&&W.__whyGl(null,WP)}
/* the strip: opaque behind the menu, gone a little below it (n: 0 the first screen .. 1 the closed bar; b: height of the bar) */
var sn=0,sb=0;function strip(n,b){n=Math.round(n*24)/24;if(n!==sn||b!==sb){sn=n;sb=b;cover()}}
function cover(){var z=C,c=O.canvas,a=c.width,k=a/w,p=90-24*sn,q=172-74*sn,g,i;if(!(a>2))return;z.globalCompositeOperation="copy";z.drawImage(c,0,0);z.save();z.beginPath();z.roundRect(16*k,14*k,a-32*k,(sb||h-34)*k,Math.min(48,(sb||999)/2)*k);z.clip();z.globalCompositeOperation="source-over";z.drawImage(F.canvas,0,0);z.restore();g=z.createLinearGradient(0,p*k,0,q*k);for(i=0;i<=8;i++){var t=i/8;g.addColorStop(t,"rgba(0,0,0,"+(1-t*t*(3-2*t)).toFixed(3)+")")}z.globalCompositeOperation="destination-in";z.fillStyle=g;z.fillRect(0,0,a,z.canvas.height)}
function fresh(){W.__fluidRe();paint(f)}
/* the bright rim the lens used to draw, without the lens; overlays (an open project, the reader) keep theirs */
W.__rimOnly=function(t,u){if(!O||W.innerWidth<=880||t.closest(".pv,.rd,.pvf,.pvl,.mobile"))return 0;var g=D.getElementById(u),m=g&&g.querySelectorAll("feImage"),i=t.__rim,n;if(!m||m.length<2)return 0;i&&i.remove();n=getComputedStyle(t);i=D.createElement("i");i.className="pic";i.__lgChk=1;i.setAttribute("aria-hidden","true");i.style.cssText="inset:-"+n.borderTopWidth+";z-index:-1;border-radius:inherit;opacity:"+g.lastElementChild.getAttribute("k2")+";background:url("+m[1].getAttribute("href")+") 0 0/100% 100% no-repeat";t.style.isolation="isolate";t.insertBefore(i,t.firstChild);t.__rim=i;["backdrop-filter","-webkit-backdrop-filter"].forEach(function(p){t.style.setProperty(p,"none","important")});return 1};
function size(){w=bg.clientWidth;h=bg.clientHeight;css(F.canvas,"width",w+"px");css(F.canvas,"height",h+"px")}
function start(){O=cv("bgo");var n=D.createElement("div");n.className="bgf";n.__lgChk=1;F=cv("");if(!O||!F||!(C=cv("hcv",1)))return O=null;n.appendChild(F.canvas);var g=bg.querySelector(".grain");bg.insertBefore(O.canvas,g);bg.insertBefore(n,g);F.b=n;D.body.appendChild(C.canvas);FR=el("div","hfr",D.body);FR.setAttribute("aria-hidden","true");T=el("i","t",FR);L=el("i","l",FR);R=el("i","r",FR);B=el("i","d",FR);[T,L,R,B].forEach(function(e){el("b","",e)});n=/url\("?(.*?)"?\)$/.exec(getComputedStyle(g).backgroundImage);root.classList.add("hz");noise(n);return 1}
W.__bgCopy=function(e){if(W.innerWidth<=880||soft()||!(e.width>2))return;if(!O){if(W.__hzOff||!start())return void(W.__hzOff=1);on=1;size();paint(e);W.__wm("47%","47%");W.__navO&&(nav.__k="",W.__navO());[].forEach.call(D.querySelectorAll(".lgx-on"),function(t){t.__lgk=null});W.LGX&&W.LGX.lite();return}if(w!==bg.clientWidth||h!==bg.clientHeight)size();paint(e)};
/* r: how far the frame has closed into the menu bar (0..1), y: the scroll */
W.__hz=function(r,y,hk){if(!O||W.innerWidth<=880||soft()||!W.__fluidRe)return 0;var H=innerHeight,d=H-34,s=(d-72)*r,u=d-s,pill=r>.85,g="none",m=y-s,o,vis;if(w!==bg.clientWidth||h!==bg.clientHeight)size();
css(nav,"height",(pill?u.toFixed(1):72)+"px");nav.classList.toggle("pill",pill);css(nav,"webkitBackdropFilter",g);css(nav,"backdropFilter",g);W.__navSat=pill?null:"saturate(1.4)";
css(FR,"display",pill?"none":"block");css(C.canvas,"display",s<1?"none":"block");css(F.b,"height",u.toFixed(1)+"px");if(!pill){css(B,"transform","translateY("+u.toFixed(1)+"px)");css(L,"transform",o="scaleY("+Math.max(0,(u-176)/100).toFixed(4)+")");css(R,"transform",o)}css(C.canvas,"opacity",Math.min(1,s/36).toFixed(2));strip(Math.max(0,Math.min(1,(r-.7)/.3)),pill?Math.round(u):0);
hk(r);css(top,"marginBottom","");css(top,"clipPath","none");top.classList.toggle("hero-off",r>.74);
o=pill?0:Math.max(0,Math.min(1,(.8-r)/.14));css(inner,"transform",y?"translateY("+m.toFixed(1)+"px)":"none");css(inner,"opacity","1");css(inner,"visibility",pill?"hidden":"");[cta,sub].forEach(function(e){e&&css(e,"opacity",o.toFixed(3))});
sw||(sw=D.querySelector("body>.tqsw"));if(sw&&sw.parentNode===D.body){css(sw,"translate",pill?"":"0 "+m.toFixed(1)+"px");css(sw,"opacity",o.toFixed(3));css(sw,"pointerEvents",o<.5?"none":"")}
W.__tqCut=.62*H*.54;return 1};
/* the glass of the front card of "Why us": the coloured background, held still while the card turns; it goes out as the card steps back */
var WC=null,WP=0;W.__whyGl=function(a,p){if(!O||W.innerWidth<=900||!W.__sat)return;WP=p;WC||(WC=a.map(function(e){var b=el("i","wgl",e),x=cv("");e.insertBefore(b,e.firstChild);b.appendChild(x.canvas);return{e:e,b:b,x:x,n:0}}));WC.forEach(function(o,i){var k=Math.max(0,1-1.9*Math.abs(i-p)),r,z,s;css(o.b,"opacity",k.toFixed(3));css(o.b,"display",k?"block":"none");if(!k)return;r=o.e.getBoundingClientRect();if(r.bottom<-50||r.top>innerHeight+50)return;s=W.__sat;z=r.height/(o.e.offsetHeight||1)||1;if(o.n!==W.__satN){o.n=W.__satN;if(o.x.canvas.width!==s.width||o.x.canvas.height!==s.height){o.x.canvas.width=s.width;o.x.canvas.height=s.height}o.x.drawImage(s,0,0)}css(o.x.canvas,"width",w+"px");css(o.x.canvas,"height",h+"px");css(o.x.canvas,"transform","scale("+(1/z).toFixed(4)+") translate("+(-r.left).toFixed(1)+"px,"+(-r.top).toFixed(1)+"px)")})};
/* the shade of the headline around the letter, inside the words themselves */
var wl=0,wx=-99,wy=-99,ws=null;W.__wm=function(a,b){if(!O||W.innerWidth<=880||soft())return 0;var t=performance.now(),x=parseFloat(a),y=parseFloat(b),e;if(Math.abs(x-wx)<.25&&Math.abs(y-wy)<.35||t-wl<70)return 1;ws=ws||D.querySelector(".hero-title");if(!ws)return 0;wl=t;wx=x;wy=y;ws.style.setProperty("--mx",a);ws.style.setProperty("--my",b);var A=ws.offsetWidth,H=ws.offsetHeight,L=[].map.call(ws.querySelectorAll(".wt"),function(i){for(var X=0,Y=0,u=i;u&&u!==ws;u=u.offsetParent)X+=u.offsetLeft,Y+=u.offsetTop;return[i,X,Y]});L.forEach(function(o){o[0].style.backgroundImage="radial-gradient("+(.54*A).toFixed(0)+"px "+(.64*H).toFixed(0)+"px at "+(A*x/100-o[1]).toFixed(1)+"px "+(H*y/100-o[2]).toFixed(1)+"px,rgba(255,255,255,.18) 12%,rgba(255,255,255,.5) 36%,#fff 72%)"});root.classList.add("wz");return 1};
var wr=0;addEventListener("scroll",function(){WC&&!wr&&(wr=requestAnimationFrame(function(){wr=0;W.__whyGl(null,WP)}))},{passive:!0});
/* a narrow window goes back to the layout of a phone */
addEventListener("resize",function(){if(O&&W.innerWidth<=880){st={};[inner,cta,sub,sw].forEach(function(e){if(e){e.style.opacity=e.style.transform=e.style.visibility=e.style.translate=e.style.pointerEvents=""}})}});
p3.addEventListener&&p3.addEventListener("change",function(){location.reload})}();"""
i = h.s.index('<script id="spd-frame">'); j = h.s.index('</script>', i)
h.s = h.s[:i] + '<script id="spd-frame">' + HZ_JS + h.s[j:]
h.rep('</style>\n</head>', HZ_CSS + '</style>\n</head>', 'HZ css')
h.rep('s.__k=K;t&&t.offsetHeight;var c=s.getBoundingClientRect()', 's.__k=K;if(t&&window.__hz&&window.__hz(r,window.pageYOffset||0,__hk)){i=!1;return}t&&t.offsetHeight;var c=s.getBoundingClientRect()', 'HZ scroll')
# G1 plates over the bare background: drawn rim, no lens
h.rep('u||l(u=o[s]="lgx"+ ++a,r,i,n,e),t.style.setProperty(', 'u||l(u=o[s]="lgx"+ ++a,r,i,n,e);if(window.__rimOnly&&window.__rimOnly(t,u))return;t.style.setProperty(', 'G1 lens')
# plates: a still coloured copy of the background instead of a picture blurred anew at every step
h.rep('function make(o,c,r){var v=c.backdropFilter,', 'function bf(e,c){return root.classList.contains("hz")?e.matches(".sl-glass")?"blur(22px) saturate(1.3)":"blur(11px) saturate(1.4)":c.backdropFilter}function hang(o,X,Y){if(o.tk!==W.__satN){o.tk=W.__satN;var s=W.__sat,k=o.k.canvas;if(k.width!==s.width||k.height!==s.height){k.width=s.width;k.height=s.height}o.k.drawImage(s,0,0)}o.k.canvas.style.transform="translate("+-X+"px,"+-Y+"px)"}function make(o,c,r){var v=bf(o.e,c);if(!o.card&&W.__sat){o.w=r.w;o.h=r.h;o.sh=[];o.tk=0;o.k=cv(W.__sat.width,W.__sat.height);o.draw=hang;o.k.canvas.style.cssText="position:absolute;left:0;top:0;width:"+bg.clientWidth+"px;height:"+bg.clientHeight+"px;will-change:transform";return!0}var ', 'G1 plates')
h.rep('function under(o){var e=o.e,c=getComputedStyle(e),r,i,z;if(!c.backdropFilter||c.backdropFilter==="none"||', 'function under(o){var e=o.e,c=getComputedStyle(e),r,i,z;if(bf(e,c)==="none"||', 'G1 under')
h.rep('if(!u||a.classList.contains("on")||!c.backdropFilter||c.backdropFilter==="none"||', 'if(!u||a.classList.contains("on")||bf(e,c)==="none"||', 'G1 cover')
h.rep('new MutationObserver(function(){if(o.card.classList.contains("on"))off(o,1e9);', 'new MutationObserver(function(){if(root.classList.contains("hz"))return;if(o.card.classList.contains("on"))off(o,1e9);', 'G1 open card')
h.rep('function heroCan(){return!hero&&', 'function heroCan(){return!1&&!hero&&', 'G1 first screen pictures')
# R1 ring
h.rep('e.style.opacity=s.toFixed(2),e.style.zIndex=Math.round(o+1e3),e.style.filter=o<0?"brightness(.55) saturate(.75) blur("+(-o/y*2).toFixed(1)+"px)":"",', 'e.style.opacity=(document.documentElement.classList.contains("hz")?s*(o<0?Math.max(.6,1+2*o/y):1):s).toFixed(2),e.style.zIndex=Math.round(o+1e3),e.style.filter=o<0&&!document.documentElement.classList.contains("hz")?"brightness(.55) saturate(.75) blur("+(-o/y*2).toFixed(1)+"px)":"",', 'R1 depth')
sw = File('lp/switch.js')
sw.rep("function chrome(){return all('header.nav').slice(0,1)}\n", "function chrome(){return all('header.nav').slice(0,1).concat(all('body>.hfr'))}\n", 'F1 with the menu')
sw.save()

a.save()
ver = hashlib.sha256(a.s.encode()).hexdigest()[:8]
h.s, n = re.subn(r'app\.js\?v=[0-9a-f]+', 'app.js?v=' + ver, h.s)
assert n >= 1
sv = hashlib.sha256(sw.s.encode()).hexdigest()[:8]
h.save()
print('app.js?v=' + ver, 'switch.js?v=' + sv)
for q in ['index.html'] + [os.path.join(d, n) for d, _, ns in os.walk(ROOT) for n in ns if n.endswith('.html') and '.github' not in d and os.sep + '.git' not in d]:
    q = os.path.join(ROOT, os.path.relpath(q, ROOT)) if os.path.isabs(q) else os.path.join(ROOT, q)
    t = open(q, encoding='utf-8', newline='').read()
    z = re.sub(r'(lp/switch\.js\?v=)[0-9a-f]+', r'\g<1>' + sv, t)
    if z != t:
        open(q, 'w', encoding='utf-8', newline='').write(z)
        print('  switch version in', os.path.relpath(q, ROOT))
