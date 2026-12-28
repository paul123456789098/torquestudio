import * as THREE from 'three';
import Lenis from 'lenis';
import {createStage,viewH,clamp,mix,seg,smooth,easeOut,easeIO} from './stage.js';
import {jewel,U} from './jewel.js';
import {meshes,texture} from './assets.js';
import {createA,TL,TRAY,PITCH,NRING} from './worldA.js';
import {createB,TB} from './worldB.js';
import {createC} from './worldC.js';
import {createSpark} from './spark.js';
import {heroFit} from './fit.js';
import {GAMES,BENEFITS,NEWS,FIELD} from './data.js';
const Q=new URLSearchParams(location.search),TEST=Q.has('test')||!!window.__boomTest;const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];
const D=Math.PI/180,HC=5.2;let TH=Math.tan(18*D);const VH=viewH;
const S=createStage($('#gl'),{keep:TEST,dpr:+Q.get('dpr')||0,move:+Q.get('move')||0});
const st={y:0,H:VH(),W:innerWidth,t:0,px:0,py:0,hx:0,hy:0,moving:false};
let A=null,B=null,C=null,spark=null,lenis=null,need=true,restN=0;const v={};const REST=+Q.get('spp')||24;
// ---------- DOM built from data
const track=$('#track'),cards=NEWS.map(([d,t,h],i)=>{const a=document.createElement('a');a.className='nw';a.href=h;a.target='_blank';a.rel='noopener';a.innerHTML=`<time>${d}</time><b></b>`;a.querySelector('b').textContent=t;track.appendChild(a);return a;});
const allNews=document.createElement('a');allNews.className='btn btn--l';allNews.href='https://booming-games.com/news/page/1';allNews.target='_blank';allNews.rel='noopener';allNews.textContent='View All News';allNews.style.position='absolute';track.appendChild(allNews);
const trayK=$('#trayK'),coinB=BENEFITS.map(([t],i)=>{const b=document.createElement('button');b.setAttribute('aria-label',t);trayK.appendChild(b);return b;});
const stats=$$('.stat').map(el=>({el,k:el.dataset.k}));
// ---------- layout
function layout(){
  const H=st.H=VH(),W=st.W=innerWidth;st.pt=W/H<1.05;document.documentElement.classList.toggle('pt',st.pt);TH=Math.max(Math.tan(18*D),st.pt?Math.max(.284*H/W,.4516):0);if(A){A.setTH(TH);A.setMode(st.pt);if(st.pt){const bar=$('#vb').offsetHeight,f=Math.min(.102*W,.054*H)*1.05,g=Math.min(.062*W,.034*H)*1.1;A.hero=heroFit(W,H,bar);A.setReel(W,H,.095*H+f+12,H-bar-.05*H-70-g-10);}}st.ppu=H/(2*HC*TH);
  $('#s1').style.height=(TL.pin+1)*H+'px';$('#games').style.top=(TL.ring[0]+.02)*H+'px';
  if(st.pt)document.documentElement.style.setProperty('--c',(W/2-.842*st.ppu).toFixed(1)+'px');const s2=$('#products'),s3=$('#news'),ts=$('#trayS');if(A)A.N.fit(TH*HC*W/H);st.newsLen=Math.round((A?A.N.end-A.N.c0:14)*st.ppu*(st.pt?1.16:.80));s3.style.height=H+st.newsLen+'px';
  const ben=$('#ben');ben.style.minHeight='';let box=null;if(st.pt&&A){const t=$('#benT'),p=$('#benP'),t0=t.textContent,p0=p.textContent;let mh=0;for(const[a,b]of BENEFITS){t.textContent=a;p.textContent=b;mh=Math.max(mh,ben.offsetHeight);}t.textContent=t0;p.textContent=p0;ben.style.minHeight=mh+'px';box=A.trayBox(W,H);ts.style.height=box[1]-box[0]+'px';}else ts.style.height='';
  st.yTray=box?s2.offsetTop+ts.offsetTop-box[0]-H/2:s2.offsetTop+s2.offsetHeight/2-H/2;st.yNews=s3.offsetTop;
  if(A){const S3=st.yNews-st.yTray,al=Math.PI/2-Math.atan(2*TH*S3/H),zn=TRAY.z+4.9/Math.tan(al),dz=A.N.dz=st.pt?Math.max(0,(H/2/st.ppu-1.86)*.36):0;A.layoutNews(zn,zn+HC*TH);
    $('.news-h').style.left=st.pt?W/2+(A.N.c0-.842)*st.ppu+'px':'';
    // captions stand on the other side of the cord
    const pp=st.ppu,X=x=>W/2+x*pp,Y=z=>H/2+z*pp;A.ns.forEach((n,i)=>{const c=cards[i],w=.9*A.N.k*1.5*pp;c.style.width=w+'px';c.style.left=X(n.x)-.75*A.N.k*pp+'px';if(n.up){c.style.top=Y(.46+dz)+'px';c.style.bottom='auto';}else{c.style.top='auto';c.style.bottom=H-Y(-.16+dz)+'px';}});
    $$('.news-c .arr').forEach(b=>b.style.top=Y(.14)+'px');if(st.pt){allNews.style.left=X(A.N.end)-W/2+20+'px';allNews.style.top=Y(-1.98+dz)+'px';}else{allNews.style.left=X(A.N.xb-1.95)+'px';allNews.style.top=Y(1.02)+'px';}}
  const s4=$('#about'),s5=$('#s5'),ft=$('.ft');st.pz=0;s5.style.height='';if(st.pt){st.pz=W*.66;s5.style.height=ft.offsetTop+ft.offsetHeight+26+st.pz+'px';}
  st.y4=s4.offsetTop;st.h4=s4.offsetHeight;st.y5=s5.offsetTop;st.h5=s5.offsetHeight;st.docH=document.documentElement.scrollHeight;
  if(B){let o;if(st.pt){const fh=$('#fldH'),hs=stats[0].el.offsetHeight,g=Math.max(10,H*.020),a=fh.offsetTop+fh.offsetHeight+Math.max(14,H*.030)+hs,b=a+g+hs,l=W*.265,r=W*.725;o={top:b+H*.012,grid:{B:[l,a],bomb:[r,a],O:[l,b],M:[r,b]}};}B.layout(W,H,st.pt,o);const m=W*.0516,bw=Math.min(W*.47,H*.86);let k=B.place(W,H,st.pt?W/2:m+bw/2,H*.52);const pw=3.3*k;k=B.place(W,H,st.pt?W/2:m+pw/2,H*.52);const bd=$('#board');st.bw=3.3*.955*k;st.bh=2.25*.93*k*.93;bd.style.width=st.bw+'px';bd.style.height=st.bh+'px';bd.style.padding=`0 ${st.bw*.065}px`;}
}
// ---------- hero words fly apart with the blast
const words=$$('.s1 .w').map((el,i)=>({el,i}));
function measureWords(){words.forEach(w=>{w.el.style.transform='';});const H=st.H;const y=scrollY;words.forEach(w=>{const r=w.el.getBoundingClientRect();w.x=r.left+r.width/2;w.y=r.top+Math.max(0,Math.min(y,TL.pin*H))-Math.min(y,TL.pin*H);w.w=r.width;const dx=w.x-st.W*.60,dy=w.y-H*.55,l=Math.hypot(dx,dy)||1;w.dx=dx/l;w.dy=dy/l;w.r=((w.i*47)%60-30);});}
const ringEl=$('#ring'),ringName=$('#ringName'),ringPlay=$('#ringPlay'),ringH=$('.ring-h'),ringN=$('.ring-n'),ringC=$('.ring-c');let curGame=0,shown=0,nameT=9;
function setGame(i){if(i===curGame)return;curGame=i;ringPlay.href=GAMES[i][1];}
// a long name takes one line too
function fitName(){ringName.style.fontSize='';if(!st.pt)return;const w=ringName.offsetWidth,m=st.W-40;if(w>m)ringName.style.fontSize=(m/w*100).toFixed(1)+'%';}
function nameStep(dt){if(nameT>=.31){if(shown===curGame)return false;nameT=0;}nameT+=dt;const h=nameT<.11;if(!h&&shown!==curGame&&!nameStep.s){shown=curGame;ringName.textContent=GAMES[shown][0];fitName();}nameStep.s=!h&&nameT<.31;const x=clamp((nameT-.11)/.2)-1,a=h?88*Math.pow(nameT/.11,2):-88*(1-(1+1.9*x*x*x+.9*x*x));ringName.style.transform=nameT>=.31?'':`perspective(600px) rotateX(${a.toFixed(2)}deg)`;return true;}
ringPlay.href=GAMES[0][1];
let sel=-1;function setBenefit(i){if(sel===i)return;sel=i;if(A)A.sel=i;$('#benT').textContent=BENEFITS[i][0];$('#benP').textContent=BENEFITS[i][1];coinB.forEach((b,k)=>b.setAttribute('aria-pressed',k===i));need=true;}
const vis={};const show=(k,el,on)=>{if(vis[k]!==on){vis[k]=on;el.hidden=!on;}};
function dom(){
  const H=st.H,u=st.y/H,b=A.b;if(!v.A)return;
  // words
  if(b<.6||vis.w!==false){const on=b<.55;if(on||vis.w!==false){words.forEach(w=>{if(b<=0){w.el.style.transform='';w.el.style.visibility='';return;}const e=(1-Math.exp(-5*b))/(1-Math.exp(-5*.55)),k=e*st.W*(.9+.25*(w.i%3));w.el.style.transform=`translate3d(${w.dx*k}px,${w.dy*k*.85}px,${e*620}px) rotate(${w.r*e*2.4}deg)`;w.el.style.visibility=on?'':'hidden';});vis.w=on;}}
  // ring captions arrive from the middle of the blast
  const rin=smooth(clamp((b-.52)/.44)),f=clamp(A.fall/.36);show('ring',ringEl,b>.52&&f<1);
  if(vis.ring){const e=easeOut(rin,3),g=f*f;ringH.style.transform=`translate3d(0,${-(1-e)*H*.42+g*H*1.25}px,0) rotate(${(1-e)*-6+g*-7}deg)`;ringN.style.transform=`translate3d(0,${(1-e)*H*.52+g*H*.6}px,0) rotate(${(1-e)*5+g*9}deg)`;ringC.style.transform=`translate3d(0,${(1-e)*H*.42+g*H*.45}px,0)`;setGame(A.nearest());}
  // coins are real buttons too
  {const near=Math.abs(st.y-st.yTray)<H*1.15;if(vis.tray!==near){vis.tray=near;trayK.style.display=near?'':'none';}if(near)tcPos();}
  // news
  const q=clamp((st.y-st.yNews)/st.newsLen);track.style.transform=`translate3d(${-A.N.path(q)*st.ppu}px,0,0)`;A.ns.forEach((n,i)=>{const on=n.f>.45;if(cards[i]._on!==on){cards[i]._on=on;cards[i].classList.toggle('on',on);}});
  $('#newsPrev').disabled=q<=.001;$('#newsNext').disabled=A.N.path(q)>=A.N.c0+A.N.xl-A.N.x0-.19;
}
const fldH=$('#fldH'),board=$('#board');
// maps a w x h box onto four screen points
function homog(w,h,p){const [[x0,y0],[x1,y1],[x2,y2],[x3,y3]]=p;const dx1=x1-x2,dx2=x3-x2,dx3=x0-x1+x2-x3,dy1=y1-y2,dy2=y3-y2,dy3=y0-y1+y2-y3,q=dx1*dy2-dx2*dy1,g=(dx3*dy2-dx2*dy3)/q,k=(dx1*dy3-dx3*dy1)/q;const a=(x1-x0+g*x1)/w,b=(x3-x0+k*x3)/h,d=(y1-y0+g*y1)/w,e=(y3-y0+k*y3)/h;return`matrix3d(${a},${d},0,${g/w},${b},${e},0,${k/h},0,0,1,0,${x0},${y0},0,1)`;}
function fieldDom(){const H=st.H,bt=B.bt;const up=bt>0?-(bt*950+bt*bt*2400):0,gone=up<-H*1.1;
  const ht=B.ev.bomb.t-.40,hon=ht>0&&!gone;fldH.style.visibility=hon?'visible':'hidden';if(hon){const t=clamp(ht/.42);fldH.style.transform=`translate3d(0,${up*.9+(1-easeOut(t,3))*H*.10}px,0) perspective(1200px) rotateX(${(1-easeOut(t,3))*-84+Math.sin(Math.PI*clamp(ht/.62))*5*(t>=1?1:0)}deg) rotate(${-bt*9}deg)`;}
  stats.forEach(({el,k},i)=>{const q=B.stats[k];const on=q&&q.on&&!gone;if(!on){if(el._v){el.style.visibility='hidden';el._v=false;}return;}el._v=true;el.style.visibility='visible';const t=clamp(q.t/.30),a=(1-easeOut(t,3))*88-Math.sin(Math.PI*clamp(q.t/.42))*7*(t>=1?1:.4);el.style.transform=`translate3d(${q.x}px,${q.y+up}px,0) translate(-50%,-100%) perspective(700px) rotateX(${a}deg) rotate(${bt*((i%2)*26-13)}deg)`;});
  const bon=B.pt>.12;if(board._v!==bon){board._v=bon;board.style.visibility=bon?'visible':'hidden';}if(bon)board.style.transform=homog(st.bw,st.bh,B.corners().map(([x,y])=>[x,y+B.off]));}
function tcPos(){const y0=$('#products').offsetTop-st.y;const r=.46*TRAY.k*st.ppu*1.02;A.tc.forEach((c,i)=>{if(!c.w)return;const p=A.proj(c.w);const b=coinB[i];b.style.left=p[0]+'px';b.style.top=p[1]-y0+'px';b.style.width=b.style.height=r*2+'px';});}
// ---------- header
const hdr=$('#hdr');let lastY=0,hy=0;function header(){const y=st.y,d=y-lastY;lastY=y;hy=clamp(hy+d,-40,60);hdr.classList.toggle('up',y>st.H*.5&&hy>30);hdr.classList.toggle('solid',y>st.H*.5&&hy<30);}
// ---------- frame
const {gl}=S;
const draw=(rt,n)=>{const H=st.H;
  if(v.C){C.prepare(rt,n);S.region(rt,v.y5,H);gl.setRenderTarget(rt);C.draw(rt,n);}
  if(v.B){B.prepare(rt,n);S.region(rt,Math.max(0,v.y4),Math.min(H,v.y5+90));gl.setRenderTarget(rt);gl.clear(false,true,false);B.draw(rt,n);if(v.A&&v.y4>0)S.shade(rt,v.y4,H*.10);}
  if(v.A){A.prepare(rt,n);S.region(rt);gl.setRenderTarget(rt);gl.clear(false,true,false);A.draw(rt,n);}};
const done=()=>{if(v.A)A.done();if(v.B)B.done();if(v.C)C.done();};
function step(dt){st.t+=dt;const H=st.H,y=st.y;st.px+=((st.tx||0)-st.px)*Math.min(1,dt*5);st.py+=((st.ty||0)-st.py)*Math.min(1,dt*5);let busy=Math.abs((st.tx||0)-st.px)+Math.abs((st.ty||0)-st.py)>.002&&y<H*.6;
  v.y4=st.y4-y;v.y5=st.y5-y;v.A=v.y4>0;v.B=v.y4<H&&v.y5>-90;v.C=v.y5<H;
  let flash=0,rays=[.5,.5,0];
  if(v.A||!A.booted){A.booted=1;busy=A.update(st,dt)||busy;flash=A.flash;rays=A.rays;}else A.spark.on=0;
  const d=y-(st.y4-H);if(d>-H*.1||B.bombOn){const hd=A.hand(st);if(B.update({p:(y-st.y4)/(st.h4-H),d,H,W:st.W,off:y<st.y4?y-st.y4:y>st.y5-H?y-(st.y5-H):0,handOn:d>=hd.d,hand:hd},dt,st)&&v.B)busy=true;if(v.B){if(B.flash>.002)flash=B.flash;if(B.rays[2]>.002)rays=B.rays;fieldDom();}}
  if(v.C||C.started){const b=C.update({vis:H-v.y5,off:y-(st.docH-H),H,W:st.W,pt:st.pt,ex:st.pt?st.h5-H-96:0,from:st.pt?st.h5-st.pz*.62:0},dt);if(v.C&&b)busy=true;}
  let th=v.A?A.th:1.75;if(v.B){const tb=mix(1.3,1.75,B.c||0);th=v.A?mix(tb,th,clamp(v.y4/H)):tb;}if(v.C)th=mix(th,1.3,clamp((H-v.y5)/H));S.th=th;
  if(vis.ring&&nameStep(dt))busy=true;S.out.flash.value=flash;S.out.rays.value.set(...rays,0);dom();header();const s=A.spark;spark.set(s.x,s.y,s.on,s.a);return busy;}
function frame(moving){if(moving){S.frameMove(draw);done();restN=0;}else if(restN<REST){S.frameRest(draw,restN>=5||REST<6);done();restN++;}}
// ---------- the picture gets lighter when the machine is busy, never slower
const gov={hz:1000/60,ema:0,n:0,cap:1,hold:0};
function govern(ms){if(ms>120)return;gov.ema=gov.ema?gov.ema*.88+ms*.12:ms;gov.n++;if(gov.n<10)return;
  if(gov.ema>gov.hz*1.32&&S.k>.58){S.k=Math.max(.58,S.k*Math.max(.80,Math.min(.94,gov.hz*1.1/gov.ema)));gov.cap=Math.min(gov.cap,S.k*1.12);gov.n=0;gov.ema=0;gov.hold=240;}
  else if(gov.ema<gov.hz*1.08&&S.k<gov.cap&&--gov.hold<0){S.k=Math.min(gov.cap,S.k*1.06);gov.n=0;gov.hold=120;}}
let last=0,still=0,wasMoving=false;
function loop(t){requestAnimationFrame(loop);const raw=t-last;last=t;const dt=clamp(raw/1000,.001,.05);if(document.hidden)return;lenis.raf(t);const y=scrollY;st.moving=Math.abs(y-st.y)>.05;const mv=st.moving||need;st.y=y;need=false;
  const run=mv||still<3||A.busy;const busy=run?step(dt):false;A.busy=busy;spark.step(dt);
  if(mv||busy){if(wasMoving)govern(raw);wasMoving=true;still=0;frame(true);}else{wasMoving=false;still++;if(still>2)frame(false);}}
// ---------- pointer
const ray=new THREE.Raycaster(),nd=new THREE.Vector2(),sph=new THREE.Sphere(),pl=new THREE.Plane(),v3=new THREE.Vector3();let down=null;
function pick(x,y){if(v.C&&y>v.y5){const h=C.pick(x,y);return h?{k:'thing'}:null;}
  if(v.B&&y>Math.max(0,v.y4)){if(!B.pickable)return null;nd.set(x/st.W*2-1,1-(y+B.off)/st.H*2);ray.setFromCamera(nd,B.cam);const p=new THREE.Vector3();pl.set(new THREE.Vector3(0,1,0),-.06);if(!ray.ray.intersectPlane(pl,p))return null;if(Math.abs(p.x-B.px)<1.65&&Math.abs(p.z-B.pz)<1.13)return null;let best=null;for(const q of B.tl)if(Math.abs(p.x-q.x)<.465&&Math.abs(p.z-q.z)<.31)best=q;return{k:'tile',p,tile:best};}
  if(!v.A)return null;nd.set(x/st.W*2-1,1-(y/st.H-A.sh)*2);ray.setFromCamera(nd,A.cam);const r=ray.ray;
  if(A.b<=0&&A.bomb){sph.center.copy(A.bomb.p);sph.radius=A.RB*1.02;if(r.intersectSphere(sph,v3))return{k:'bomb'};for(const k in A.LET){const l=A.LET[k];const bx=l.m.geometry.boundingBox||(l.m.geometry.computeBoundingBox(),l.m.geometry.boundingBox);const b=bx.clone().applyMatrix4(l.m.matrix);if(r.intersectBox(b,v3))return{k:'letter',id:k,p:v3.clone(),c:b.getCenter(new THREE.Vector3())};}}
  if(A.stage==='ring'&&A.b>.8&&A.fall<=0){let best=null;A.rs.forEach((q,i)=>{if(Math.abs(q.d)>2.2||!q.q)return;const n=new THREE.Vector3(0,0,1).applyQuaternion(q.q);pl.setFromNormalAndCoplanarPoint(n,q.t);if(!r.intersectPlane(pl,v3))return;const e=v3.clone().sub(q.t).applyQuaternion(q.q.clone().invert());if(Math.abs(e.x)<.75&&Math.abs(e.y)<.5){const ds=v3.distanceTo(r.origin);if(!best||ds<best.ds)best={k:'game',i,ds,x:e.x/.75,y:e.y/.5,d:q.d};}});return best||{k:'space'};}
  if(A.stage==='tray'||A.stage==='news'){for(let i=0;i<9;i++){const c=A.tc[i];if(!c.w||c.t<.6)continue;pl.set(v3.set(0,1,0),-.32);const p=new THREE.Vector3();if(r.intersectPlane(pl,p)){const dx=p.x-c.x,dz=p.z-c.z;if(Math.hypot(dx,dz)<.47*TRAY.k)return{k:'coin',i,x:dx/.40,y:dz/.40};}}
    const p=new THREE.Vector3();pl.set(new THREE.Vector3(0,1,0),-.06);if(r.intersectPlane(pl,p))for(let i=0;i<A.ns.length;i++){const n=A.ns[i];if(n.f>.99&&Math.abs(p.x-n.x)<.75*A.N.k&&Math.abs(p.z-n.z)<.5*A.N.k)return{k:'news',i,x:(p.x-n.x)/(.75*A.N.k),y:(p.z-n.z)/(.5*A.N.k)};}}
  return null;}
const onUI=e=>e.target.closest&&e.target.closest('a,button');let hov=null;
function hover(e){const h=onUI(e)&&!e.target.closest('.tray-k')?null:pick(e.clientX,e.clientY);const k=h?h.k:'';A.hoverRing=k==='game'?h.i:-1;A.hoverCoin=k==='coin'?h.i:-1;A.hoverNews=k==='news'?h.i:-1;B.hover=k==='tile'?{x:h.p.x,z:h.p.z}:B.hover&&!k?null:B.hover;if(k!=='tile')B.hover=null;if(h&&h.x!==undefined){st.hx=h.x;st.hy=h.y;}document.documentElement.style.cursor=k==='bomb'||k==='space'||k==='thing'?'grab':k==='game'||k==='news'||k==='coin'||k==='letter'||(k==='tile'&&h.tile)?'pointer':'';if(k==='coin')setBenefit(h.i);hov=h;need=true;}
addEventListener('pointermove',e=>{if(!A)return;if(e.pointerType==='mouse'){st.tx=e.clientX/st.W*2-1;st.ty=-(e.clientY/st.H*2-1);}
  if(down){const dx=e.clientX-down.x,dy=e.clientY-down.y;down.mv+=Math.abs(dx)+Math.abs(dy);if(down.h.k==='thing')C.move(e.clientX,e.clientY);const now=performance.now(),ddt=Math.max(1,now-down.t)/1000;if(down.h.k==='bomb'){A.spin+=dx*.0085;down.v=mix(down.v,dx*.0085/ddt,.4);}else if(!down.tc&&(down.h.k==='game'||down.h.k==='space')){A.yawOff-=dx/st.W*4.4;down.v=mix(down.v,-dx/st.W*4.4/ddt,.4);}down.x=e.clientX;down.y=e.clientY;down.t=now;need=true;return;}
  if(e.pointerType!=='touch')hover(e);},{passive:true});
addEventListener('pointerdown',e=>{if(!A||e.button||(onUI(e)))return;const h=pick(e.clientX,e.clientY);if(!h)return;const tc=e.pointerType==='touch';down={h,x:e.clientX,y:e.clientY,t:performance.now(),v:0,mv:0,tc};if(tc&&(h.k==='game'||h.k==='space'))return;if(h.k==='thing'){C.take(e.clientX,e.clientY);document.documentElement.style.cursor='grabbing';document.documentElement.style.userSelect='none';}if(h.k==='bomb'||h.k==='game'||h.k==='space'){A.drag={kind:h.k==='bomb'?'bomb':'ring'};document.documentElement.style.cursor='grabbing';document.documentElement.style.userSelect='none';}
  if(h.k==='letter'){const l=A.LET[h.id];const up=(h.p.y-.15);l.v[0]-=1.30+up*.75;l.v[1]+=(h.p.x>h.c.x?-1:1)*.42;need=true;}});
addEventListener('pointercancel',()=>{if(down){down=null;A.drag=null;C.drop();}});
addEventListener('pointerup',e=>{if(!down)return;const d=down;down=null;document.documentElement.style.cursor='';document.documentElement.style.userSelect='';if(d.h.k==='thing')C.drop();if(A.drag){if(performance.now()-d.t>90)d.v=0;if(A.drag.kind==='bomb')A.spinV=clamp(d.v,-16,16);else{A.yawV=clamp(d.v*.5,-9,9);A.offT=Math.round(A.yawOff+A.idx+clamp(d.v*.16,-3,3))-Math.round(A.idx);}A.drag=null;}
  if(d.mv<(d.tc?16:6)){if(d.h.k==='bomb')lenis.scrollTo((TL.ring[0]+.04)*st.H,{duration:2.1,easing:t=>t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2});else if(d.h.k==='game'){if(Math.abs(d.h.d)<.5)window.open(GAMES[d.h.i][1],'_blank','noopener');else A.offT+=Math.round(d.h.d);}else if(d.h.k==='news')window.open(NEWS[d.h.i][2],'_blank','noopener');else if(d.h.k==='coin')setBenefit(d.h.i);else if(d.h.k==='tile'){B.clicks.push({x:d.h.p.x,z:d.h.p.z,t:0});if(d.h.tile)window.open(FIELD[d.h.tile.cover][1],'_blank','noopener');}else if(d.h.k==='thing')C.kick(d.x,d.y);}need=true;});
const turn=k=>{const t=Math.round(A.idx)+k;if(t<0||t>15){A.offT+=k;need=true;return;}lenis.scrollTo((mix(TL.ring[0],TL.ring[1],t/15)+(t===0?.03:0))*st.H,{duration:.6});};
$('#ringPrev').onclick=()=>turn(-1);$('#ringNext').onclick=()=>turn(1);
const newsGo=k=>{const L=A.N.end-A.N.c0,q=(st.y-st.yNews)/st.newsLen*L/A.N.dx;lenis.scrollTo(st.yNews+clamp((Math.round(q)+k)*A.N.dx/L)*st.newsLen,{duration:.8});};$('#newsPrev').onclick=()=>newsGo(-1);$('#newsNext').onclick=()=>newsGo(1);
coinB.forEach((b,i)=>{b.onclick=()=>setBenefit(i);b.onfocus=()=>{A.hoverCoin=i;setBenefit(i);need=true;};b.onblur=()=>{A.hoverCoin=-1;need=true;};});
$$('a[href^="#"]').forEach(a=>a.addEventListener('click',e=>{const t=$(a.getAttribute('href'));if(!t)return;e.preventDefault();const id=a.getAttribute('href');const y=id==='#top'?0:id==='#games'?(TL.ring[0]+.03)*st.H:id==='#products'?st.yTray:t.offsetTop;const far=Math.abs(y-st.y)/st.H;lenis.scrollTo(y,{duration:Math.min(3.2,1.2+far*.22),easing:x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2});}));
// ---------- menu on a phone
const burger=$('#burger'),menu=$('#menu'),root=document.documentElement;menu.hidden=false;const setMenu=on=>{root.classList.toggle('menu-on',on);burger.setAttribute('aria-expanded',on);burger.setAttribute('aria-label',on?'Close':'Menu');if(on)hdr.classList.remove('up');if(lenis)on?lenis.stop():lenis.start();};
burger.onclick=()=>setMenu(!root.classList.contains('menu-on'));menu.addEventListener('click',e=>{if(e.target.closest('a'))setMenu(false);},true);addEventListener('keydown',e=>{if(e.key==='Escape')setMenu(false);});
// ---------- start
const idle=()=>new Promise(r=>requestAnimationFrame(()=>setTimeout(r,0)));
// touch every material, geometry and texture of a world before it is scrolled to
function warm(w){const v0=w.objs.map(o=>o.visible);w.objs.forEach(o=>o.visible=true);S.pw=64;S.ph=36;S.jit=[0,0];const rt=S.T.rs;S.region(rt);try{w.prepare(rt,0);for(const r of[false,true]){S.rest=r;S.region(rt);gl.setRenderTarget(rt);w.draw(rt,0);}S.rest=false;w.done&&w.done();}finally{w.objs.forEach((o,i)=>o.visible=v0[i]);}}
(async()=>{
  const meshP=meshes(),ringP=texture('ring.avif',{srgb:true}),smallP=Promise.all([texture('micro.webp',{repeat:true}),texture('dust.webp',{repeat:true}),texture('boom.webp')]),fieldP=texture('field.avif',{srgb:true});
  const [G,ring,[micro,dust,boom]]=await Promise.all([meshP,ringP,smallP]);if(document.fonts)await document.fonts.ready;
  U.uMicro.value=micro;U.uDust.value=dust;S.size();A=createA(S,G,{ring,boom});B=createB(S,G,{field:null});C=createC(S,G,{});spark=createSpark();layout();measureWords();setBenefit(0);
  lenis=new Lenis({lerp:.115,wheelMultiplier:1,smoothWheel:!matchMedia('(prefers-reduced-motion: reduce)').matches,autoRaf:false});
  let rt;addEventListener('resize',()=>{if(innerWidth===st.W&&VH()===st.H)return;const r=st.y/Math.max(1,document.documentElement.scrollHeight-st.H);S.size();layout();if(Math.abs(innerWidth-st.lw)>1||Math.abs(st.H-st.lh)>1)scrollTo(0,r*(document.documentElement.scrollHeight-st.H));st.lw=innerWidth;st.lh=st.H;st.y=scrollY;measureWords();need=true;});st.lw=innerWidth;st.lh=st.H;
  window.__A=A;window.__B=B;window.__C=C;window.__st=st;window.__S=S;window.__lenis=lenis;
  const rest=async()=>{const f=await fieldP;B.setField(f);await gl.compileAsync(B.sc,B.cam);await gl.compileAsync(C.sc,C.cam);await idle();gl.initTexture(f);await idle();warm(B);await idle();await C.init();warm(C);await idle();A.fullWarm=true;warm(A);S.n=0;restN=0;need=true;};
  if(TEST){st.y=0;step(.016);await rest();window.__go=(y,sec=2,spp=4,sim=1/30)=>{y=Math.min(y,st.docH-st.H);st.y=y;scrollTo(0,y);for(let t=0;t<sec;t+=sim)step(sim);restN=0;S.n=0;for(let i=0;i<spp;i++)S.frameRest(draw,i===spp-1);done();spark.step(.03);spark.step(.03);gl.getContext().finish();};window.__move=(y,sec=2)=>{st.y=y;scrollTo(0,y);for(let t=0;t<sec;t+=1/30)step(1/30);S.frameMove(draw);done();for(let i=0;i<8;i++)spark.step(.03);gl.getContext().finish();};window.__poster=(fov,spp)=>{st.hf=fov;st.y=0;step(.016);S.n=0;for(let i=0;i<spp;i++)S.frameRest(draw,i===spp-1);done();for(let i=0;i<12;i++)spark.step(.03);gl.getContext().finish();};window.__cost=(y,n=24)=>{const c=gl.getContext(),px=new Uint8Array(4),H=st.H,sync=()=>{gl.setRenderTarget(null);c.readPixels(0,0,1,1,c.RGBA,c.UNSIGNED_BYTE,px);};const cpu=[],all=[];for(let i=0;i<n;i++){const t0=performance.now();st.y=Math.min(st.docH-H,(y+.004*i)*H);step(1/60);const t1=performance.now();S.frameMove(draw);done();sync();const t2=performance.now();cpu.push(t1-t0);all.push(t2-t0);}const m=a=>a.slice(4).sort((p,q)=>p-q)[Math.floor((a.length-4)/2)];return[+m(cpu).toFixed(1),+m(all).toFixed(1)];};window.DONE=1;return;}
  st.y=scrollY;step(.016);await gl.compileAsync(A.sc,A.cam);S.frameMove(draw);done();
  // how fast is this machine: the hero frame, timed with a read-back
  const c=gl.getContext(),px=new Uint8Array(4),ts=[];for(let i=0;i<4;i++){const t0=performance.now();S.frameMove(draw);done();gl.setRenderTarget(null);c.readPixels(0,0,1,1,c.RGBA,c.UNSIGNED_BYTE,px);ts.push(performance.now()-t0);}const gms=Math.min(...ts);if(gms>6.2)S.k=clamp(Math.sqrt(5.8/gms),.58,1);gov.cap=1;
  restN=0;S.n=0;for(let i=0;i<8;i++)S.frameRest(draw,i===7);done();restN=8;
  document.documentElement.classList.remove('boot');document.documentElement.classList.add('live');
  // refresh rate of the display
  const iv=[];await new Promise(r=>{let l=0;const f=t=>{if(l)iv.push(t-l);l=t;iv.length<14?requestAnimationFrame(f):r();};requestAnimationFrame(f);});iv.sort((a,b)=>a-b);gov.hz=iv[2]>30&&iv[11]-iv[2]<3?iv[5]:clamp(iv[5],1000/144,1000/50);
  requestAnimationFrame(loop);await rest();window.READY=1;
  if(Q.has('bench')){const wait=ms=>new Promise(r=>setTimeout(r,ms));await wait(2500);const H=st.H,out=[];const pts=(Q.get('pts')||'0.05,0.7,1.1,2.2,3.7,4.6,5.1,6.5,8.2,9.6,10.4,11.3,11.9,12.6,13.9').split(',').map(Number);
    for(const p of pts){scrollTo(0,p*H);await wait(500);const d=[];let last=0,n=0;await new Promise(res=>{const f=t=>{if(last)d.push(t-last);last=t;n++;scrollTo(0,(p+.10*Math.sin(n*.045))*H);if(n<110)requestAnimationFrame(f);else res();};requestAnimationFrame(f);});d.sort((a,b)=>a-b);out.push(p+':'+(d.reduce((a,b)=>a+b,0)/d.length).toFixed(1)+'/'+d[Math.floor(d.length*.95)].toFixed(0));document.title=out.join(' ');}
    document.title='DONE k'+S.k.toFixed(2)+' '+innerWidth+'x'+innerHeight+'@'+devicePixelRatio+' '+out.join(' ');}
})().catch(e=>{window.ERR=String(e&&e.stack||e);console.error(e);document.documentElement.classList.remove('boot');document.documentElement.classList.add('nogl');});
