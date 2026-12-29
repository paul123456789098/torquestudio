import {makeGL} from './gl.js';import {makeFilm} from './film.js';import {makeLight} from './light.js';import * as S from './shade.js';import {build,wall} from './dom.js';import {mix,clamp,lin,ss} from './math.js';import {read,META,NOISE} from './assets.js';import {bush} from './bush.js';import {makeBetween,makeFly} from './between.js';
if(__PERF__)self.__st={up:0,dr:0,ds:0,n:0,ne:0};
const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)],root=document.documentElement;const Q=new URLSearchParams(__DEV__?location.search:'');
build();
const small=()=>innerWidth<=1000;
// ---------------------------------------------------------------- scroll: native position, one smoothing
let tgt=scrollY,cur=scrollY,wheel=false,glide=null,kick=()=>{};const maxS=()=>root.scrollHeight-innerHeight;
function setS(v){scrollTo({left:0,top:v,behavior:'instant'})}
const calm=matchMedia('(prefers-reduced-motion:reduce)');
addEventListener('wheel',e=>{if(small()||calm.matches||e.ctrlKey||e.metaKey||e.shiftKey)return;const t=e.target.closest&&e.target.closest('textarea,select');if(t&&t===document.activeElement&&t.scrollHeight>t.clientHeight+2)return;e.preventDefault();glide=null;if(!wheel){cur=tgt=scrollY;wheel=true}const k=e.deltaMode===1?32:e.deltaMode===2?innerHeight:1;const dx=Math.abs(e.deltaX)>Math.abs(e.deltaY)?e.deltaX:e.deltaY;tgt=clamp(tgt+dx*k,0,maxS());kick()},{passive:false});
function goTo(y){y=clamp(y,0,maxS());if(small()||calm.matches){scrollTo({top:y,behavior:calm.matches?'instant':'smooth'});return}const d=Math.abs(y-scrollY);wheel=false;glide={a:scrollY,b:y,t:0,d:clamp(.9+d/8000,.9,2.4)};kick()}
const PINNED={process:0,industries:0,cases:0};
addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href^="#"]');if(!a)return;const id=a.getAttribute('href').slice(1),el=id==='top'?null:document.getElementById(id);e.preventDefault();let y=0;if(el){const r=el.getBoundingClientRect();y=id in PINNED?r.top+scrollY+2:(id==='about'?$('.man'):el.querySelector('h2')||el).getBoundingClientRect().top+scrollY-innerHeight*.17}goTo(y);try{history.replaceState(null,'','#'+id)}catch(x){}});
{const b=$('#mb'),set=o=>{root.classList.toggle('mo',o);b.setAttribute('aria-expanded',String(o));b.textContent=o?'Close':'Menu'};b.addEventListener('click',()=>set(!root.classList.contains('mo')));$('#nv').addEventListener('click',e=>{if(e.target.closest('a'))set(false)});addEventListener('keydown',e=>{if(e.key==='Escape')set(false)})}
['pointerdown','keydown','touchstart'].forEach(n=>addEventListener(n,()=>{if(glide&&n!=='pointerdown')glide=null},{passive:true}));
const hd=$('#hd');let lastY=scrollY,hs='top';
function header(y){if(root.classList.contains('mo'))return;/* on the first screen the header is part of the page and leaves with it, later it comes back as a bar when the page goes up */const st=hs==='top'?(y>hd.offsetHeight?'':'top'):y<2?'top':y<lastY-3?'up':y>lastY+3?'':hs;if(st!==hs){const cut=hs==='top';hs=st;if(cut)hd.style.transition='none';hd.className=st;if(cut){hd.offsetHeight;hd.style.transition=''}}lastY=y}
addEventListener('scroll',()=>{header(scrollY);if(!wheel&&!glide)tgt=cur=scrollY;kick()},{passive:true});hs=scrollY<2?'top':'';hd.className=hs;
// ---------------------------------------------------------------- the film
const cv=$('#gl');let off=null,gone=0;const still=()=>{root.classList.remove('gl');root.classList.add('flat')};
function boot(){let K=null;try{K=makeGL(cv)}catch(e){}if(!K)return still();const c=new AbortController();off=c;start(K,c.signal).catch(e=>{if(c.signal.aborted)return;still();throw e})}
cv.addEventListener('webglcontextlost',e=>{e.preventDefault();off&&off.abort();root.classList.remove('gl');clearTimeout(gone);gone=setTimeout(still,6000)});cv.addEventListener('webglcontextrestored',()=>{clearTimeout(gone);root.classList.remove('flat');boot()});
// lens positions of the first shot, in centimetres from the glass
const FD=[13.5,18.5,24,30.5,40.2,52,70,130],HERO=4;
const fdIndex=d=>{const x=1/clamp(d,FD[0],FD[7]);for(let i=0;i<7;i++){const a=1/FD[i],b=1/FD[i+1];if(x<=a&&x>=b)return i+(a-x)/(a-b)}return HERO};
async function start(K,signal){const gl=K.gl,on=(t,n,f,o)=>t.addEventListener(n,f,{...(o||{}),signal}),lost=()=>signal.aborted;
  const P={film:K.prog(S.FILM),slab:K.prog(S.SLAB),light:K.prog(S.LIGHT_F,S.LIGHT_V),glow:K.prog(S.GLOW),blur:K.prog(S.BLUR)};
  const film=await makeFilm(K,read,META,small()?300e6:640e6);if(lost())return;const light=makeLight(K),R={};for(const n in META)if(META[n].len&&(film.ok||!META[n].of)&&!(small()&&META[n].of&&META[n].of!=='focus'))R[n]=film.reel(n,META[n]);for(const n in R)if(R[n].of&&R[R[n].of])R[R[n].of].key=R[n];const FS=(R.focus.n-1)/7,SUN=META.dolly.sn||[[.717,.319]];signal.addEventListener('abort',()=>{film.stop();light.stop()});film.onnew=()=>kick();
  const noise=K.tex(512,512,'RGBA8','RGBA','UNSIGNED_BYTE',NOISE(),{repS:1});gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_WRAP_T,gl.REPEAT);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.LINEAR);
  const gob=bush(K);const between=META.castgeo&&R.cast?makeBetween(K,META.castgeo):null;let fly=null;const IDS=META.dolly.ids,onReel=x=>{let i=0;while(i<IDS.length-2&&IDS[i+1]<=x)i++;return i+clamp((x-IDS[i])/(IDS[i+1]-IDS[i]))};makeFly(K,read,META.dolly).then(f=>{if(!lost()){fly=f;kick()}}).catch(()=>{});const black=K.tex(1,1,'RGBA8','RGBA','UNSIGNED_BYTE',new Uint8Array(4));
  const tk=$('#tk');
  // ---- the page measured
  let VW=1,VH=1,CH=1,DP=1,rem=16,sec={},M=false,TR={};const st=cv.parentElement;
  function measure(){VW=root.clientWidth;VH=innerHeight;M=small();CH=Math.max(st.clientHeight,VH);rem=parseFloat(getComputedStyle(root).fontSize);sec={};const y0=scrollY;for(const e of $$('main>section,main>#desk,#ft,#team,#blog')){const r=e.getBoundingClientRect();sec[e.id]={t:r.top+y0,h:r.height}}
    DP=Math.min(__DEV__&&Q.has('dp')?+Q.get('dp'):devicePixelRatio||1,2);DP=Math.min(DP,Math.sqrt(9.4e6/(VW*VH)));const w=Math.round(VW*DP),h=Math.round(CH*DP);if(cv.width!==w||cv.height!==h){cv.width=w;cv.height=h}rail();for(const [k,e,q] of [['value','.big',80],['contact','.nm',45]]){const r=$(e).getBoundingClientRect(),o=$('#'+k).getBoundingClientRect(),w_=M?(o.width/rem)*.97:q;TR[k]=[k==='contact'&&!M?1.7:(r.left+r.width/2-o.left)/rem-w_/2,(r.top+r.height/2-o.top)/rem-w_/4.8,w_,w_/2.4]}}
  // the long table: where the words lie on it, in rem from its left end
  const X0=[66,145,224,303],TX=27.2,LEN=366;const ins=$$('.in');function rail(){ins.forEach((e,i)=>e.style.left=M?'':(X0[i]+TX)+'rem');if(M)tk.style.transform=''}
  // ---- hand
  const ptr={x:.7,y:.4,on:false,t:0};on(window,'pointermove',e=>{if(e.pointerType==='touch')return;const x=e.clientX/VW,y=e.clientY/VH,n=performance.now(),d=Math.max(8,n-ptr.t)/1000;if(ptr.on&&d<.2){gx.s+=clamp((x-ptr.x)*46,-3,3);gy.s+=clamp((y-ptr.y)*30,-2,2)}ptr.x=x;ptr.y=y;ptr.on=true;ptr.ui=!!(e.target.closest&&e.target.closest('a,button,h1,p'));ptr.t=n;kick()},{passive:true});on(document.documentElement,'pointerleave',()=>{ptr.on=false;kick()});
  // spring values: a hand on the lens ring never stops dead
  const spr=(v,w,z=1)=>({v,s:0,w,z,go(t,dt){const n=Math.max(1,Math.ceil(dt/.008)),h=dt/n;for(let i=0;i<n;i++){const a=(t-this.v)*this.w*this.w-2*this.z*this.w*this.s;this.s+=a*h;this.v+=this.s*h}if(Math.abs(t-this.v)<1e-4&&Math.abs(this.s)<1e-3){this.v=t;this.s=0;return false}return true}});
  const foc=spr(0,5.2,.82),px=spr(.5,4),py=spr(.5,4),sunX=spr(0,3.2),svcY=spr(0,7),near=spr(0,5.2,.82),gx=spr(0,4.6,.16),gy=spr(0,5.3,.18);
  // ---- words made of light
  const GW=640,GH=267;const mapRT=()=>K.rt(GW,GH,'RGBA32F','RGBA','FLOAT',{near:1});const words={};let nm={a:null,b:null,m:1,w:.5};
  const LW=1500,LH=Math.round(LW/2.4),lt=K.rt(LW,LH),g1=K.rt(LW>>2,LH>>2),g2=K.rt(LW>>2,LH>>2),lo=K.rt(LW,LH);
  async function word(k,s,o){const rt=mapRT();await light.text(s,rt,o);words[k]=rt}
  let nk=0,nb=false,nw=null;async function name(s){nw=s;if(nb)return;nb=true;while(nw!==null){const w=nw;nw=null;const k='n'+(++nk);await word(k,w,{fill:.94,hfill:.60,floor:.016});if(lost())return;const o=nm.b;if(nm.a&&nm.a!==o&&words[nm.a]){words[nm.a].free();delete words[nm.a]}nm={a:o||k,b:k,m:o?0:1};kick()}nb=false}
  const fi=$('#fm [name=first]');on(fi,'input',()=>name((fi.value.trim()||'CloverStone').slice(0,14)));
  function lightWord(a,b,m,unf,t,disp,shim){gl.bindFramebuffer(gl.FRAMEBUFFER,lt.f);gl.viewport(0,0,LW,LH);gl.clearColor(0,0,0,1);gl.clear(gl.COLOR_BUFFER_BIT);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE);const area=(LW/GW)*(LH/GH);K.use(P.light,{uTa:a,uTb:b,uM:[1/2.4,1/2.4,m,1],uW:[unf,t,disp,shim],uB:[area*.55,7]});gl.uniform2i(P.light.u.uN.l,GW,GH);gl.drawArraysInstanced(gl.TRIANGLES,0,(GW-1)*(GH-1)*6,3);gl.disable(gl.BLEND);
    const bl=(src,dst,x,y)=>{K.to(dst);K.use(P.blur,{uT_:src,uS_:[x/src.w,y/src.h],uD:[dst.w,dst.h]});K.tri()};bl(lt,g1,2,0);bl(g1,g2,0,1.5);for(const r of [1.6,3.2]){bl(g2,g1,r,0);bl(g1,g2,0,r)}K.to(lo);K.use(P.glow,{uL:lt,uG:g2,uKk:[1,.17]});K.tri()}
  // ---- where the film is at this place of the page
  const STEP=[0,3.6,9,17,32,41,48],lis=$$('#ph li'),cas=$$('.ca'),sps=$$('.sp'),sls=$$('#sl button');let stepNow=-1,caseNow=-1,svcNow=-1,hover=-1,insNow=-2;
  sls.forEach((b,i)=>{on(b,'pointerenter',()=>{hover=i;kick()});on(b,'pointerleave',()=>{if(hover===i)hover=-1;kick()});on(b,'focus',()=>{hover=i;kick()});on(b,'blur',()=>{if(hover===i)hover=-1});on(b,'click',()=>{hover=i;goTo(sec.services.t+wall.pos[i][0][0]*rem-VH*.46)})});
  lis.forEach((l,i)=>on(l,'click',()=>goTo(sec.process.t+(i+.5)/6*(sec.process.h-VH*.9)-VH*.06)));
  const ROWS=[[800,1864,677,889],[775,1800,488,669],[905,1622,333,485],[1040,1510,202,329],[1120,1501,93,199]].map(r=>[r[0]/1920-.008,r[1]/1920+.008,r[2]/1050-.004,r[3]/1050+.008]);let onNum=-1,scT=0;const cf=spr(0,8.5,.9);
  function numberAt(){if(!ptr.on||M||ptr.t<scT+60)return-1;const g_=sec.cases.t-cur;if(g_>VH*.2||g_+sec.cases.h<VH*.8||ptr.x<.36)return-1;const u=cover(R.nums,.55,.5,1.018+.024*cf.v/12),X=(ptr.x-.5)*u[0]+u[2],Y=(ptr.y-.5)*u[1]+u[3];return ROWS.findIndex(r=>X>r[0]&&X<r[1]&&Y>r[2]&&Y<r[3])}
  on(window,'click',e=>{if(onNum>=0&&!(e.target.closest&&e.target.closest('a,button')))goTo(sec.cases.t+(onNum+1)/5*(sec.cases.h-VH))});on(window,'scroll',()=>{scT=performance.now()},{passive:true});
  const casesX=()=>{const p=(cur-sec.cases.t)/(sec.cases.h-VH);return Math.max(0,(hold(clamp(p),6,.5)-1)*3)};
  const hold=(p,n,w=.52)=>{// n stops with a flat place at each of them
    const q=clamp(p)*(n-1),i=Math.min(n-2,Math.floor(q)),f=q-i;return i+ss(f,w/2,1-w/2)};
  function pickStep(i){if(i===stepNow)return;stepNow=i;lis.forEach((l,k)=>{l.classList.toggle('o',k===i);l.classList.toggle('d',k<i)})}
  function pickCase(i){if(i===caseNow)return;caseNow=i;cas.forEach((c,k)=>c.classList.toggle('o',k===i))}
  function pickSvc(i){if(i===svcNow)return;svcNow=i;sps.forEach((c,k)=>{c.classList.toggle('o',k===i);c.querySelector('a').tabIndex=k===i?0:-1})}
  const ZW=240,ZH=131;let zmap=null,zt=null;
  let clock=0,T=0,last=0,intro=0,vy=0,yv=0;const ND=[-1.15,.62,.18,.46];
  // a window taller than the frame keeps at least the share `least` of its width, the picture goes on above and below as its own reflection
  const cover=(r,ax,ay,over=1.028,least=.94)=>{const aw=VW/VH,af=r.w/r.h;let w=1,h=1;if(aw<af){w=Math.max(aw/af,least);h=w*af/aw}else h=af/aw;w/=over;h/=over;return[w,h,clamp(ax,w/2,1-w/2),h>1?.5:clamp(ay,h/2,1-h/2)]};
  // tall screens: a share w of the frame across the window, the point (cx,cy) of it at the height sy
  const tall=(r,cx,cy,w,sy)=>{const h=w*(r.w/r.h)*(CH/VW);return[w,h,cx,cy-(sy-.5)*h]};
  const ID=[1,1,0,0];
  // hand-held: the camera breathes, more so when it is moving
  const sway=()=>{const t=T;return[(Math.sin(t*.61)+.6*Math.sin(t*1.27+1.3)+.3*Math.sin(t*2.9))*.0011+(px.v-.5)*-.011,(Math.sin(t*.53+2)+.5*Math.sin(t*1.49))*.0013+(py.v-.5)*-.008]};
  // the lens moves by about a centimetre each way; depths are kept as shares of the nearest one
  const hand=k=>zt?[(px.v-.5)*.055*k,(py.v-.5)*.026*k,1/40.2*10]:[0,0,0];
  function drawFilm(r,x,o){const f=film.at(r,x);if(!f)return false;const u=o.fit||cover(r,o.ax??.7,o.ay??.42),s=o.still?[0,0]:sway(),X=o.X||[ID,ID],y0=Math.max(0,Math.floor((o.top??0)*DP)),y1=Math.min(cv.height,Math.ceil((o.bot??1e6)*DP));if(y1<=y0)return true;K.to(null);/* only between the stones above and below it */gl.enable(gl.SCISSOR_TEST);gl.scissor(0,cv.height-y1,cv.width,y1-y0);K.use(P.film,{uA:o.A||f.a,uB:o.B||f.b,uK:o.K??f.k,uNight:o.night||0,uFade:o.fade??1,uDark:o.dark||0,uNd:o.nd||[0,0,0,0],uZ:zt||black,uPar:o.par||[0,0,0],uHot:o.hot||0,uAir:o.air||[0,1,1,1],uHand:[ptr.on?ptr.x:-9,ptr.on?ptr.y:-9,gx.v,gy.v],uWi:o.wi||[0,0,0,0],uFl:o.fl||[0,0,0,0],uMz:o.mz||[0,0,0],uGob:gob,uT:T,uXA:X[0],uXB:X[1],uFit:[u[0],u[1],u[2]+s[0],u[3]+s[1]],uEdge:[(o.top??-1e5)*DP,(o.bot??1e5)*DP,rem*DP,1],uRes:[cv.width,cv.height],uClock:clock,uNoise:noise,uGr:Math.max(1,DP*.86)});K.tri();gl.disable(gl.SCISSOR_TEST);return true}
  const PL=h=>M?[56,62,.18,0]:[94.5,h,0,0];
  function slab(o){// o: textures, rect in css px, light. pl: size of the plate in units of the stone and where it starts
    const u=o.u||rem,pl=o.pl||[94.5,o.h/u,0,0];if(o.yy){pl[3]=(o.yy[0]-o.y)/o.h;o={...o,y:o.yy[0],h:o.yy[1],pl}}
    const y0=Math.max(0,Math.floor((o.clip?o.clip[0]:o.y)*DP)),y1=Math.min(cv.height,Math.ceil((o.clip?o.clip[1]:o.y+o.h)*DP));if(y1<=y0)return;gl.enable(gl.SCISSOR_TEST);gl.scissor(0,cv.height-y1,cv.width,y1-y0);K.to(null);
    K.use(P.slab,{uE:o.E,uS:o.S,uS2:o.S2||o.S,uK:o.k||0,uGob:gob,uTx:o.tx||black,uRem:u*DP,uPl:[1/pl[0],1/pl[1],pl[2],pl[3]],uT:T,uPad:o.pad||0,uMb:o.mb||0,uR:[o.x*DP,o.y*DP,o.w*DP,o.h*DP],uSpan:[...(o.span||[0,1]),0,0],uSun:o.sun,uEnv:o.env,uWin:o.win||[0,0,1,1],uWin2:o.win2?[o.win2[0],o.win2[1],o.win2[2]+gx.v,o.win2[3]+gy.v]:[1,0,gx.v,gy.v],uTr:o.tr||[0,0,1,1],uTg:[o.tg||0,0,0],uRes:[cv.width,cv.height],uSc:o.sc,uEdgeOn:o.edge||[1,1],uMode:o.mode||0,uClock:clock,uNoise:noise,uGr:Math.max(1,DP*.86)});K.tri();gl.disable(gl.SCISSOR_TEST)}
  const day=[1,.945,.845],dayE=[.865,.95,1.10];
  // a hand waved through the light stirs it
  const touch=()=>.0042*Math.min(1.4,Math.abs(gx.v)+Math.abs(gy.v));
  let exact=true,L_=[];
  // when the hand is off the wheel the film runs on to the nearest whole frame and stops there
  let rest=0;const rested=(x,ids)=>mix(x,ids?ids.reduce((a,b)=>Math.abs(b-x)<Math.abs(a-x)?b:a):Math.round(x),ss(rest,0,1));
  function draw(){const p0=__PERF__?performance.now():0;const y=cur,g=id=>sec[id].t-y,H=id=>sec[id].h,b=id=>g(id)+H(id),L=L_=[],ML=(VW-94.5*rem)/2,W=94.5*rem;exact=true;const dir=y>=last?1:-1;const F=(r,x,n=1)=>{L.push([r,clamp(x,0,r.n-1),dir,n])};const chk=(r,x)=>{const f=film.at(r,x);if(!f||!f.exact)exact=false;return f};
    // 1. the meadow
    const vT=g('value');if(vT>0){const a1=sec.about.t+sec.about.h-VH,s=clamp(y/a1),x=rested(39*(s*.62+ss(s,0,1)*.38),IDS),X=onReel(x);const fo=clamp(foc.v,0,7),fr=fo*FS,q=ss(x,0,3.2);if(x<5&&R.kfocus)F(R.kfocus,0,0);F(R.dolly,X,2);if(x<6)F(R.focus,fr,1);
      // how far the camera goes while the shutter is open
      const al=META.dolly.al,xs=clamp(vy*39/a1/48*.8,-3,3),xa=clamp(x-xs/2,0,39),xb=clamp(x+xs/2,0,39),i0=Math.floor(x),j0=Math.min(39,i0+1),mz=[mix(al[i0][0],al[j0][0],x-i0),mix(al[i0][1],al[j0][1],x-i0),clamp(Math.abs(Math.log(sizeAt(xb)/sizeAt(xa))),0,.09)];
      const sn=SUN[Math.min(SUN.length-1,Math.round(x))],vis=Math.exp(-Math.pow((px.v-.5)/.42,2))*(.86+.14*Math.sin(T*.83)*Math.sin(T*.37+1)),fl=[sn[0],sn[1],vis*mix(1,.72,s),0];
      const fit=M?tall(R.dolly,mix(.72,.66,s),mix(.40,.42,s),mix(.42,.52,s),mix(.62,.60,s)):cover(R.dolly,mix(.705,.62,s),mix(.36,.45,s),1.028+.007*(HERO-fo)*(1-q),mix(.74,.95,s)),fade=M?mix(1,.50,ss(y,VH*.35,VH*1.1)):1,wi=[.0011,gx.v*.0016,q<1?1:0,(1-q)*ss(fo,2.6,5.4)*.9+.0001],bot=vT<VH?vT:undefined,o={fit,nd:ND,bot,wi,fl,fade,par:q<1?hand(1-q):undefined};
      const D=x>=.004?chk(R.dolly,X):null;if(D){// the first frame of the move is the first shot itself, with the lens wherever the hand has left it
        const a=D.i===0&&film.one(R.focus,Math.round(fr))||D.a,t=D.j<=D.i||D.k<.003?a:D.k>.997?D.b:fly&&!(__DEV__&&self.__plain)?fly(a,D.b,D.i,D.j,mix(IDS[D.i],IDS[D.j],D.k)):null;drawFilm(R.dolly,X,t?{...o,mz,A:t,B:t,K:0}:{...o,mz,A:a})}
      else if(chk(R.focus,fr))drawFilm(R.focus,fr,o)}
    // 2. casting
    const iT=g('industries'),vB=b('value');if(vB<VH&&iT>0){const p=clamp((y-(sec.process.t-VH*.75))/(H('process')-VH*.35));const q=p*6,i=Math.min(5,Math.floor(q)),x=rested(mix(STEP[i],STEP[i+1],q-i));F(R.cast,x,2);if(x>42&&R.kcast)F(R.kcast,0,0);const cf_=chk(R.cast,x),mid=between&&cf_&&cf_.j>cf_.i&&cf_.k>.004&&cf_.k<.996&&!(__DEV__&&self.__plain)?between(cf_.a,cf_.b,cf_.i,cf_.j,cf_.k):null;drawFilm(R.cast,x,{A:mid,B:mid,K:mid?0:undefined,ax:.56,ay:.45,fit:M?tall(R.cast,.605,.44,.50,.32):undefined,hot:ss(x,17,18.5)*(1-ss(x,43,45)),air:[.62*(1-ss(x,14,18)+ss(x,43,48)),.42,.62,.34],top:vB>0?vB:undefined,bot:iT<VH?iT:undefined});if(M&&g('process')<VH)shelf(Math.max(g('process'),0)+Math.min(0,b('process')-VH),.60);pickStep(clamp(Math.floor(clamp((y-sec.process.t+VH*.06)/(H('process')-VH*.9))*6),0,5))}
    // 3. the long table
    const iB=b('industries');if(iT<VH&&iB>0){const h=H('industries'),p=clamp((y-sec.industries.t)/(h-VH)),run=LEN-94.5*VW/W;const st=[0,...X0.map((x,i)=>x+13-47.2)];st[4]=run;st[0]=0;const stops=[-2.4,X0[0]-27.5,X0[1]-27.5,X0[2]-27.5,run+1.8];const top=iT>0?iT:iB<VH?iB-VH:0;const way=v=>{const q=clamp(v)*4,k=Math.min(3,Math.floor(q)),f=q-k;return mix(stops[k],stops[k+1],f*.35+ss(f,.12,.88)*.65)};let xr=way(p),u=rem;const mb=M?0:clamp((way(p+.002)-way(p-.002))/.004*vy/(h-VH)/48*.8,-1.7,1.7)/(LEN/4);if(M){u=VW/48;const c=hold(p,5,.62);xr=(c<1?mix(X0[0]-34,X0[0],c):mix(X0[Math.floor(c)-1],X0[Math.min(3,Math.floor(c))],c%1))-24;const n=Math.round(p*4)-1;if(n!==insNow){insNow=n;tk.classList.toggle('h',n<0);ins.forEach((e,i)=>e.classList.toggle('o',i===n))}}else tk.style.transform=`translate3d(${(-xr*rem).toFixed(2)}px,0,0)`;const PH=56*u,oy=M?top+VH*.36-PH*.52:top+(VH-PH)/2;const r=R.pano,x0=-xr*u,TW=LEN*u;for(let i=0;i<4;i++){const a=x0+TW*i/4;if(a>VW||a+TW/4<0)continue;F(r,i*2,0);chk(r,i*2);const E=film.one(r,i*2),Sx=film.one(r,i*2+1);if(E&&Sx)slab({E,S:Sx,u,x:x0,y:oy,w:TW,h:PH,yy:M||PH<VH?[top,VH]:undefined,pl:[LEN,56,0,0],span:[i/4,(i+1)/4],pad:4/2204,clip:[top,top+VH],sc:[META.pano.sc[i*2],META.pano.sc[i*2+1]],sun:[...day,1.5],env:[...dayE,1.15],win2:[.62,0,0,0],edge:[0,0],mb});else exact=false}if(M)shelf(top,.55);const nx=Math.min(3,Math.floor((xr*u+VW)/(TW/4)));F(r,Math.min(3,nx+1)*2,0)}
    // 4. the wall
    const sT=g('services'),sB=b('services');if(M&&sT<VH&&sB>0&&R.value){F(R.value,0,0);const E=film.one(R.value,0),Sx=film.one(R.value,1),a=clamp((VH-sT)/(H('services')+VH));if(E&&Sx)slab({E,S:Sx,x:0,y:sT,w:VW,h:H('services'),pl:PL(105),mode:1,sc:META.value.sc,sun:[...day,1.5],env:[...dayE,.86],win:[VW/rem*.5,(VH*.42-sT)/rem,15,12],win2:[mix(.5,-.5,a),.5,0,0]});else exact=false}
    if(!M&&sT<VH&&sB>0&&R.wall){const s=clamp((VH-sT)/(H('services')+VH)),a=clamp(s*8+sunX.v*1.1,0,8),i=Math.min(7,Math.floor(a)),k=a-i;F(R.wall,0,0);const w=film.one(R.wall,0),A=film.one(R.wall,1+i),B=film.one(R.wall,2+i);const cy=(VH*.47-sT)/rem;if(w&&A&&B)slab({E:w,S:A,S2:B,k,x:ML,y:sT,w:W,h:112*rem,mode:1,sc:[META.wall.sc[0],Math.max(META.wall.sc[1+i],META.wall.sc[2+i])],sun:[1,mix(.93,.97,1-Math.abs(a-4)/4),mix(.80,.92,1-Math.abs(a-4)/4),2.15],env:[.85,.945,1.11,.86],win:[mix(33,46,px.v),cy+svcY.v,30,13.5],win2:[mix(.55,-.55,a/8),.55,a*2.2,0],edge:[1,1]});else exact=false;
      let best=0,bd=1e9;wall.pos.forEach((q,n)=>{const d=Math.abs(sT+(q[0][0]-1.9)*rem-VH*.46);if(d<bd){bd=d;best=n}});pickSvc(hover>=0?hover:best)}
    // 5. numbers
    const dT=g('desk');if(sB<VH&&dT>0){const h=H('cases'),p=(y-sec.cases.t)/(h-VH),pre=clamp(cf.v,0,12);F(R.nums,pre,2);if(R.knums&&Math.abs(pre/3-Math.round(pre/3))<.4)F(R.knums,Math.round(pre/3),0);chk(R.nums,pre);drawFilm(R.nums,pre,{ax:.55,ay:.5,fit:M?tall(R.nums,.70,.50,.64,.23):cover(R.nums,.55,.5,1.018+.024*pre/12),top:sB>0?sB:undefined,bot:dT<VH?dT:undefined});if(M&&g('cases')<VH)shelf(Math.max(g('cases'),0)+Math.min(0,b('cases')-VH),.40);pickCase(onNum>=0?onNum+1:clamp(Math.round(clamp(p)*5),0,5))}
    // the day goes on over the desk and ends on the last stone
    const ev=clamp((y-(sec.contact.t-VH*1.25))/(VH*1.0));
    if(M&&dT<VH&&b('desk')>0&&R.value){F(R.value,0,0);const E=film.one(R.value,0),Sx=film.one(R.value,1);if(E&&Sx)slab({E,S:Sx,x:0,y:dT,w:VW,h:H('desk'),pl:PL(105),sc:META.value.sc,sun:[1,mix(.945,.74,ev),mix(.845,.46,ev),1.35*(1-.9*ev)],env:[mix(.865,.40,ev),mix(.95,.60,ev),mix(1.10,1.22,ev),mix(1.05,.42,ev)],win2:[.8,0,0,0]});else exact=false}
    if(!M&&dT<VH&&b('desk')>0&&R.table){F(R.table,0,0);const E=film.one(R.table,0),Sx=film.one(R.table,1);chk(R.table,0);if(E&&Sx)slab({E,S:Sx,x:ML,y:dT,w:W,h:128*rem,sc:META.table.sc,sun:[1,mix(.945,.74,ev),mix(.845,.46,ev),1.22*(1-.9*ev)],env:[mix(.865,.40,ev),mix(.95,.60,ev),mix(1.10,1.22,ev),mix(1.04,.42,ev)],win2:[.72,0,11,0]})}
    const cT=g('contact'),cB=b('contact');if(cT<VH&&cB>0&&R.value){F(R.value,0,0);const E=film.one(R.value,0),Sx=film.one(R.value,1);chk(R.value,0);let tx=null;if(E&&Sx){const nr=cT+(TR.contact[1]+8)*rem;if(nm.b&&words[nm.b]&&nr<VH*1.1&&nr>-22*rem){lightWord(words[nm.a],words[nm.b],nm.m,.03+mix(.0,.6,1-ss(ev,.45,1))+.55*4*nm.m*(1-nm.m)*.35,T*.5,.012,.0016+touch());tx=lo.t}slab({E,S:Sx,x:M?0:ML,y:cT,w:M?VW:W,h:H('contact'),pl:M?PL(105):[94.5,105,1,0],sc:META.value.sc,sun:[1,mix(.945,.74,ev),mix(.845,.46,ev),1.4*(1-.96*ev)],env:[mix(.865,.40,ev),mix(.95,.60,ev),mix(1.10,1.22,ev),mix(1.12,.40,ev)],win2:[.78,0,3,0],tx,tr:TR.contact,tg:2.1*ss(ev,.3,1)})}}
    if(vT<VH&&vB>0&&R.value){F(R.value,0,0);const E=film.one(R.value,0),Sx=film.one(R.value,1);chk(R.value,0);let tx=null;if(E&&Sx){const c=vT+(TR.value[1]+TR.value[3]/2)*rem-VH*.5,u=clamp(Math.abs(c)/(VH*.62));if(words.value&&vT+(TR.value[1]+TR.value[3])*rem>0){lightWord(words.value,words.value,0,.040+.96*ss(u,.40,1)*(c>0?1:.8),T*.55+c*.004,.010+.05*u,.0014+touch());tx=lo.t}slab({E,S:Sx,x:M?0:ML,y:vT,w:M?VW:W,h:H('value'),pl:PL(105),sc:META.value.sc,sun:[...day,1.02],env:[...dayE,.80],win:[M?22:mix(55.5,52,u),-.06,.75,1],win2:[.93,0,0,0],tx,tr:TR.value,tg:2.5})}}
    // 6. the same meadow by night
    if(cB<VH){const s=clamp((VH-cB)/(VH*.9)),x=mix(1.1,HERO,ss(s,.12,1))+ (ptr.on&&s>.98?near.v:0);F(R.focus,clamp(x,0,7)*FS,1);if(s>.5&&R.kfocus)F(R.kfocus,0,0);chk(R.focus,clamp(x,0,7)*FS);drawFilm(R.focus,clamp(x,0,7)*FS,{wi:[.0013,gx.v*.0016,1,ss(x,2.6,5.4)*.9+.0001],fit:M?tall(R.focus,.72,.40,.44,.27):cover(R.focus,.705,.36,1.028,.9),night:1,dark:M?.93:0,par:hand(1),top:cB>0?cB:undefined})}
    film.need(L);last=y;if(__PERF__){const m=performance.now()-p0;self.__st.dr=Math.max(self.__st.dr,m);self.__st.ds+=m;self.__st.n++;if(!exact)self.__st.ne++}}
  const sizeAt=x=>{const al=META.dolly.al,i=Math.floor(x),j=Math.min(39,i+1);return Math.exp(mix(Math.log(al[i][2]),Math.log(al[j][2]),x-i))};
  // tall screens: the lower part of a pinned shot is a slab of stone with the words on it
  function shelf(top,share){const E=film.one(R.value,0),Sx=film.one(R.value,1);L_.push([R.value,0,1,0]);if(!E||!Sx){exact=false;return}const y=top+VH*share;slab({E,S:Sx,x:0,y,w:VW,h:CH+VH,pl:PL(105),sc:META.value.sc,sun:[...day,1.2],env:[...dayE,1.0],win2:[.75,0,0,0],edge:[1,0]})}
  // ---- depth of the first shot under the hand
  read('depth.bin').then(b=>{const f=new Float32Array(b.buffer.slice(b.byteOffset,b.byteOffset+b.byteLength));zmap=f.subarray(0,ZW*ZH);const n=f.subarray(ZW*ZH);zt=K.tex(ZW,ZH,'R16F','RED','FLOAT',n);kick()}).catch(()=>{});
  function depthAt(x,y,o,l){if(!zmap)return 40.2;const u=cover(R.focus,.705,.36,o,l),U=(x-.5)*u[0]+u[2],V=(y-.5)*u[1]+u[3];let m=1e9;const cx=Math.round(U*ZW-.5),cy=Math.round(V*ZH-.5);for(let j=-1;j<=1;j++)for(let i=-1;i<=1;i++){const a=clamp(cx+i,0,ZW-1),b=clamp(cy+j,0,ZH-1);m=Math.min(m,zmap[b*ZW+a])}return m}
  function step(dt){let live=false;const y0=cur;
    if(glide){glide.t+=dt/glide.d;const t=clamp(glide.t),e=t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;setS(mix(glide.a,glide.b,e));cur=tgt=scrollY;if(t>=1)glide=null;live=true}
    else if(wheel){cur+=(tgt-cur)*(1-Math.exp(-dt*9));if(Math.abs(tgt-cur)<.3){cur=tgt;wheel=false}setS(cur);live=true}else cur=scrollY;
    /* speed of the page, as the shutter sees it */vy+=((cur-y0)/Math.max(dt,.004)-vy)*(1-Math.exp(-dt*22));if(Math.abs(vy)<1)vy=0;{const r=Math.abs(vy)<26?1:0,o=rest;rest+=(r-rest)*(1-Math.exp(-dt*(r?3.6:15)));if(Math.abs(r-rest)<.004)rest=r;if(rest!==o)live=true}const top=cur<4;let ft=HERO;if(top&&ptr.on&&!ptr.ui&&intro>1.9){/* point at a thing and it comes into focus; over the sky or the words the lens goes back to the one with four leaves */const z=depthAt(ptr.x,ptr.y,1.028,.74);if(z<96)ft=fdIndex(z)}if(intro<.5)ft=.2;live=foc.go(ft,dt*(top?1:2.2))||live;
    live=px.go(ptr.on?ptr.x:.5,dt)||live;live=py.go(ptr.on?ptr.y:.5,dt)||live;live=sunX.go(ptr.on?(ptr.x-.5)*2:0,dt)||live;
    let sy=0;if(hover>=0&&sec.services){sy=clamp((sec.services.t-cur+(wall.pos[hover][0][0]-1.9)*rem-VH*.47)/rem,-16,16)}live=svcY.go(sy,dt)||live;gx.v=clamp(gx.v,-3,3);gy.v=clamp(gy.v,-2,2);{const v=clamp(vy/2600,-1,1);gx.s+=v*dt*5;gy.s-=v*dt*7}live=gx.go(0,dt)||live;live=gy.go(0,dt)||live;
    {const n=numberAt();if(n!==onNum){onNum=n;root.style.cursor=n>=0?'pointer':'';live=true}const t=n>=0?n*3:casesX();if(n>=0||Math.abs(cf.v-t)>.004&&cf.free)cf.free=1;if(cf.free){live=cf.go(t,dt)||live;if(n<0&&Math.abs(cf.v-t)<.02&&Math.abs(cf.s)<.05)cf.free=0}else{cf.v=t;cf.s=0}}
    /* the last shot has the same lens in it */let nt=0;if(ptr.on&&!ptr.ui&&!M&&sec.contact&&sec.contact.t+sec.contact.h-cur<VH*.12){const z=depthAt(ptr.x,ptr.y,1.028,.9);if(z<96)nt=fdIndex(z)-HERO}live=near.go(nt,dt)||live;if(nm.m<1){nm.m=Math.min(1,nm.m+dt/.9);live=true}
    return live}
  // ---- running: every frame while something moves, 24 a second when only the film runs
  let ready=false,raf=0,pt=0,acc=0,awake=0;const FPS=1/24;
  function loop(now){raf=0;if(lost()||!ready)return;if(__DEV__&&self.__hold){raf=requestAnimationFrame(loop);return}const dt=Math.min(.05,(now-pt)/1000||.016);pt=now;const live=step(dt);T+=dt;intro+=dt;acc+=dt;const tick=acc>=FPS;if(tick){acc%=FPS;clock++}if(live)awake=now;if(live||tick||now-awake<120||!film.idle)draw();if(!document.hidden)raf=requestAnimationFrame(loop)}
  kick=()=>{awake=performance.now();if(!raf&&ready&&!lost()){pt=awake;raf=requestAnimationFrame(loop)}};on(document,'visibilitychange',()=>{if(!document.hidden)kick()});
  let rz=0;on(window,'resize',()=>{cancelAnimationFrame(rz);rz=requestAnimationFrame(()=>{measure();if(ready){draw();kick()}})});
  if(document.fonts&&document.fonts.load)await Promise.all([document.fonts.load('500 40px HG'),document.fonts.load('700 40px HG')]).catch(()=>{});if(lost())return;
  measure();for(const k in P)if(!P[k].ready)P[k].fin();
  await Promise.all([R.focus.ready,R.dolly.ready]);if(lost())return;film.need([[R.focus,0,1,1]]);
  for(let i=0;film.ok&&i<400&&!(film.at(R.focus,1)||{}).exact&&!lost();i++){await new Promise(r=>setTimeout(r,16));film.need([[R.focus,0,1,1]])}
  ready=true;cur=tgt=scrollY;pt=performance.now();draw();root.classList.add('gl');kick();
  await word('value','$750M+',{fill:.96,hfill:.62,floor:.016});await name('CloverStone');if(__DEV__){window.__film={film,R,sec:()=>sec,draw,set(y,o={}){cur=tgt=y;setS(y);cur=y;if('t'in o)T=o.t;if('intro'in o)intro=o.intro;if('vy'in o)vy=o.vy;rest=o.rest||0;if('foc'in o){foc.v=o.foc;foc.s=0}if('px'in o){ptr.on=true;ptr.x=o.px;ptr.y=o.py??.5;px.v=o.px;py.v=o.py??.5;sunX.v=(o.px-.5)*2}},async sure(y,o){for(let i=0;i<300;i++){this.set(y,o);draw();if(exact&&film.idle)break;await new Promise(r=>setTimeout(r,20))}this.set(y,o);draw();gl.finish();return exact},get rem(){return rem},exact:()=>exact};document.title='ready'}}
boot();
