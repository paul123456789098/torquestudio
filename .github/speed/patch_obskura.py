#!/usr/bin/env python3
# Obskura (/obskura.html): the same page, less work. Exact replacements, each must match exactly once.
# Run on a clean main:  python3 .github/speed/patch_obskura.py [path to obskura.html]
#
# What and why (numbers in reports/obskura.md):
#  1. films: both have a single key frame, so every seek decodes them from the beginning. On the way down the film now
#     runs to its place instead (Chromium), a frame already shown is not asked for again, the frame at rest is checked;
#  2. loading: the opening first, then the shelf, the rest in page order with the first move of the visitor;
#  3. rest: the clock, the line at the top and the ticker work only where they are seen or have something new;
#  4. scrolling: all scenes measure first and write after, and write only what has changed;
#  5. grain: the same dots without a blend mode, so the page is not drawn through a buffer of its own;
#  6. small things: pointer label, release valve of the reveals, two shared blocks that worked for nothing here.
import sys, hashlib
F = sys.argv[1] if len(sys.argv) > 1 else 'obskura.html'
s = open(F, encoding='utf-8').read()

def rep(why, old, new):
    global s
    n = s.count(old)
    if n != 1: sys.exit('%s: %d matches instead of 1' % (why, n))
    s = s.replace(old, new)

rep('first screen comes first: its still and its film are asked for from the head', '''<link rel="icon" href="data:image/svg+xml''',
'''<link rel="preload" as="image" href="pmedia/3d2b5e3ef2cc.webp" fetchpriority="high" media="(prefers-reduced-motion:no-preference)"/>
<link rel="preload" as="fetch" href="pmedia/c598b9ff2ef5.mp4" type="video/mp4" crossorigin media="(prefers-reduced-motion:no-preference)"/>
<link rel="preload" as="image" href="pmedia/2c5db9a78557.webp" fetchpriority="high" media="(prefers-reduced-motion:reduce)"/>
<link rel="icon" href="data:image/svg+xml''')

rep('grain without a blend mode: the whole page is no longer drawn into a buffer of its own on every frame',
'''pointer-events:none;opacity:.5;mix-blend-mode:multiply}''', '''pointer-events:none;opacity:.5}''')
rep('the same grain as black dots: multiply by a grey under 26/255 alpha is exactly a black of 26 minus that grey',
'''  for(var i=0;i<a.length;i+=4){var v=220+Math.random()*35;a[i]=a[i+1]=a[i+2]=v;a[i+3]=26;}
''', '''  for(var i=0;i<a.length;i+=4)a[i+3]=26-Math.round(Math.round(220+Math.random()*35)*26/255);
''')

rep('progress lines are laid out on their own', '''.railprog i{display:block;''', '''.railprog,.seqbar{contain:strict}
.railprog i{display:block;''')
rep('the ticker stands while it is off the screen', '''@keyframes mq{to''', '''.mq.off .mq-t{animation-play-state:paused}
@keyframes mq{to''')
rep('ticker starts standing', '''<div class="mq"><div''', '''<div class="mq off"><div''')
rep('ticker runs on the screen', '''  t.innerHTML=unit+unit+unit+unit;
''', '''  t.innerHTML=unit+unit+unit+unit;
  onSight(t.parentNode,'80px 0px',function(on){t.parentNode.classList.toggle('off',!on);});
''')

# ---- one frame of scrolling: everything is read first, then written, and only what has changed
rep('read, then write', '''var SCROLLERS=[],raf=0;
function onScroll(fn){SCROLLERS.push(fn);}
function tickAll(){raf=0;for(var i=0;i<SCROLLERS.length;i++)SCROLLERS[i]();}
''', '''var READ=[],WRITE=[],raf=0;
/* all scenes measure first and write after, so a frame never lays the page out twice */
function onScroll(read,write){READ.push(read);WRITE.push(write);}
function tickAll(){raf=0;var i;for(i=0;i<READ.length;i++)READ[i]();for(i=0;i<WRITE.length;i++)WRITE[i]();}
/* a write that touches the page only when the value is new */
function setter(put){var last;return function(x){if(x!==last)put(last=x);};}
function flag(el,name){return setter(function(on){el.classList.toggle(name,on);});}
function through(sec){var r=sec.getBoundingClientRect(),span=r.height-innerHeight;
  return span>0?Math.min(1,Math.max(0,-r.top/span)):0;}
function onSight(el,margin,fn){
  if(!window.IntersectionObserver){fn(true);return;}
  new IntersectionObserver(function(es){fn(es[es.length-1].isIntersecting);},{rootMargin:margin}).observe(el);
}

/* ---------- what is loaded when: the opening alone, then the shelf, then the rest of the page in its order.
   Pictures stay lazy for the browser as well, so one that comes close is loaded whatever the queue is doing. ---------- */
var LATER=[],inFlight=0,allowed=0;
function later(fn){LATER.push(fn);}
function pump(){
  while(inFlight<2&&allowed>0&&LATER.length){
    allowed--;inFlight++;
    (function(done){var over=false;LATER.shift()(function(){if(over)return;over=true;inFlight--;done();});})(pump);
  }
}
function openQueue(n){if(n>allowed){allowed=n;pump();}}
/* the first film is here (or will not come): two or six pictures of the shelf; the first move of the visitor: everything */
var opened=false,moved=false;
function openingDone(){
  if(opened)return;opened=true;if(moved){openQueue(1e9);return;}
  setTimeout(function(){openQueue(matchMedia('(max-width:640px)').matches?2:6);},300);
}
function move(){if(moved)return;moved=true;if(opened)openQueue(1e9);}
addEventListener('scroll',function mv(){if(scrollY<4)return;removeEventListener('scroll',mv);move();},{passive:true});
$('#bar').addEventListener('pointerenter',move);   /* the menu can jump anywhere */
''')

rep('grid of the wordmark is measured again only when its width has changed', '''  function fit(){
    sec.style''', '''  var had=0;
  function fit(){
    if(had&&had===host.getBoundingClientRect().width)return;
    sec.style''')
rep('remember the width', '''    sec.classList.add('fitted');
''', '''    sec.classList.add('fitted');had=avail;
''')

rep('pictures wait for their turn', '''  im.src=src;if(alt)im.alt=alt;
}
''', '''  im.loading='lazy';im.src=src;if(alt)im.alt=alt;
  later(function(done){
    im.loading='eager';
    if(im.complete&&im.naturalWidth)return done();
    im.addEventListener('load',done);im.addEventListener('error',done);setTimeout(done,8000);
  });
}
''')

# ---- films
A, B = '/* ---------- one scrubber, used by every pinned film: scroll is the transport ---------- */', '/* iOS will not decode a frame for a film'
if s.count(A) != 1 or s.count(B) != 1: sys.exit('films: the block is not found once')
i0, i1 = s.index(A), s.index(B)
if hashlib.sha1(s[i0:i1].encode()).hexdigest() != '350e9f70840bcfaa20f3551d55b629a637a022ca': sys.exit('films: the block has changed since this script was written')
FILMS = r'''/* ---------- one scrubber, used by every pinned film: scroll is the transport ----------
   Each film has a single key frame, so showing any moment by a seek decodes the film from its beginning. Two rules
   follow: a moment inside the frame that is already on the screen is never asked for, and on the way forward (Chromium)
   the film runs to its place at the speed the seeks used to approach it, which decodes every frame once. */
var FPS=24;
function frameAt(t){return Math.floor(t*FPS+.001);}
function makeScrub(sec,v,mp4,webm,poster,onT,o){
  var dur=0,cur=0,tgt=0,vraf=0,dead=false,asked=-1,t=0,last=0;
  var going=false,watch=false,seen=-1,still=0,fixed=-1,past=-1,beat=16,was=0,out=false;
  var runs='requestVideoFrameCallback' in v&&!!navigator.userAgentData;
  function drop(){if(dead)return;dead=true;if(onT)onT(1);
    o.still(function(){v.style.display='none';});if(o.ready)o.ready();}
  if(RM){v.remove();if(onT)onT(1);o.still(function(){});return;}
  if(!mp4&&!webm){drop();return;}
  /* blobs are always fully seekable — a plain src over http can be clamped to frame 0 */
  var src=(v.canPlayType&&v.canPlayType('video/mp4; codecs="avc1.640029"'))?mp4:webm;
  if(!src){drop();return;}
  function use(u){v.src=u;v.load();}
  v.addEventListener('loadedmetadata',function(){dur=v.duration||0;try{v.pause();}catch(e){}read();write();});
  v.addEventListener('error',drop);
  v.addEventListener('seeked',function(){if(going)return;
    if(runs&&!out&&ahead(v.currentTime)){cur=v.currentTime;kick();}else show();});
  /* the loop below stops in a hidden tab, the film must not run on without it */
  v.addEventListener('timeupdate',function(){if(going&&v.currentTime>tgt+.1)halt();});
  document.addEventListener('visibilitychange',function(){if(!document.hidden)rest();else if(going)halt();});

  var begun=false;
  function start(done){
    if(begun)return done&&done();begun=true;
    if(poster)v.poster=poster;
    setTimeout(function(){if(!dur)drop();},14000);
    function ready(){if(o.ready)o.ready();if(done)done();}
    if(typeof fetch==='function'&&src.slice(0,5)!=='data:'){
      fetch(src).then(function(r){return r.arrayBuffer();})
        .then(function(b){use(URL.createObjectURL(new Blob([b],{type:src===mp4?'video/mp4':'video/webm'})));ready();})
        .catch(function(){use(src);ready();});
    } else {use(src);ready();}
  }

  function show(){
    if(dead||v.seeking||v.readyState<1||frameAt(cur)===asked)return;
    asked=frameAt(cur);look();try{v.currentTime=cur;}catch(e){}
  }
  function look(){if(runs&&!watch){watch=true;v.requestVideoFrameCallback(function(n,m){watch=false;seen=m.mediaTime;if(going)look();else rest();});}}
  function halt(){
    going=false;v.pause();cur=v.currentTime;asked=frameAt(cur);if(asked===frameAt(tgt))cur=tgt;else if(cur>tgt)past=tgt;
    look();rest();
  }
  function rest(){clearTimeout(still);still=setTimeout(exact,160);}
  /* the film has come to rest: if the frame on the screen is not the one the scroll asks for, that one is fetched */
  function exact(){
    if(going||dead||document.hidden)return;
    if(vraf||v.seeking){rest();return;}
    past=-1;
    if(runs&&!out&&Math.round(seen*FPS)!==frameAt(tgt)&&fixed!==tgt){fixed=tgt;asked=-1;}
    cur=tgt;show();
  }
  function ahead(m){return frameAt(tgt)>frameAt(m);}
  /* the aim is the middle of the wanted frame; the speed falls with the distance, as the easing of the seeks does:
     about a fifth of the way in one frame of the display, more carefully where those frames are long.
     Where decoding is slow the clock does not run away from the picture, and on the place it all but stands
     until the wanted frame has come to the screen */
  function run(){
    if(!going){going=true;past=seen=fixed=-1;clearTimeout(still);look();}
    var m=v.currentTime*FPS,left=frameAt(tgt)+.5-m,late=seen<0?0:m-Math.round(seen*FPS);
    var rate=left<.2?.0625:Math.min(10,Math.max(.5,left/FPS*Math.min(18,200/beat)));
    if(late>4)rate=Math.max(.0625,rate*Math.max(0,12-late)/8);
    if(Math.abs(rate-v.playbackRate)>rate*.04)v.playbackRate=rate;
    if(v.paused){var p=v.play();if(p&&p.catch)p.catch(function(e){
      if(e.name==='NotAllowedError'){runs=going=false;cur=v.currentTime;kick();}});}
    kick();
  }
  function kick(){if(!vraf)vraf=requestAnimationFrame(step);}
  function step(now){
    vraf=0;if(dead)return;
    if(now-was<200)beat+=(Math.max(8,now-was)-beat)*.2;was=now;
    if(going){
      /* until the wanted frame is on the screen, not only due by the clock: the screen is a little behind it.
         Never to the very end: a film that has ended would start again */
      if(Math.round(seen*FPS)<frameAt(tgt)&&v.currentTime*FPS<Math.min(frameAt(tgt)+1.5,dur*FPS-.2)){run();return;}
      halt();if(cur===tgt)return;
    } else if(runs&&!out&&!v.seeking&&v.readyState>2&&ahead(v.currentTime)){run();return;}
    /* the page was busy for a moment and the film has run too far: it waits for the scroll to catch up, and goes back
       (see exact) only if the scroll has stopped short of it */
    if(past>=0&&tgt>=past&&!v.seeking){rest();return;}
    past=-1;
    var d=tgt-cur;cur+=d*0.26;
    if(Math.abs(d)<0.004)cur=tgt;
    show();
    if(cur!==tgt)kick();
  }
  function read(){t=through(sec);var r=sec.getBoundingClientRect();out=r.bottom<-60||r.top>innerHeight+60;}
  function write(){
    if(onT)onT(t);
    if(dead||!dur)return;
    tgt=t*dur*0.998;
    if(tgt===last&&asked>=0&&!(out&&cur!==tgt))return;
    last=tgt;
    if(!out)return kick();
    /* nobody sees it: one seek to where it will be met again */
    if(going)halt();
    cur=tgt;show();
  }
  onScroll(read,write);
  return start;
}

/* ---------- the opening: scroll runs the film, forward and back ---------- */
(function(){
  var box=$('#openF'),sec=$('#top'),v=$('#openV'),on=$('#openA');
  if(!box)return;
  /* under the film lies its first frame, the picture of the poster; the last one is fetched only where the film is not shown */
  if(!RM)on.src=HERO_FIRST;
  var start=makeScrub(sec,v,HERO_MP4,HERO_WEBM,HERO_FIRST,null,{ready:openingDone,still:function(then){
    on.onload=on.onerror=then;on.src=HERO_ON;}});
  if(start)start();else openingDone();
})();

/* ---------- the campaign band: a second film on the same transport ---------- */
function campaign(){
  var sec=$('#campaign'),v=$('#campV'),po=$('#campPoster'),fill=$('#seqFill');
  if(!sec||!v)return;
  po.loading='lazy';po.src=CAMP_POSTER;
  var width=setter(function(x){fill.style.width=x;});
  var start=makeScrub(sec,v,CAMP_MP4,CAMP_WEBM,CAMP_POSTER,function(t){if(fill)width((t*100).toFixed(1)+'%');},
    {still:function(then){then();}});
  function go(done){po.loading='eager';if(start)start(done);else if(done)done();}
  later(go);
  onSight(sec,'200% 0px',function(near){if(near)go();});
}

'''
s = s[:i0] + FILMS + s[i1:]

rep('a film that has come after the first touch is nudged at the next one', '''  var done=false;
  function unlock(){
    if(done)return;done=true;
    removeEventListener('touchstart',unlock);
    ['openV','campV'].forEach(function(id){
      var v=document.getElementById(id);
      if(!v||!v.play)return;
''', '''  var left=['openV','campV'];
  function unlock(){
    left=left.filter(function(id){
      var v=document.getElementById(id);
      if(!v||!v.play)return false;
      if(v.readyState<1)return v.style.display!=='none';
''')
rep('the nudge itself', '''      var pr;try{pr=v.play();}catch(e){return;}
''', '''      var pr;try{pr=v.play();}catch(e){return false;}
''')
rep('end of the nudge', '''      if(pr&&pr.then)pr.then(back,function(){});else back();
    });
''', '''      if(pr&&pr.then)pr.then(back,function(){});else back();
      return false;
    });
    if(!left.length)removeEventListener('touchstart',unlock);
''')

rep('the nudge is for iOS: in Chromium it would only cut into a film that is already running', '''  if(RM||!matchMedia('(hover:none)').matches)return;
''', '''  if(RM||navigator.userAgentData||!matchMedia('(hover:none)').matches)return;
''')

# ---- editorial spread
rep('spread pictures and the campaign film take their turn after the shelf', '''(function(){
  $$('#spread .f').forEach(function(f,i){setImg(f,SPREAD[i]);});
})();
''', '''function spreadPictures(){
  $$('#spread .f').forEach(function(f,i){setImg(f,SPREAD[i]);});
}
''')
rep('spread frame', '''  function frame(){
    if(words.length&&tEl){
      var p2=Math.min(1,Math.max(0,(innerHeight*0.88-tEl.getBoundingClientRect().top)/(innerHeight*0.45)));
      var k=Math.round(p2*words.length);
      words.forEach(function(w,i){w.classList.toggle('up',i<k);});
    }
    var seen=0;
    plates.forEach(function(p,i){if(p.getBoundingClientRect().top<innerHeight*0.62)seen=i;});
    if(num)num.textContent='0'+(seen+1);
  }
  onScroll(frame);frame();
''', '''  var k=0,seen=0;
  var lift=setter(function(k){words.forEach(function(w,i){w.classList.toggle('up',i<k);});});
  var count=setter(function(n){if(num)num.textContent='0'+n;});
  onScroll(function(){
    if(words.length&&tEl)
      k=Math.round(Math.min(1,Math.max(0,(innerHeight*0.88-tEl.getBoundingClientRect().top)/(innerHeight*0.45)))*words.length);
    seen=0;
    plates.forEach(function(p,i){if(p.getBoundingClientRect().top<innerHeight*0.62)seen=i;});
  },function(){lift(k);count(seen+1);});
''')
rep('statement frame', '''  function frame(){
    var r=sec.getBoundingClientRect(),span=r.height-innerHeight;
    var t=span>0?Math.min(1,Math.max(0,-r.top/span)):0;
    /* all three lines are up by 55% of the scene — no one should scroll for a sentence */
    var k=Math.floor(Math.min(1,t/0.55)*lines.length*0.999);
    lines.forEach(function(l,i){l.classList.toggle('on',i<=Math.min(lines.length-1,k));});
  }
  onScroll(frame);frame();
''', '''  var k=0,lift=setter(function(k){lines.forEach(function(l,i){l.classList.toggle('on',i<=Math.min(lines.length-1,k));});});
  onScroll(function(){
    /* all three lines are up by 55% of the scene — no one should scroll for a sentence */
    k=Math.floor(Math.min(1,through(sec)/0.55)*lines.length*0.999);
  },function(){lift(k);});
''')

# ---- shelf
rep('shelf frame', '''  function frame(){
    var r=sec.getBoundingClientRect(),span=r.height-innerHeight;
    var t=span>0?Math.min(1,Math.max(0,-r.top/span)):0;
    track.style.transform='translate3d('+(-t*travel).toFixed(1)+'px,0,0)';
    fill.style.width=(t*100).toFixed(1)+'%';
    num.textContent='0'+Math.min(M.length,Math.floor(t*M.length)+1);
  }
''', '''  var t=0,move=setter(function(x){track.style.transform=x;}),width=setter(function(x){fill.style.width=x;}),
      count=setter(function(n){num.textContent='0'+n;});
  function read(){if(!mq.matches)t=through(sec);}
  function write(){
    if(mq.matches)return;
    move('translate3d('+(-t*travel).toFixed(1)+'px,0,0)');
    width((t*100).toFixed(1)+'%');
    count(Math.min(M.length,Math.floor(t*M.length)+1));
  }
''')
rep('shelf on a phone', '''    fill.style.width=(t*100).toFixed(1)+'%';
    var k=Math.round(stage.scrollLeft/(stage.clientWidth*0.76+14));
    num.textContent='0'+Math.min(M.length,Math.max(1,k+1));
''', '''    var k=Math.round(stage.scrollLeft/(stage.clientWidth*0.76+14));
    width((t*100).toFixed(1)+'%');
    count(Math.min(M.length,Math.max(1,k+1)));
''')
rep('shelf after a resize', '''    else { drop(); measure(); frame(); }
''', '''    else { drop(); measure(); read(); write(); }
''')
rep('shelf on scroll', '''  onScroll(function(){ if(!mq.matches)frame(); });
''', '''  onScroll(read,write);
''')
rep('the other views of a frame are fetched when the pointer comes over it, not when it is already asking for them', '''    track.appendChild(a);
  });
''', '''    a.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse')views(i,[1,2]);});
    track.appendChild(a);
  });
  spreadPictures();campaign();
''')
rep('fetching the other views', '''function imgFor(p,k){''', '''/* the other views of a frame, ahead of the click or the sweep that shows them */
var HAVE={};
function views(i,ks){ks.forEach(function(k){var u=imgFor(i,k);if(!HAVE[u])(HAVE[u]=new Image()).src=u;});}
function imgFor(p,k){''')
rep('index views', '''    a.addEventListener('mouseleave',function(){
      if(pos===0)return;''', '''    a.addEventListener('pointerenter',function(e){if(e.pointerType==='mouse')views(i,[0,1,2]);});
    a.addEventListener('mouseleave',function(){
      if(pos===0)return;''')

# ---- pointer label
rep('the label moves only while it can be seen', '''    el.style.left=e.clientX+'px';el.style.top=e.clientY+'px';
    var t=e.target.closest?''', '''    var t=e.target.closest?''')
rep('label state', '''    if(want)el.textContent='Open';
    if(want!==shown){shown=want;el.classList.toggle('on',want);}
  },{passive:true});
''', '''    if(want||shown||e.timeStamp<fades){el.style.left=e.clientX+'px';el.style.top=e.clientY+'px';}
    if(want)el.textContent='Open';
    if(want!==shown){shown=want;if(!want)fades=e.timeStamp+260;el.classList.toggle('on',want);}
  },{passive:true});
''')
rep('label fades', '''  if(coarse||RM)return;
  addEventListener('pointermove',''', '''  if(coarse||RM)return;
  var fades=0;   /* it still follows the pointer while it fades out */
  addEventListener('pointermove',''')

# ---- bar
rep('bar frame', '''  function frame(){
    var y=bar.getBoundingClientRect().bottom-2;
    var inv=darks.some(function(s){var r=s.getBoundingClientRect();return r.top<=y&&r.bottom>=y;});
    bar.classList.toggle('inv',inv);
    var cur=-1;
    secs.forEach(function(s,i){if(s&&s.getBoundingClientRect().top<=innerHeight*0.4)cur=i;});
    links.forEach(function(a,i){a.classList.toggle('on',i===cur);});
  }
  onScroll(frame);frame();
''', '''  var inv=false,cur=-1,flip=flag(bar,'inv'),mark=setter(function(cur){links.forEach(function(a,i){a.classList.toggle('on',i===cur);});});
  onScroll(function(){
    var y=bar.getBoundingClientRect().bottom-2;
    inv=darks.some(function(s){var r=s.getBoundingClientRect();return r.top<=y&&r.bottom>=y;});
    cur=-1;
    secs.forEach(function(s,i){if(s&&s.getBoundingClientRect().top<=innerHeight*0.4)cur=i;});
  },function(){flip(inv);mark(cur);});
''')

# ---- countdown
rep('the clock is written while it is on the screen, the line at the top when its text changes', '''  function tick(){
    var s=''', '''  var onScreen=false,line=setter(function(x){top.innerHTML=x;}),clock=setter(function(x){el.textContent=x;});
  onSight(el,'24px 0px 160px 0px',function(on){onScreen=on;if(on)tick();});
  function tick(){
    var s=''')
rep('clock text', '''    el.textContent=pad(d)+':'+pad(h)+':'+pad(m)+':'+pad(s);
    if(top)top.innerHTML='640 pairs<i> · closes in '+d+'d '+pad(h)+'h</i>';
''', '''    if(onScreen)clock(pad(d)+':'+pad(h)+':'+pad(m)+':'+pad(s));
    if(top)line('640 pairs<i> · closes in '+d+'d '+pad(h)+'h</i>');
''')

# ---- reveals
rep('the release valve does not animate what nobody can see', '''  setTimeout(function(){$$('.rev').forEach(function(el){el.classList.add('in');});},4000);
''', '''  setTimeout(function(){
    var far=$$('.rev:not(.in)').map(function(el){var r=el.getBoundingClientRect();return [el,r.top>innerHeight*2||r.bottom<-innerHeight];});
    far.forEach(function(p){if(p[1])p[0].style.transition='none';p[0].classList.add('in');});
    setTimeout(function(){far.forEach(function(p){p[0].style.transition='';});},100);
  },4000);
''')

# ---- shared blocks that work for nothing on this page
rep('the corner button is replaced by the strip at the top: its scroll listener leaves with it', ''' function upd(){ raf=0; var y=scrollY''', ''' function upd(){ raf=0; if(!b.isConnected){ removeEventListener('scroll',ask); return; } var y=scrollY''')
rep('named listener', ''' addEventListener('scroll',function(){ if(!raf) raf=requestAnimationFrame(upd); },{passive:true}); })();</script>
<!-- /torque-back -->''', ''' function ask(){ if(!raf) raf=requestAnimationFrame(upd); }
 addEventListener('scroll',ask,{passive:true}); })();</script>
<!-- /torque-back -->''')
rep('strip: nothing on this page reads its height, and writing it on the root restyles every element', '''      var H=b.offsetHeight; document.documentElement.style.setProperty('--tqc-h',H+'px');
      var all=document.body.querySelectorAll('*');
''', '''      var H=b.offsetHeight;   /* the height is not written on the root: nothing on this page reads it, and the write restyled the whole document */
      var all=document.body.querySelectorAll('.bar,.stage,.grain,.pv,.pvbar,.pvinfo,.lb,.scrim,.bag,.cur,.mnav');   /* everything on this page that is fixed or sticky */
''')

open(F, 'w', encoding='utf-8').write(s)
print('ok', len(s))
