#!/usr/bin/env python3
"""Causa Prima (/lp/site/causa/): speed patches. Run once from anywhere on a clean main; every replacement must match exactly once.
Nothing here changes what the page looks like or how it behaves. What each patch removes:

 F  films. The first screen's picture shared the network with three films (9 MB), so on 4G it was painted after 2.4 s and the ball's
    film came after 7 s, long after the ball had finished its entrance. Now one file at a time, in the order the page needs them:
    picture, left ball, flight, right ball, then the two lower films; a film whose section is on screen jumps the queue.
    Inside a frame on /design-for-saas/ the two lower films wait until the visitor touches the frame.
 P  picture. A portrait phone shows only the middle quarter of plate.jpg. plate-m.jpg and plate-s.jpg are the middle of the same file cut out
    without re-encoding (same DCT blocks, whole 16 px blocks, 0 of 255 difference). The picture is named in the HTML, not by the script.
 S  seeks. The films run at 24 frames a second, but the page asked for a new position whenever it moved by 1/90 s: up to four seeks in a
    row landed on the frame already shown, and each one empties the decoder and decodes from the previous key frame (4-12 frames).
    A seek is made only when the frame changes; the frame shown at every moment is the same.
 L  loops. Three animation loops and a 250 ms poll ran for ever. Now they stop when nothing changes and start on the first event.
    At rest the ball kept swinging by 1e-10 of a pixel, and each change of sign swapped two full-screen films.
 M  measurements. Each frame of the first screen read the sizes of four labels between writing them (3-4 forced layouts).
    Sizes are read once and again only when they can have changed.
 B  backdrop blur. Chrome computes backdrop-filter also for elements with opacity 0: three of the four cards over the walking film, the
    invoice and the labels over the flight. It is switched off for exactly the time they are invisible.
 G  grain. A 200% x 200% noise layer with mix-blend-mode was moved six times a second under the page: every section covers it, and over
    the bare background (#fcfcfb) overlay at 7% changes nothing in 8 bits. Every step redrew the whole window. Removed: 0 pixels differ.
 A  css animations that are off screen or inside an invisible card stand still.
 R  phones. The address bar hiding made the page re-measure every scroll trigger in the middle of a scroll (ScrollTrigger itself ignores
    that on purpose), and Lenis registered blocking touch listeners although it never cancels a touch here.
"""
import os
ROOT = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lp', 'site', 'causa')


class File:
    def __init__(self, rel):
        self.path = os.path.join(ROOT, rel); self.rel = rel
        self.s = open(self.path, encoding='utf-8', newline='').read()

    def r(self, old, new, tag):
        n = self.s.count(old)
        assert n == 1, f'{self.rel} [{tag}]: anchor found {n} times'
        self.s = self.s.replace(old, new)

    def cut(self, a, b, new, tag):
        """replace everything from a up to (not including) b"""
        assert self.s.count(a) == 1, f'{self.rel} [{tag}]: start found {self.s.count(a)} times'
        i = self.s.index(a); j = self.s.index(b, i)
        self.s = self.s[:i] + new + self.s[j:]

    def save(self):
        open(self.path, 'w', encoding='utf-8', newline='').write(self.s); print('  patched', self.rel)


# ---------------------------------------------------------------- html
h = File('index.html')
h.r('<link rel="preload" href="assets/img/plate.jpg" as="image" fetchpriority="high">\n'
    '<link rel="preload" href="media/balL.mp4" as="fetch" crossorigin fetchpriority="low">\n'
    '<link rel="preload" href="media/flight.mp4" as="fetch" crossorigin fetchpriority="low">\n',
    '<link rel="preload" href="assets/fonts/culture-500.woff2" as="font" type="font/woff2" crossorigin>\n'
    '<link rel="preload" href="assets/fonts/culture-400.woff2" as="font" type="font/woff2" crossorigin>\n', 'F P')
h.r('<img class="hero__plate" id="plate" alt="" fetchpriority="high">',
    '<picture><source media="(max-aspect-ratio: 3/5)" srcset="assets/img/plate-s.jpg"><source media="(max-aspect-ratio: 3/4)" srcset="assets/img/plate-m.jpg">'
    '<img class="hero__plate" id="plate" src="assets/img/plate.jpg" alt="" fetchpriority="high"></picture>', 'P')
h.r('window.__A={"plate": "assets/img/plate.jpg", "balL"', 'window.__A={"balL"', 'P')
h.r('<link rel="stylesheet" href="assets/style.css">', '<link rel="stylesheet" href="assets/style.css?v=2">', 'version')
h.r('<script src="assets/app.js" defer></script>', '<script src="assets/app.js?v=2" defer></script>', 'version')
h.save()

# ---------------------------------------------------------------- css
c = File('assets/style.css')
c.r('.hero__media{position:absolute;inset:0;z-index:0;transform-origin:50% 50%;will-change:transform}',
    '.hero__media{position:absolute;inset:0;z-index:0;transform-origin:50% 50%;will-change:transform;transform:translate3d(0,0,0) scale(1.04)}', 'P: the script\'s first value')
c.r('background:rgba(252,252,251,.93);backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);box-shadow:0 40px 80px -40px rgba(60,30,10,.6);font-size:13px;transition:opacity .5s,transform .7s var(--ease);pointer-events:none}',
    'background:rgba(252,252,251,.93);backdrop-filter:none;-webkit-backdrop-filter:none;box-shadow:0 40px 80px -40px rgba(60,30,10,.6);font-size:13px;transition:opacity .5s,transform .7s var(--ease),backdrop-filter 0s .5s,-webkit-backdrop-filter 0s .5s;pointer-events:none}', 'B')
c.r('.w.on{opacity:1;transform:translate(-50%,0);pointer-events:auto}',
    '.w.on{opacity:1;transform:translate(-50%,0);pointer-events:auto;backdrop-filter:blur(18px);-webkit-backdrop-filter:blur(18px);transition:opacity .5s,transform .7s var(--ease)}\n'
    '.tq-nb{backdrop-filter:none!important;-webkit-backdrop-filter:none!important}\n'
    '.tq-off,.tq-off *,.tq-off::before,.tq-off *::before{animation-play-state:paused!important}', 'B A')
c.cut('.grain{position:fixed;', '\n/* photographed garden */', '', 'G')
c.save()

# ---------------------------------------------------------------- js
j = File('assets/app.js')

# R: Lenis cancels a touch only when stopped or locked, which this page never asks for
j.r('this.element.addEventListener("touchstart",this.onTouchStart,Bi),this.element.addEventListener("touchmove",this.onTouchMove,Bi),this.element.addEventListener("touchend",this.onTouchEnd,Bi)}on(',
    'this.element.addEventListener("touchstart",this.onTouchStart,{passive:!0}),this.element.addEventListener("touchmove",this.onTouchMove,{passive:!0}),this.element.addEventListener("touchend",this.onTouchEnd,{passive:!0})}on(', 'R')

# L: ScrollTrigger's empty loop, and its poll while nothing scrolls (We is 0 once the end of a scroll has been announced)
j.r('Ul(),ef(),Tt.register(D)', 'Ul(),Tt.register(D)', 'L empty loop')
j.r('xl=function(){return re()-We>34&&(bn||', 'xl=function(){return We&&re()-We>34&&(bn||', 'L poll')

HELP = r'''var tqLenis=(q,T)=>{let on=1,idle=0,fresh=0,fd=1e3/60,A=q.animate,go=A.fromTo,tk=(r,d,f,m)=>{if(m===2)return;let t=r*1e3;fresh?(q.time=t-fd,fresh=0):q.time&&(fd=Math.min(50,Math.max(4,t-q.time)));q.raf(t);A.isRunning?idle=0:++idle>60&&(T.remove(tk),on=0)};A.fromTo=function(...a){go.apply(A,a);idle=0;on||(on=fresh=1,T.add(tk))};T.add(tk)};
var tqOff=(e,v)=>e.classList.toggle("tq-off",v),tqAway=new IntersectionObserver(L=>L.forEach(e=>tqOff(e.target,!e.isIntersecting)),{rootMargin:"60px 0px"});
'''
j.r('Wi.on("scroll",I.update),vt.ticker.add(s=>Wi.raf(s*1e3)),vt.ticker.lagSmoothing(0));',
    'Wi.on("scroll",I.update),tqLenis(Wi,vt.ticker),vt.ticker.lagSmoothing(0));[".announce",".backed__rail",".verbs__stage"].forEach(s=>F(s)&&tqAway.observe(F(s)));', 'L Lenis, A')
j.r('vt.registerPlugin(I);var F=(s,t=document)=>t.querySelector(s),', 'vt.registerPlugin(I);' + HELP + 'var F=(s,t=document)=>t.querySelector(s),', 'helpers')

# L: sections entering and leaving wake the loop
j.r('t.target===Ko&&(Ir.final=t.isIntersecting)}),{rootMargin:"10% 0px"});', 't.target===Ko&&(Ir.final=t.isIntersecting),tqGo()}),{rootMargin:"10% 0px"});', 'L')

# F: one queue for all films. S: seek only to another frame, tell whether the film still has to move
j.cut('function Cn(s,t,w){', 'var Jl=F("#plate");', r'''var tqQ=[],tqBusy=1,tqIn=self===top,tqFps=24,tqNext=()=>{if(tqBusy||!tqQ.length)return;let k=tqQ.findIndex(q=>q.now());if(k<0&&!(tqIn||tqQ[0].first))return;let q=tqQ.splice(k<0?0:k,1)[0];tqBusy=1;q.go().then(()=>{tqBusy=0;tqNext()})};
tqIn||["pointermove","pointerdown","wheel","touchstart","keydown","scroll"].forEach(n=>addEventListener(n,()=>{tqIn||(tqIn=!0,tqNext())},{passive:!0,once:!0}));
function Cn(s,t,now,first){if(!s||!t)return null;t.muted=!0,t.playsInline=!0,t.preload="auto";let i={el:t,t:0,cur:-1,k:-1,ready:!1},u=()=>{t.src=s,t.load()};return t.addEventListener("loadeddata",()=>{i.ready=!0,t.classList.add("is-ready"),tqGo()}),/^(media\/|\.\/|\/|https?:)/.test(s)?tqQ.push({now,first,go:()=>fetch(s,{priority:"low"}).then(e=>{if(!e.ok)throw 0;return e.arrayBuffer()}).then(e=>{t.src=URL.createObjectURL(new Blob([e],{type:"video/mp4"})),t.load()}).catch(u)}):(t.src=Pf(s,"video/mp4"),t.load()),i}
function vs(s,t,i=.22,e=!1){if(!s||!s.ready||!s.el.duration)return 0;let d=s.el.duration-.05;s.t=wi(s.t,t,i);let r=e?Qe(s.t,0,d):Qe(s.t,0,.999)*d,m=Math.abs(r-s.cur)>1/90;if(m&&!s.el.seeking){let k=Math.floor(r*tqFps);k!==s.k&&(s.el.currentTime=Math.max(r,(k+.05)/tqFps),s.k=k),s.cur=r,m=!1}return Math.abs(t-s.t)*(e?1:d)<1e-4?(s.t=t,m):!0}''', 'F S')
j.r('dr.plate&&Jl&&(Jl.src=dr.plate);var tu=Cn(dr.balL,F("#balL")),eu=Cn(dr.balR,F("#balR")),Tn=Cn(dr.flight,F("#flightFilm")),Bo=Cn(dr.walk,F("#verbFilm"),Promise.all([tu,eu,Tn].map(x=>x&&x.p))),Wo=Cn(dr.dusk,F("#duskFilm"),Bo&&Bo.p),',
    'dr.plate&&Jl&&(Jl.src=dr.plate);var tu=Cn(dr.balL,F("#balL"),()=>!1,1),Tn=Cn(dr.flight,F("#flightFilm"),()=>Ir.hero&&E.p>.02,1),eu=Cn(dr.balR,F("#balR"),()=>Ir.hero&&E.touched,1),Bo=Cn(dr.walk,F("#verbFilm"),()=>Ir.verbs),Wo=Cn(dr.dusk,F("#duskFilm"),()=>Ir.final),'
    'tqStart=()=>{tqBusy&&(tqBusy=0,tqNext())};!Jl||Jl.complete?setTimeout(tqStart):["load","error"].forEach(n=>Jl.addEventListener(n,tqStart,{once:!0}));var ', 'F order')

# M: sizes of the stage and of the labels, read once
j.r('nu=F("#heroCopy");function su(s){', r'''nu=F("#heroCopy"),tqB=0,tqBox=()=>tqB||(tqB={w:ge.clientWidth,h:ge.clientHeight,lw:gs.offsetWidth,lh:gs.offsetHeight,rw:ms.offsetWidth,rh:ms.offsetHeight,dw:Sn.offsetWidth,dh:Sn.offsetHeight});addEventListener("resize",()=>{tqB=0,tqGo()});new ResizeObserver(()=>{let o=tqB,n=(tqB=0,tqBox());for(let k in n)if(!o||o[k]!==n[k]){tqGo();break}}).observe(ge);function su(s){''', 'M')
j.r('function xs(s,t){let i=ge.clientWidth,e=ge.clientHeight,', 'function xs(s,t){let{w:i,h:e}=tqBox(),', 'M')

# L: everything that moves the ball wakes the loop
j.r('ge.style.cursor="grabbing",Ho=E.x,Uo=performance.now())});', 'ge.style.cursor="grabbing",Ho=E.x,Uo=performance.now(),tqGo())});', 'L grab')
j.r('else E.p<.12&&(ge.style.cursor=lu(s)?"grab":"")});', 'else E.p<.12&&(ge.style.cursor=lu(s)?"grab":"");tqGo()});', 'L pointer')
j.r('E.drag&&(E.drag=!1,ge.style.cursor="")};', 'E.drag&&(E.drag=!1,ge.style.cursor="",tqGo())};', 'L release')
j.r('E.v=2.2,si.classList.remove("is-on")});I.create({trigger:Qo,start:"top top",end:"bottom bottom",scrub:!0,onUpdate:s=>{E.p=s.progress}});',
    'E.v=2.2,si.classList.remove("is-on"),tqGo()});I.create({trigger:Qo,start:"top top",end:"bottom bottom",scrub:!0,onUpdate:s=>{E.p=s.progress,tqGo()}});', 'L hint, hero progress')
j.r('setTimeout(()=>{E.touched||si.classList.add("is-on")},1600))}', 'setTimeout(()=>{E.touched||(si.classList.add("is-on"),tqGo())},1600))}', 'L hint appears')
j.r('E.held>.35?su(!0):!e&&E.agreed&&(Math.abs(E.x)>.12||E.drag)&&su(!1)}function Df(){',
    'E.held>.35?su(!0):!e&&E.agreed&&(Math.abs(E.x)>.12||E.drag)&&su(!1);return E.intro||E.drag||!E.agreed||Math.abs(E.x)+Math.abs(E.v)+Math.abs(E.th)+Math.abs(E.thv)>1e-4}function Df(){', 'L ball at rest')
j.r('s&&s.ready&&(s.el.style.opacity=1,t&&(t.el.style.opacity=0),vs(s,Lf(Math.abs(E.x)),.5,!0))}',
    'return s&&s.ready&&(s.el.style.opacity=1,t&&(t.el.style.opacity=0),vs(s,Lf(Math.abs(E.x)),.5,!0))}', 'L')

# M, B, A: labels
j.r('function Af(s){let t=1-Ae(.02,.1,s),i=ge.clientWidth,e=ge.clientHeight,r=Yr(-1),n=Yr(1),o=(f,_)=>Math.min(f,e-_.offsetHeight-12),a=(f,_)=>Qe(f-_.offsetWidth*.5,8,i-_.offsetWidth-8);gs.style.transform=`translate(${a(r.x,gs)}px, ${o(r.y+22,gs)}px)`,ms.style.transform=`translate(${a(n.x,ms)}px, ${o(n.y+22,ms)}px)`,',
    'var tqT=-1,tqH="";function Af(s){let t=1-Ae(.02,.1,s),B=tqBox(),{w:i,h:e}=B,H=[E.agreed,si.classList.contains("is-on"),i,e,B.lw,B.rw,B.dw].join();if(t===0&&tqT===0&&H===tqH)return;(t===0)!==(tqT===0)&&([gs,ms].forEach(x=>x.classList.toggle("tq-nb",t===0)),tqOff(si,t===0)),tqT=t,tqH=H;'
    'let r=Yr(-1),n=Yr(1),o=(f,_)=>Math.min(f,e-_-12),a=(f,_)=>Qe(f-_*.5,8,i-_-8);gs.style.transform=`translate(${a(r.x,B.lw)}px, ${o(r.y+22,B.lh)}px)`,ms.style.transform=`translate(${a(n.x,B.rw)}px, ${o(n.y+22,B.rh)}px)`,', 'M B A labels')
j.r('Sn.style.transform=`translate(${l.x-Sn.offsetWidth/2}px, ${l.y-l.r-Sn.offsetHeight-10}px)`,', 'Sn.style.transform=`translate(${l.x-B.dw/2}px, ${l.y-l.r-B.dh-10}px)`,', 'M chip')
j.r('u&&ru.textContent!==u&&(ru.textContent=u);', 'u&&ru.textContent!==u&&(ru.textContent=u,tqB=0);', 'M chip text')
j.r('h.textContent!==p&&(h.textContent=p),Sn.classList.toggle("is-ok",c)}', 'h.textContent!==p&&(h.textContent=p,tqB=0),Sn.classList.toggle("is-ok",c);return!tqB}', 'M label text')

# L: the page's loop
j.cut('document.addEventListener("visibilitychange",()=>{qo=!document.hidden,', 'addEventListener("resize",()=>I.refresh());', r'''document.addEventListener("visibilitychange",()=>{qo=!document.hidden,tqGo()});var Go=0,tqR=0,tqN=0,tqDt=1/60,tqFresh=1;
/* the loop runs while something moves and two frames more; the first step after a stop is as long as an ordinary frame */
function tqGo(){tqN=2,!tqR&&qo&&(tqR=1,tqFresh=1,requestAnimationFrame(cu))}
function cu(s){tqR=0;if(!qo)return;let t=tqFresh?tqDt:Math.min(.05,Math.max(0,(s-Go)/1e3)),m=!1;tqFresh?tqFresh=0:t>.003&&(tqDt=t);Go=s;Ir.hero&&tqBox();Rf(t)&&(m=!0);if(Ir.hero){let i=E.p;i>.02&&!E.drag&&(E.x=wi(E.x,0,.12),E.v=0);let e=1-Ae(0,.08,i),a=E.pointerX*e,b=E.pointerY*e;E.px=wi(E.px,a,.05),E.py=wi(E.py,b,.05),Math.abs(E.px-a)+Math.abs(E.py-b)<1e-4?(E.px=a,E.py=b):m=!0,E.look.x=-E.px*22,E.look.y=-E.py*10,E.look.z=1.04,iu.style.transform=`translate3d(${E.look.x}px, ${E.look.y}px, 0) scale(${E.look.z})`;let r=Ae(.06,.12,i);Tn&&Tn.ready&&(Mf.style.opacity=r,vs(Tn,Ae(.1,.97,i))&&(m=!0)),iu.style.visibility=r>=1&&Tn&&Tn.ready?"hidden":"visible",r<1&&Df()&&(m=!0),Af(i)&&(m=!0);let n=Ae(0,.1,i);nu.style.opacity=1-n,nu.style.transform=`translate(-50%, ${-n*80}px)`;let o=Ae(.02,.1,i);ys.style.opacity=1-o,ys.style.translate=`0 ${o*60}px`,ys.classList.toggle("tq-nb",o>=1)}if(Ir.verbs&&Bo){let i=0;for(let r of[.25,.5,.75])i+=Ae(r-.1,r+.1,Vo.p)/3;vs(Bo,i)&&(m=!0);let e=Vo.p*4%1;Bo.el.style.transform=`scale(${1.02+.03*Math.sin(Math.PI*e)})`}if(Ir.final&&Wo){let i=Ko.getBoundingClientRect(),e=innerHeight,r=Qe(1-i.top/e,0,1.7)/1.7;vs(Wo,Ae(.1,1,r))&&(m=!0),Wo.el.style.transform=`scale(${wi(1,1.1,r)})`}(m||tqN-->0)&&(tqR=1,requestAnimationFrame(cu))}
tqGo(),tqFresh=0,Go=performance.now(),["scroll","wheel"].forEach(n=>addEventListener(n,tqGo,{passive:!0}));''', 'L loop')

# R: on a touch screen a change of height alone (the address bar) leaves every trigger where it was
j.r('addEventListener("resize",()=>I.refresh());', 'var tqW=innerWidth,tqVh=innerHeight;addEventListener("resize",()=>{if(I.isTouch===1&&innerWidth===tqW&&Math.abs(innerHeight-tqVh)<=innerHeight*.25)return;tqW=innerWidth,tqVh=innerHeight,I.refresh()});', 'R')
j.r('let _=f();addEventListener("resize",()=>{_=f()}),I.create({trigger:".plat",start:"top top",end:"bottom bottom",scrub:!0,onUpdate(d){let g=d.progress,',
    'let _=f(),q=Wt(".bars i",t),qk=[],z=I.create({trigger:".plat",start:"top top",end:"bottom bottom",scrub:!0,onUpdate:dd});addEventListener("resize",()=>{_=f(),I.isTouch===1&&z.progress>0&&dd(z)});function dd(d){let g=d.progress,', 'R dashboard follows the bar')
j.r('Wt(".bars i",t).forEach((C,B)=>{C.style.setProperty("--k",Ae(.05+B*.02,.3+B*.02,g))})}})})();',
    'q.forEach((C,B)=>{let K=Ae(.05+B*.02,.3+B*.02,g);K!==qk[B]&&(qk[B]=K,C.style.setProperty("--k",K))})}})();', 'bars')

# A: the blinking dot inside a card that has faded out; L: the section's progress wakes the loop
j.r('e=F("#verbProg"),r=-1;function n(R){R!==r&&(r=R,', 'e=F("#verbProg"),r=-1,tqC;function n(R){R!==r&&(r=R,tqOff(t[R],!1),clearTimeout(tqC),tqC=setTimeout(()=>t.forEach((x,V)=>tqOff(x,V!==r)),520),', 'A')
j.r('onUpdate(R){Vo.p=R.progress,e.style.transform', 'onUpdate(R){Vo.p=R.progress,tqGo(),e.style.transform', 'L verbs')

# L: ScrollTrigger refreshes on load by itself, just before this; M: labels may have another width once the fonts are here
j.r('addEventListener("load",()=>I.refresh());document.fonts&&document.fonts.ready.then(()=>I.refresh());', 'document.fonts&&document.fonts.ready.then(()=>{tqB=0,tqGo(),I.refresh()});', 'fonts')
j.r('(()=>{let s=document.createElement("canvas");s.width=s.height=220;let t=s.getContext("2d"),i=t.createImageData(220,220);for(let r=0;r<i.data.length;r+=4){let n=Math.random()*255;i.data[r]=i.data[r+1]=i.data[r+2]=n,i.data[r+3]=255}t.putImageData(i,0,0);let e=document.createElement("div");e.className="grain",e.setAttribute("aria-hidden","true"),e.style.backgroundImage=`url(${s.toDataURL()})`,document.body.insertBefore(e,document.body.firstChild.nextSibling)})();', '', 'G')
j.save()
