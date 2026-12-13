/* Torque: the switch between the general page, iGaming and SaaS.
   A drop of glowing liquid in a glass capsule. On a click the page leaves element by element,
   the letter T turns away edge-on, the next page opens with its letter turning in. */
(function(){
var SBASE=((doc0=document.currentScript)&&doc0.src||'').replace(/[^\/]*$/,''),doc0,CFG=window.__TQSW||{},KEYS=['a','g','s'],NAMES={a:'All',g:'iGaming',s:'SaaS'},self=Math.max(0,KEYS.indexOf(CFG.self)),URLS=CFG.urls||{},HP=Math.PI/2,doc=document,root=doc.documentElement;
[].forEach.call(doc.querySelectorAll('.tqsw-pre'),function(n){n.remove()});
var RM=matchMedia&&matchMedia('(prefers-reduced-motion: reduce)').matches;
/* where each page keeps its letter, as parts of the screen: centre x, centre y, height */
var MOB=innerWidth<=880,DPOS={a:[.497,.433,.424],g:[.677,.474,.613],s:[.502,.482,.58]},MPOS={a:[.5,.245,.3],g:[.5,.44,.22],s:[.5,.44,.22]};
/* where each page keeps its letter, as parts of the window: centre x, centre y, height. Read at the moment of use, never at load: a page in a frame can start at a size it does not keep */
var POS={};KEYS.forEach(function(k){Object.defineProperty(POS,k,{get:function(){return(innerWidth<=880?MPOS:DPOS)[k]}})});
function keep(){}

/* ---------- the capsule ---------- */
var css='.tqsw{position:absolute;left:clamp(16px,3.84vw,58px);z-index:30;height:46px;border-radius:46px;display:flex;align-items:center;background:#ffffff06;border:1px solid rgba(255,255,255,.2);box-shadow:0 1px #ffffff47 inset,0 -1px #ffffff0d inset,0 30px 60px -42px #000000d9;-webkit-backdrop-filter:blur(11px) saturate(1.4);backdrop-filter:blur(11px) saturate(1.4);touch-action:none;pointer-events:auto;cursor:pointer;user-select:none;-webkit-user-select:none;-webkit-tap-highlight-color:transparent}'+
'.tqsw canvas{position:absolute;left:0;top:0;width:100%;height:100%;border-radius:46px;pointer-events:none}'+
'.tqsw a{position:relative;z-index:1;display:flex;align-items:center;height:46px;padding:0 19px;font:500 14.7px/1 Inter,system-ui,sans-serif;letter-spacing:-.16px;color:#fff;text-decoration:none;white-space:nowrap;-webkit-user-drag:none}.tqsw a:first-of-type{padding-left:24px}.tqsw a:last-of-type{padding-right:24px}'+
'.tqsw a:focus-visible{outline:2px solid #f0a04b;outline-offset:-6px;border-radius:40px}'+'@media(hover:none) and (pointer:coarse){.tqsw canvas{display:none}.tqsw a[aria-current]:before{content:"";position:absolute;inset:4px 3px;z-index:-1;border-radius:40px;background:radial-gradient(120% 140% at 50% 0%,#ffb067 0%,#f07a22 45%,#c9520f 100%);box-shadow:0 0 14px -2px #ff7a1e99,0 1px #ffd4a8 inset}.tqsw a[aria-current]{text-shadow:0 1px 2px #7a2c0066}.tqsw a:not([aria-current]){color:#ffffffb3}.tqsw a:active:not([aria-current]){color:#fff}}'+
'.tqsw.tqsw-m{left:auto;top:50%;bottom:auto;margin-top:-19px;height:38px;border-radius:38px;box-shadow:0 1px #ffffff33 inset}.tqsw.tqsw-m canvas{border-radius:38px}.tqsw.tqsw-m a{height:38px;padding:0 10px;font-size:13px}.tqsw.tqsw-m a:first-of-type{padding-left:14px}.tqsw.tqsw-m a:last-of-type{padding-right:14px}html.tq-see,html.tq-see body{background:transparent!important}html.tq-see .st h1,html.tq-see .st .about,html.tq-see .cs,html.tq-see header.nav,html.tq-see .hero-hint,html.tq-see .hero-foot,html.tq-see #sndBtn,html.tq-see body>.bg,html.tq-see .hero-media{will-change:opacity,translate}';
var stl=doc.createElement('style');stl.textContent=css;doc.head.appendChild(stl);
var sw=doc.createElement('nav'),cv=doc.createElement('canvas');sw.className='tqsw';sw.setAttribute('aria-label','Audience');sw.appendChild(cv);
var bs=KEYS.map(function(k,i){var a=doc.createElement('a');a.href=URLS[k]||'#';a.textContent=NAMES[k];a.draggable=false;if(i===self)a.setAttribute('aria-current','page');sw.appendChild(a);return a});
var want=self,busy=false,g=null,TCH=matchMedia('(hover:none) and (pointer:coarse)').matches;
if(!TCH)try{g=cv.getContext('webgl',{premultipliedAlpha:true,alpha:true,antialias:false})}catch(e){}
var ND=6,FS='precision highp float;uniform vec2 r;uniform float t,d,e,ws;uniform vec4 b,hv;uniform vec4 dA[6];uniform float an[6];\n'+
'float sg(vec2 p,vec2 a,vec2 c,float w){vec2 pa=p-a,ba=c-a;float h=clamp(dot(pa,ba)/max(dot(ba,ba),.0001),0.,1.);return length(pa-ba*h)-w;}\n'+
'float sm(float x,float y,float k){float u=clamp(.5+.5*(y-x)/k,0.,1.);return mix(y,x,u)-k*u*(1.-u);}\n'+
'float hs(vec2 p){return fract(sin(dot(p,vec2(127.1,311.7)))*43758.5453);}float ns(vec2 p){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(hs(i),hs(i+vec2(1.,0.)),f.x),mix(hs(i+vec2(0.,1.)),hs(i+1.),f.x),f.y);}\n'+
'float F(vec2 p){float cy=r.y*.5;vec2 q=vec2(p.x,(p.y-cy)/(1.+b.w)+cy);float u=clamp((p.x-b.x)/max(b.y-b.x,1.),0.,1.);float s=sg(q,vec2(b.x,cy),vec2(b.y,cy),0.)-b.z*(1.-ws*sin(3.14159*u));\n'+
' for(int i=0;i<6;i++){if(dA[i].z>.01){vec2 c=vec2(dA[i].x,cy+dA[i].y);s=sm(s,length(p-c)-dA[i].z,8.);if(dA[i].w>.05)s=sm(s,sg(p,c,vec2(an[i],cy),dA[i].w),7.);}}\n'+
' if(hv.y>.05){vec2 c=vec2(hv.x,cy);s=sm(s,length(p-c)-hv.y,10.);s=sm(s,sg(p,c,vec2(hv.z,cy),hv.w),8.);}\n return s;}\n'+
'void main(){vec2 p=gl_FragCoord.xy/d;p.y=r.y-p.y;vec2 w=vec2(ns(p*.032+vec2(t*.45,0.)),ns(p*.032+vec2(7.,t*.38)))-.5;p+=w*(1.1+e*3.2);\n'+
' float s=F(p),gx=(F(p+vec2(2.5,0.))-F(p-vec2(2.5,0.)))*.2,gy=(F(p+vec2(0.,2.5))-F(p-vec2(0.,2.5)))*.2;\n'+
' float in_=smoothstep(.7,-.7,s),dp=clamp(-s/(b.z*.95),0.,1.),fl=ns(p*.09+vec2(-t*.5,t*.21)),k=pow(dp,.62)*(.84+.16*fl);\n'+
' vec3 col=mix(vec3(.50,.10,.02),vec3(.80,.31,.05),smoothstep(0.,.35,k));col=mix(col,vec3(.98,.60,.20),smoothstep(.3,.8,k));col=mix(col,vec3(1.,.82,.55),smoothstep(.8,1.,k)*.6);\n'+
' vec3 n=normalize(vec3(vec2(gx,gy)*(1.-dp)*1.5,.8));float sp=pow(max(dot(n,normalize(vec3(-.3,-.66,.69))),0.),9.)*(1.-smoothstep(.45,.95,dp))*smoothstep(0.,.12,dp);col+=vec3(1.,.86,.62)*sp*.26;\n'+
' float gl=exp(-max(s,0.)/6.5)*.34;vec3 o=col*in_+vec3(.95,.42,.08)*gl*(1.-in_);float al=in_*.97+gl*(1.-in_)*.9;gl_FragColor=vec4(o,al);}';
var GR=false,U={},W=0,H=46,D=Math.min(1.5,devicePixelRatio||1),L=[],R0=H/2-5,ok=false;
function sh(t,x){var o=g.createShader(t);g.shaderSource(o,x);g.compileShader(o);return o}
function glInit(){if(!g)return;var pr=g.createProgram();g.attachShader(pr,sh(g.VERTEX_SHADER,'attribute vec2 p;void main(){gl_Position=vec4(p,0.,1.);}'));g.attachShader(pr,sh(g.FRAGMENT_SHADER,FS));g.bindAttribLocation(pr,0,'p');g.linkProgram(pr);var px=g.getExtension('KHR_parallel_shader_compile'),pn=0;
 (function fin(){if(px&&pn++<300&&!g.getProgramParameter(pr,px.COMPLETION_STATUS_KHR))return setTimeout(fin,16);if(!g.getProgramParameter(pr,g.LINK_STATUS)){g=null;lay();return}
 g.useProgram(pr);g.bindBuffer(g.ARRAY_BUFFER,g.createBuffer());g.bufferData(g.ARRAY_BUFFER,new Float32Array([-1,-1,3,-1,-1,3]),g.STATIC_DRAW);g.enableVertexAttribArray(0);g.vertexAttribPointer(0,2,g.FLOAT,false,0,0);
 ['r','t','d','e','ws','b','hv','dA','an'].forEach(function(n){U[n]=g.getUniformLocation(pr,n)});g.enable(g.BLEND);g.blendFunc(g.ONE,g.ONE_MINUS_SRC_ALPHA);GR=true})()}
function lay(){W=sw.offsetWidth;if(!W)return;H=sw.offsetHeight||46;R0=H/2-5;cv.width=W*D;cv.height=H*D;L=bs.map(function(b){return{x:b.offsetLeft+b.offsetWidth/2,w:Math.max(2,b.offsetWidth/2-R0-3)}});
 if(!g){bs.forEach(function(b,i){b.style.color=i===want?'#fff':'rgba(255,255,255,.62)';if(!TCH)b.style.background=i===want?'radial-gradient(closest-side,#e0871fcc,#e0871f00)':''})}}
var hd={x:0,v:0},tl={x:0,v:0},hw=0,q=0,qv=0,E=0,DR=[],last=-1e9,hov=-1,hk=0,hx=0,drag=null,press=0,dnf=0,NAP=false,seed=7,B={lo:0,hi:0,R:R0,ws:0},dA=new Float32Array(ND*4),AN=new Float32Array(ND),vis=true;
function rnd(){seed=(seed*16807)%2147483647;return seed/2147483647}
function sim(dt){var tx=drag!=null?drag:L[want].x,tw=L[want].w,pv=hd.v,i,o;
 hd.v+=(185*(tx-hd.x)-16.5*hd.v)*dt;hd.x+=hd.v*dt;tl.v+=(58*(tx-tl.x)-11*tl.v)*dt;tl.x+=tl.v*dt;hw+=(tw-hw)*Math.min(1,dt*9);
 var lo=Math.min(hd.x,tl.x)-hw,hi=Math.max(hd.x,tl.x)+hw,mn=R0+4,mx=W-R0-4;
 if(lo<mn){qv+=(mn-lo)*.018*dt*60;lo=mn;if(hi<lo+2*hw)hi=lo+2*hw}if(hi>mx){qv+=(hi-mx)*.018*dt*60;hi=mx;if(lo>hi-2*hw)lo=hi-2*hw}
 qv+=-(Math.abs(hd.v)-Math.abs(pv))*.0042;qv+=(-250*q-11*qv)*dt;q+=qv*dt;q=Math.max(-.3,Math.min(.3,q));
 var sp=Math.abs(hd.v)/650;E+=(sp-E)*Math.min(1,dt*(sp>E?14:2.4));
 var len0=2*hw+2*R0,len=hi-lo+2*R0,R=R0*Math.max(.8,Math.min(1,Math.pow(len0/len,.3)))*(1-press*.07);B.ws=Math.max(0,Math.min(.6,(len/len0-1)*.42));
 var dir=hd.v>0?1:-1,te=dir>0?lo-R*.35:hi+R*.35;
 if(Math.abs(hd.v)>230&&DR.length<ND&&Math.abs(te-last)>13+rnd()*9){DR.push({x:te,v:tl.v*.2,r:3.6+rnd()*3.6,y:(rnd()-.5)*7,a:0,s:dir});last=te}
 for(i=DR.length-1;i>=0;i--){o=DR[i];o.a+=dt;var ax=o.s>0?lo-R*.1:hi+R*.1,gap=(ax-o.x)*o.s,kk=Math.min(520,10+300*o.a*o.a);
  o.v+=(kk*(ax-o.x)-8.5*o.v)*dt;o.x+=o.v*dt;o.y*=1-Math.min(1,dt*2.5);o.n=Math.max(0,4.6-gap*.095)*Math.min(1,o.a*12);o.ax=ax;
  if(o.a>.07&&gap<o.r*.5+R*.25){qv+=1.5*o.r/R0;E=Math.min(1.2,E+.12);DR.splice(i,1)}}
 if(!DR.length&&Math.abs(hd.v)<40)last=-1e9;
 hk+=((hov>=0&&hov!==want&&drag==null&&!busy?1:0)-hk)*Math.min(1,dt*7);if(hov>=0)hx+=(L[hov].x-hx)*Math.min(1,dt*10);press+=((drag!=null||dnf?1:0)-press)*Math.min(1,dt*14);
 B.lo=lo;B.hi=hi;B.R=R}
function draw(t){var i,o;for(i=0;i<ND;i++){o=DR[i];dA[i*4]=o?o.x:0;dA[i*4+1]=o?o.y:0;dA[i*4+2]=o?o.r:0;dA[i*4+3]=o?o.n:0;AN[i]=o?o.ax:0}
 var h_=hx>(B.lo+B.hi)/2?1:-1,ed=h_>0?B.hi+B.R*.55:B.lo-B.R*.55;
 g.viewport(0,0,cv.width,cv.height);g.clearColor(0,0,0,0);g.clear(g.COLOR_BUFFER_BIT);g.uniform2f(U.r,W,H);g.uniform1f(U.t,t%1000);g.uniform1f(U.d,D);g.uniform1f(U.e,E);g.uniform1f(U.ws,B.ws);
 g.uniform4f(U.b,B.lo,B.hi,B.R*(1+.025*Math.sin(t*1.7)),q);g.uniform4fv(U.dA,dA);g.uniform1fv(U.an,AN);g.uniform4f(U.hv,ed+h_*(6+hk*15),hk*6.6,ed-h_*4,hk*4.2);g.drawArrays(g.TRIANGLES,0,3);
 var c0=(B.lo+B.hi)/2,hf=(B.hi-B.lo)/2+B.R;bs.forEach(function(b,i){var c=1-Math.min(1,Math.max(0,(Math.abs(c0-L[i].x)-hf*.35)/(hf*.9)));b.style.color='rgba(255,255,255,'+Math.min(1,.62+.38*c+(hov===i?.3:0)).toFixed(2)+')'})}
var tkl=0,TK=0;function wake(){if(!TK&&g&&vis&&!doc.hidden)TK=requestAnimationFrame(tick)}
function tick(now){if(!g||!vis||doc.hidden){TK=0;tkl=0;return}TK=requestAnimationFrame(tick);if(!ok||!GR||NAP||window.__SWM){tkl=0;return}var t=now/1000,dt=Math.min(.033,tkl?t-tkl:.016);tkl=t;var n=Math.max(1,Math.round(dt/.008)),i;for(i=0;i<n;i++)sim(dt/n);draw(t)}
function xy(e){return e.clientX-sw.getBoundingClientRect().left}
function near(x){var b=0;L.forEach(function(l,i){if(Math.abs(l.x-x)<Math.abs(L[b].x-x))b=i});return b}
function warm(i){var h=host();if(i!==self&&h&&h.warm)try{h.warm(KEYS[i])}catch(e){}}
bs.forEach(function(b,i){var tm=0;b.addEventListener('pointerenter',function(e){hov=i;if(hk<.05)hx=(B.lo+B.hi)/2;if(e.pointerType==='mouse'){clearTimeout(tm);tm=setTimeout(function(){warm(i)},110)}});b.addEventListener('pointerleave',function(){if(hov===i)hov=-1;clearTimeout(tm)});
 b.addEventListener('click',function(e){if(e.metaKey||e.ctrlKey||e.shiftKey||e.button)return;e.preventDefault();if(!e.detail)pick(i)});b.addEventListener('dragstart',function(e){e.preventDefault()})});
['click','mousedown','mouseup','pointerup','touchstart','touchend'].forEach(function(n){sw.addEventListener(n,function(e){e.stopPropagation()})});
var dn=null;sw.addEventListener('pointerdown',function(e){e.stopPropagation();if(e.button||busy)return;dn={x:xy(e),m:0};dnf=1;try{sw.setPointerCapture(e.pointerId)}catch(_){}warm(near(dn.x))});
sw.addEventListener('pointermove',function(e){if(!dn)return;var x=xy(e);dn.m+=Math.abs(x-dn.x);dn.x=x;if(dn.m>6)drag=Math.max(L[0].x,Math.min(L[2].x,x))});
sw.addEventListener('pointerup',function(e){if(!dn)return;var x=xy(e),i=near(drag!=null?drag:x);dn=null;dnf=0;drag=null;pick(i)});sw.addEventListener('pointercancel',function(){dn=null;dnf=0;drag=null});

/* ---------- helpers for the page side ---------- */
function seg(t,a,d){return Math.max(0,Math.min(1,(t-a)/d))}function sm(u){return u*u*(3-2*u)}function inC(u){return u*u*u}function outQ(u){return 1-Math.pow(1-u,4)}function ioC(u){return u<.5?4*u*u*u:1-Math.pow(-2*u+2,3)/2}
var SL=window.__TQSLOW||(function(){try{if(window.parent!==window&&window.parent.__TQSL)return window.parent.__TQSL}catch(e){}var m=/[?&]tqslow=(\d+)/.exec(location.search);return m?+m[1]:1})();window.__TQSL=SL;function clock(){return performance.now()/SL}
var ANI=[];function an(el,kf,o){if(!el||!el.animate)return;var a=el.animate(kf,Object.assign({fill:'both'},o));if(SL!==1)a.playbackRate=1/SL;ANI.push(a);return a}
function leave(els,t0,st,y){els.forEach(function(e,n){an(e,[{translate:'0 0',opacity:1},{translate:'0 '+y+'px',opacity:0}],{duration:240,delay:t0+n*st,easing:'cubic-bezier(.5,0,.75,0)'})})}
function arrive(els,t0,st,y,d){els.forEach(function(e,n){an(e,[{translate:'0 '+y+'px',opacity:.004},{translate:'0 0',opacity:1}],{duration:d||620,delay:t0+n*st,easing:'cubic-bezier(.16,1,.3,1)'})})}
function clearAn(){ANI.forEach(function(a){try{a.cancel()}catch(e){}});ANI=[]}
function run(dur,fn){return new Promise(function(res){var t0=clock();(function f(){var t=clock()-t0;fn(Math.min(t,dur));if(t<dur)requestAnimationFrame(f);else res()})()})}
function all(q,r){return [].slice.call((r||doc).querySelectorAll(q))}
var EA=440,TURN=1040,SW=TURN/2,WD=60,WS=55,LS=50,LD=WD+2*WS;
function turnAt(t){return 2*ioC(Math.max(0,Math.min(1,t/TURN)))}/* 0 at rest, 1 edge-on (the swap), 2 at rest on the new page */
function slide(u){return(1-Math.cos(Math.PI*Math.max(0,Math.min(1,u))))/2}
/* One change, element by element, no zoom and no fade of the page as a whole, and never a dark screen:
   the new page waits under the old one with its letter and words hidden. While the old page's words and lines leave and its letter turns away edge-on
   on its way to where the new letter stands, the old light dissolves and the new light grows out from that place, so the scene is rebuilt, not blacked out.
   At edge-on the two pages swap in one frame: only the letter changes. The new letter turns in, the header returns, the word rises from the letter outwards, then the lines. */
var GL=SW;function mask(el,x,y,R,S){var v=R==null?'':'radial-gradient(circle at '+x.toFixed(0)+'px '+y.toFixed(0)+'px,#000 '+R.toFixed(0)+'px,transparent '+(R+S).toFixed(0)+'px)';el.style.webkitMaskImage=el.style.maskImage=v}
function dimEls(els,from,to,t0,d,ease){els.forEach(function(e){an(e,[{opacity:from},{opacity:to}],{duration:d,delay:t0,easing:ease||'ease'})})}

/* ---------- the two landing pages: the letter lives in their own 3D scene ---------- */
function landing(){var lines=function(){return all('.st h1,.st .about').concat(all('.cs'))},chrome=function(){return all('header.nav,#nav').slice(0,1)},TG=window.__TG=window.__TG||{},cam=null,rig=null,LT=null,E1=null,sv=[],ksc=1,BK=1,BA=1,glc=function(){return doc.getElementById('gl')};
 function ctr(){if(!cam||!rig)return null;var v=rig.position.clone().project(cam),x=(v.x+1)/2*innerWidth,y=(1-v.y)/2*innerHeight;return isFinite(x)&&isFinite(y)?[x,y]:null}
 TG.sp=0;TG.turn=0;TG.x=0;TG.y=0;
 function bgK(k){BK=k;try{var u=window.TQ.dbg.bg.material.uniforms;u.uK.value=k;if(u.uA)u.uA.value=BA}catch(e){}}function bgA(a){BA=a;bgK(BK)}function rv(x,y,r,s){try{var u=window.TQ.dbg.bg.material.uniforms.uRv;if(!u)return;var c=glc(),k=c&&c.width?c.width/innerWidth:1;u.value.set(x*k,(innerHeight-y)*k,r==null?-1:r*k,(s||1)*k)}catch(e){}}
 function wpp(){if(!cam||!rig)return 0;var d=cam.position.distanceTo(rig.position);return 2*d*Math.tan(cam.fov*Math.PI/360)/(cam.zoom||1)/innerHeight}
 var act0=0;TG.pre=function(r,word,c){rig=r;cam=c;sv.length=0;bgK(BK);var act=(TG.turn||LT||ksc!==1||TG.hide||TG.hid||TG.x||TG.y)?1:0,sa=act||act0;act0=act;if(TG.hide){r.visible=false;TG.hid=1}else if(TG.hid){r.visible=true;TG.hid=0}if(ksc!==1){sv.push([r,r.scale.x]);r.scale.multiplyScalar(ksc);r.updateMatrixWorld(true)}
  if(TG.turn){var Q=r.quaternion,V=r.position.constructor,n=new V(0,0,1).applyQuaternion(Q),v=new V().subVectors(c.position,r.position),th=wrapA(Math.atan2(n.x,n.z)-Math.atan2(v.x,v.z)),f=TG.turn;if(f>0&&!TG.D){TG.D=th>=0?1:-1;setD(TG.D)}var D=f>0?(TG.D||1):getD(),d=f>=0?f*(D*HP-th):-f*(-D*HP-th);Q.premultiply(new Q.constructor().setFromAxisAngle(new V(0,1,0),d));r.updateMatrixWorld(true)}
  if(LT){var ch=word.children.length?word.children[word.children.length-1].children:[],o=ch.slice().sort(function(a,b){return Math.abs(a.position.x-r.position.x)-Math.abs(b.position.x-r.position.x)}),n=o.length,t=clock()-LT.t0,w=wpp(),i,a,y,u,m;
   for(i=0;i<n;i++){if(LT.m==='in'){u=seg(t,WD+i*WS,620);a=sm(Math.min(1,u*1.8));y=-46*(1-outQ(u))}else if(LT.m==='hold'){a=0;y=0}else{u=seg(t,(n-1-i)*28,220);a=1-sm(u);y=30*inC(u)}
    m=o[i].children[0]&&o[i].children[0].material;if(m&&m.uniforms&&m.uniforms.uA)m.uniforms.uA.value*=a;o[i].visible=o[i].visible&&(a>.004||TG.warm);if(y){o[i].position.y+=y*w;o[i].updateMatrixWorld(true)}}}return sa};

/* phones: the page text sits right above and right below the letter, wherever the letter lands on this screen */
 var MF=0,MT=-1,MB=-1;function mfit(r,c){if(innerWidth>880||!c||++MF%10||!r.visible)return;var V=r.position.constructor,p=new V(),lo=9,hi=-9;
  r.traverseVisible(function(o){if(!o.isMesh||!o.geometry)return;var b;if(o.isInstancedMesh){if(!o.boundingBox)o.computeBoundingBox();b=o.boundingBox}else{if(!o.geometry.boundingBox)o.geometry.computeBoundingBox();b=o.geometry.boundingBox}if(!b||!isFinite(b.min.y))return;
   for(var k=0;k<8;k++){p.set(k&1?b.max.x:b.min.x,k&2?b.max.y:b.min.y,k&4?b.max.z:b.min.z).applyMatrix4(o.matrixWorld).project(c);if(p.y<lo)lo=p.y;if(p.y>hi)hi=p.y}});
  if(!(hi>lo)||hi-lo>1.6||hi>1.2||lo<-1.2)return;var t=(1-hi)*50,b2=(1-lo)*50,st=doc.documentElement.style;
  if(Math.abs(t-MT)>.6){MT=t;st.setProperty('--tt',t.toFixed(1))}try{if(window.__shift&&Math.abs(window.__shift())<1)st.setProperty('--ttr',t.toFixed(1))}catch(_){}if(Math.abs(b2-MB)>.6){MB=b2;st.setProperty('--tb',b2.toFixed(1))}}
 TG.post=function(){for(var i=0;i<sv.length;i++)sv[i][0].scale.setScalar(sv[i][1])};
 function eng(){return new Promise(function(res){if(window.TQ&&window.TQ.ready)return res();doc.addEventListener('tq:ready',function(){res()},{once:true})})}
 function frames(n){return new Promise(function(r){(function f(){if(n--<=0)return r();requestAnimationFrame(f)})()})}
 /* the first look is fully on the graphics card: nothing is left to prepare when the letter first shows */
 function hot(){return new Promise(function(res){var n=0;(function f(){if((window.TQ&&window.TQ.hot)||n++>90)return res();setTimeout(f,100)})()})}
 return{
  first:function(){return eng().then(hot)},
  settled:function(){return eng().then(function(){return new Promise(function(res){var last=-1,same=0,n=0;(function f(){var w=window.TQ&&window.TQ.warm;if(w===last)same++;else{same=0;last=w}if(same>=4||n++>40)return res();setTimeout(f,400)})()})})},
  hold:function(){root.classList.add('tq-arr');swv('hidden');TG.hide=0;TG.warm=1;TG.turn=-1;TG.x=0;TG.y=0;ksc=1;bgK(0);LT={m:'hold',t0:0};chrome().forEach(function(e){e.style.opacity='0.004'})},
  /* waiting: draw the letter a few times unseen so the card has everything, then hide it and stop drawing until called */
  held:function(){return eng().then(hot).then(function(){if(window.TQ)window.TQ.off=false;bgK(0);return frames(3)}).then(function(){TG.hide=1;TG.warm=0;return frames(2)}).then(function(){if(window.TQ&&root.classList.contains('tq-arr')&&TG.hide)window.TQ.off=true})},
  glow:function(){if(window.TQ)window.TQ.off=false;TG.hide=1;TG.warm=0;var p=POS[KEYS[self]],x=p[0]*innerWidth,y=p[1]*innerHeight,dg=Math.hypot(innerWidth,innerHeight);bgK(0);rv(x,y,0,dg*.5);
   return run(GL,function(t){var u=seg(t,0,GL);bgK(sm(Math.min(1,u*1.25)));rv(x,y,dg*1.1*outQ(u),dg*.5)}).then(function(){rv(0,0)})},
  show:function(){TG.hide=0},
  geom:function(){var c=ctr()||[POS[KEYS[self]][0]*innerWidth,POS[KEYS[self]][1]*innerHeight];return[c[0],c[1],POS[KEYS[self]][2]*innerHeight]},
  sleep:function(v){if(window.TQ)window.TQ.off=!!v},
  early:function(same){if(E1)return;if(window.TQ){window.TQ.off=false;window.TQ.seen=1;window.TQ.quiet=performance.now()+9000}LT={m:'in',t0:clock()};var ls=lines(),ch=chrome();ch.forEach(function(e){e.style.opacity=''});if(!same)dimEls(ch,.004,1,80,360);arrive(ls,LD,LS,22);E1={t:clock(),end:Math.max(LD+ls.length*LS+620,WD+6*WS+620)}},
  in_:function(same){if(!E1)this.early(same);TG.hide=0;swv('');rv(0,0);var left=Math.max(SW,E1.end-(clock()-E1.t));
   return run(left,function(t){TG.turn=-Math.max(0,2-turnAt(SW+t));bgK(1)}).then(function(){E1=null;TG.turn=0;LT=null;bgK(1);root.classList.remove('tq-arr');clearAn();if(window.TQ)window.TQ.quiet=performance.now()+1600})},
  out:function(to,g,same){var T=window.TQ;if(T&&T.rot){T.rot.vy=0}var w=wpp()||0,c0=ctr(),me=c0||[POS[KEYS[self]][0]*innerWidth,POS[KEYS[self]][1]*innerHeight],dx=g[0]-me[0],dy=g[1]-me[1],r=g[2]/(POS[KEYS[self]][2]*innerHeight);
   bgA(0);leave(lines(),0,30,-22);if(!same)dimEls(chrome(),1,0,40,300);LT={m:'out',t0:clock()};
   return run(SW,function(t){var u=seg(t,0,SW),e=slide(u);TG.turn=turnAt(t);TG.x=dx*w*e;TG.y=-dy*w*e;ksc=1+(r-1)*ss2(u);bgK(1-sm(seg(t,0,SW*.92)))})},
  reset:function(){E1=null;TG.sp=0;TG.turn=0;TG.D=0;TG.x=0;TG.y=0;TG.hide=0;TG.warm=0;ksc=1;LT=null;BA=1;bgK(1);swv('');rv(0,0);chrome().forEach(function(e){e.style.opacity=''});clearAn();root.classList.remove('tq-arr')}}}
/* the size of the two letters is matched only while the letter is close to edge-on, so it never reads as a zoom */
function setD(d){try{window.top.__TQD=d}catch(e){}}function getD(){try{return window.top.__TQD||1}catch(e){return 1}}
function wrapA(a){return((a+Math.PI)%(2*Math.PI)+2*Math.PI)%(2*Math.PI)-Math.PI}
function ss2(u){var x=Math.max(0,Math.min(1,(u-.86)/.14));return x*x*(3-2*x)}

/* ---------- the general page: its letter is a separate canvas over the page ---------- */
function home(){var cvs=doc.getElementById('heroLogo3d'),comp=doc.getElementById('heroCompose'),base=null,m0='',E1=null;
 /* the opening loader keeps two graphics contexts alive after it is gone; with three pages loaded the browser drops the oldest ones (the background light), so release them */
 var SLP=false,sc0=window.__screenCovered;window.__screenCovered=function(){return SLP||(sc0?sc0.apply(this,arguments):false)};
 (function trim(){var L=doc.querySelector('.loader');if(L&&!L.classList.contains('done')&&getComputedStyle(L).display!=='none')return setTimeout(trim,800);setTimeout(function(){[['ldFluid','webgl'],['loader3d','webgl2']].forEach(function(a){var c=doc.getElementById(a[0]);if(!c)return;try{var g=c.getContext(a[1]),x=g&&g.getExtension('WEBGL_lose_context');if(x)x.loseContext()}catch(e){}})},1500)})();
 function q3(){var h=window.__H;return h&&h.q&&h.q.children&&h.q.children.length?h.q:null}
 function words(){if(!comp)return[];var r=comp.getBoundingClientRect(),c=r.left+r.width/2;return all('.hero-title .w',comp).sort(function(a,b){var p=a.getBoundingClientRect(),s=b.getBoundingClientRect();return Math.abs(p.left+p.width/2-c)-Math.abs(s.left+s.width/2-c)})}
 function lines(){return all('.hero-hint').concat(all('.hero-foot'))}
 function light(){return all('body>.bg,.hero-media')}
 function chrome(){return all('header.nav').slice(0,1)}
 function ready3(){return new Promise(function(res){var n=0;(function f(){if(q3()||(comp&&/no3d/.test(comp.className)&&n>40)||n>360)return res(q3());n++;requestAnimationFrame(f)})()})}
 function yawOf(q){var V=q.position.constructor;q.updateMatrixWorld(true);var n=q.getWorldDirection(new V());return Math.atan2(n.x,n.z)}
 function ctr(){if(!cvs)return null;var r=cvs.getBoundingClientRect();return r.width?[r.left+r.width/2,r.top+r.height/2]:null}
 function setLight(v){light().forEach(function(e){e.style.opacity=v})}
 function loaded(){var L=doc.querySelector('.loader');return !L||L.classList.contains('done')||getComputedStyle(L).display==='none'}
 function settle(ms){return new Promise(function(res){var n=0;(function f(){if((loaded()&&q3())||n++>75)return setTimeout(res,ms);setTimeout(f,200)})()})}
 function pose(q){if(base==null)base=[q.rotation.x,q.rotation.y];window.__tgh=1;q.rotation.set(base[0],base[1],q.rotation.z);q.rotation.y=base[1]+(-getD()*HP-yawOf(q))}
 var lastR=null;setInterval(function(){var q=q3();if(!q||window.__tgh)return;var r=[q.rotation.x,q.rotation.y];if(lastR&&Math.abs(r[0]-lastR[0])<.002&&Math.abs(r[1]-lastR[1])<.002)base=r;lastR=r},400);
 return{
  first:function(){return settle(700)},
  settled:function(){return settle(1500)},
  hold:function(){window.__tqp=1;window.__tqz=0;SLP=false;all('.hero-title .w').forEach(function(e){e.style.transition='none'});root.classList.add('tq-arr');swv('hidden');setLight('0.004');chrome().forEach(function(e){e.style.opacity='0'});if(cvs){cvs.style.opacity='0.004';cvs.style.transform=''}},
  /* waiting: draw the letter a few times unseen in its edge-on pose, then stop all drawing of this page until called */
  held:function(){var first=!(loaded()&&q3());return settle(first?700:0).then(ready3).then(function(q){if(q)pose(q);return new Promise(function(r){requestAnimationFrame(function(){requestAnimationFrame(function(){requestAnimationFrame(r)})})})}).then(function(){if(root.classList.contains('tq-arr'))SLP=true})},
  glow:function(){SLP=false;window.__tqz=1;var lt=light();lt.forEach(function(e){e.style.opacity='';an(e,[{opacity:.004},{opacity:1}],{duration:GL*.82,easing:'cubic-bezier(.4,0,.2,1)'})});return run(GL,function(){})},
  show:function(){var q=q3();if(q)pose(q);window.__tqz=0;if(cvs)cvs.style.opacity=''},
  geom:function(){var c=ctr()||[POS.a[0]*innerWidth,POS.a[1]*innerHeight];return[c[0],c[1],POS.a[2]*innerHeight]},
  sleep:function(v){SLP=!!v},
  early:function(){if(E1)return;SLP=false;var ws=words(),ls=lines(),ch=chrome();ch.forEach(function(e){e.style.opacity=''});dimEls(ch,0,1,80,360);arrive(ws,WD,WS,46);arrive(ls,LD,LS,22);E1={t:clock(),end:Math.max(WD+ws.length*WS+620,LD+ls.length*LS+620)}},
  in_:function(){if(!E1)this.early();SLP=false;window.__tqz=0;var me=this;return ready3().then(function(q){var lt=light(),ch=chrome();if(q){if(base==null)base=[q.rotation.x,q.rotation.y];window.__tgh=1;q.rotation.y=base[1]-HP;q.rotation.x=base[0]}
    var y0=0;if(q){var sy=q.rotation.y,sx=q.rotation.x;q.rotation.set(base[0],base[1],q.rotation.z);var tb=yawOf(q);y0=-getD()*HP-tb;q.rotation.y=base[1]+y0}
    swv('');if(cvs)cvs.style.opacity='';lt.forEach(function(e){e.style.opacity=''});var left=Math.max(SW,E1.end-(clock()-E1.t));
    return run(left,function(t){var qq=q3()||q;if(qq)qq.rotation.y=base[1]+y0*Math.max(0,2-turnAt(SW+t))}).then(function(){E1=null;if(q)q.rotation.y=base[1];window.__tgh=0;all('.hero-foot,.hero-hint').forEach(function(e){e.style.animation='none';e.style.opacity='1'});window.__tqp=0;setTimeout(alignHome,0);var wt=all('.hero-title .w');wt.forEach(function(e){e.style.transition='none'});root.classList.remove('tq-arr');clearAn();wt.forEach(function(e){getComputedStyle(e).opacity});requestAnimationFrame(function(){wt.forEach(function(e){e.style.transition=''})})})})},
  out:function(to,g){window.__tqp=1;var q=q3(),me=ctr()||[POS.a[0]*innerWidth,POS.a[1]*innerHeight],dx=g[0]-me[0],dy=g[1]-me[1],r=g[2]/(POS.a[2]*innerHeight),from=0,tgt=0,fx=0;
   if(q){window.__tgh=1;from=q.rotation.y;fx=q.rotation.x;if(base==null)base=[fx,from];var yw=yawOf(q),D=yw>=0?1:-1;setD(D);tgt=from+(D*HP-yw)}
   m0=cvs?getComputedStyle(cvs).transform:'none';if(m0==='none')m0='';leave(lines().reverse(),0,30,-22);leave(words().reverse(),0,30,-30);dimEls(light(),1,0,0,SW*.92,'cubic-bezier(.45,0,.55,1)');dimEls(chrome(),1,0,40,300);
   return run(SW,function(t){var u=seg(t,0,SW),e=slide(u),qq=q3()||q;if(qq){qq.rotation.y=from+(tgt-from)*turnAt(t)}
    if(cvs)cvs.style.transform='translate('+(dx*e).toFixed(1)+'px,'+(dy*e).toFixed(1)+'px) '+m0+' scale('+(1+(r-1)*ss2(u)).toFixed(4)+')'})},
  reset:function(){E1=null;var q=q3();if(q&&base)q.rotation.y=base[1];window.__tgh=0;window.__tqp=0;window.__tqz=0;if(cvs){cvs.style.transform='';cvs.style.opacity=''}setLight('');swv('');chrome().forEach(function(e){e.style.opacity=''});clearAn();root.classList.remove('tq-arr')}}}

var page=null,EMB=false;try{EMB=window.parent!==window&&!!window.parent.__TQHOST}catch(e){EMB=false}
function host(){try{return EMB?window.parent.__TQHOST:window.__TQHOST}catch(e){return null}}
function keyOf(path){for(var k in URLS){if(URLS[k]&&new URL(URLS[k],location.href).pathname.replace(/index\.html$/,'')===path.replace(/index\.html$/,''))return k}return null}

/* ---------- the host: the window on top. It keeps the three pages alive, each next one in a frame over the current,
   and runs one continuous change between them: the old letter turns away edge-on at the place of the new one, the new one turns in ---------- */
var DBG=/[?&]tqdbg/.test(location.search),DT0=performance.now();function dbg(m){if(DBG)try{doc.title='TQ '+m}catch(e){}}
function raf(n){return new Promise(function(r){(function f(){if(n--<=0)return r();requestAnimationFrame(f)})()})}
function mkHost(){var H={wins:{},cur:CFG.self,busy:false,z:0};
 /* the address bar will change while this document stays: pin where its own relative addresses point */
 if(!doc.querySelector('base')){var bs_=doc.createElement('base');bs_.href=location.href.split('#')[0];doc.head.insertBefore(bs_,doc.head.firstChild)}
H.wins[CFG.self]={w:window,f:null,t:doc.title};
 /* pages are see-through from the start, over one dark sheet under everything: nothing has to be repainted when a change begins */
 var bd=doc.createElement('div');bd.className='tq-base';bd.setAttribute('aria-hidden','true');doc.body.appendChild(bd);root.classList.add('tq-see');
 var st=doc.createElement('style');st.textContent='html.tq-hid{overflow:hidden!important}html.tq-hid body>*:not(.tq-fr):not(.tq-base){opacity:.004!important;pointer-events:none!important}html.tq-hid body>header,html.tq-hid body>#sndBtn{visibility:hidden!important}.tq-base{position:fixed;left:0;top:0;width:100%;height:100%;z-index:-2;background:#070504;pointer-events:none}.tq-fr{position:fixed;left:0;top:0;width:100%;height:100%;border:0;opacity:.004;pointer-events:none;z-index:2147483000;background:transparent;color-scheme:dark}';doc.head.appendChild(st);
 function frame(k){var f=doc.createElement('iframe'),o={w:null,f:f};f.className='tq-fr';f.setAttribute('title',NAMES[k]);f.setAttribute('allow','autoplay');f.setAttribute('inert','');o.ready=new Promise(function(res){o.res=res});f.src=URLS[k]+'?sw='+(CFG.v||'1')+'#tqsw';doc.body.appendChild(f);return o}
 function wait(N){return Promise.race([N.ready,new Promise(function(_,rej){setTimeout(function(){rej(new Error('slow'))},window.__TQWAIT||20000)})])}
 H.ready=function(win){for(var k in H.wins){var o=H.wins[k];if(o.f&&o.f.contentWindow===win){o.w=win;o.prep=Promise.resolve();o.res&&o.res()}}try{window.__SM&&window.__SM.wake(false)}catch(e){}};
 /* a pointer on a capsule button: load that page, or if it is loaded, put it in its waiting state now, so the click starts moving at once */
 H.paint=function(win){var o=null,k;for(k in H.wins)if(H.wins[k].f&&H.wins[k].f.contentWindow===win)o=H.wins[k];if(!o||H.busy)return Promise.resolve();return raf(12)};
 /* the general page, when it is the one hidden: kept painted the same way, and out of reach of the keyboard and screen readers */
 function hideTop(v){root.classList.toggle('tq-hid',v);[].forEach.call(doc.body.children,function(e){if(e.classList.contains('tq-fr')||e.classList.contains('tq-base'))return;if(v)e.setAttribute('inert','');else e.removeAttribute('inert')})}
 function prepOf(N){return N.prep||(N.prep=Promise.resolve().then(function(){return N.w.__TQSWAPI.rehold()}))}
 function drop(keep){for(var x in H.wins){var o=H.wins[x];if(o&&o.f&&x!==H.cur&&x!==keep){try{o.f.remove()}catch(e){}delete H.wins[x]}}}
 H.warm=function(k){if(H.busy||k===H.cur||!URLS[k])return;var N=H.wins[k];if(!N){drop(k);H.wins[k]=frame(k);return}if(N.w)try{prepOf(N)}catch(e){}};
 /* not called any more: another page loads only when the pointer comes to its button or it is clicked (see H.warm) */
 function free(){return new Promise(function(r){(function f(){if(!H.busy)return r();setTimeout(f,400)})()})}
 H.preload=function(){var c=navigator.connection;if(c&&c.saveData)return;var ks=KEYS.filter(function(k){return k!==CFG.self&&URLS[k]}),p=page.settled();
  ks.forEach(function(k){p=p.then(free).then(function(){if(!H.wins[k])H.wins[k]=frame(k);return H.wins[k].ready.then(function(){return new Promise(function(r){setTimeout(r,500)})},function(){})})})};
 /* after a change, the pages left behind go back to their waiting state, so the next click starts at once too */
 function reprep(){if(H.busy)return;KEYS.forEach(function(x){var o=H.wins[x];if(x!==H.cur&&o&&o.w&&!o.prep)try{prepOf(o)}catch(e){}})}
 H.go=function(k,push){if(H.busy&&k!==H.cur&&URLS[k]){/* a click while the last change is still landing: run it right after */if(H.nextRes)H.nextRes(false);H.next=k;return new Promise(function(r){H.nextRes=r})}
  if(H.busy||k===H.cur||!URLS[k])return Promise.resolve(false);H.busy=true;var O=H.wins[H.cur],N=H.wins[k],prep;
  if(!N){drop(k);N=H.wins[k]=frame(k)}prep=N.w?prepOf(N):wait(N);
  var tA=performance.now();dbg('loading '+k);
  return prep.then(function(){N.prep=null;window.__TQB=1;try{window.__SM&&window.__SM.go(k)}catch(e){}dbg('ready '+k+' in '+Math.round(performance.now()-tA)+'ms');var oa=O.w.__TQSWAPI,na=N.w.__TQSWAPI,g=na.geom(),ti=KEYS.indexOf(k),same=(H.cur!=='a'&&k!=='a');
   /* the new page goes under the old one: the old one dissolves to show the new light growing */
   if(N.f){N.f.style.visibility='visible';N.f.style.zIndex=O.f?(+O.f.style.zIndex||2147483000)-1:-1;N.f.style.opacity=1}else hideTop(false);
   na.glow();var shT=0,eT=setTimeout(function(){try{na.early(same)}catch(e){}},Math.max(0,SW-EA)*SL);
   return oa.leave(ti,g,same).then(function(){clearTimeout(shT);clearTimeout(eT);try{na.early(same)}catch(e){}na.show()}).then(function(){
    /* the swap: one frame, at edge-on, with the old light already gone and the new one in place */
    if(N.f){N.f.style.zIndex=2147483000+(++H.z);N.f.style.pointerEvents='auto';N.f.removeAttribute('inert')}
    if(O.f){O.f.style.opacity='';O.f.style.pointerEvents='none';O.f.setAttribute('inert','')}else hideTop(true);
    var p=na.arrive(same);oa.rest();H.cur=k;try{var aw=N.f?N.w:window;if(!aw.__tqActive){aw.__tqActive=1;aw.dispatchEvent(new Event('tq:active'))}}catch(e){}try{if(!N.t)N.t=N.w.document.title;doc.title=N.t;if(push!==false)history.pushState({tq:k},'',URLS[k])}catch(e){}
    try{(N.f?N.w:window).focus()}catch(e){}return p}).then(function(){H.busy=false;window.__TQB=0;setTimeout(reprep,450);if(H.next){var nk=H.next,nr=H.nextRes;H.next=null;H.nextRes=null;if(nk!==H.cur)setTimeout(function(){H.go(nk).then(nr)},0);else nr(false)}dbg('done '+k+' load+turn '+Math.round(performance.now()-tA)+'ms');return true})}).catch(function(e){window.__TQB=0;if(DBG){dbg('FAIL '+k+' '+(e&&e.message||e));return false}location.href=URLS[k]})};
 addEventListener('popstate',function(){var k=keyOf(location.pathname);if(k&&k!==H.cur){if(H.busy)location.reload();else H.go(k,false)}else if(!k&&H.cur!=='a')location.reload()/* the general page keeps its own addresses for sections, cases and blog posts: leave those to it */});
 return H}

function guard(e){if(busy&&!(e.target.closest&&e.target.closest('.tqsw'))){e.stopPropagation();e.preventDefault()}}['click','pointerdown','mousedown'].forEach(function(n){addEventListener(n,guard,true)});
/* phones go to the next page directly: loading it in a frame on top of the running one would keep two 3D pages in memory at once */
var TOUCH=matchMedia('(hover:none) and (pointer:coarse)').matches;
function pick(i){if(busy||!ok)return;want=i;if(i===self)return;var url=URLS[KEYS[i]];if(!url)return;busy=true;hov=-1;var h=host();
 if(h&&!RM&&!TOUCH){h.go(KEYS[i]).then(function(r){if(r===false){busy=false;want=self}});return}
 try{sessionStorage.setItem('tq_swin',String(Date.now()));sessionStorage.setItem('tq_swt',String(Date.now()))}catch(e){}
 setTimeout(function(){location.href=url},RM?0:240)}

/* phones: once the page has stood still for a moment, the other two pages and what their first screen needs are fetched into the
   browser's cache (each page lists those files in window.__TQPF; the general page names its scripts and fonts as preloads), so a change
   of page reads from the cache instead of the network. Not on save-data or 2G connections. */
if(TOUCH&&!EMB)(function(){var Q=0,D=0;['touchstart','touchmove','scroll'].forEach(function(n){addEventListener(n,function(){Q=performance.now()},{passive:true})});
 function get(u){return fetch(u,{credentials:'same-origin'}).then(function(r){return r.ok?r.arrayBuffer():null},function(){return null})}
 function run(){if(D)return;var c=navigator.connection;if(c&&(c.saveData||/(^|-)2g$/.test(c.effectiveType||'')))return;var w=performance.now()-Q;if(w<1500)return setTimeout(run,1600-w);D=1;
  var L=[];KEYS.forEach(function(k,i){if(i!==self&&URLS[k])L.push(new URL(URLS[k],location.href).href)});
  (function next(){var u=L.shift();if(!u)return;fetch(u,{credentials:'same-origin'}).then(function(r){return r.text()}).then(function(h){var S=[],m;
    h.replace(/<link rel="modulepreload" href="([^"]+)"/g,function(_,x){S.push(x)});
    h.replace(/<link rel="preload" href="([^"]+)" as="font"/g,function(_,x){S.push(x)});
    m=h.match(/window\.__TQPF=(\[[^\]]*\])/);if(m)try{S=S.concat(JSON.parse(m[1]))}catch(e){}
    return S.reduce(function(p,x){return p.then(function(){return get(new URL(x,u).href)})},Promise.resolve())}).catch(function(){}).then(function(){setTimeout(next,300)})})()}
 function arm(){setTimeout(run,3000)}if(doc.readyState==='complete')arm();else addEventListener('load',arm)})();

/* diagnostics, only when asked for (?tqdiag in the address, kept for the session; ?tqdiag=0 turns it off): a small panel that shows on
   the phone itself where the time of a page change goes - tap to new page, the page's own download, first paint, poster, engine, model, 3D ready */
(function(){var on;try{var q=location.search;if(/[?&]tqdiag=0/.test(q))sessionStorage.removeItem('tqdiag');else if(/[?&]tqdiag/.test(q))sessionStorage.setItem('tqdiag','1');on=sessionStorage.getItem('tqdiag')}catch(e){}if(!on)return;
 var T0=performance.timeOrigin||(performance.timing&&performance.timing.navigationStart)||0,tap=0;try{tap=+sessionStorage.getItem('tq_swt')||0;sessionStorage.removeItem('tq_swt')}catch(e){}
 var box=doc.createElement('pre');box.style.cssText='position:fixed;left:6px;bottom:6px;z-index:2147483647;margin:0;padding:6px 8px;max-width:94vw;font:10px/1.4 ui-monospace,Menlo,monospace;color:#fff;background:rgba(0,0,0,.8);border-radius:6px;pointer-events:none;white-space:pre-wrap';
 var rd=0,slow=0,last=0,frames=0;(function f(t){if(last&&t-last>50)slow++;last=t;frames++;if(t<20000)requestAnimationFrame(f)})(performance.now());
 function ms(x){return x==null||isNaN(x)||x<=0?'-':Math.round(x)+''}
 function sz(e){return e.transferSize===0&&e.decodedBodySize>0?'cache':Math.round((e.transferSize||e.encodedBodySize||0)/1024)+'KB'}
 function res(rx){var a=performance.getEntriesByType('resource').filter(function(r){return rx.test(r.name)});return a.length?a.map(function(e){return ms(e.responseEnd)+'ms '+sz(e)}).join(' + '):'-'}
 function draw(){var n=performance.getEntriesByType('navigation')[0]||{},p=performance.getEntriesByType('paint'),fcp=(p.filter(function(x){return x.name==='first-contentful-paint'})[0]||{}).startTime,
  post=doc.getElementById('tqPost'),gl=doc.getElementById('gl');if(!rd&&(window.TQ&&window.TQ.ready||doc.body.classList.contains('ready')))rd=performance.now();
  box.textContent=['page '+location.pathname+(tap?'   tap>nav '+ms(T0-tap)+'ms':''),
   'html '+ms(n.responseEnd)+'ms '+(n.responseEnd?sz(n):'')+'   dom '+ms(n.domContentLoadedEventEnd)+'   paint '+ms(fcp),
   'poster '+(post?(post.complete&&post.naturalWidth?'shown':'loading'):'none')+'   engine '+res(/app\.js\?v=/),
   'model '+res(/\/glb\//)+'   3D ready '+(rd?ms(rd):'...')+(gl&&gl.clientWidth?'   dpr '+(gl.width/gl.clientWidth).toFixed(2):''),
   'slow frames '+slow+'/'+frames+'   '+innerWidth+'x'+innerHeight+' @'+devicePixelRatio].join('\n')}
 function mount(){doc.body.appendChild(box);draw();var k=setInterval(function(){draw();if(performance.now()>25000)clearInterval(k)},250)}
 if(doc.body)mount();else addEventListener('DOMContentLoaded',mount)})();

function mountIt(){var mob=innerWidth<=880,nav=mob&&doc.querySelector('header.nav,#nav,.nav'),m=nav||(CFG.mount&&doc.querySelector(CFG.mount))||doc.body;sw.classList.toggle('tqsw-m',!!nav);sw.style.top=sw.style.bottom=sw.style.right='';
  if(nav)sw.style.right=(CFG.self==='a'?62:12)+'px';else if(m!==doc.body)sw.style.bottom='21px';else sw.style.top='calc(100svh - 67px)';if(sw.parentNode!==m)m.appendChild(sw);return m}
function alignHome(){if(CFG.self!=='a'||innerWidth<=880||sw.classList.contains('tqsw-m'))return;var b=doc.querySelector('.hero-foot .btn');if(!b||!b.offsetHeight)return;
 var y=0,e=b;while(e){y+=e.offsetTop;e=e.offsetParent}var cy=y+b.offsetHeight/2;sw.style.top=Math.round(cy-sw.offsetHeight/2)+'px';
 var sb=doc.getElementById('sndBtn');if(sb&&getComputedStyle(sb).position==='fixed'){sb.style.top='auto';sb.style.right=Math.round(sw.getBoundingClientRect().left)+'px';sb.style.bottom=Math.round(innerHeight-cy-sb.offsetHeight/2)+'px'}}
/* ---------- sound: one button on every page; each page has its own background and they cross-fade on a change ---------- */
var SKEY='tq_snd',VOL=.3,sbtn=null;function sndOn(){try{return localStorage.getItem(SKEY)!=='off'}catch(e){return true}}
function SM(){try{return window.top.__SM||null}catch(e){return null}}
function swv(v){sw.style.visibility=v;if(sbtn)sbtn.style.visibility=v}
var SCSS='@property --sa{syntax:"<angle>";initial-value:0deg;inherits:false}@keyframes snbspin{to{--sa:360deg}}@keyframes snbglow{0%,to{opacity:.55}50%{opacity:1}}@keyframes sb{0%,to{height:3px}50%{height:13px}}'+
 '.tq-snd{position:fixed;right:58px;bottom:21px;z-index:300;display:inline-flex;align-items:center;gap:10px;padding:10px 16px;border:0;border-radius:100px;background:#160d076b;color:#bcb6ad;font:400 .7rem/1.6 Inter,system-ui,-apple-system,sans-serif;letter-spacing:.14em;text-transform:uppercase;cursor:pointer;-webkit-backdrop-filter:blur(10px);backdrop-filter:blur(10px);transition:color .3s;-webkit-tap-highlight-color:transparent}'+
 '.tq-snd>span{position:relative;z-index:1}.tq-snd:focus-visible{outline:2px solid #f0a04b;outline-offset:5px}'+
 '.tq-snd:before{content:"";position:absolute;inset:0;z-index:0;border-radius:inherit;padding:1.5px;background:conic-gradient(from var(--sa),#ff5a12,#ffc46a,#ff3d00,#ffb060,#ff7a1f,#ff5a12);-webkit-mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);-webkit-mask-composite:xor;mask:linear-gradient(#000 0 0) content-box,linear-gradient(#000 0 0);mask-composite:exclude;animation:snbspin 4.5s linear infinite;filter:drop-shadow(0 0 6px rgba(255,110,30,.6));pointer-events:none}'+
 '.tq-snd:after{content:"";position:absolute;inset:0;z-index:0;border-radius:inherit;pointer-events:none;box-shadow:0 0 22px -3px #ff6e1e8c;animation:snbglow 2.6s ease-in-out infinite}'+
 '.tq-snd.on{color:#fff}.tq-snd .bars{display:flex;align-items:center;gap:2px;height:13px}.tq-snd .bars i{width:2px;height:3px;background:currentColor;border-radius:1px}.tq-snd.on .bars i{animation:sb .9s ease-in-out infinite}.tq-snd.on .bars i:nth-child(2){animation-delay:.15s}.tq-snd.on .bars i:nth-child(3){animation-delay:.3s}.tq-snd.on .bars i:nth-child(4){animation-delay:.45s}'+
 '.tq-snd.on:before{animation-duration:6.5s;filter:drop-shadow(0 0 3px rgba(255,110,30,.35))}.tq-snd.on:after{animation-duration:4.5s;box-shadow:0 0 14px -6px #ff6e1e66}'+
 '@media(max-width:880px){.tq-snd{right:14px;bottom:14px;width:36px;height:36px;padding:0;gap:0;justify-content:center}.tq-snd .lbl{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}.tq-snd:after{animation:none}.tq-snd.on .bars i{animation:none;height:8px}body.pv-open .tq-snd{top:auto!important;bottom:14px!important;right:14px!important}}'+
 '@media(prefers-reduced-motion:reduce){.tq-snd:before,.tq-snd:after,.tq-snd.on .bars i{animation:none}}';
function showSnd(on){if(!sbtn||CFG.self==='a')return;sbtn.classList.toggle('on',on);sbtn.setAttribute('aria-pressed',on?'true':'false');var l=sbtn.querySelector('.lbl');if(l)l.textContent=on?'Sound on':'Sound off'}
window.__TQSND=showSnd;
/* the only short sounds: the drum of the concepts on the iGaming page (the letter changes stay silent) */
var FXN=null;
function fxu(n){return SBASE+'fx/'+CFG.self+'-'+n+'.mp3'}
function here(){var m=SM();return m&&m.cur===CFG.self?m:null}
function EMBQ(){return document.documentElement.classList.contains('tq-arr')}
if(FXN){
 var SPL=null,SPT=0;window.__TQFX={spin:function(){var m=here();if(!m)return;if(!SPL)SPL=m.fx(fxu('spin'),{loop:2.05,fadeIn:.06,v:.75});clearTimeout(SPT);SPT=setTimeout(function(){SPL&&SPL.stop(.2);SPL=null},4200)},
  stop:function(last){var m=here();if(!m)return;m.fx(fxu('stop'));if(last&&SPL){SPL.stop(.12);SPL=null;clearTimeout(SPT)}},
  halt:function(){if(SPL){SPL.stop(.15);SPL=null;clearTimeout(SPT)}}}}
function mkSnd(){
 if(CFG.self==='a'){sbtn=doc.getElementById('sndBtn');(function(){var st=doc.createElement('style');st.textContent='@media(max-width:880px){#sndBtn.snd{opacity:1!important;pointer-events:auto!important;transform:none!important;inset:auto 14px 14px auto!important;width:40px;height:40px;padding:0!important;gap:0!important;justify-content:center;border-radius:50%}#sndBtn #sndLabel{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}}';doc.head.appendChild(st)})();/* the general page keeps its own switch: tell the rest of the site when it is used */if(sbtn)sbtn.addEventListener('click',function(){setTimeout(function(){var m=SM();if(m)m.fromHome()},0)})}
 else{var st=doc.createElement('style');st.textContent=SCSS;doc.head.appendChild(st);var b=doc.createElement('button');b.type='button';b.className='tq-snd';b.setAttribute('aria-pressed','false');b.innerHTML='<span class="bars" aria-hidden="true"><i></i><i></i><i></i><i></i></span><span class="lbl">Sound off</span>';
  b.addEventListener('click',function(e){e.preventDefault();e.stopPropagation();var m=SM();if(m)m.toggle()});['pointerdown','mousedown','mouseup','pointerup'].forEach(function(n){b.addEventListener(n,function(e){e.stopPropagation()})});
  doc.body.appendChild(b);sbtn=b;showSnd(sndOn())}
 /* a click or key anywhere on any page lets the browser start the sound */
 ['pointerdown','keydown','touchend'].forEach(function(n){addEventListener(n,function(){var m=SM();if(m){m.wake(true);FXN&&setTimeout(function(){m.fxPre(FXN.map(fxu))},300)}},true)})}
function mkSM(){var M={on:sndOn(),cur:CFG.self,ctx:null,out:null,tr:{}},/* one background for the whole site: the general page's own track */
 TA={u:location.origin+'/ambient.mp3',len:0,g:1},TRK={a:TA};
 function C(){if(!M.ctx){var A=window.AudioContext||window.webkitAudioContext;if(!A)return null;try{M.ctx=new A();M.out=M.ctx.createGain();M.out.connect(M.ctx.destination)}catch(e){M.ctx=null;return null}}return M.ctx}
 function win(k){var H=window.__TQHOST;if(H&&H.wins[k]&&H.wins[k].w)return H.wins[k].w;return k===CFG.self?window:null}
 function homeEng(){var w=win('a'),S=w&&w.__SND;return S&&S.s&&S.a&&S.s.state==='running'?S:null}
 function trk(k){return M.tr[k]||(M.tr[k]={g:null,src:null,ld:null})}
 function load(k){var t=trk(k);if(!t.ld)t.ld=fetch(TRK[k].u).then(function(r){if(!r.ok)throw new Error(r.status);return r.arrayBuffer()}).then(function(b){return new Promise(function(res,rej){C().decodeAudioData(b,res,rej)})});return t.ld}
 function lvl(k,v){var c=C();if(!c)return;var t=trk(k);if(!t.g){t.g=c.createGain();t.g.gain.value=0;t.g.connect(M.out)}
  t.g.gain.cancelScheduledValues(c.currentTime);t.g.gain.setTargetAtTime(v*TRK[k].g,c.currentTime,.5);
  if(v>0&&!t.src&&!t.busy){t.busy=1;load(k).then(function(b){t.busy=0;if(t.src)return;var x=c.createBufferSource(),T=TRK[k];x.buffer=b;x.loop=true;if(T.len&&b.duration>T.len+1.5){x.loopStart=1;x.loopEnd=1+T.len}x.connect(t.g);x.start(0,T.len?1:0);t.src=x},function(){t.busy=0;t.ld=null;})}}
 /* one background runs on through every change of page: the general page's own sound when it is running, otherwise the same track played here */
 function apply(){var c=C(),H=homeEng(),own=CFG.self==='a'||!!H;
  if(H)try{H.a.gain.cancelScheduledValues(H.s.currentTime);H.a.gain.setTargetAtTime(M.on?1:0,H.s.currentTime,.5)}catch(e){}
  if(!c||c.state!=='running')return;var v=M.on&&!own?VOL:0;if(v||M.tr.a)lvl('a',v)}
 var LA=0;function apply0(){LA=performance.now();apply()}
 /* the general page's own sound starts by itself in its frame: keep it in step with the page on screen */
 setInterval(function(){if(performance.now()-LA<2500)return;var H=homeEng(),c=M.ctx;if(H){var d=M.on?1:0;if(Math.abs(H.a.gain.value-d)>.05)apply0()}if(c&&c.state==='running'&&M.tr.a&&M.tr.a.src&&H&&M.tr.a.g.gain.value>.01)apply0()},1500);
 var FXV=.62,FXB={};
 function fxBuf(u){var c=C();if(!c)return Promise.resolve(null);return FXB[u]||(FXB[u]=fetch(u).then(function(r){if(!r.ok)throw 0;return r.arrayBuffer()}).then(function(b){return new Promise(function(res,rej){c.decodeAudioData(b,res,rej)})}).catch(function(){delete FXB[u];return null}))}
 M.fxPre=function(L){var c=M.ctx;if(c&&c.state==='running')L.forEach(fxBuf)};
 M.fx=function(u,o){o=o||{};var c=C();if(!M.on||!c||c.state!=='running')return null;var h={stop:function(f){h.dead=1;if(!h.src)return;var t=c.currentTime,k=f||.1;h.g.gain.cancelScheduledValues(t);h.g.gain.setTargetAtTime(0,t,k/3);try{h.src.stop(t+k*2)}catch(_){}}};
  fxBuf(u).then(function(b){if(!b||h.dead||!M.on)return;var x=c.createBufferSource(),g=c.createGain(),v=(o.v||1)*FXV;x.buffer=b;if(o.loop){x.loop=true;x.loopStart=.5;x.loopEnd=.5+o.loop}
   g.gain.value=o.fadeIn?0:v;if(o.fadeIn)g.gain.setTargetAtTime(v,c.currentTime,o.fadeIn/3);x.connect(g);g.connect(M.out);x.start(0,o.loop?.5:0);h.src=x;h.g=g});return h};
 M.go=function(k){M.cur=k;apply0()};
 M.toggle=function(){M.set(!M.on)};
 M.set=function(v){M.on=v;try{if(v)localStorage.removeItem(SKEY);else localStorage.setItem(SKEY,'off')}catch(e){}
  var w=win('a'),S=w&&w.__SND;if(S&&S.btn&&!!S.on!==v)try{S.btn.click()}catch(e){}M.wake(true);M.sync()};
 M.fromHome=function(){M.on=sndOn();M.wake(true);M.sync()};
 M.sync=function(){var H=window.__TQHOST,ws=H?Object.keys(H.wins).map(function(k){return H.wins[k].w}):[window];ws.forEach(function(w){try{w&&w.__TQSND&&w.__TQSND(M.on)}catch(e){}})};
 M.wake=function(g){var c=C();if(c&&c.state==='suspended'&&g)c.resume().then(apply0,function(){});apply0();setTimeout(apply,80)};
 return M}

function start(){var m=mountIt();glInit();lay();if(!W)return;hd.x=tl.x=L[want].x;hw=L[want].w;if(g)sim(.001);ok=true;
 page=CFG.self==='a'?home():landing();mkSnd();if(window.top===window)window.__SM=mkSM();
 if(!EMB&&window.top===window&&innerWidth>880&&!RM){window.__TQHOST=mkHost()}
 dbg('start host='+!!window.__TQHOST+' rm='+RM+' w='+innerWidth+'x'+innerHeight+' emb='+EMB+' gl='+!!g);
 if(DBG&&/tqdbg=go/.test(location.search)&&window.__TQHOST)setTimeout(function(){window.__TQHOST.go(CFG.self==='g'?'s':'g',false)},2500);
 if('IntersectionObserver' in window)new IntersectionObserver(function(e){vis=e[e.length-1].isIntersecting;wake()}).observe(sw);doc.addEventListener('visibilitychange',wake);
 function yc(e){var y=0,h=e.offsetHeight;while(e){y+=e.offsetTop;e=e.offsetParent}return y+h/2}
 function sndPlace(){if(!sbtn||CFG.self==='a')return;var r;if(sw.classList.contains('tqsw-m')||innerWidth<=880){/* phones: a round icon in the top bar, just left of the page switch */r=sw.getBoundingClientRect();if(!r.height){sbtn.style.right=sbtn.style.bottom=sbtn.style.top='';return}sbtn.style.bottom='auto';sbtn.style.top=Math.round(r.top+r.height/2-sbtn.offsetHeight/2)+'px';sbtn.style.right=Math.round(innerWidth-r.left+8)+'px';return}sbtn.style.top='';r=sw.getBoundingClientRect();if(!r.height)return;sbtn.style.right=Math.round(r.left)+'px';sbtn.style.bottom=Math.round(innerHeight-(r.top+r.height/2)-sbtn.offsetHeight/2)+'px'}
 function place(){var c=doc.querySelector('.cs #cats')||doc.querySelector('.cs');if(!c||m===doc.body||sw.classList.contains('tqsw-m'))return;sw.style.bottom='21px';var a=c.getBoundingClientRect(),b=sw.getBoundingClientRect();if(innerWidth>880&&a.left<b.right+14&&a.width>0){sw.style.bottom='92px';return}if(a.width&&c.offsetHeight)sw.style.bottom=Math.round(21+yc(sw)-yc(c))+'px'}
 addEventListener('resize',function(){var k=innerWidth<=880;if(k!==MOB){MOB=k;m=mountIt();hd.x=tl.x=0}lay();if(L[want]&&!hd.x){hd.x=tl.x=L[want].x;hw=L[want].w}place();sndPlace();alignHome()});[400,1200,2500].forEach(function(t){setTimeout(function(){place();sndPlace()},t)});alignHome();[300,1200,3000].forEach(function(t){setTimeout(alignHome,t)});
 if(EMB&&root.classList.contains('tq-arr')){root.classList.add('tq-see');var PH=window.parent.__TQHOST;page.first().then(function(){root.classList.remove('tq-arr');return PH.paint?PH.paint(window):0}).then(function(){NAP=true;page.hold();return page.held()}).then(function(){try{PH.ready(window)}catch(e){}});
  /* inside a frame: links to other pages belong to the window on top */
  doc.addEventListener('click',function(e){var a=e.target.closest&&e.target.closest('a[href]');if(!a||a.closest('.tqsw')||e.defaultPrevented)return;var u;try{u=new URL(a.href,location.href)}catch(_){return}
   if(u.origin+u.pathname===location.origin+location.pathname)return;e.preventDefault();if(a.target==='_blank')window.open(u.href,'_blank','noopener');else window.top.location.href=u.href})}
 else root.classList.remove('tq-arr');
 addEventListener('pageshow',function(e){if(e.persisted){busy=false;want=self;page&&page.reset()}});
 wake()}
function snap(){want=self;busy=false;hov=-1;drag=null;DR.length=0;if(L[self]){hd.x=tl.x=L[self].x;hd.v=tl.v=0;hw=L[self].w}}
window.__TQSWAPI={page:function(){return page},pick:function(i){pick(i)},sim:sim,draw:draw,state:function(){return{busy:busy,want:want,ok:ok,W:W}},
 geom:function(){return page.geom()},
 leave:function(to,g,same){want=to;busy=true;return page.out(to,g,same)},
 rest:function(){page.reset();page.sleep(true);snap();NAP=true},
 glow:function(){return page.glow()},early:function(same){page.early(same)},show:function(){page.show()},
 rehold:function(){NAP=true;page.reset();page.sleep(false);snap();try{scrollTo(0,0)}catch(e){}page.hold();return page.held()},
 arrive:function(same){NAP=false;qv+=2.2;var to=setTimeout(function(){page.reset()},7000*SL);return page.in_(same).then(function(){clearTimeout(to)},function(){clearTimeout(to);page.reset()})}};
(doc.fonts&&doc.fonts.ready?doc.fonts.ready:Promise.resolve()).then(function(){if(doc.readyState==='loading')doc.addEventListener('DOMContentLoaded',start);else start()});
})();
