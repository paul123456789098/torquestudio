#!/usr/bin/env python3
"""Speed patches for the home page, second wave (index.html, app.js). Run once from the repo root on a clean main:
     python3 .github/speed/patch_home_2.py
Every patch is an exact replacement with exactly one match (checked); app.js gets a new ?v= from its content.
What was found and how it was measured: .github/speed/reports/home.md

  F1  the frame of the first screen: saturate(1.4) as a full-screen backdrop filter -> the background drawn a second time, saturated,
      clipped to the frame. Same pixels (max 4-7 of 255, more than 2 levels in under 0.07% of pixels), redrawn at the pace of the background.
  K1  glass over the bare background (sections, contacts; on the resting first screen also the audience capsule, the sound button and
      the cookie card of a first visit) and over the still cover of a closed work card:
      the same filter with the same numbers drawn by the same engine into a small picture under the plate, at the pace of the background,
      instead of a live backdrop filter on every frame of the screen; plates inside other plates get their flat colour directly
  I1-I6  loops and endless animations that ran on every frame of the screen with nothing to change: parallax, cursor star, background timer,
      sound levels, an unused SVG filter, decorations of sections that are off the screen
  N1-N2  scroll handlers that measured and wrote the same values on every frame
  D1  the soft mask of the headline moves in steps of 0.1% instead of 0.01%
  E1-E4  3D: fire pressure 22 passes -> 11, water waves drawn only where there is water, flames in the same multisampled pass as the letter,
      the distance atlas of the water filled 5 times faster
  L1-L5  loading: 3 throw-away WebGL contexts and 1 unused one less, shaders linked without stopping the page, letter files asked for earlier
  S1-S2  videos and covers start one at a time, ahead, in a quiet moment
  G1  trial, off by default: ?glass=still (the rest of the live glass turns into pictures while the page is being scrolled)
Address switches for comparison on a real video card: ?frame=old (F1 and K1 off), ?pic=off (K1 off), ?glass=still (G1 on)."""
import hashlib, os, re, sys

ROOT = sys.argv[1] if len(sys.argv) > 1 else os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..')


class File:
    def __init__(self, rel):
        self.rel, self.path = rel, os.path.join(ROOT, rel)
        self.s = open(self.path, encoding='utf-8', newline='').read()

    def rep(self, old, new, tag, count=1):
        n = self.s.count(old)
        assert n == count, f'{self.rel} {tag}: anchor found {n} times'
        self.s = self.s.replace(old, new)

    def before(self, anchor, text, tag):
        n = self.s.count(anchor)
        assert n == 1, f'{self.rel} {tag}: anchor found {n} times'
        self.s = self.s.replace(anchor, text + anchor)

    def save(self):
        open(self.path, 'w', encoding='utf-8', newline='').write(self.s)
        print('  patched', self.rel)


def lean(t):
    """the page gets the scripts without the comments that stand on their own lines; the comments stay here"""
    return '/* speed: .github/speed/patch_home_2.py */\n' + re.sub(r'^/\*.*?\*/\n', '', t, flags=re.S | re.M)


h = File('index.html')
a = File('app.js')

FRAME_CSS = r'''.bgx{position:absolute;inset:0;isolation:isolate}.bgx-s{filter:saturate(1.4)}.tqs{position:absolute;z-index:31;pointer-events:none;-webkit-backdrop-filter:saturate(1.4);backdrop-filter:saturate(1.4)}html.nv-c #nav .nav-cta{-webkit-backdrop-filter:none;backdrop-filter:none}'''

IDLE_CSS = r'''.anof .hero-title .wt,.anof .hero-hint svg,.anof .plaque-ring b,.anof .about-plaque:after,.anof .dlb-live i,.anof .rd-orb i,body:not(.rd-open):not(.rd-closing)>.rd .rd-orb i{animation-play-state:paused!important}'''

NEST_CSS = r'''.pic{position:absolute;display:block;overflow:hidden;pointer-events:none}@media(min-width:881px){html.lgx-ready:not(.tq-flat) :is(.svc-plaque :is(.faq-item,.cta-pill).lgx-rim,.about-plaque :is(.morph,.resume-close).lgx-rim,.nav.pill .nav-cta){-webkit-backdrop-filter:none;backdrop-filter:none;isolation:isolate}html.lgx-ready:not(.tq-flat) .svc-plaque :is(.faq-item,.cta-pill).lgx-rim{background-color:#2e282133}html.lgx-ready:not(.tq-flat) .svc-plaque .faq-item.lgx-rim:is(.open,:hover){background-color:#423c3537}html.lgx-ready:not(.tq-flat) .svc-plaque .cta-pill.lgx-rim:hover{background-color:#59534e3d}html.lgx-ready:not(.tq-flat) .about-plaque .morph.lgx-rim{background-color:#100a0333}html.lgx-ready:not(.tq-flat) .about-plaque .resume-close.lgx-rim{background-color:#150d0799}html.lgx-ready:not(.tq-flat) .about-plaque .resume-close.lgx-rim:hover{background-color:#1f120ac6}html.lgx-ready:not(.tq-flat) .nav.pill .nav-cta:not(:hover){background-color:#1c171283}}'''

FRAME_JS = lean(r'''/* speed: the colour of the first-screen frame (#nav, saturate 1.4) without a full-screen backdrop filter.
 Behind the frame there is only the page background, so the background is drawn a second time, already saturated, clipped to the frame:
 the same operation on the same pixels, but at the background's own pace (24 a second), not on every frame of the screen.
 The audience capsule stands between the background and the frame: under it the background stays raw, over it a small plate does what the frame did.
 ?frame=old brings the backdrop filter back (for comparison). */
!function(){var W=window,D=document,bg=D.querySelector("body>.bg"),f=D.getElementById("fluid"),nav=D.getElementById("nav"),on=0,A,P,S,sw,swr=null,geo="",bw=0,bh=0,OFF="display:none";
W.__navS=function(r,u,p){return p};
if(!bg||!f||!nav||!(W.chrome||/Chrome\//.test(navigator.userAgent))||!(W.CSS&&CSS.supports("backdrop-filter","blur(1px)"))||/[?&]frame=old\b/.test(location.search)||matchMedia("(prefers-reduced-motion:reduce)").matches)return;
function box(c){var b=D.createElement("div"),v=D.createElement("canvas"),x=null,k=[v];b.className="bgx "+c;v.className="fluid";b.appendChild(v);["grain","vignette"].forEach(function(n){var e=D.createElement("div");e.className=n;b.appendChild(e);k.push(e)});b.style.cssText=OFF;bg.appendChild(b);
try{x=v.getContext("2d",{alpha:!1})}catch(e){}return{b:b,v:v,x:x,k:k,s:OFF,on:0}}
function put(o,s){if(o.s!==s){o.s=s;o.b.style.cssText=s;return 1}}
function copy(o,e){if(o.v.width!==e.width||o.v.height!==e.height){o.v.width=e.width;o.v.height=e.height}o.x.drawImage(e,0,0)}
function meas(){bw=bg.clientWidth;bh=bg.clientHeight;if(!sw)sw=D.querySelector("body>.tqsw");swr=null;if(!sw)return;var q=sw.getBoundingClientRect(),y=W.pageYOffset||0;if(q.width)swr=[Math.floor(q.left),Math.floor(q.top+y),Math.ceil(q.right),Math.ceil(q.bottom+y)]}
function off(){if(on){on=0;W.__navSat=null;D.documentElement.classList.remove("nv-c");put(A,OFF);put(P,OFF);put(S,OFF);P.on=0}}
/* no video card: copying a picture is dearer there than the filter itself, so such computers keep the old way */
function soft(){return/^(software|no hardware)/.test(W.__tqFlat||"")}
W.__bgCopy=function(e){if(on){if(soft())return void again();copy(A,e);P.on&&copy(P,e)}};
W.__navS=function(r,u,p){
if(r>.85||W.innerWidth<=880||W.__tqp||W.__navOld||soft()||!W.__fluidRe||!(f.width>2)){off();return p}
if(!A){A=box("bgx-s");P=box("bgx-p");S={b:D.createElement("i"),s:""};S.b.className="tqs";S.b.setAttribute("aria-hidden","true");put(S,OFF);S.b.__lgChk=1;D.body.appendChild(S.b);if(!A.x||!P.x){W.__navOld=1;return p}}
var g=W.innerWidth+"x"+W.innerHeight,y=W.pageYOffset||0,fresh=!on,nb=14+u;
if(geo!==g||!swr){geo=g;meas()}
put(A,"clip-path:inset(14px 16px "+(bh-nb)+"px round 48px)");
if(!W.__navPic&&swr&&swr[1]-y<nb&&swr[3]-y>14){var t=swr[1]-y,l=swr[0],w=swr[2]-l,h=swr[3]-swr[1];
if(put(P,"overflow:hidden;left:"+l+"px;top:"+t+"px;width:"+w+"px;height:"+h+"px;right:auto;bottom:auto")){P.k[0].style.cssText="left:"+-l+"px;top:"+-t+"px;width:"+bw+"px;height:"+bh+"px;right:auto;bottom:auto";P.k[1].style.backgroundPosition=P.k[2].style.backgroundPosition=-l+"px "+-t+"px";P.k[2].style.backgroundSize=bw+"px "+bh+"px"}
put(S,"left:"+l+"px;top:"+swr[1]+"px;width:"+w+"px;height:"+Math.min(h,nb-t)+"px");P.on||(P.on=fresh=1)}
else if(P.on)P.on=0,put(P,OFF),put(S,OFF);
if(fresh){on=1;W.__navSat="saturate(1.4)";D.documentElement.classList.add("nv-c");W.__fluidRe();W.__bgCopy(f)}
return"none"};
function again(){swr=null;W.__navO&&W.__navO()}
var tqp=W.__tqp;try{Object.defineProperty(W,"__tqp",{configurable:!0,get:function(){return tqp},set:function(v){var c=!v!==!tqp;tqp=v;c&&(W.__picOff&&W.__picOff(),again())}})}catch(e){}
var n=0;!function look(){var q=D.querySelector("body>.tqsw");if(q){W.ResizeObserver&&new ResizeObserver(again).observe(q);new MutationObserver(again).observe(q,{attributes:!0,attributeFilter:["style","class"]});again()}else if(n++<200)setTimeout(look,150)}()}();''')

PIC_JS = lean(r'''/* speed: glass as a picture.
 One live backdrop filter anywhere in the window is enough for the browser to put the whole window together by itself on every frame of the screen (a Mac could otherwise take the layers as they are), and every plate touched by a change is blurred anew on each of these frames.
 Behind most plates there is only the page background: it changes 24 times a second and stands still during a scroll. So the same filter with the same numbers is drawn by the same engine (canvas filter) into a small picture under the plate,
 at the pace of the background; a scroll redraws it for the new place. The first screen at rest has no live filter left at all.
 Behind the glass of a closed work card there is only its own cover: that picture is drawn once.
 Live glass stays where something else passes behind it (menu pill, sound button below the first screen, slides, an open card, reviews), and for the time of a change of size, a hover, an open project or a change of audience.
 ?pic=off keeps live filters everywhere. ?glass=still (trial, off by default) also turns the remaining live glass into pictures of the background while the page is being scrolled. */
!function(){var W=window,D=document,Q=location.search,bg=D.querySelector("body>.bg"),f=D.getElementById("fluid"),nav=D.getElementById("nav"),snd=D.getElementById("sndBtn"),root=D.documentElement;
W.__pic=function(){return 0};
if(!bg||!f||!nav||!(W.chrome||/Chrome\//.test(navigator.userAgent))||!W.ResizeObserver||!W.IntersectionObserver||W.__rm||/[?&](pic=off|frame=old|glass=(flat|lite))\b/.test(Q)||!("filter"in CanvasRenderingContext2D.prototype)||!("roundRect"in CanvasRenderingContext2D.prototype))return;
var p3=matchMedia("(color-gamut:p3)"),STILL=/[?&]glass=still\b/.test(Q),q=1,vw=0,vh=0,F,B,T,N,M,bw=0,bh=0,nz,nm="",held=0,last=-1e9,tm=0,raf=0,hero=0,H=[],S=[],moving=0,bs=0,fr=0,hn=0,rn=0,all1=0,rim=0;
var L=[].map.call(D.querySelectorAll(".ret-step,#dlBoard,.svc-plaque,.about-plaque,#contactForm,.cta-pill,.cl"),function(e){return{e:e,on:0,near:0,t:0,n:0}}).concat([].map.call(D.querySelectorAll(".crow.sl"),function(k){return{e:k.querySelector(".sl-glass"),card:k,on:0,near:0,t:0,n:0}}));
function cv(w,h,a){var c=D.createElement("canvas");c.__lgChk=1;c.width=Math.max(1,w);c.height=Math.max(1,h);return c.getContext("2d",{alpha:!!a,colorSpace:p3.matches?"display-p3":"srgb"})}
function grow(x,w,h){var c=x.canvas;if(c.width<w||c.height<h){c.width=Math.max(c.width,w);c.height=Math.max(c.height,h)}}
function px(v){return Math.round(v*q)/q}
/* the noise of the background: its own tile for glass that shows it, its mean for glass that blurs it away */
var gi=new Image,g0=0;gi.onload=function(){noise();plan(50)};
function noise(){if(!gi.naturalWidth)return;var c=D.createElement("canvas"),n=160,x,d,r=0,g=0,b=0,a=0,i;c.width=c.height=n;x=c.getContext("2d",{willReadFrequently:!0,colorSpace:p3.matches?"display-p3":"srgb"});x.drawImage(gi,0,0,n,n);d=x.getImageData(0,0,n,n).data;for(i=0;i<d.length;i+=4){a+=d[i+3];r+=d[i]*d[i+3];g+=d[i+1]*d[i+3];b+=d[i+2]*d[i+3]}
if(!a)return;r/=a;g/=a;b/=a;a/=255*n*n;nm=p3.matches?"color(display-p3 "+[r,g,b].map(function(v){return(v/255).toFixed(5)}).join(" ")+" / "+a.toFixed(5)+")":"rgba("+[r,g,b].map(function(v){return v.toFixed(3)}).join()+","+a.toFixed(5)+")";nz=cv(Math.round(n*q),Math.round(n*q),1);nz.drawImage(gi,0,0,nz.canvas.width,nz.canvas.height)}
function setup(){q=W.devicePixelRatio||1;vw=bg.clientWidth;vh=bg.clientHeight;bw=Math.ceil(vw/4);bh=Math.ceil(vh/4);F=cv(f.width,f.height);B=cv(bw,bh);T=cv(400,200);N=cv(400,200);M=cv(400,200);noise()}
/* the vignette of .bg; x is drawn at k px per css px from the point X,Y of the window */
function shade(x,X,Y,k){x.setTransform(1.25*vw*k,0,0,.95*vh*k,(.5*vw-X)*k,(.3*vh-Y)*k);var g=x.createRadialGradient(0,0,0,0,0,1);g.addColorStop(.36,"rgba(7,5,4,0)");g.addColorStop(.72,"rgba(7,5,4,.5)");g.addColorStop(1,"rgba(7,5,4,.92)");x.fillStyle=g;x.fillRect(-9,-9,18,18);x.setTransform(1,0,0,1,0,0)}
function lay(x,w,h,l,t,W1,H1,noiseFill,X,Y,k){x.globalCompositeOperation="source-over";x.globalAlpha=1;x.drawImage(F.canvas,l,t,W1,H1);x.globalCompositeOperation="overlay";x.globalAlpha=.1;x.fillStyle=noiseFill;x.fillRect(0,0,w,h);x.globalCompositeOperation="source-over";x.globalAlpha=1;shade(x,X,Y,k)}
function base(){bs=1;lay(B,bw,bh,0,0,bw,bh,nm,0,0,bw/vw)}
/* a piece of a picture with its own edges mirrored around it, as the browser does behind glass */
function mirror(x,src,sx,sy,sw,sh,w,h,mx,my){grow(x,w+2*mx,h+2*my);for(var I=Math.ceil(mx/w),J=Math.ceil(my/h),i=-I,j;i<=I;i++)for(j=-J;j<=J;j++){x.setTransform(i&1?-1:1,0,0,j&1?-1:1,mx+(i+(i&1))*w,my+(j+(j&1))*h);x.drawImage(src,sx,sy,sw,sh,0,0,w,h)}x.setTransform(1,0,0,1,0,0)}
/* the shadow of the plate that stands just before this one falls under its glass too */
function shadows(e,r){var l=[],p=e,n=0;while((p=p.previousElementSibling)&&n<2){if(p.className==="pic")continue;n++;var c=getComputedStyle(p),z=p.getBoundingClientRect();if(!c.boxShadow||c.boxShadow==="none"||z.bottom<r.y-90||z.top>r.y+r.h+90||z.right<r.x-90||z.left>r.x+r.w+90)continue;l=outer(c.boxShadow,z.left-r.x,z.top-r.y,z.width,z.height,parseFloat(c.borderTopLeftRadius)||0).concat(l)}return l}
function outer(v,x,y,w,h,a){var l=[];v.split(/,(?![^(]*\))/).forEach(function(t){var m=/^\s*(.+?\))\s+(-?[\d.]+)px\s+(-?[\d.]+)px\s+([\d.]+)px\s+(-?[\d.]+)px/.exec(t);m&&!/inset/.test(t)&&l.unshift({x:x,y:y,w:w,h:h,a:a,c:m[1],dx:+m[2],dy:+m[3],b:+m[4],g:-m[5]})});return l}
function cast(x,l,k,ox,oy){l.forEach(function(z){x.save();x.shadowColor=z.c;x.shadowBlur=z.b*k;x.shadowOffsetX=8192+z.dx*k;x.shadowOffsetY=z.dy*k;x.fillStyle="#000";x.beginPath();rr(x,(z.x+z.g-ox)*k-8192,(z.y+z.g-oy)*k,(z.x+z.w-z.g-ox)*k-8192,(z.y+z.h-z.g-oy)*k,(z.a-z.g)*k);x.fill();x.restore()})}
function blur(o,X,Y){var k=o.k,s=o.s,c=o.src,x0=Math.max(X,0),x1=Math.min(X+o.w,vw),y0=Math.max(Y,0),y1=Math.min(Y+o.h,vh),cut=y0>Y||y1<Y+o.h,z;if(y1-y0<1){if(c){y0=Y;y1=Y+o.h}else if(Y>vh/2){y1=vh;y0=vh-150}else{y0=0;y1=150}}if(x1-x0<8)return;
if(c){z=(x0-X)+"_"+(y0-Y)+"_"+(x1-x0)+"_"+(y1-y0);if(o.seen===z)return;o.seen=z}else bs||base();
var w=Math.max(2,Math.round((x1-x0)*s)),h=Math.max(2,Math.round((y1-y0)*s)),m=Math.ceil(3*o.b*s),mx=m,my=cut?Math.max(m,Math.ceil(Math.min(150*s,4*h))):m,b=bw/vw,dx=(x1-x0)*o.kx/w,dy=(y1-y0)*o.ky/h,ax=(x0-X)*o.kx-mx*dx,ay=(y0-Y)*o.ky-my*dy;
if(c)mirror(T,c.canvas,(x0-X)*c.canvas.width/o.w,(y0-Y)*c.canvas.height/o.h,(x1-x0)*c.canvas.width/o.w,(y1-y0)*c.canvas.height/o.h,w,h,mx,my);else if(o.sh.length||o.paint){grow(N,w,h);N.drawImage(B.canvas,x0*b,y0*b,(x1-x0)*b,(y1-y0)*b,0,0,w,h);cast(N,o.sh,s,x0-X,y0-Y);o.paint&&o.paint(o,x0,y0,w,h,w/(x1-x0));mirror(T,N.canvas,0,0,w,h,w,h,mx,my)}else mirror(T,B.canvas,x0*b,y0*b,(x1-x0)*b,(y1-y0)*b,w,h,mx,my);k.save();k.beginPath();k.rect(ax,ay,(w+2*mx)*dx,(h+2*my)*dy);k.clip();k.drawImage(T.canvas,0,0,w+2*mx,h+2*my,ax,ay,(w+2*mx)*dx,(h+2*my)*dy);k.restore()}
/* refracting glass shows the background itself: here it is drawn point for point */
function glass(o,X,Y){var g=Math.ceil(5*q),w=o.pw,h=o.ph,n=nz.canvas.width,p;if(o.warm){o.warm--;o.k.filter="none";o.k.filter=o.url}grow(N,w,h);N.fillStyle="#07050a";N.fillRect(0,0,w,h);p=N.createPattern(nz.canvas,"repeat");p.setTransform(new DOMMatrix([1,0,0,1,-(Math.round(X*q)%n),-(Math.round(Y*q)%n)]));lay(N,w,h,-X*q,-Y*q,vw*q,vh*q,p,X,Y,q);o.frame&&edge(N,X,Y,w,h,q);o.sh.length&&cast(N,o.sh,q,0,0);mirror(T,N.canvas,0,0,w,h,w,h,g,g);o.k.drawImage(T.canvas,0,0,w+2*g,h+2*g,-g,-g,w+2*g,h+2*g)}
/* the frame of the first screen where it passes under the sound button: its colour, outer shadow and inner lines */
function rr(x,l,t,r,b,a){x.roundRect(l,t,Math.max(0,r-l),Math.max(0,b-t),Math.max(0,a))}
function edge(x,X,Y,w,h,q){var u=parseFloat(nav.style.height)||0,l=(16-X)*q,t=(14-Y)*q,r=(vw-16-X)*q,b=(14+u-Y)*q,a=48*q,far=8192,c=M;grow(c,w,h);c.globalCompositeOperation="copy";c.filter="saturate(1.4)";c.drawImage(x.canvas,0,0,w,h,0,0,w,h);c.filter="none";
x.save();x.beginPath();x.rect(-far,-far,2*far,2*far);rr(x,l,t,r,b,a);x.clip("evenodd");x.shadowColor="#000000a6";x.shadowBlur=48*q;x.shadowOffsetX=far;x.shadowOffsetY=22*q;x.fillStyle="#000";x.beginPath();rr(x,l+26*q-far,t+26*q,r-26*q-far,b-26*q,22*q);x.fill();x.restore();
x.save();x.beginPath();rr(x,l,t,r,b,a);x.clip();x.drawImage(c.canvas,0,0,w,h,0,0,w,h);x.restore();
x.save();x.beginPath();rr(x,l+q,t+q,r-q,b-q,a-q);x.clip();[[-1,"#ffffff1c"],[1.2,"#ffffff4d"]].forEach(function(z){x.beginPath();x.rect(-far,-far,2*far,2*far);rr(x,l+q+(z[0]-.2)*q,t+q+(z[0]-.2)*q,r-q+(z[0]+.2)*q,b-q+(z[0]+.2)*q,a-.8*q);x.fillStyle=z[1];x.fill("evenodd")});x.restore()}
/* the page's own glass filter for a canvas of q pixels per css px */
function scaled(id){if(q===1)return id;var k=id+"q"+String(q).replace(".","_");if(!D.getElementById(k)){var s=D.getElementById(id),c=s.cloneNode(!0);c.id=k;[c].concat([].slice.call(c.children)).forEach(function(e){["width","height","stdDeviation","scale"].forEach(function(a){var v=e.getAttribute(a);v!=null&&e.setAttribute(a,(v*q).toFixed(4))})});s.parentNode.appendChild(c)}return k}
function make(o,c,r){var v=c.backdropFilter,u=/url\("?#([^")]+)"?\)/.exec(v),b=/blur\(([\d.]+)px\)\s*(.*)/.exec(v),s,w,h;if(u?!D.getElementById(u[1]):!b)return!1;o.w=r.w;o.h=r.h;o.sh=[];
if(u){o.pw=w=Math.round(r.w*q);o.ph=h=Math.round(r.h*q);s=Math.max(h,Math.ceil(16600/w));o.k=cv(w,s,1);o.k.filter=o.url="url(#"+scaled(u[1])+")";o.draw=glass;o.warm=8;h=s/q}
else{o.b=+b[1];o.s=s=Math.min(1,Math.max(.25,Math.sqrt(17e3/(r.w*r.h))));w=Math.ceil(r.w*s);h=Math.ceil(r.h*s);o.k=cv(w,h,1);o.kx=w/r.w;o.ky=h/r.h;o.k.filter="blur("+(o.b*(o.kx+o.ky)/2).toFixed(3)+"px)"+(b[2]?" "+b[2]:"");o.draw=blur;h=r.h}
o.k.canvas.style.cssText="position:absolute;left:0;top:0;width:"+r.w+"px;height:"+h+"px;border-radius:0";return!0}
function radius(c){return"border-radius:"+[c.borderTopLeftRadius,c.borderTopRightRadius,c.borderBottomRightRadius,c.borderBottomLeftRadius].join(" ")}
function box(e){var r=e.getBoundingClientRect();return{x:r.left,y:r.top,l:px(r.left),t:px(r.top),w:px(r.width),h:px(r.height)}}
function set(e,n,v,p){v?e.style.setProperty(n,v,p||""):e.style.removeProperty(n)}
/* the swap itself must not be animated */
function still(e,fn){var v=e.style.getPropertyValue("transition"),p=e.style.getPropertyPriority("transition");set(e,"transition","none","important");fn();getComputedStyle(e).backgroundColor;set(e,"transition",v,p)}
function keep(o,l){o.old=l.map(function(n){return[n,o.e.style.getPropertyValue(n),o.e.style.getPropertyPriority(n)]})}
function pic(css){var i=D.createElement("i");i.className="pic";i.setAttribute("aria-hidden","true");i.__lgChk=1;i.style.cssText=css;return i}
function off(o,ms){if(o.on){o.on=0;ro.unobserve(o.e);o.box.remove();o.deco&&o.deco.remove();still(o.e,function(){o.old.forEach(function(z){z[0]==="backdrop-filter"&&(W.__tqFlat||W.__lgxLite)?set(o.e,z[0],""):set(o.e,z[0],z[1],z[2])})})}o.t=performance.now()+(ms||350)}
function plain(e){for(var u=e;u&&u!==D.body;u=u.parentElement){var c=getComputedStyle(u);if(c.opacity!=="1"||c.transform!=="none"||c.translate&&c.translate!=="none"||u!==e&&(c.filter!=="none"||c.backdropFilter!=="none"))return!1}return!0}
/* a plate in the page: the picture is its neighbour in the same parent, so it travels with it */
function under(o){var e=o.e,c=getComputedStyle(e),r,i,z;if(!c.backdropFilter||c.backdropFilter==="none"||e.classList.contains("lgx-rim")||!plain(e))return!1;r=box(e);if(r.w<20||r.h<20||!make(o,c,r))return!1;o.sh=shadows(e,r);o.box=i=pic("left:0;top:0;width:"+r.w+"px;height:"+r.h+"px;"+radius(c));i.appendChild(o.k.canvas);e.parentNode.insertBefore(i,e);z=i.getBoundingClientRect();i.style.left=r.l-z.left+"px";i.style.top=r.t-z.top+"px";
keep(o,["backdrop-filter","isolation"]);set(e,"isolation","isolate");set(e,"backdrop-filter","none","important");o.on=1;o.n=0;o.sz=r.w+"x"+r.h;ro.observe(e);grab();o.draw(o,r.l,r.t);return!0}
/* a closed work card: behind its glass there is only its own cover, which stands still, so the cover is drawn once and only blurred again where the edge of the window cuts the plate; an open or moving card keeps live glass */
function cover(o){var a=o.card,e=o.e,m=a.querySelector(".sl-img"),h=a.querySelector(".sl-sh"),g=a.querySelector(".sl-frame"),u=/url\("?(.*?)"?\)$/.exec(m.style.backgroundImage),c=getComputedStyle(e),r,x,s,w,hh,n,W1=g.offsetWidth,O=g.offsetHeight,X=e.offsetLeft-g.offsetLeft,Y=e.offsetTop-g.offsetTop,k,b,z,i;
if(!u||a.classList.contains("on")||!c.backdropFilter||c.backdropFilter==="none"||getComputedStyle(h).opacity!=="1"||getComputedStyle(m).transform!=="matrix(1.05, 0, 0, 1.05, 0, 0)"||!plain(e))return!1;if(!o.im||o.im.u!==u[1]){o.im=new Image;o.im.u=u[1];o.im.src=u[1]}x=o.im;if(!x.complete||!x.naturalWidth)return!1;
r=box(e);if(!make(o,c,r)||o.draw!==blur)return!1;s=o.s;w=Math.round(r.w*s);hh=Math.round(r.h*s);n=o.src=cv(w,hh);o.seen="";k=Math.max(W1/x.naturalWidth,O/x.naturalHeight);b=parseFloat(getComputedStyle(m).backgroundPositionY)/100||0;
n.imageSmoothingQuality="high";n.setTransform(1.05*s,0,0,1.05*s,(W1/2*(1-1.05)-X)*s,(O/2*(1-1.05)-Y)*s);n.drawImage(x,(W1-x.naturalWidth*k)/2,(O-x.naturalHeight*k)*b,x.naturalWidth*k,x.naturalHeight*k);n.setTransform(s,0,0,s,-X*s,-Y*s);z=n.createLinearGradient(0,0,0,O);z.addColorStop(0,"#07050438");z.addColorStop(.4,"#0705042e");z.addColorStop(1,"#07050457");n.fillStyle=z;n.fillRect(X,Y,r.w+2,r.h+2);
o.box=i=pic("left:0;top:0;width:"+r.w+"px;height:"+r.h+"px;z-index:1;"+radius(c));i.appendChild(o.k.canvas);a.insertBefore(i,e);z=i.getBoundingClientRect();i.style.left=r.l-z.left+"px";i.style.top=r.t-z.top+"px";keep(o,["backdrop-filter"]);set(e,"backdrop-filter","none","important");o.on=1;o.n=0;o.sz=r.w+"x"+r.h;ro.observe(e);o.draw(o,r.l,r.t);return!0}
/* a plate that floats above the page: the picture lies inside it, and the plate's own fill, border and inner lines are laid over the picture again */
function inside(o){var e=o.e,c=getComputedStyle(e),r,bl,bt,at,z=[],w=[],d;if(!c.backdropFilter||c.backdropFilter==="none")return!1;r=box(e);if(o.own){r.w=e.offsetWidth;r.h=e.offsetHeight;r.l=r.x;r.t=r.y}if(r.w<20||r.h<20||!make(o,c,r))return!1;bl=parseFloat(c.borderLeftWidth)||0;bt=parseFloat(c.borderTopWidth)||0;(c.boxShadow==="none"?[]:c.boxShadow.split(/,(?![^(]*\))/)).forEach(function(s){(/inset/.test(s)?z:w).push(s)});
at="left:"+(r.l-r.x-bl)+"px;top:"+(r.t-r.y-bt)+"px;width:"+r.w+"px;height:"+r.h+"px;z-index:-1;"+radius(c);o.box=pic(at);o.box.appendChild(o.k.canvas);o.deco=d=pic(at+";box-sizing:border-box;border:"+bl+"px solid "+c.borderLeftColor+";box-shadow:"+(z.join()||"none"));d.style.backgroundColor=c.backgroundColor;d.style.backgroundImage=c.backgroundImage;e.insertBefore(d,e.firstChild);e.insertBefore(o.box,d);
keep(o,["backdrop-filter","background","border-color","box-shadow","filter","isolation"]);still(e,function(){set(e,"isolation","isolate");set(e,"backdrop-filter","none","important");set(e,"background","none","important");set(e,"border-color","transparent","important");set(e,"box-shadow",w.join()||"none","important");o.sat&&set(e,"filter","saturate(1.4)")});o.on=1;o.sz=r.w+"x"+r.h;o.own||ro.observe(e);grab();o.draw(o,r.l,r.t);return!0}
function busy(){return D.hidden||W.innerWidth<=880||W.__tqp||W.__tqFlat||!nm||!(f.width>2)||!W.__fluidRe||held||/(^| )(loading|pv-open|pv-closing|pvf-open|pvl-open|rd-open|rd-closing|menu-open)( |$)/.test(D.body.className)}
function ready(){fr=0;if(!F||F.canvas.width!==f.width||F.canvas.height!==f.height||q!==(W.devicePixelRatio||1)||vw!==bg.clientWidth||vh!==bg.clientHeight)setup()}
/* the background as it is on the screen now (it is drawn once more: its canvas does not keep the picture) */
function grab(){if(!fr){fr=1;W.__fluidRe();F.drawImage(f,0,0);bs=0}}
/* first screen at rest: the audience capsule (it stands inside the frame, so the frame's colour is given to it as a whole) and the sound button */
function heroCan(){return!hero&&snd&&(W.pageYOffset||0)<1&&root.classList.contains("nv-c")&&!/tq-(arr|hid)/.test(root.className)}
function heroOn(){var s=D.querySelector("body>.tqsw"),r,n,z,a,b;if(!s||!s.__lgk||!snd.__lgk||W.__lgxLite||snd.matches(":hover"))return;r=s.getBoundingClientRect();n=nav.getBoundingClientRect();z=snd.getBoundingClientRect();if(!r.width||getComputedStyle(s).visibility==="hidden"||r.left<n.left+8||r.right>n.right-8||r.top<n.top+48||r.bottom>n.bottom)return;
if([].some.call(D.querySelectorAll(".hero .w,.hero-foot,.hero-hint,.hero p,.hero a"),function(e){var k=e.getBoundingClientRect();return k.width&&k.right>z.left-6&&k.left<z.right+6&&k.bottom>z.top-6&&k.top<z.bottom+6}))return;
a={e:s,sat:1,out:getComputedStyle(s).boxShadow,fill:getComputedStyle(s).backgroundColor};b={e:snd,frame:1};hero=1;W.__navPic=1;if(!inside(a)||!inside(b)){off(a);off(b);hero=0;W.__navPic=0;return}H=[a,b];W.__navO&&W.__navO()}
/* the consent card of a first visit lies over the capsule, the frame and the edge of the text: they are drawn under its glass as well */
function words(X,Y,w,h){var x=cv(w,h,1),r=D.createRange();[].forEach.call(D.querySelectorAll(".hero-foot p"),function(p){var t=D.createTreeWalker(p,4),n,c,b,f,m,re;while(n=t.nextNode()){c=getComputedStyle(n.parentNode);x.font=c.fontStyle+" "+c.fontWeight+" "+c.fontSize+" "+c.fontFamily;x.letterSpacing=c.letterSpacing==="normal"?"0px":c.letterSpacing;x.fillStyle=c.color;for(re=/\S+/g;m=re.exec(n.data);){r.setStart(n,m.index);r.setEnd(n,m.index+m[0].length);b=r.getBoundingClientRect();if(b.right<X||b.left>X+w||b.bottom<Y||b.top>Y+h)continue;f=x.measureText(m[0]);x.fillText(m[0],b.left-X,b.top-Y+(b.height+f.fontBoundingBoxAscent-f.fontBoundingBoxDescent)/2)}}});return x.canvas}
function beneath(o,X,Y,w,h,k){var a=H[0],e=a.e,r=e.getBoundingClientRect(),c=e.querySelector(":scope>canvas"),x=o.x||(o.x=cv(w,h,1));edge(N,X,Y,w,h,k);x.setTransform(1,0,0,1,0,0);x.clearRect(0,0,w,h);cast(x,outer(a.out,r.left-X,r.top-Y,r.width,r.height,r.height/2),k,0,0);x.setTransform(k,0,0,k,-X*k,-Y*k);x.save();x.beginPath();x.roundRect(r.left,r.top,r.width,r.height,r.height/2);x.clip();x.drawImage(a.k.canvas,0,0,a.pw,a.ph,r.left,r.top,r.width,r.height);x.fillStyle=a.fill;x.fillRect(r.left,r.top,r.width,r.height);
try{W.__TQSWAPI.draw(performance.now()/1e3)}catch(z){}try{x.drawImage(c,r.left+1,r.top+1,r.width-2,r.height-2)}catch(z){}[].forEach.call(e.querySelectorAll("a"),function(t){var z=t.getBoundingClientRect(),s=getComputedStyle(t),f;x.font=s.fontWeight+" "+s.fontSize+" "+s.fontFamily;x.letterSpacing=s.letterSpacing;x.fillStyle=s.color;f=x.measureText(t.textContent);x.fillText(t.textContent,z.left+parseFloat(s.paddingLeft),z.top+(z.height+f.fontBoundingBoxAscent-f.fontBoundingBoxDescent)/2)});x.restore();
N.filter="saturate(1.4)";N.drawImage(x.canvas,0,0,w,h,0,0,w,h);N.filter="none";N.imageSmoothingQuality="high";N.drawImage(o.tx,(o.ox-X)*k,(o.oy-Y)*k,o.tx.width*k,o.tx.height*k);N.imageSmoothingQuality="low"}
function card(){var e=D.querySelector("body>.ck"),c,r,o;if(!hero||!e||H.length>2||!W.__TQSWAPI||!W.__TQSWAPI.draw)return 0;/* it is in the page but has not come up yet: wait for it */if(!e.classList.contains("in"))return e.__seen?0:1;e.__seen=1;c=getComputedStyle(e);if(c.opacity!=="1"||c.transform!=="none"||!e.__lgk)return 1;r=e.getBoundingClientRect();if([].some.call(D.querySelectorAll(".hero .btn,.hero .wt,.hero-hint"),function(t){var k=t.getBoundingClientRect();return k.right>r.left&&k.left<r.right&&k.bottom>r.top&&k.top<r.bottom}))return 0;
o={e:e,paint:beneath,ox:Math.floor(r.left),oy:Math.floor(r.top)};o.tx=words(o.ox,o.oy,Math.ceil(r.width)+1,Math.ceil(r.height)+1);inside(o)&&H.push(o);return 0}
function heroOff(){if(hero){hero=0;W.__navPic=0;H.forEach(function(o){off(o)});H=[];W.__navO&&W.__navO()}}
/* glass that stands in a group of its own has nothing behind it: only the bright edge of the filter is seen, always the same. The hint is such a plate while the letter (its foot is at 77% of its canvas) and the words do not reach it */
function rims(){var wait=0,a=D.getElementById("heroLogo3d"),z=a&&a.getBoundingClientRect();[].forEach.call(D.querySelectorAll(".hero .btn-line,.hero-hint"),function(e){var v=e.style.getPropertyValue("backdrop-filter"),g=/url\("?#([^")]+)"?\)/.exec(v),i=e.__rim,r,m,k,far=1;if(W.__tqFlat||W.__lgxLite){if(i){i.remove();e.__rim=null}return}
if(e.id==="heroHint"&&z&&z.width){r=e.getBoundingClientRect();far=r.top-6>z.top+.78*z.height&&![].some.call(D.querySelectorAll(".hero .wt"),function(t){var k=t.getBoundingClientRect();return k.right>r.left-10&&k.left<r.right+10&&k.bottom>r.top-10&&k.top<r.bottom+10})}
if(!far){if(i){i.remove();e.__rim=null;g||set(e,"backdrop-filter",e.__live,"important")}wait=wait||rn++<40;return}
if(!g||!(g=D.getElementById(g[1]))){wait=wait||!i&&rn++<40;return}m=g.querySelectorAll("feImage");k=g.lastElementChild;if(m.length<2)return;i&&i.remove();
rim=1;i=e.__rim=pic("inset:-"+getComputedStyle(e).borderTopWidth+";z-index:-1;border-radius:inherit;opacity:"+k.getAttribute("k2"));i.style.background="url("+m[1].getAttribute("href")+") 0 0/100% 100% no-repeat";e.insertBefore(i,e.firstChild);e.__live=v;set(e,"backdrop-filter","none","important")});return wait}
/* a phone, or a window that has been narrow from the start, has no work here */
function small(){return W.innerWidth<=880&&!rim}
function plan(ms){clearTimeout(tm);tm=0;if(small())return;tm=setTimeout(run,ms||60);if(!g0){g0=1;gi.src=(/url\("?(.*?)"?\)$/.exec(getComputedStyle(bg.querySelector(".grain")).backgroundImage)||[])[1]||""}}
function run(){tm=0;var n=performance.now(),wait=rims(),l;if(busy())return void(W.__fluidRe||held||W.innerWidth<=880||rn++<60&&plan(700));l=L.filter(function(o){return!o.on&&o.near&&!o.e.classList.contains("lgx-rim")});ready();/* one plate at a time */if(l.some(function(o){if(o.hov);else if(o.t>n)wait=wait||o.t-n<5e3;else if(o.card?cover(o):under(o))return!0;else if(o.n++<40)wait=1}))return plan(all1?0:90);if(heroCan()){n-last>380&&heroOn();if(!hero&&hn++<24)wait=1}if(hero&&card()&&hn++<24)wait=1;wait&&plan(500)}
function act(){last=performance.now();hn=0;heroOff();tm||plan(420)}
function all(){hn=rn=0;heroOff();L.forEach(function(o){off(o)});tm||plan(400)}
function redraw(tick){raf=0;var y=[],k=H[2];if(k&&!k.e.classList.contains("in")&&getComputedStyle(k.e).visibility==="hidden")off(H.pop());L.forEach(function(o){if(o.on&&o.near)if(o.e.style.getPropertyValue("backdrop-filter")!=="none")off(o),tm||plan(400);else y.push([o,o.box.getBoundingClientRect()])});S.forEach(function(o){o.on&&o.e.style.getPropertyValue("backdrop-filter")!=="none"&&off(o)});(tick?H:[]).concat(S).forEach(function(o){o.on&&y.push([o,(o.own?o.e:o.box).getBoundingClientRect()])});if(H.some(function(o){return o.e.style.getPropertyValue("backdrop-filter")!=="none"}))return act();y.forEach(function(z){var r=z[1];r.bottom>-200&&r.top<vh+200&&z[0].draw(z[0],px(r.left),px(r.top))})}
W.__picTick=function(e){if(F&&q!==(W.devicePixelRatio||1))return all();if(!F||held||!hero&&!L.some(function(o){return o.on&&o.near&&!o.card}))return;if(busy()||F.canvas.width!==e.width||F.canvas.height!==e.height)return all();F.drawImage(e,0,0);bs=0;redraw(1)};
W.__picOff=all;
/* the glass script may give such a plate its live filter again (its size changed) */
[].forEach.call(D.querySelectorAll(".hero .btn-line,.hero-hint"),function(e){new MutationObserver(function(){/url/.test(e.style.getPropertyValue("backdrop-filter"))&&(tm||plan(120))}).observe(e,{attributes:!0,attributeFilter:["style"]})});
var ro=new ResizeObserver(function(l){l.forEach(function(x){L.concat(H).forEach(function(o){if(o.on&&o.e===x.target){var r=o.e.getBoundingClientRect();if(px(r.width)+"x"+px(r.height)!==o.sz)H.indexOf(o)<0?(off(o),tm||plan(400)):act()}})})});
var io=new IntersectionObserver(function(l){l.forEach(function(x){L.forEach(function(o){if(o.e===x.target){o.near=x.isIntersecting?1:0;o.n=0;o.near&&!o.on&&(tm||plan(80))}})})},{rootMargin:"700px 0px"});
L.forEach(function(o){io.observe(o.e);if(o.card){new MutationObserver(function(){if(o.card.classList.contains("on"))off(o,1e9);else if(o.t>1e8)o.t=performance.now()+1700,tm||plan(1800)}).observe(o.card,{attributes:!0,attributeFilter:["class"]});return}if(o.e.matches(".cta-pill,.cl")){o.e.addEventListener("pointerenter",function(){o.hov=1;off(o)});o.e.addEventListener("pointerleave",function(){o.hov=0;o.t=performance.now()+700;tm||plan(720)})}});
/* trial: the rest of the live glass, only while the page moves */
function stills(){if(moving)return;moving=1;if(busy())return;ready();S=[];[].forEach.call(D.querySelectorAll("#nav.pill,#sndBtn,.why-slide,.sl-glass,.rv-sl"),function(e){var r=e.getBoundingClientRect(),o={e:e,own:1};if(r.bottom>-300&&r.top<vh+300&&r.width&&inside(o))S.push(o)});var e=function(){if(performance.now()-last<180)return void setTimeout(e,60);moving=0;S.forEach(function(o){off(o)});S=[]};setTimeout(e,180)}
addEventListener("scroll",function(){if(small())return;last=performance.now();hn=0;if(hero&&(W.pageYOffset||0)>=1)heroOff();STILL&&stills();raf||!S.length&&!L.some(function(o){return o.on&&o.near})||(raf=requestAnimationFrame(function(){redraw(0)}));tm||hero||plan(420)},{passive:!0});
["wheel","touchmove","keydown"].forEach(function(n){addEventListener(n,function(){last=performance.now()},{passive:!0,capture:!0})});D.addEventListener("pointerdown",function(e){H.length>2&&e.target.closest&&e.target.closest(".ck")&&act()},{passive:!0,capture:!0});addEventListener("pointerup",function(){hn=0;heroCan()&&(tm||plan(900))},{passive:!0,capture:!0});if(snd){snd.addEventListener("pointerenter",act);snd.addEventListener("pointerleave",function(){tm||plan(720)})}
addEventListener("resize",function(){last=performance.now();all()});D.addEventListener("visibilitychange",function(){D.hidden||all()});p3.addEventListener&&p3.addEventListener("change",function(){F=null;all()});
new MutationObserver(function(){busy()?(hero||L.some(function(o){return o.on}))&&all():tm||plan(400)}).observe(D.body,{attributes:!0,attributeFilter:["class"],childList:!0});new MutationObserver(function(){W.__tqFlat&&(all(),rims())}).observe(root,{attributes:!0,attributeFilter:["class"]});
/* for tests: 0 all live and held so, 1 pictures now; answers how many plates are pictures */
W.__pic=function(v){if(v===0){all();held=1;clearTimeout(tm);tm=0}else if(v===1){held=0;last=-1e9;L.forEach(function(o){o.t=0;o.n=0});all1=1;for(var i=0;i<9;i++)clearTimeout(tm),run();all1=0}return L.filter(function(o){return o.on}).length+(hero?" + first screen":"")};
plan(1500)}();''')

IDLE_JS = lean(r'''/* speed: endless decorative animations rest while their section is far from the screen (they used to be recalculated on every frame of the page, wherever it was) */
!function(){if(!window.IntersectionObserver)return;var o=new IntersectionObserver(function(l){l.forEach(function(e){e.target.classList.toggle("anof",!e.isIntersecting)})},{rootMargin:"250px 0px"});[].forEach.call(document.querySelectorAll("main>section"),function(s){s.querySelector(".hero-title,.plaque-ring,.about-plaque,.dlb-live,.rd-orb")&&o.observe(s)})}();''')

VIDEO_JS = lean(r'''/* speed: a video's decoder and first picture are prepared ahead, one video at a time and in a quiet moment (they used to start three to five at once in the middle of a scroll) */
!function(){var c=navigator.connection;if(!window.IntersectionObserver||window.__rm||c&&c.saveData)return;
var L=(window.__vcL||[]).concat([].map.call(document.querySelectorAll("video.svc-vid-alpha"),function(v){return{v:v}})),Q=[],on=0,t0=0;if(!L.length)return;
function quiet(){return document.readyState==="complete"&&!document.body.classList.contains("loading")&&performance.now()>(window.__scrollQuiet||0)&&!document.hidden}
function run(){if(!Q.length){on=0;return}if(!quiet()&&(!t0||performance.now()-t0<900||document.body.classList.contains("loading")))return void setTimeout(run,140);t0=performance.now();var o=Q.shift(),v=o.v,d=0;function nx(){d||(d=1,(window.requestIdleCallback||setTimeout)(function(){setTimeout(run,60)},{timeout:400}))}
if(v.readyState>=2||v.__kicked)return nx();v.addEventListener("loadeddata",function(){try{o.x&&o.i<0&&o.x.drawImage(v,0,0,o.c.width,o.c.height)}catch(e){}nx()},{once:!0});setTimeout(nx,1500);v.preload="metadata"}
var io=new IntersectionObserver(function(l){l.forEach(function(e){if(e.isIntersecting){io.unobserve(e.target);L.forEach(function(o){(o.c||o.v)===e.target&&Q.push(o)})}});Q.length&&!on&&(on=1,setTimeout(run,300))},{rootMargin:"1400px 0px"});
setTimeout(function(){L.forEach(function(o){io.observe(o.c||o.v)})},2500)}();''')

# F1 frame
h.rep('</style></head>','</style><style id="spd-css">'+FRAME_CSS+'</style></head>','F1 css')
h.rep('window.__scrollQuiet=0,window.__scrollMark=','window.__fluidRe=function(){t.uniform2f(p,e.width,e.height),t.drawArrays(t.TRIANGLES,0,3)},window.__scrollQuiet=0,window.__scrollMark=','F1 redraw')
h.rep('t.drawArrays(t.TRIANGLES,0,3),window.__fluidGrab&&window.__fluidGrab(e)','t.drawArrays(t.TRIANGLES,0,3),window.__fluidGrab&&window.__fluidGrab(e),window.__bgCopy&&window.__bgCopy(e),window.__picTick&&window.__picTick(e)','F1 copy')
h.rep('window.__navGlass||"blur(18px) saturate(1.3)":"saturate(1.4)";if(','window.__navGlass||"blur(18px) saturate(1.3)":"saturate(1.4)";p=window.__navS?window.__navS(r,u,p):p;if(','F1 nav')
h.rep('function hkOK(){return null!=hkOK.v','window.__navO=o;function hkOK(){return null!=hkOK.v','F1 expose')
h.before('<script>!function(){"use strict";document.getElementById("yr")', '<script id="spd-frame">' + FRAME_JS + '</script>\n', 'F1 script')
a.rep('/saturate\\(([\\d.]+)\\)/.exec(getComputedStyle(','/saturate\\(([\\d.]+)\\)/.exec(window.__navSat||getComputedStyle(','F1 liquid')
# I1 parallax loop: stops when it has arrived, wakes on the pointer
h.rep('if(function e(){if(window.__screenCovered())requestAnimationFrame(e);else{var t=window.__covered(),a=r/innerWidth-.5,i=c/innerHeight-.5;if(!n){',
      'if(function e(){if(window.__screenCovered())setTimeout(e,150);else{var t=window.__covered(),a=r/innerWidth-.5,i=c/innerHeight-.5,go=!1;if(!n){', 'I1 start')
h.rep('w&&(w.style.transform="translate("+y.toFixed(2)+"px,"+_.toFixed(2)+"px)"),g.forEach(function(e){e.x+=.07*(a*e.d-e.x),e.y+=.07*(i*e.d-e.y),',
      'go=m.length>0||Math.abs(55*a-y)+Math.abs(55*i-_)>.004,w&&(w.style.transform="translate("+y.toFixed(2)+"px,"+_.toFixed(2)+"px)"),g.forEach(function(e){e.x+=.07*(a*e.d-e.x),e.y+=.07*(i*e.d-e.y),go=go||Math.abs(a*e.d-e.x)+Math.abs(i*e.d-e.y)>.004,', 'I1 still')
h.rep('requestAnimationFrame(e)}}(),o){var b=document.querySelector(".hero h1")',
      'go?requestAnimationFrame(e):window.__pxW=function(){window.__pxW=null,requestAnimationFrame(e)}}}(),o){var b=document.querySelector(".hero h1")', 'I1 stop')
h.rep('window.addEventListener("mousemove",function(e){r=e.clientX,c=e.clientY});',
      'window.addEventListener("mousemove",function(e){r=e.clientX,c=e.clientY,window.__pxW&&window.__pxW()}),window.addEventListener("resize",function(){window.__pxW&&window.__pxW()});', 'I1 wake')
# I2 cursor star
h.rep('addEventListener("pointermove",function(e){t=e.clientX,n=e.clientY},{passive:!0}),function o(){var r=window.__rm?1:.5;a+=(t-a)*r,i+=(n-i)*r,e.style.transform="translate("+a+"px,"+i+"px)",requestAnimationFrame(o)}()',
      'var on=1;function o(){var r=window.__rm?1:.5;a+=(t-a)*r,i+=(n-i)*r,Math.abs(t-a)+Math.abs(n-i)<.02&&(a=t,i=n),e.style.transform="translate("+a+"px,"+i+"px)",a===t&&i===n?on=0:requestAnimationFrame(o)}addEventListener("pointermove",function(e){t=e.clientX,n=e.clientY,on||(on=1,requestAnimationFrame(o))},{passive:!0}),o()', 'I2 star')
# I3 background: wakes when its next picture is due, not on every frame of the screen
h.rep('window.addEventListener(e,window.__scrollMark,{passive:!0,capture:!0})}),function n(a){if(window.__screenCovered&&window.__screenCovered())requestAnimationFrame(n);else{',
      'window.addEventListener(e,window.__scrollMark,{passive:!0,capture:!0})}),Fl.f=1e3/60,Fl(_);function Fl(a){var dq=a-(Fl.a||0);dq>5.5&&dq<Fl.f&&(Fl.f=dq),Fl.a=a;if(window.__screenCovered&&window.__screenCovered())document.hidden||document.body.classList.contains("loading")?requestAnimationFrame(Fl):setTimeout(function(){requestAnimationFrame(Fl)},90);else{', 'I3 covered')
h.rep('if(requestAnimationFrame(n),!(a<window.__scrollQuiet||b&&a-E<b)){E=a;', 'if(!(a<window.__scrollQuiet||b&&a-E<b)){E=a;', 'I3 loop')
h.rep('window.__picTick&&window.__picTick(e)}}}(_)}}}}', 'window.__picTick&&window.__picTick(e)}var q=Math.min(500,Math.max(E+Math.ceil((b-.5)/Fl.f)*Fl.f-.86*Fl.f,window.__scrollQuiet-2)-performance.now());q>2?setTimeout(function(){requestAnimationFrame(Fl)},q):requestAnimationFrame(Fl)}}}}}}', 'I3 next')
# I4 sound levels: the loop runs while a level is moving
h.rep('function e(){if(s?y&&(h+=.05*(m-h),', 'function e(){WK=0;if(s?y&&(h+=.05*(m-h),', 'I4 a')
h.rep('V.frequency.value+=.06*(P-V.frequency.value)}requestAnimationFrame(e)}()}function Q(){',
      'V.frequency.value+=.06*(P-V.frequency.value)}(s?y&&(Math.abs(m-h)>5e-4||m<.01&&_&&_.playing()):r&&(Math.abs(m-h)>5e-4||!l&&!r.paused))||d&&l&&(f>.004||v>.004)||H||B||O&&(Math.abs(W-O.gain.value)>2e-4||Math.abs(P-V.frequency.value)>.5)?(WK=1,requestAnimationFrame(e)):(d&&l&&(f=v=0,o.gain.value=0),WF=e)}();["pointermove","pointerdown","pointerup","keydown","click","touchstart","touchend","focus"].forEach(function(e){window.addEventListener(e,wk,{passive:!0,capture:!0})}),document.addEventListener("visibilitychange",wk)}function wk(){!WK&&WF&&(WK=1,requestAnimationFrame(WF))}function Q(){', 'I4 b')
h.rep('function ne(){var e,t;l&&x?', 'function ne(){wk();var e,t;l&&x?', 'I4 ne')
h.rep('function $(){s&&!y&&(', 'function $(){wk(),s&&!y&&(', 'I4 start')
h.rep('x=null,A=null;window.__SND=', 'x=null,A=null,WK=0,WF=null;window.__SND=', 'I4 state')
# I5 dead weight: an SVG filter nobody uses, with an endless animation inside
h.rep('<animate attributeName="baseFrequency" dur="9s" values="0.012 0.018;0.02 0.013;0.012 0.018" repeatCount="indefinite"/>', '', 'I5 unused filter animation')
# I6 endless css animations stand still while their section is far from the screen
h.rep('</style></head>',IDLE_CSS+'</style></head>','I6 css')
h.before('<script type="module" src="app.js', '<script id="spd-idle">' + IDLE_JS + '</script>\n', 'spd-idle')
# E1 fire: two pressure iterations in one pass (22 passes -> 11 per sub-step); the value between them is rounded to half float exactly as the texture used to do
a.rep('''void main(){ float c=texture2D(uP,vUv).x; float s=Pp(vec2(-uTx.x,0.0),c)+Pp(vec2(uTx.x,0.0),c)+Pp(vec2(0.0,-uTx.y),c)+Pp(vec2(0.0,uTx.y),c); gl_FragColor=vec4((s-texture2D(uDiv,vUv).x)*0.25,0.0,0.0,1.0); }`''',
'''float J(vec2 q){ return unpackHalf2x16(packHalf2x16(vec2((texture2D(uP,q+vec2(-uTx.x,0.0)).x+texture2D(uP,q+vec2(uTx.x,0.0)).x+texture2D(uP,q+vec2(0.0,-uTx.y)).x+texture2D(uP,q+vec2(0.0,uTx.y)).x-texture2D(uDiv,q).x)*0.25,0.0))).x; }
void main(){ vec2 lo=uTx*0.5, hi=1.0-lo; float s=J(vec2(max(vUv.x-uTx.x,lo.x),vUv.y))+J(vec2(min(vUv.x+uTx.x,hi.x),vUv.y))+J(vec2(vUv.x,max(vUv.y-uTx.y,lo.y)))+J(vec2(vUv.x,min(vUv.y+uTx.y,hi.y))); gl_FragColor=vec4((s-texture2D(uDiv,vUv).x)*0.25,0.0,0.0,1.0); }`''', 'E1 shader')
a.rep('float Pp(vec2 o, float c){ return texture2D(uP,vUv+o).x; }\n', '', 'E1 helper')
a.rep('for(var $t=0;$t<22;$t++)', 'for(var $t=0;$t<11;$t++)', 'E1 loop')
# E2 water: the wave grid is an atlas of 1280 x 960 cells of which only the skin of the letter (27%) ever holds a value; draw the 8 x 8 blocks that contain it (39%)
a.rep('et=new Me(new lr(2,2),ze);et.frustumCulled', 'et=new Me(function(){var bk=[],nx=n/8,ny=l/8,q0=function(x0,x1,y0){var L0=x0/nx*2-1,R0=x1/nx*2-1,B0=y0/ny*2-1,T0=(y0+1)/ny*2-1;bk.push(L0,B0,0,R0,B0,0,R0,T0,0,L0,B0,0,R0,T0,0,L0,T0,0)};for(var by=0;by<ny;by++)for(var bx=0,st=-1;bx<=nx;bx++){var hit=!1;if(bx<nx)for(var iy=0;iy<8&&!hit;iy++)for(var ix=0;ix<8;ix++)if(Math.abs(s[(by*8+iy)*n+bx*8+ix])<x+1e-4){hit=!0;break}hit?st<0&&(st=bx):st>=0&&(q0(st,bx,by),st=-1)}var bg=new Dr;bg.setAttribute("position",new ir(new Float32Array(bk),3));return bg}(),ze);et.frustumCulled', 'E2 blocks')
# E4 water: the distance atlas (1.2 million cells) was filled in one go with Math.hypot; the same numbers without it, 5 times faster (0 cells differ)
a.rep('Math.hypot(Math.max(Be,0),Math.max(H,0))', 'Math.sqrt(Math.max(Be,0)*Math.max(Be,0)+Math.max(H,0)*Math.max(H,0))', 'E4 atlas')
# E3 fire: the flames used to be a second render into the 4x multisampled picture (stored, loaded and resolved twice a frame). They are now the last object of the first render.
#    The surface is still lit by the previous state of the gas: that texture is kept untouched while the step runs (a third buffer).
a.rep('b:U(F,Z,!0),swap:function(){var ue=this.a;this.a=this.b,this.b=ue}}}', 'b:U(F,Z,!0),swap:function(){var ue=this.a;this.a=this.b,this.b=ue}}}function oe3(F,Z){var q=oe(F,Z);return q.c=U(F,Z,!0),q.turn=function(){var h=this.a;this.a=this.b,this.b=this.c,this.c=h},q}', 'E3 buffers')
a.rep('st:oe(Qe,Q)}', 'st:oe3(Qe,Q)}', 'E3 state')
a.rep('(r[Je].a.dispose(),r[Je].b.dispose())', '(r[Je].a.dispose(),r[Je].b.dispose(),r[Je].c&&r[Je].c.dispose())', 'E3 dispose')
a.rep('be(dt,r.st.b),r.st.swap()', 'be(dt,r.st.b),fe?r.st.swap():r.st.turn()', 'E3 first swap')
a.rep('draw:function(F,Z,ue){if(n){', 'mat:ut,prep:function(Z,ue){if(n){', 'E3 prep')
a.rep('ut.uniforms.uTx.value.set(1/o,1/i),x.material=ut,a.setRenderTarget(F);var Je=a.autoClear;a.autoClear=!1,a.render(D,R),a.autoClear=Je}}', 'ut.uniforms.uTx.value.set(1/o,1/i)}return n}', 'E3 prep end')
a.rep('C.add(L),C.add(Te),C.add(pt),m={P:r,', 'C.add(L),C.add(Te),C.add(pt);var fq=new Me(new lr(2,2),_.mat);fq.frustumCulled=!1,fq.renderOrder=1e9,fq.visible=!1,C.add(fq),m={fq:fq,P:r,', 'E3 flames object')
a.rep('if(a.setRenderTarget(e),a.setClearColor(0,0),a.clear(),a.render(L,oe),m&&m.on>.01&&m.mesh){var ye=', 'if(m&&m.on>.01&&m.mesh){L.updateMatrixWorld(),oe.updateMatrixWorld();var ye=', 'E3 order')
a.rep('ye>0&&_.step(ye,m.mesh,I.value),_.draw(e,Math.min(1,m.on*1.2),I.value)}else mt.fOn=!1,mt.ft=0;', 'ye>0&&_.step(ye,m.mesh,I.value),m.fq.visible=!!_.prep(Math.min(1,m.on*1.2),I.value)}else mt.fOn=!1,mt.ft=0;a.setRenderTarget(e),a.setClearColor(0,0),a.clear(),a.render(L,oe),m&&(m.fq.visible=!1);', 'E3 one render')
# S1 videos: the decoder is created and the first picture drawn ahead, one video at a time, in a quiet moment; near the screen only play() is left, one start per frame group
h.rep('kp=n-lp>500;kp&&(lp=n);window.__vcL.forEach(function(o){if(o.vis&&(any=!0,!(window.__covered&&window.__covered()))){var v=o.v;if(kp&&window.__keepPlaying(v,!0,n),!(v.readyState<2)){',
      'wt=100;window.__vcL.forEach(function(o){if(o.vis&&(any=!0,!(window.__covered&&window.__covered()))){var v=o.v,kp=n-(o.kp||-1e9)>500&&(!v.paused||n-lp>90);if(kp&&(o.kp=n,v.paused&&(lp=n),window.__keepPlaying(v,!0,n)),wt=Math.min(wt,v.paused?v.__freeze?100:40:v.readyState<2?40:o.xf&&o.fs?0:1e3*((Math.floor((v.currentTime||0)*o.f+.001)+1)/o.f-(v.currentTime||0))/(v.playbackRate||1)),!(v.readyState<2)){', 'S1 loop')
h.rep('any&&!document.hidden?requestAnimationFrame(t):window.__vcR=0})}}', 'any&&!document.hidden?wt>14?setTimeout(function(){requestAnimationFrame(t)},wt-10):requestAnimationFrame(t):window.__vcR=0})}}', 'S1 next')
h.before('<script type="module" src="app.js', '<script id="spd-video">' + VIDEO_JS + '</script>\n', 'spd-video')
# S2 covers of the work section: all are fetched and decoded at once, but put on the page one per quiet moment
h.rep("""function a(){e.forEach(function(e){e.__bg||(e.__bg=1,e.style.backgroundImage="url('"+e.getAttribute("data-bg")+"')")})}""",
"""function a(){var L=[],on=0;function run(){var s=L.shift();s?(s(),(window.requestIdleCallback||setTimeout)(function(){setTimeout(run,50)},{timeout:300})):on=0}e.forEach(function(e){if(!e.__bg){e.__bg=1;var i=new Image,u=e.getAttribute("data-bg"),d=0,f=function(){d||(d=1,L.push(function(){e.style.backgroundImage="url('"+u+"')"}),on||(on=1,run()))};i.src=u,i.decode?i.decode().then(f,f):i.onload=i.onerror=f,setTimeout(f,4e3)}})}""", 'S2 covers')
h.rep('(a(),n.disconnect())},{rootMargin:"900px 0px"});n.observe(t)', '(a(),n.disconnect())},{rootMargin:"1500px 0px"});n.observe(t)', 'S2 earlier')
# L1 the two 3D canvases asked for a throw-away WebGL context each, only to see whether WebGL exists; creating the renderer answers the same question
a.rep('try{var Tt=document.createElement("canvas"),rt=Tt.getContext("webgl2")||Tt.getContext("webgl");if(!rt)return;var Pe=rt.getExtension("WEBGL_lose_context");Pe&&Pe.loseContext(),a=new zr({canvas:j,antialias:!0,alpha:!0})}catch{return}', 'try{a=new zr({canvas:j,antialias:!0,alpha:!0})}catch{return}', 'L1 test contexts', 2)
# L2 the shared context for chroma-key videos is made when the first video needs it (computers with VP9 never do)
h.rep('window.__GLK=function(){if(window.__off', 'Object.defineProperty(window,"__GLK",{configurable:!0,get:function(){var g=function(){if(window.__off', 'L2 start')
h.rep('0,0,_.width,_.height),!0)}}}(),window.__keepPlaying=function', '0,0,_.width,_.height),!0)}}}();return Object.defineProperty(window,"__GLK",{value:g,writable:!0,configurable:!0}),g}}),window.__keepPlaying=function', 'L2 end')
h.rep('bustKey("bustvid","bustkey"),bustKey("bustvid2","bustkey2");\n', '''window.__near=function(c,f){if(!c||window.__va()||!window.IntersectionObserver)return f();var o=new IntersectionObserver(function(e){e[e.length-1].isIntersecting&&(o.disconnect(),f())},{rootMargin:"1000px 0px"});o.observe(c)},["","2"].forEach(function(k){window.__near(document.getElementById("bustkey"+k),function(){bustKey("bustvid"+k,"bustkey"+k)})});\n''', 'L2 portraits')
h.rep('for(var t=1;t<=16;t++)e(t)}();', 'for(var t=1;t<=16;t++)!function(t){var c=document.getElementById("svckey"+t);c&&window.__near(c.parentNode,function(){e(t)})}(t)}();', 'L2 icons')
# L3 background shaders are linked by the driver in the background instead of stopping the page; the same context tells the speed guard whether the video card is real
PLK='(function go(){if(ke&&kn++<500&&!t.getProgramParameter(%s,ke.COMPLETION_STATUS_KHR))return void setTimeout(go,10);if(t.getProgramParameter(%s,t.LINK_STATUS)){'
h.rep('try{t=e.getContext("webgl",{alpha:!1,antialias:!1})||e.getContext("experimental-webgl")}catch(e){}if(t){var n=document.getElementById("mesh"),',
      'var m,h,g,ke,kn=0,G0={};try{t=e.getContext("webgl",{alpha:!1,antialias:!1,failIfMajorPerformanceCaveat:!0}),G0.g=!!t;if(t){var dx=t.getExtension("WEBGL_debug_renderer_info");G0.r=dx?String(t.getParameter(dx.UNMASKED_RENDERER_WEBGL)):""}else t=e.getContext("webgl",{alpha:!1,antialias:!1})||e.getContext("experimental-webgl");window.__gl0=G0}catch(e){}if(t){var n=document.getElementById("mesh"),', 'L3 context')
h.rep('t.linkProgram(l),t.getProgramParameter(l,t.LINK_STATUS)){t.useProgram(l);', 't.linkProgram(l),ke=t.getExtension("KHR_parallel_shader_compile"),n&&(n.style.display="none"),1)'+PLK%('l','l')+'t.useProgram(l);', 'L3 link')
h.rep('f=t.getUniformLocation(l,"mo");n&&(n.style.display="none");var m=!o||innerWidth<=880,h=x(),g=0;', 'f=t.getUniformLocation(l,"mo");m=!o||innerWidth<=880,h=x(),g=0;', 'L3 names')
h.rep(',q):requestAnimationFrame(Fl)}}}}}}', ',q):requestAnimationFrame(Fl)}}}else n&&(n.style.display="")})()}}}', 'L3 end')
h.rep('t.compileShader(a),t.getShaderParameter(a,t.COMPILE_STATUS)?a:null}function x(){', 't.compileShader(a),a}function x(){', 'L3 no question')
h.rep('t.attachShader(n,r),t.attachShader(n,a),t.linkProgram(n),t.getProgramParameter(n,t.LINK_STATUS)){t.useProgram(n);', 't.attachShader(n,r),t.attachShader(n,a),t.linkProgram(n),ke=t.getExtension("KHR_parallel_shader_compile"),1)'+PLK%('n','n')+'t.useProgram(n);', 'L3 loader link')
h.rep('l=.6*Math.min(window.devicePixelRatio||1,1.5);h(),addEventListener("resize",h);', 'l=.6*Math.min(window.devicePixelRatio||1,1.5),h(),addEventListener("resize",h);', 'L3 loader size')
h.rep('var c=t.getUniformLocation(n,"res"),f=t.getUniformLocation(n,"t"),l=.6*', 'var c=t.getUniformLocation(n,"res"),f=t.getUniformLocation(n,"t");l=.6*', 'L3 loader names')
h.rep('(removeEventListener("resize",h),t=null)}(v)}else e.style.background="var(--bg)"}else', '(removeEventListener("resize",h),t=null)}(v)}else e.style.background="var(--bg)"})()}else', 'L3 loader end')
h.rep('else{var t=null;try{t=e.getContext("webgl",{alpha:!1,antialias:!1})||e.getContext("experimental-webgl")}catch(e){}if(t){var r=m(', 'else{var t=null,l,ke,kn=0;try{t=e.getContext("webgl",{alpha:!1,antialias:!1})||e.getContext("experimental-webgl")}catch(e){}if(t){var r=m(', 'L3 loader vars')
h.rep('t.compileShader(a),t.getShaderParameter(a,t.COMPILE_STATUS)?a:null}function h(){if(!t)return;', 't.compileShader(a),a}function h(){if(!t)return;', 'L3 loader no question')
h.rep('try{var c=document.createElement("canvas"),g=c.getContext("webgl",{failIfMajorPerformanceCaveat:!0}),r="";if(g){', 'try{var c,g=window.__gl0&&window.__gl0.g,r=g&&window.__gl0.r||"";if(!window.__gl0&&(c=document.createElement("canvas"),g=c.getContext("webgl",{failIfMajorPerformanceCaveat:!0}))){', 'L3 guard')
# L4 the first look of the letter is compiled in the background, and its tables are read before the first frame that uses it
a.rep('try{a.compile(C,z)}catch{}window.__tqDbg={', '(a.compileAsync?a.compileAsync(C,z).catch(function(){}):Promise.resolve(a.compile(C,z))).then(function(){(a.info.programs||[]).forEach(function(p){try{p.getUniforms(),p.getAttributes()}catch{}});window.__tqDbg={', 'L4 start')
a.rep('o&&o.classList.add("on")}),j.style.opacity="0";', 'o&&o.classList.add("on")})}),j.style.opacity="0";', 'L4 end')
a.rep('var he=new Br(a);if(Ee)re=ot();', 'var he=new Br(a);try{Ee&&he.compileEquirectangularShader()}catch{}if(Ee)re=ot();', 'L4 environment shader')
# D1 the headline's soft mask follows the letter in steps of 0.1% of its width instead of 0.01% (at most 0.33 of one brightness level): it used to be painted again on every frame
a.rep('we&&(we.style.setProperty("--mx",(47+Math.sin(q.rotation.y)*8).toFixed(2)+"%"),we.style.setProperty("--my",(47+Math.sin(q.rotation.x*1.4)*5.5).toFixed(2)+"%"))',
      'we&&function(mx,my){mx!==ma.mx&&we.style.setProperty("--mx",ma.mx=mx),my!==ma.my&&we.style.setProperty("--my",ma.my=my)}((47+Math.sin(q.rotation.y)*8).toFixed(1)+"%",(47+Math.sin(q.rotation.x*1.4)*5.5).toFixed(1)+"%")', 'D1 mask')
# L5 files of the letter are asked for as soon as the page text has arrived, not after two scripts have been read. Computers only: on a phone they would compete with the film of the loader
h.rep('</script></body>\n</html>', '</script><link rel="modulepreload" media="(min-width:881px)" href="js/RGBELoader-3F43MRE7.js"><link rel="modulepreload" media="(min-width:881px)" href="js/DRACOLoader-XLDH4MFT.js">'+''.join('<link rel="preload" media="(min-width:881px)" as="fetch" crossorigin href="%s">'%u for u in ('tq/T.glb','draco/draco_wasm_wrapper.js','draco/draco_decoder.wasm','tq/env3.hdr'))+'</body>\n</html>', 'L5 preload')
h.rep('if(n)return!0!==i&&(s.style.height="72px",', 'if(n)return!0!==i&&(window.__navS&&window.__navS(1,72,""),s.style.height="72px",', 'F1 narrow')
# N1 once the first screen has left, its frame is a finished pill: nothing to measure or write on every scroll frame (the hero's own content is at zero opacity from 57% of the way)
h.rep('void(i=!0);t&&t.offsetHeight;var c=s.getBoundingClientRect()', 'void(i=!0,s.__k="");var K=1===r?innerWidth+"x"+innerHeight+window.__navGlass:"";if(K&&K===s.__k)return;s.__k=K;t&&t.offsetHeight;var c=s.getBoundingClientRect()', 'N1 nav')
# N2 the "why" carousel far from the screen: its place has not changed, so nothing is written
h.rep('s=(n>0?a/n:0)*(o-1),l||(l=requestAnimationFrame(u))', 's=(n>0?a/n:0)*(o-1),l||s===c&&ev&&"scroll"===ev.type||(l=requestAnimationFrame(u))', 'N2 why')
h.rep('function p(){var t=e.getBoundingClientRect(),n=e.offsetHeight-innerHeight,a=Math.min(Math.max(-t.top,0),n);', 'function p(ev){var t=e.getBoundingClientRect(),n=e.offsetHeight-innerHeight,a=Math.min(Math.max(-t.top,0),n);', 'N2 why event')
h.rep('x.clearRect(0,0,W,H),x.drawImage(v,0,0,W,H));o.t=s}', 'x.clearRect(0,0,W,H),x.drawImage(v,0,0,W,H));o.t=s,o.fs&&(wt=0)}', 'S1 crossfade')
# K1 glass over the bare background is a picture under the plate, not a live filter; plates standing inside other plates see only a flat colour: that colour is given to them directly
h.rep('</style></head>',NEST_CSS+'</style></head>','K1 css')
h.before('<script type="module" src="app.js', '<script id="spd-pic">' + PIC_JS + '</script>\n', 'spd-pic')

a.save()
v = hashlib.sha1(open(a.path, 'rb').read()).hexdigest()[:8]
old = sorted(set(re.findall(r'app\.js\?v=[0-9a-f]+', h.s)))
assert len(old) == 1, old
h.s = h.s.replace(old[0], 'app.js?v=' + v)
h.save()
