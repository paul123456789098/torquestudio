#!/usr/bin/env python3
"""Home page on a slow line (24.12.2026). Can be run again on a patched page; goes after all the others.
What was wrong since 23.12: patch_home_2.py prepared the videos of the icons and busts with preload="metadata". Chrome then
stops the player before the first picture is decoded and still reports it as ready (readyState 3 or 4), so the page painted
an empty picture on the canvas, took the poster away and waited for the rest of the file. On a fast line nobody saw it, on
5 Mbit/s the places stayed empty.
  1. the queue loads for real (preload="auto" and load()), the nearest one first, one file at a time, and only when everything on the screen has what it needs
     and a video lost on the way is asked for again every 5 s while its place is near the screen
  2. every icon and bust shows its own first picture at once (alpha/*-poster.webp, 6 to 30 KB each) until its video really runs
  3. the sound file (420 KB) no longer goes ahead of the pictures while the sound is off, and the next materials
     of the 3D letter do not when the letter is off the screen"""
import re,sys,os
R=os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__)))); P=os.path.join(R,'index.html')
s=t=open(P,encoding='utf-8').read()
def one(a,b,what):
    global s
    if b in s: return
    assert s.count(a)==1,(what,s.count(a)); s=s.replace(a,b)
def block(i,js,before):
    """a script of its own; an older copy is replaced"""
    global s
    s=re.sub(r'<script id="%s">.*?</script>\n?'%i,'',s,flags=re.S); assert s.count(before)==1,(i,s.count(before)); s=s.replace(before,'<script id="%s">%s</script>\n%s'%(i,js,before))
# 1
one('if(v.readyState>=2||v.__kicked)return nx();v.addEventListener("loadeddata",function(){try{o.x&&o.i<0&&o.x.drawImage(v,0,0,o.c.width,o.c.height)}catch(e){}nx()},{once:!0});setTimeout(nx,1500);v.preload="metadata"}',
    'if(v.readyState>=2||v.__kicked)return nx();v.addEventListener("loadeddata",function(){try{o.x&&o.i<0&&o.x.drawImage(v,0,0,o.c.width,o.c.height)}catch(e){}},{once:!0});["canplaythrough","error"].forEach(function(k){v.addEventListener(k,nx,{once:!0})});setTimeout(nx,15e3);v.__kicked=!0;v.preload="auto";try{v.load()}catch(e){nx()}}','queue loads for real')
one('t0=performance.now();var o=Q.shift(),v=o.v,d=0;',
    'if(L.some(function(o){return o.v.__kicked&&o.v.readyState<4&&!o.v.error&&far(o)<innerHeight/2+350})&&(w0=w0||performance.now(),performance.now()-w0<2e4))return void setTimeout(run,250);w0=0;t0=performance.now();Q.sort(function(a,b){return far(a)-far(b)});var o=Q.shift(),v=o.v,d=0;','nearest first')
one('function quiet(){return document.readyState==="complete"','var w0=0;function far(o){var r=(o.c||o.v).getBoundingClientRect();return Math.abs(r.top+r.height/2-innerHeight/2)}\nfunction quiet(){return document.readyState==="complete"','distance')
one('if(e.readyState<2){if(!e.__kicked){e.__kicked=!0;try{e.preload="auto",e.load()}catch(e){}}}','if(e.readyState<2){if(!e.__kicked||e.error&&r-(e.__rt||0)>5e3){e.__kicked=!0,e.__rt=r;try{e.preload="auto",e.load()}catch(e){}}}','a video that failed on the way is asked for again')
# 2
block('spd-still','''/* speed: .github/speed/patch_slow.py */
!function(){var D=document,S=[];[].forEach.call(D.querySelectorAll("video[data-kalpha]"),function(v){var c=D.getElementById(v.id.replace("vid","key")),d=v.dataset;c&&S.push([c,(innerWidth<=880&&d.kalpham||d.kalpha).replace(/\\.webm$/,"-poster.webp")])});
window.__live=function(c,t){(t>.04||window.__rm)&&(c.__stl===1&&(c.style.background=""),c.__stl=2)};
function go(){S.forEach(function(s){var i=new Image;i.decoding="async";i.fetchPriority="high";i.onload=function(){s[0].__stl||(s[0].style.background="url("+i.src+") 50%/100% 100% no-repeat",s[0].__stl=1)};i.onerror=function(){s[2]||(s[2]=1,setTimeout(function(){i.src=s[1]},5e3))};i.src=s[1]})}
D.readyState==="complete"?go():addEventListener("load",go);
var f=window.fetch;window.fetch=function(u,o){return"string"==typeof u&&/(^|\\/)tq\\//.test(u)&&scrollY>innerHeight*.7?f.call(this,u,Object.assign({priority:"low"},o)):f.apply(this,arguments)}}();''','<script>function bustKey(e,t){')
one('o.t=s,o.fs&&(wt=0)','o.t=s,2!==c.__stl&&window.__live(c,s),o.fs&&(wt=0)','canvas of the alpha videos')
one('i.draw(u,l,l,1,a)||(f(),c=!0)','i.draw(u,l,l,1,a)?2!==a.__stl&&window.__live(a,r.currentTime):(f(),c=!0)','bust drawn by the video card')
one('h||(p=1-p),b=s}},Kk=','h||(p=1-p),b=s,2!==a.__stl&&window.__live(a,s)}},Kk=','icon drawn by the video card')
one('J.go=null,fetch(t).then(','J.go=null,fetch(t,l?{}:{priority:"low"}).then(','the sound of the page waits for the pictures')
if s!=t: open(P,'w',encoding='utf-8').write(s); print('changed index.html')
