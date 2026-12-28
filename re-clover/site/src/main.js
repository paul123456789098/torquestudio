import {makeGL} from './gl.js';import * as S from './shaders.js';import {makeInk} from './ink.js';import {makeLight} from './light.js';import {rodLut,ROD} from './rod.js';import {BLOCK,BSHADOW} from './block.js';import {bin,img,plane16} from './assets.js';import {OUTL} from './outline.js';
import {qm,qa,qc,rot,slerp,mix,mix3,clamp,lin,ss,s5,eo,D} from './math.js';import {build} from './dom.js';
const Q=new URLSearchParams(__DEV__?location.search:'');const PERF=__DEV__&&Q.has('perf'),TEST=__DEV__&&(Q.has('test')||Q.has('perf')||Q.has('grid')),DS=__DEV__&&Q.has('ds')?+Q.get('ds'):0,RUNQ=__DEV__&&Q.has('run');const $=s=>document.querySelector(s),$$=s=>[...document.querySelectorAll(s)];const root=document.documentElement;
build();
const small=()=>innerWidth<=1000,flatOnly=()=>small()&&innerHeight<480;
// ---------------------------------------------------------------- scroll: native position, one smoothing
let tgt=scrollY,cur=scrollY,wheel=false,glide=null,kick=()=>{};const maxS=()=>root.scrollHeight-innerHeight;
function setS(v){scrollTo({left:0,top:v,behavior:'instant'})}
addEventListener('wheel',e=>{if(small()||matchMedia('(prefers-reduced-motion:reduce)').matches||e.ctrlKey||e.metaKey||e.shiftKey)return;const t=e.target.closest&&e.target.closest('textarea,select');if(t&&t===document.activeElement&&t.scrollHeight>t.clientHeight+2)return;e.preventDefault();glide=null;if(!wheel){cur=tgt=scrollY;wheel=true}const k=e.deltaMode===1?32:e.deltaMode===2?innerHeight:1;tgt=clamp(tgt+e.deltaY*k,0,maxS());kick()},{passive:false});
export function goTo(y){y=clamp(y,0,maxS());if(small()){scrollTo({top:y,behavior:'smooth'});return}const d=Math.abs(y-scrollY);wheel=false;glide={a:scrollY,b:y,t:0,d:clamp(.75+d/7000,.8,2)};kick()}
addEventListener('click',e=>{const a=e.target.closest&&e.target.closest('a[href^="#"]');if(!a)return;const id=a.getAttribute('href').slice(1),el=id==='top'?null:document.getElementById(id);e.preventDefault();let y=0;if(el){const h=id==='process'?el:el.querySelector('h2')||el;y=h.getBoundingClientRect().top+scrollY-(id==='process'?0:small()?80:innerHeight*.17)}goTo(y);try{history.replaceState(null,'','#'+id)}catch(x){}});
// phone menu
{const b=$('#mb'),set=o=>{root.classList.toggle('mo',o);b.setAttribute('aria-expanded',String(o));b.textContent=o?'Close':'Menu'};b.addEventListener('click',()=>set(!root.classList.contains('mo')));$('#nv').addEventListener('click',e=>{if(e.target.closest('a'))set(false)});addEventListener('keydown',e=>{if(e.key==='Escape')set(false)})}
['pointerdown','keydown','touchstart'].forEach(n=>addEventListener(n,()=>{if(glide&&n!=='pointerdown')glide=null},{passive:true}));
const hd=$('#hd');let lastY=scrollY,hs='top';
function header(y){if(root.classList.contains('mo'))return;const st=y<innerHeight*.12?'top':y<lastY-3?'up':y>lastY+3?'':hs;if(st!==hs){hs=st;hd.className=st}lastY=y}
addEventListener('scroll',()=>{header(scrollY);if(!wheel&&!glide){tgt=cur=scrollY}kick()},{passive:true});hd.className=scrollY<innerHeight*.12?'top':'';if(!hd.className)hs='';
// ---------------------------------------------------------------- engine
const cv=$('#gl'),still_=()=>{root.classList.remove('gl');root.classList.add('flat')};let off=null,gone=0;
// flat: the page without the live scene. A phone lying on its side gets it too, and the scene starts when the phone is turned back
function boot(){let K=null;try{K=makeGL(cv)}catch(e){}if(!K)return still_();const c=new AbortController();off=c;start(K,c.signal).catch(e=>{if(c.signal.aborted)return;still_();throw e})}
if(flatOnly()){root.classList.add('flat');const w=()=>{if(flatOnly())return;removeEventListener('resize',w);root.classList.remove('flat');boot()};addEventListener('resize',w)}else boot();
// graphics taken away by the system (a phone does this to tabs in the background): text comes back at once, the scene as soon as it is allowed
cv.addEventListener('webglcontextlost',e=>{e.preventDefault();off&&off.abort();root.classList.remove('gl');clearTimeout(gone);gone=setTimeout(still_,6000)});
cv.addEventListener('webglcontextrestored',()=>{clearTimeout(gone);if(flatOnly())return;root.classList.remove('flat');boot()});
async function start(K,signal){const gl=K.gl;const addEventListener=(n,f,o)=>window.addEventListener(n,f,{...(o||{}),signal}),lost=()=>signal.aborted;
  const P={};const mk=(n,f,v)=>P[n]=K.prog(f,v);mk('pho',S.PHOTON);mk('spl',S.SPLAT_F,S.SPLAT_V);mk('blu',S.BLUR);mk('bl4',S.BLUR.replace(/vec3/g,'vec4').replace(/\.rgb/g,'').replace('vec4(c,1.)','c'));mk('sha',S.SHADOW_F,S.SHADOW_V);mk('hsh',S.HSHADOW);mk('gro',S.GROUND);mk('sto',S.STONE);mk('vie',S.VIEW);mk('pre',S.PRESENT);mk('prl',S.PRESENTL);mk('cop',S.COPY);mk('dwn',S.DOWN);
  mk('rel',S.RELIEF);mk('rod',ROD);mk('blk',BLOCK);mk('bsh',BSHADOW);
  const light=makeLight(K),ink=makeInk(K);signal.addEventListener('abort',()=>{ready=false;light.stop()});
  // ---- geometry of the page
  let VW=0,VH=0,DP=1,u=1,v=1,CAM=2400,an={},sec={},R={};const GW=DS?256:small()?512:768,GH=Math.round(GW*.45),NW=Math.round(GW*2/3),NH=Math.round(NW*.45),LW=Math.round(GW*(small()?.62:.46)),LH=Math.round(LW*.45),CS=DS?.4:small()?2:1.5,SS=DS?.25:small()?1.7:1;let M=false,m=1,MG=0,CH=0,T0=0,T1=0;const lvhE=document.createElement('i');lvhE.style.cssText='position:fixed;left:0;top:0;width:1px;height:100vh;height:100lvh;visibility:hidden;pointer-events:none';document.body.append(lvhE);let gr,fr,ac,sh,sb,s2,ca,cb,g1,g2,lo=null,lv=0,IQ=1;const LV=[1,.72,.52];
  function rts(){for(const r of [gr,fr,ac,sh,sb,s2,ca,cb,g1,g2])r&&r.free();const w=Math.round(VW*DP),h=Math.round(CH*DP);cv.width=w;cv.height=h;if(lo){lo.gr.free();lo.fr.free();lo=null}gr=K.rt(w,h);fr=K.rt(w,h);ac=K.rt(w,h);sh=K.rt(Math.round(VW*SS),Math.round(CH*SS),'RGBA8','RGBA','UNSIGNED_BYTE');s2=K.rt(Math.round(sh.w*.5),Math.round(sh.h*.5),'RGBA8','RGBA','UNSIGNED_BYTE');sb=K.rt(s2.w,s2.h,'RGBA8','RGBA','UNSIGNED_BYTE');ca=K.rt(Math.round(VW*CS),Math.round(CH*CS));cb=K.rt(Math.round(VW*CS),Math.round(CH*CS));g1=K.rt(Math.round(VW*CS/6),Math.round(CH*CS/6));g2=K.rt(g1.w,g1.h)}
  function measure(){VW=root.clientWidth;M=small();VH=M?lvhE.offsetHeight||innerHeight:innerHeight;MG=M?Math.round(VH*.11):0;CH=VH+2*MG;if(M){m=u=16*root_()/15;v=.5*m;CAM=1200*m}else{u=VW/1512;v=Math.min(u,VH/827);CAM=2400*u}an={};sec={};const y0=scrollY;for(const e of $$('[data-a]')){const r=e.getBoundingClientRect();an[e.dataset.a]={x:r.left+r.width/2-VW/2,y:r.top+r.height/2+y0,w:r.width,h:r.height}}for(const e of $$('main>section,#ft')){const r=e.getBoundingClientRect();sec[e.id]={t:r.top+y0,h:r.height}}
    {const p=$('.pin').getBoundingClientRect(),r=$('[data-a=stone]').getBoundingClientRect();an.stone.off=r.top+r.height/2-p.top;an.stone.ph=p.height}{const r=$('.man').getBoundingClientRect();an.man={t:r.top+y0,b:r.bottom+y0}}const l=$('#sl').getBoundingClientRect();R.rows={t:l.top+y0,h:l.height,n:$('#sl').children.length,x:l.left-VW/2};hold()}
  // the canvas sits in a sticky holder as tall as the pinned chapter: the browser itself carries it along with the page
  const h1=cv.parentElement,h0=h1.parentElement,strip=h0.previousElementSibling;
  function hold(){if(!M){for(const e of [h0,h1,cv,strip])e.style.cssText='';return}T0=Math.round(sec.process.t);const p=Math.round(an.stone.ph),h=Math.round(sec.process.h),C=sec.cases,rem=16*root_();T1=T0+h-p;h0.style.top=T0+'px';h0.style.height=h+'px';h1.style.height=p+'px';cv.style.top=-MG+'px';cv.style.height=CH+'px';strip.style.cssText=`left:${11*m}px;right:${11*m}px;top:${C.t+2.4*rem}px;height:${C.h-3.8*rem}px`}
  let under=false;const place=s=>{if(!M)return;cv.style.transform='translate3d(0,'+(s-clamp(s,T0,T1))+'px,0)';/* rows still passing below the card stay out of the gap under it */const u=s+innerHeight<R.rows.t+R.rows.h+8*m;if(u!==under){under=u;$('#sd').classList.toggle('u',u)}};
  // room for the longest service text is kept, so nothing below the card moves when it changes
  let cardH=null;const show=i=>{window.__svc(i);if(cardH)$('#sd').style.height=cardH[i]+'px'};
  function card(){const d=$('#sd'),w=$('.sv');d.style.height=w.style.gridTemplateRows='';cardH=null;if(!M)return;const H=[];for(let i=0;i<R.rows.n;i++){window.__svc(i);H.push(d.offsetHeight)}const h=Math.max(...H);cardH=H;show(Math.max(0,act));w.style.gridTemplateRows=Math.ceil(R.rows.h+h+24*m)+'px'}
  function resize(){measure();card();if(M)measure();DP=Math.min(Math.max(__DEV__&&Q.has('dp')?+Q.get('dp'):devicePixelRatio||1,1),M?3:2);DP=Math.min(DP,Math.sqrt((M?4.7e6:15.5e6)/(VW*CH)))*(DS||1);ink.collect(VW,DP);rts();if(M&&!lv)lv=1}
  // ---- textures
  const TX={};
  async function leaf(){const [d,uu,vc]=await Promise.all([bin('leaf_d.bin'),bin('leaf_u.bin'),bin('leaf_v.bin')]);const W=512,H=567;const a=plane16(d,W,H,-.62,.62),b=plane16(uu,W,H,0,1);const A=new Float32Array(W*H*4),B=new Float32Array(W*H*2),px=1.12/W,py=1.24/H;
    for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=y*W+x,l=x?i-1:i,r=x<W-1?i+1:i,t=y?i-W:i,o=y<H-1?i+W:i;const kx=1/((r-l)*px),ky=1/(((o-t)/W)*py);A[i*4]=a[i];A[i*4+1]=(a[r]-a[l])*kx;A[i*4+2]=(a[o]-a[t])*ky;A[i*4+3]=b[i];B[i*2]=(b[r]-b[l])*kx;B[i*2+1]=(b[o]-b[t])*ky}
    TX.LA=K.tex(W,H,'RGBA16F','RGBA','FLOAT',A);TX.LB=K.tex(W,H,'RG16F','RG','FLOAT',B);TX.LC=K.tex(1024,1134,'RG8','RG','UNSIGNED_BYTE',vc,{levels:3});K.mip(TX.LC);
    // start points of the photons: uniform grid -> clover
    const N=512,g=new Float32Array(N*N);const smp=(X,Y)=>{const fx=(X+.04)/1.12*W-.5,fy=(Y+.62)/1.24*H-.5;if(fx<0||fy<0||fx>=W-1||fy>=H-1)return .3;const i=fy|0,j=fx|0,p=fy-i,q=fx-j,o=i*W+j;return (a[o]*(1-q)+a[o+1]*q)*(1-p)+(a[o+W]*(1-q)+a[o+W+1]*q)*p};
    for(let y=0;y<N;y++)for(let x=0;x<N;x++){const X=((x+.5)/N*2-1)*1.12/1.035,Y=((y+.5)/N*2-1)*1.12/1.035,ax=Math.abs(X),ay=Math.abs(Y);g[y*N+x]=clamp(.5-smp((ax+ay)*Math.SQRT1_2,(ax-ay)*Math.SQRT1_2)*N/2.24)}
    const h=light.blur(g,N,N,.9);for(let i=0;i<h.length;i++)h[i]=.015+.985*h[i];TX.S=K.rt(GW,GH,'RGBA32F','RGBA','FLOAT',{near:1});TX.S0=K.rt(NW,NH,'RGBA32F','RGBA','FLOAT',{near:1});TX.S1=K.rt(LW,LH,'RGBA32F','RGBA','FLOAT',{near:1});await light.map(h,N,N,[TX.S,TX.S0,TX.S1],[-.5,-.5,2.24,2.24],72)}
  async function env(){const b=await bin('env.bin');const W=1024,H=512,n=W*H,f=new Float32Array(n*4);for(let c=0;c<3;c++){const q=plane16(b,W,H,0,1,c);for(let i=0;i<n;i++)f[i*4+c]=(Math.pow(2,q[i]*13.5)-1)/24}for(let i=0;i<n;i++)f[i*4+3]=1;TX.env=K.tex(W,H,'RGBA16F','RGBA','FLOAT',f,{levels:8,repS:1});K.mip(TX.env)}
  const up=(b,ifmt,lv=5)=>{const t=K.tex(b.width,b.height,ifmt,'RGBA','UNSIGNED_BYTE',b,{levels:lv});K.mip(t);b.close&&b.close();return t};
  async function stone(){const [a,n,m,z]=await Promise.all([img('st_a.avif'),img('st_n.avif'),img('st_m.webp'),bin('st_z.bin')]);const W=1024,q=plane16(z,W,W,0,1);const c=document.createElement('canvas');c.width=c.height=W;const x=c.getContext('2d',{willReadFrequently:true});x.drawImage(m,0,0,W,W);const md=x.getImageData(0,0,W,W).data,f=new Float32Array(W*W*4);for(let i=0;i<W*W;i++){f[i*4]=q[i];f[i*4+1]=md[i*4]/255}
    const t=K.tex(W,W,'RGBA16F','RGBA','FLOAT',f,{levels:9});K.mip(t);TX.stone={a:up(a,'SRGB8_ALPHA8'),n:up(n,'RGBA8'),h:t,hr:[-.40,1.06],w:2.4,top:.60,gz:-.34,px:1536};const ab=new Uint16Array((await bin('agate.bin')).buffer);TX.ag=K.tex(2048,8,'RGBA16F','RGBA','HALF_FLOAT',ab)}
  async function relief(k,w,top){try{const [a,n,h]=await Promise.all([img('r_'+k+'_a.avif'),img('r_'+k+'_n.avif'),img('r_'+k+'_h.avif')]);const px=a.width;TX[k]={a:up(a,'SRGB8_ALPHA8'),n:up(n,'RGBA8'),h:up(h,'RGBA8'),hr:[0,top],w,top:top+.004,gz:0,px}}catch(e){if(__DEV__&&TEST)console.log('no relief',k)}}
  const T=.30,HD=.13,SHAPE=[T,HD,.045,.02],SIG=[.0050,.0019,.00036];
  // ---- live state
  let act=-1;const lamp={x:0,y:0,tx:0,ty:0};let L=[0,0,-1];const ptr={x:-1e4,y:-1e4,in:false};const spin={q:[0,0,0,1],w:[0,0,0],hold:false,k:0};const tilt={x:0,y:0,tx:0,ty:0};let over=-1;const turn={a:0,v:0};
  const rod={y:null,t:0,hover:-1};const lens=[0,1,2,3].map(()=>({x:0,y:0,vx:0,vy:0,h:0}));const blk=[0,1,2,3,4].map(()=>({x:0,y:0,vx:0,vy:0}));const post=[0,1,2].map(()=>({h:0,t:0}));
  const maps={};const calm=matchMedia('(prefers-reduced-motion:reduce)').matches;let intro=TEST||calm||scrollY>innerHeight*.5?1:0,nm={a:null,b:null,m:1,df:0};
  function lampL(){const px=lamp.x,py=lamp.y;const p=M?[-640+px*420,-830+py*330,1000]:[-886+px*560,-798+py*470,1000],l=Math.hypot(...p);L=[-p[0]/l,-p[1]/l,-p[2]/l]}
  // ---- poses
  const flat=qa(0,0,1,0);const tiltq=(ax,ay,deg,sp)=>qm(qa(ax,ay,0,deg*D),qa(0,0,1,sp));
  const pose=(x,y,z,r,q)=>({c:[x,y,z],R:r,q});const pmix=(a,b,t)=>t<=0?a:t>=1?b:{c:mix3(a.c,b.c,t),R:mix(a.R,b.R,t),q:slerp(a.q,b.q,t)};
  function inst(p,n=5,sep=0){const c=[],q=[];for(let i=0;i<4;i++){const ql=qm(p.q,qa(0,0,1,Math.PI/4+i*Math.PI/2)),o=rot(ql,[sep,0,-T/2]);c.push([p.c[0]+o[0]*p.R,p.c[1]+o[1]*p.R,p.c[2]+o[2]*p.R,p.R]);q.push(ql)}if(n>4){const ql=qm(p.q,qa(0,0,1,Math.PI/2-.10)),o=rot(ql,[.02,0,-T/2]);c.push([p.c[0]+o[0]*p.R,p.c[1]+o[1]*p.R,p.c[2]+o[2]*p.R,p.R]);q.push(ql)}return{c,q}}
  const OUT=[[.08,0],[.32,.27],[.32,-.27],[.62,.49],[.62,-.49],[.88,.42],[.88,-.42],[1.02,.12],[1.02,-.12]];
  function low(g){let m=1e9;g.c.forEach((c,i)=>{if(i<4)for(const o of OUT)for(const z of [0,T]){const p=rot(g.q[i],[o[0],o[1],z]);m=Math.min(m,c[2]+p[2]*c[3])}else for(let k=0;k<6;k++){const s=.03+.67*k/5,x=Math.sin(s)*1.92,y=1.92-Math.cos(s)*1.92,p=rot(g.q[i],[x,y,.075]);m=Math.min(m,c[2]+(p[2]-.055)*c[3])}});return m}
  const lift=(g,z)=>{const m=low(g);if(m<z)g.c.forEach(c=>c[2]+=z-m);return g};
  const vy=y=>y-SY-VH/2;let SY=0;
  // stone lapping: height of the cut
  const CUT0=.60,CR=.60,CZ=-.16,CUT1=CZ+.088*CR;
  function cutAt(p){const a=[0,.17,.34,.50,.66,.82],lv=[CUT0,.43,.30,.185,.085,-.01,CUT1];let c=CUT0;for(let i=0;i<6;i++)c+=(lv[i+1]-lv[i])*(.45*lin(p,a[i]+.02,a[i]+.165)+.55*ss(p,a[i]+.02,a[i]+.165));return c}
  // ---- scene as a function of scroll
  function scene(s){if(M)return sceneM(s);SY=s;const st={g:null,rel:[],blk:[],rod:null,roll:null,stone:null,flag:[1e5,1e5,1,1],fdir:[.906,.423],cag:[1,0,0],tx:null,dev:[0,1,0,0],ka:[.49,.57],gk:[.05,.20,.95],ga:[.40,.55,1.02],split:false};
    const V=sec.value,PR=sec.process,I=sec.industries,SV=sec.services,C=sec.cases,B=sec.blog,CO=sec.contact,F=sec.ft;
    const shade=(a0,a1,b0,b1)=>{const w=1500*u;const a=mix(w,-w,ss(s,a0,a1)),b=mix(w,-w,ss(s,b0,b1));return[a,b,130,.10]};
    // hero, manifesto, value
    if(s<V.t+1.35*VH&&an.hero){const h=an.hero;const H=pose(h.x,vy(h.y),80*v,258*v,tiltq(.7,-.7,16,.30));
      if(intro<1){const e=1-s5(intro,0,1);H.c[0]+=140*e*v;H.c[1]-=420*e*v;H.c[2]+=620*e*v;H.q=qm(qa(.7,-.7,0,-.9*e),qm(H.q,qa(0,0,1,-1.1*e)))}
      const A=sec.about;const k=(s-.2*VH)*.00115;const mx=mix(520,-512,s5(s,A.t+.42*VH,A.t+1.02*VH));const Mp=pose(mx*u,mix(10,-20,ss(s,A.t+.42*VH,A.t+1.02*VH))*v,46*v,206*v,tiltq(.8,.5,2.2,.5+k));
      const val=an.value;const W=pose(-512*u,vy(val.y)-20*v,150*v,168*v,tiltq(.6,.8,27,.9+k*.6));
      let p=pmix(H,Mp,s5(s,0,.95*VH));const e2=s5(s,V.t-.92*VH,V.t-.10*VH);p=pmix(p,W,e2);st.p=p;st.n=5;
      st.dev=[vy(0)*0+Mp.c[1]+40*v,330*v,vy(an.man.t-20),vy(an.man.b+20)];
      const w=ss(s,V.t-.62*VH,V.t-.16*VH),df=1-s5(s,V.t-.42*VH,V.t+.10*VH);if(w>0)st.tx={a:'value',b:'value',m:0,w,df:df*.55,x:val.x,y:vy(val.y),tw:val.w/.97,ph:1.3+s*.0011};
      st.flag=shade(V.t-.85*VH,V.t-.20*VH,V.t+.42*VH,V.t+1.02*VH);const sd=ss(s,V.t-.6*VH,V.t-.2*VH);st.cag=[mix(1,2.1,sd),mix(0,.12,sd),0]}
    if(an.stone0&&s<1.25*VH)st.stone={x:an.stone0.x,y:vy(an.stone0.y),U:142*v,rot:.6,cut:CUT0+.02,polish:0};
    // process: the stone is ground down to the clover, then the clover lifts out
    if(s>PR.t-1.1*VH&&s<I.t+I.h+.2*VH){const pin=clamp(s,PR.t,PR.t+PR.h-VH),p=lin(s,PR.t,PR.t+PR.h-VH),q=lin(s,PR.t-.35*VH,PR.t+PR.h-VH);const x=an.stone.x,y=pin-s,U=322*v,ro=.35+.55*q+turn.a;const c=cutAt(lin(p,0,.80));st.p6=p;
      if(y>-VH*1.1)st.stone={x,y,U,rot:ro,cut:c,polish:1};
      const lf=s5(p,.83,1);const zb=(CZ+.34)*U;let G=pose(x,y,zb+T/2*CR*U,CR*U,qa(0,0,1,ro));const face=(c+.34)*U;st.fz=face;st.set=c<.12&&lf<.06?1-lin(lf,.002,.05):0;st.n=5;
      if(c<CZ+(T+HD)*CR+.004&&y>-VH*1.2||lf>0){
        // journey over the four materials
        const s0=PR.t+PR.h-VH,ys=[0,1,2,3].map(i=>an['s'+i].y);const side=[520,-548,545,-520].map(k=>k*u);
        const aS=[3.75,6.54,10.03,12.82];let X=side[0],Y=-30*v,An=aS[0];for(let i=0;i<3;i++){const e=s5(s,mix(ys[i],ys[i+1],.18)-.5*VH,mix(ys[i],ys[i+1],.86)-.5*VH);X=mix(X,side[i+1],e);An=mix(An,aS[i+1],e)}An+=(s-s0-VH)*.00016+turn.a;Y+=-95*v*Math.sin(Math.PI*lin(s,ys[1]-.4*VH,ys[2]-.1*VH));
        const Tr=pose(X,Y,250*v,136*v,tiltq(.5,.8,19,An));const e=s5(s,s0+.05*VH,s0+.78*VH);const up=pose(x-20*u,y-10*v,(zb+T/2*CR*U)+mix(0,330*v,lf),CR*U*mix(1,.86,lf),qm(qa(.6,.8,0,.52*lf),qa(0,0,1,ro+.35*lf)));
        G=lf>0?pmix(up,Tr,e):G;if(lf>0)st.fz=face*(1-ss(s,s0,s0+.45*VH));st.p=G;st.t2=e;
        const land=[0,1,2,3].map(i=>s5(s,ys[i]-.98*VH,ys[i]-.56*VH));if(land[0]>0){st.split=true;st.land=land}
        st.out=s5(s,ys[3]-.5*VH,ys[3]+.35*VH)}
      }
    // materials
    ['paper','wool','card','bis'].forEach((k,i)=>{const a=an['s'+i];const y=vy(a.y);if(Math.abs(y)>VH*.5+a.h*.75||!TX[k])return;st.rel.push({k,x:a.x,y,U:a.w/2.0,rot:[-.035,.075,.045,-.10][i],i})});
    ['bag','key','box'].forEach((k,i)=>{const a=an['o'+i];const y=vy(a.y);if(Math.abs(y)>VH*.5+a.h*.8||!TX[k])return;const h=post[i].h;st.rel.push({k,x:a.x,y,U:a.w/[1.62,2.2,1.78][i]*(1+.02*h),rot:[.02,-.12,-.02][i]+(y/VH)*.10+h*[.09,-.11,.08][i],o:i})});
    // reading bar
    {const r=R.rows,rh=r.h/r.n;const y=vy(r.t);if(y<VH*.8&&y+r.h>-VH*.65&&rod.y!==null)st.rod={x:r.x+23.5*16*root_()-(1-s5(s,SV.t-.62*VH,SV.t-.02*VH))*1.05*VW,y:y+rh*(rod.y+.5),hl:23.6*16*root_(),r:rh*.5}}
    // blue roll and light writing
    if(s>C.t-1.05*VH&&s<C.t+C.h+.9*VH){const m=40*u,top=C.t+3.2*16*root_(),end=C.t+C.h-1.5*16*root_();const f=mix(.90,1.28,ss(s,C.t+.05*VH,C.t+.65*VH));let yc=clamp(s+VH*f,top+4,end);const left=(end-yc)/(end-top);const r=Math.sqrt(mix(34*34,82*82,left))*v;st.roll=[vy(yc),r,vy(top),VW/2-m];
      const n=5;let i=0,e=0;for(let k=0;k<n-1;k++){const y=an['c'+(k+1)].y;const t=s5(s,y-1.10*VH,y-.66*VH);if(t>0){i=k;e=t}}const a=an['c'+i],b=an['c'+Math.min(n-1,i+1)];const inn=ss(s,a.y-1.02*VH,a.y-.62*VH);const bump=Math.sin(Math.PI*e);
      const first=i===0&&e===0?1-s5(s,a.y-.86*VH,a.y-.46*VH):0;const sx=[1,-1,1,-1,1],px=k=>(sx[k]>0?505:-500)*u;
      const yv=k=>clamp(vy(an['c'+k].y),-.16*VH,.20*VH)-30*v;const Z=pose(mix(px(i),px(Math.min(n-1,i+1)),e),mix(yv(i),yv(Math.min(n-1,i+1)),e)-60*bump*v,mix(170,250,bump)*v,150*v,tiltq(mix(.6,-.5,(sx[i]>0?0:1)*(1-e)+(sx[Math.min(n-1,i+1)]>0?0:1)*e),.8,26,1.2+(s-C.t)*.0009));
      const ent=1-s5(s,C.t-.55*VH,C.t+.28*VH),ex=s5(s,C.t+C.h-.75*VH,C.t+C.h+.15*VH);Z.c[0]+=(ent*260+ex*380)*u;Z.c[1]-=(ent*1.05+ex*1.1)*VH;Z.c[2]+=(ent+ex)*620*v;Z.q=qm(qa(.5,-.8,0,(ent-ex)*.9),Z.q);
      if(ent<1&&ex<1){st.p=Z;st.n=5;st.split=false;st.set=0;st.fz=0;const tw=k=>an['c'+k].w/.97;const j=Math.min(n-1,i+1);st.tx={a:'c'+i,b:'c'+j,m:e,w:inn*(1-ss(s,C.t+C.h-.62*VH,C.t+C.h-.2*VH)),df:Math.max(first*.55,.42*bump),x:mix(a.x,b.x,e),y:mix(vy(a.y),vy(b.y),e),tw:mix(tw(i),tw(j),e),ph:.7+i+e*2.2}}
      st.gk=[.20,.26,.40];st.ga=[1.16,1.20,1.30];st.flag=shade(C.t-.72*VH,C.t+.06*VH,C.t+C.h-.78*VH,C.t+C.h-.10*VH);const sd=ss(s,C.t-.5*VH,C.t)*(1-ss(s,C.t+C.h-.6*VH,C.t+C.h));st.cag=[mix(1,1.9,sd),0,mix(0,.46,sd)]}
    // portraits
    for(let i=0;i<5;i++){const a=an['t'+i];if(!a)continue;const y=vy(a.y);if(Math.abs(y)>VH*.5+a.h)continue;const col=i<2?i:i-2;const e=1-eo(lin(s,a.y-(1.06-.05*col)*VH,a.y-(.60-.07*col)*VH));st.blk.push({i,x:a.x+blk[i].x+e*(520+120*col)*u,y:y+blk[i].y+e*30*v,w:a.w/2,h:a.h/2,H:(i<2?74:58)*v,rot:[-.012,.016,.014,-.018,.012][i]+e*.16+blk[i].x*.00016})}
    // contact: evening light, the visitor's name, and back into the stone
    if(s>CO.t-1.02*VH){const a=an.name,q=an.stone1;const in_=s5(s,CO.t-.80*VH,CO.t-.02*VH);const e=s5(s,CO.t+CO.h-1.22*VH,maxS()-4);const U=284*v,x=q.x,y=vy(q.y),zb=(CZ+.34)*U;
      if(y<VH)st.stone={x,y,U,rot:-.42+turn.a,cut:CUT1,polish:1};
      const N=pose(478*u,vy(CO.t)+300*u,160*v,150*v,tiltq(.6,.8,27,.5+(s-CO.t)*.0008));N.c[0]-=(1-in_)*300*u;N.c[1]-=(1-in_)*.9*VH;N.c[2]+=(1-in_)*700*v;
      const hv=pose(x,y,zb+T/2*CR*U+210*v*(1-ss(e,.55,1)),CR*U,qm(qa(.6,.8,0,.45*(1-ss(e,.5,.95))),qa(0,0,1,-.42+turn.a-1.2*(1-ss(e,.3,.97)))));
      st.p=pmix(N,hv,s5(e,0,.62));st.n=5;const face=(CUT1+.34)*U;st.fz=face*ss(e,.25,.6);{const off=210*v*(1-ss(e,.55,1));st.set=e>.6?1-lin(off,.4*v,15*v):0}
      st.flag=shade(CO.t-.70*VH,CO.t-.05*VH,CO.t+CO.h-.80*VH,CO.t+CO.h-.12*VH);const sd=ss(s,CO.t-.5*VH,CO.t)*(1-ss(s,CO.t+CO.h-.7*VH,CO.t+CO.h-.2*VH));st.cag=[mix(1,2.1,sd),mix(0,.12,sd),0];
      if(nm.b)st.tx={a:nm.a||nm.b,b:nm.b,m:nm.m,w:ss(in_,.55,.95)*(1-ss(e,0,.3)),df:Math.max(nm.df,.5*(1-s5(in_,.75,1))),x:a.x,y:vy(a.y),tw:a.w/.95,ph:.9}}
    return st}
  const root_=()=>parseFloat(getComputedStyle(root).fontSize)/16;
  // ---- the same story for an upright screen: the clover lives in empty places of the column and flies over text only between them
  function sceneM(s){SY=s;const st={g:null,rel:[],blk:[],rod:null,roll:null,stone:null,flag:[1e5,1e5,1,1],fdir:[.906,.423],cag:[1,0,0],tx:null,dev:[0,1,0,0],ka:[.49,.57],gk:[.05,.20,.95],ga:[.40,.55,1.02],split:false};
    const PR=sec.process,SV=sec.services,C=sec.cases,CO=sec.contact,F=sec.ft,rem=16*root_();const w0=600*m,shade=(a0,a1,b0,b1)=>[mix(w0,-w0,ss(s,a0,a1)),mix(w0,-w0,ss(s,b0,b1)),66*m,.10];const sl=(k,dx,dy=0)=>[an[k].x+dx*m,vy(an[k].y)+dy*m];
    // first screen, manifesto, the number
    const val=an.value,m1=an.m1.y,m2=an.m2.y;
    if(s<val.y+.9*VH){const h=an.hero,k=VW/390,R0=clamp(Math.min(h.w*.425,(h.h+2*k)/2.12),92*k,178*k),hy=vy(h.y)+Math.max(1.03*R0-.5*h.h,-.03*h.h);const H=pose(VW/2-R0*1.036-13*k,hy,34*k,R0,tiltq(.7,-.7,15,1.02));
      if(intro<1){const e=Math.sin(Math.PI*intro)*(1-intro);H.q=qm(qa(.8,-.6,0,-.34*e),qm(H.q,qa(0,0,1,-.30*e)));H.c[2]+=60*e*m}
      const Fp=pose(mix(92,-78,ss(s,an.man.t-.66*VH,an.man.b-.62*VH))*m,.150*VH,44*m,84*m,tiltq(.8,.5,13,1.9+s*.0021));
      const D1=pose(...sl('m1',-70),40*m,90*m,tiltq(.6,.8,15,2.6+(s-m1)*.0012)),D2=pose(...sl('m2',72,4),66*m,86*m,tiltq(.6,.8,24,4.0+(s-m2)*.0010));
      let p=pmix(H,Fp,s5(s,.02*VH,.60*VH));p=pmix(p,D1,s5(s,m1-1.0*VH,m1-.64*VH));p=pmix(p,D2,s5(s,m1-.10*VH,m1+.20*VH));st.p=p;st.n=5;
      st.dev=[p.c[1]-6*m,150*m,vy(an.man.t-12*m),vy(an.man.b+12*m)];
      const w=ss(s,val.y-1.02*VH,val.y-.68*VH),df=1-s5(s,val.y-.86*VH,val.y-.46*VH);if(w>0)st.tx={a:'value',b:'value',m:0,w,df:df*.55,x:val.x,y:vy(val.y),tw:val.w/.95,ph:1.3+s*.0016};
      st.flag=shade(val.y-1.25*VH,val.y-.66*VH,val.y-.24*VH,val.y+.20*VH);const sd=ss(s,val.y-1.0*VH,val.y-.6*VH);st.cag=[mix(1,2.1,sd),mix(0,.12,sd),0];
      const q=[H.c[0]+.55*R0,hy+.60*R0];if(s<h.y+VH*.8)st.stone={x:q[0],y:q[1],U:.46*R0,rot:.6,cut:CUT0+.02,polish:0}}
    // the stone is ground down to the clover, the clover lifts out and travels over the four materials
    const cy=[0,1,2,3].map(i=>an['s'+i].y-an['s'+i].h*.5);
    if(s>PR.t-1.05*VH&&s<cy[3]+1.1*VH){const A=an.stone,end=PR.t+PR.h-A.ph,pin=clamp(s,PR.t,end),p=lin(s,PR.t,end),q=lin(s,PR.t-.35*VH,end);const x=A.x,y=pin-s+A.off-VH/2,U=Math.min(A.w,A.h)*.5/1.10,ro=.35+.55*q+turn.a,c=cutAt(lin(p,0,.80));st.p6=p;
      if(y>-CH*.5-U*1.25)st.stone={x,y,U,rot:ro,cut:c,polish:1};
      const lf=s5(p,.83,1),zb=(CZ+.34)*U;let G=pose(x,y,zb+T/2*CR*U,CR*U,qa(0,0,1,ro));const face=(c+.34)*U;st.fz=face;st.set=c<.12&&lf<.06?1-lin(lf,.002,.05):0;st.n=5;
      if(c<CZ+(T+HD)*CR+.004||lf>0){const up=pose(x-6*m,y-6*m,(zb+T/2*CR*U)+mix(0,150*m,lf),CR*U*mix(1,.92,lf),qm(qa(.6,.8,0,.50*lf),qa(0,0,1,ro+.35*lf)));
        const D3=pose(...sl('m3',62,2),120*m,86*m,tiltq(.5,.8,18,2.75+(s-end)*.0010)),cor=i=>pose(an['s'+i].x+(i%2?-1:1)*an['s'+i].w*.375,cy[i]-SY-VH/2-10*m,118*m,[63,61,59,58][i]*m,tiltq(.5,.8,17,[3.75,2.5,3.75,2.5][i]+(s-cy[i])*.0007));
        const e=s5(s,end+.02*VH,end+.38*VH);if(lf>0){G=pmix(up,D3,e);G=pmix(G,cor(0),s5(s,cy[0]-.96*VH,cy[0]-.66*VH));for(let i=0;i<3;i++)G=pmix(G,cor(i+1),s5(s,cy[i]-.20*VH,cy[i+1]-.60*VH));st.fz=face*(1-ss(s,end,end+.24*VH))}
        st.p=G;st.t2=e;const land=cy.map(y0=>s5(s,y0-.64*VH,y0-.30*VH));if(land[0]>0){st.split=true;st.land=land}st.out=s5(s,cy[3]-.26*VH,cy[3]+.30*VH)}}
    ['paper','wool','card','bis'].forEach((k,i)=>{const a=an['s'+i];const y=vy(a.y);if(Math.abs(y)>CH*.5+a.h*.75||!TX[k])return;st.rel.push({k,x:a.x,y,U:a.w/2.0,rot:[-.035,.065,.045,-.08][i],i})});
    ['bag','key','box'].forEach((k,i)=>{const a=an['o'+i];const y=vy(a.y);if(Math.abs(y)>CH*.5+a.h*.9||!TX[k])return;const h=post[i].h;st.rel.push({k,x:a.x,y,U:Math.min(a.w/[1.62,2.2,1.78][i],a.h*.62),rot:[.02,-.12,-.02][i]+(y/VH)*.16,o:i})});
    // reading bar
    {const r=R.rows,rh=r.h/r.n,y=vy(r.t);if(y<CH*.6&&y+r.h>-CH*.6&&rod.y!==null)st.rod={x:-(1-s5(s,r.t-1.0*VH,r.t-.60*VH))*1.08*VW,y:y+rh*(rod.y+.5),hl:VW/2-9*m,r:rh*.5}}
    // blue roll and light writing
    if(s>C.t-1.2*VH&&s<C.t+C.h+.9*VH){const top=C.t+2.2*rem,end=C.t+C.h-1.2*rem,f=mix(.90,1.24,ss(s,C.t-.1*VH,C.t+.4*VH));const yc=clamp(s+VH*f,top+4,end),left=(end-yc)/(end-top),rr=Math.sqrt(mix(15*15,36*36,left))*m;st.roll=[vy(yc),rr,vy(top),VW/2-11*m];
      let i=0,e=0;for(let k=0;k<4;k++){const y=an['c'+(k+1)].y,t=s5(s,y-1.16*VH,y-.76*VH);if(t>0){i=k;e=t}}const j=Math.min(4,i+1),a=an['c'+i],b=an['c'+j],bump=Math.sin(Math.PI*e);const inn=ss(s,an.c0.y-1.02*VH,an.c0.y-.70*VH),first=i===0&&e===0?1-s5(s,an.c0.y-.88*VH,an.c0.y-.48*VH):0;
      const sx=k=>k%2?-1:1,px=k=>sx(k)*82*m,py=k=>vy(an['c'+k].y-an['c'+k].h*.5)-88*m;const Z=pose(mix(px(i),px(j),e),mix(py(i),py(j),e)-20*bump*m,mix(84,140,bump)*m,76*m,tiltq(mix(.6*sx(i),.6*sx(j),e),.8,24,[2.7,1.1,2.7,1.1,2.7][i]+([2.7,1.1,2.7,1.1,2.7][j]-[2.7,1.1,2.7,1.1,2.7][i])*e+(s-C.t)*.0005));
      const ent=1-s5(s,an.c0.y-1.32*VH,an.c0.y-.84*VH),ex=s5(s,an.c4.y+.02*VH,an.c4.y+.46*VH);Z.c[0]+=(ent*270-ex*330)*m;Z.c[1]-=ent*.10*VH;Z.c[2]+=(ent+ex)*160*m;Z.q=qm(qa(.5,-.8,0,(ent-ex)*.8),Z.q);
      if(ent<1&&ex<1){st.p=Z;st.n=5;st.split=false;st.set=0;st.fz=0;const tw=k=>an['c'+k].w/.95;st.tx={a:'c'+i,b:'c'+j,m:e,w:inn*(1-ss(s,an.c4.y+.02*VH,an.c4.y+.36*VH)),df:Math.max(first*.55,.42*bump),x:mix(a.x,b.x,e),y:mix(vy(a.y),vy(b.y),e),tw:mix(tw(i),tw(j),e),ph:.7+i+e*2.2}}
      st.gk=[.20,.26,.40];st.ga=[1.16,1.20,1.30];st.flag=shade(C.t-.85*VH,C.t-.10*VH,C.t+C.h-.85*VH,C.t+C.h-.20*VH);const sd=ss(s,C.t-.5*VH,C.t)*(1-ss(s,C.t+C.h-.6*VH,C.t+C.h));st.cag=[mix(1,1.9,sd),0,mix(0,.46,sd)]}
    // portraits come in from their own side
    for(let i=0;i<5;i++){const a=an['t'+i];if(!a)continue;const y=vy(a.y);if(Math.abs(y)>CH*.5+a.h)continue;const d=a.x<0?-1:1,e=1-eo(lin(s,a.y-1.10*VH,a.y-.62*VH));st.blk.push({i,x:a.x+blk[i].x+d*e*270*m,y:y+blk[i].y+e*24*m,w:a.w/2,h:a.h/2,H:34*m,rot:[-.016,.018,.014,-.018,.014][i]+d*e*.20+blk[i].x*.0005})}
    // evening light, the visitor's name, and back into the stone
    if(s>CO.t-1.02*VH){const a=an.name,q=an.stone1,U=Math.min(q.w,q.h)*.5/1.06,x=q.x,y=vy(q.y),zb=(CZ+.34)*U,y4=an.m4.y;const in_=s5(s,y4-1.16*VH,y4-.66*VH),e=s5(s,q.y-1.04*VH,Math.min(q.y-.40*VH,maxS()-6));
      if(y<CH*.5+U*1.3)st.stone={x,y,U,rot:-.42+turn.a,cut:CUT1,polish:1};
      const N=pose(...sl('m4',66),70*m,86*m,tiltq(.6,.8,24,2.3+(s-CO.t)*.0010));N.c[0]+=(1-in_)*260*m;N.c[1]-=(1-in_)*.16*VH;N.c[2]+=(1-in_)*220*m;
      const off=120*m*(1-ss(e,.52,1)),hv=pose(x+300*m*(1-s5(e,0,.56)),y-60*m*(1-s5(e,0,.56)),zb+T/2*CR*U+off,CR*U,qm(qa(.6,.8,0,.50*(1-ss(e,.45,.95))),qa(0,0,1,-.42+turn.a-1.5*(1-ss(e,.1,.97)))));
      st.p=e>0?hv:N;st.n=5;const face=(CUT1+.34)*U;st.fz=e>0?face*ss(e,.2,.5):0;st.set=e>.6?1-lin(off,.5*m,8*m):0;
      st.flag=shade(CO.t-.95*VH,CO.t-.28*VH,F.t-1.0*VH,F.t-.42*VH);const sd=ss(s,CO.t-.7*VH,CO.t-.2*VH)*(1-ss(s,F.t-1.0*VH,F.t-.6*VH));st.cag=[mix(1,2.1,sd),mix(0,.12,sd),0];
      if(nm.b&&e<=0)st.tx={a:nm.a||nm.b,b:nm.b,m:nm.m,w:ss(s,a.y-1.02*VH,a.y-.70*VH),df:Math.max(nm.df,.5*(1-s5(s,a.y-.90*VH,a.y-.52*VH))),x:a.x,y:vy(a.y),tw:a.w/.95,ph:.9+s*.0012}}
    return st}

  // glass instances for a state, with the hand's rotation applied
  function glass(st){if(!st.p)return null;const tw=Math.hypot(tilt.x,tilt.y);const p={c:[...st.p.c],R:st.p.R,q:qm(spin.q,tw>1e-4&&!st.set?qm(qa(-tilt.y/tw,tilt.x/tw,0,tw),st.p.q):st.p.q)};const a=2*Math.acos(clamp(Math.abs(spin.q[3]),0,1));if(a>.002)p.c[2]+=Math.min(1,a*1.4)*(st.stone&&st.fz>0?210:120)*v;let g=inst(p,st.n);
    if(!st.set&&(a>.002||tw>1e-4))lift(g,(st.fz||0)+3);
    if(st.split){const tops=[.075,.165,.185,.16];for(let i=0;i<4;i++){const e=st.land[i];if(e<=0)continue;const S_=an['s'+i],Us=S_.w/2,r=M?S_.w*[.333,.342,.325,.347][i]:[176,164,182,150][i]*v,l=lens[i];const ang=[-.5,2.5,-.35,2.2][i]+l.x*.0016;const q=qm(qa(.5,.8,0,.05*(1-e)),qa(0,0,1,ang));const at=[S_.x+[.46,-.34,.30,.36][i]*Us+l.x,vy(S_.y)+[.40,.34,.40,.36][i]*Us+l.y,tops[i]*Us+5*v+l.h*26*v];const o=rot(q,[.56,0,0]);const c=[at[0]-o[0]*r,at[1]-o[1]*r,at[2],r];const m=g.c[i];const arc=Math.sin(Math.PI*e)*70*v;g.c[i]=[mix(m[0],c[0],e),mix(m[1],c[1],e),mix(m[2],c[2],e)+arc,mix(m[3],c[3],e)];g.q[i]=slerp(g.q[i],q,e)}
      if(st.out>0&&g.c[4]){g.c[4][0]-=st.out*VW*.9;g.c[4][1]+=st.out*160*v}}
    return g}
  // ---- drawing
  const box=(x0,y0,x1,y1)=>{const w=gr.w,h=gr.h,a=Math.max(0,Math.floor((x0+VW/2)*DP)),b=Math.max(0,Math.floor((y0+CH/2)*DP)),c=Math.min(w,Math.ceil((x1+VW/2)*DP)),d=Math.min(h,Math.ceil((y1+CH/2)*DP));return c>a&&d>b?[a,b,c-a,d-b]:null};
  const sc=(b,rt)=>{gl.enable(gl.SCISSOR_TEST);const kx=rt.w/gr.w,ky=rt.h/gr.h;gl.scissor(Math.floor(b[0]*kx),Math.floor(b[1]*ky),Math.ceil(b[2]*kx)+1,Math.ceil(b[3]*ky)+1)};
  const persp=(x,z)=>x*CAM/(CAM-Math.min(z,CAM*.83));
  function gbox(g,ids){let a=1e9,b=1e9,c=-1e9,d=-1e9;for(const i of ids){const o=i<4?rot(g.q[i],[.55,0,.18]):rot(g.q[i],[.62,.2,.07]),r=.74*g.c[i][3],z=g.c[i][2]+o[2]*g.c[i][3],x=g.c[i][0]+o[0]*g.c[i][3],y=g.c[i][1]+o[1]*g.c[i][3],k=CAM/(CAM-Math.min(z,CAM*.83));a=Math.min(a,(x-r)*k);b=Math.min(b,(y-r)*k);c=Math.max(c,(x+r)*k);d=Math.max(d,(y+r)*k)}return[a-3,b-3,c+3,d+3]}
  const lin3=h=>{const n=parseInt(h,16);return[16,8,0].map(s=>{const x=((n>>s)&255)/255;return x<.04045?x/12.92:((x+.055)/1.055)**2.4})};
  const COL={base:lin3('e6eaee'),i0:lin3('0a0f1e'),i1:lin3('1d4fd7'),i2:lin3('4c566c'),blue:lin3('1e52dc'),j0:lin3('ffffff'),j1:lin3('c3d4ff'),j2:lin3('dbe5ff')};
  let ph=null,ph0=null,ph1=null;const lut=new Float32Array(512*4);let lutT=null;
  function hf(t,r,cut,soft=0){return{uA:t.a,uN:t.n,uH:t.h,uR:[r.x,r.y,r.U,t.gz],uRr:[Math.cos(r.rot),Math.sin(r.rot),t.w,t.top],uHr:t.hr,uLod:Math.max(0,Math.log2(t.px/t.w/(r.U*DP)))+soft,uTop:cut===undefined?9:cut}}
  let PF=null,pf0=0;const shf={get f(){return sh.f},u8:1};const tick=(n,rt)=>{if(!PF)return;const b=new Float32Array(4);if(rt){gl.bindFramebuffer(gl.FRAMEBUFFER,rt.f);if(rt.u8)gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,new Uint8Array(4));else gl.readPixels(0,0,1,1,gl.RGBA,gl.FLOAT,b)}gl.finish();const t=performance.now();PF[n]=(PF[n]||0)+t-pf0;pf0=t};
  let BARE=0;
  function draw(st,j){if(PF){tick('x');}const page=[VW,CH,0,0],vp=[gr.w,gr.h],cam=[0,0,CAM];const g=st.G;const lit={uKA:st.ka,uFlag:st.flag,uFdir:st.fdir,uL:L,uGk:st.gk,uGa:st.ga};const fz=st.fz||0;
    const p20=a=>{while(a.length<20)a.push(0);return a};const Gc=g&&p20(g.c.flat()),Gq=g&&p20(g.q.flat());const gu=(ids,z)=>({uLA:TX.LA,uLB:TX.LB,uLC:TX.LC,uEnv:TX.env,uShape:SHAPE,uIc:Gc,uIq:Gq,uNI:g.c.length,uMask:ids.reduce((a,i)=>a|1<<i,0),uSig:SIG.map(x=>x/v),uEnvR:[1,0,.75,0],uFz:z});
    const groups=!g?[]:st.split?[...g.c.map((_,i)=>i).filter(i=>i<4&&st.land[i]>.0).map(i=>[i]),g.c.map((_,i)=>i).filter(i=>i>3||!(st.land[i]>.0))]:[g.c.map((_,i)=>i)];
    // shadows
    K.to(s2);gl.disable(gl.SCISSOR_TEST);gl.disable(gl.BLEND);gl.clearColor(1,1,1,1);gl.clear(gl.COLOR_BUFFER_BIT);gl.enable(gl.BLEND);gl.blendFunc(gl.DST_COLOR,gl.ZERO);let any=false;
    const reach=(x,y,r,z)=>box(x-r-30,y-r-30,x+r+z*1.7+60,y+r+z*1.6+60);
    for(const r of st.rel){const t=TX[r.k];const b=reach(r.x,r.y,t.w*r.U*.55,t.top*r.U);if(!b)continue;any=true;sc(b,s2);K.use(P.hsh,{...hf(t,r,undefined,1.6),uPg:[VW,CH],uRes:[s2.w,s2.h],uL:L});K.tri()}
    if(st.stone&&TX.stone){const r=st.stone,b=reach(r.x,r.y,1.15*r.U,.95*r.U);if(b){any=true;sc(b,s2);K.use(P.hsh,{...hf(TX.stone,r,r.cut,1.6),uPg:[VW,CH],uRes:[s2.w,s2.h],uL:L});K.tri()}}
    for(const r of st.blk){const b=reach(r.x,r.y,Math.max(r.w,r.h)*1.1,r.H);if(!b)continue;any=true;sc(b,s2);K.use(P.bsh,{uPg:[VW,CH],uRes:[s2.w,s2.h],uL:L,uB:[r.x,r.y,r.w,r.h],uBr:[Math.cos(r.rot),Math.sin(r.rot),r.H,13*v]});K.tri()}
    gl.disable(gl.SCISSOR_TEST);gl.disable(gl.BLEND);if(any){K.to(sb);K.use(P.bl4,{uT:s2,uS:[.75,0]});K.tri();K.to(s2);K.use(P.bl4,{uT:sb,uS:[0,.75]});K.tri()}
    K.to(sh);gl.clearColor(1,1,1,1);gl.clear(gl.COLOR_BUFFER_BIT);
    if(g){if(!TX.ol)TX.ol=K.tex(56,1,'RGBA32F','RGBA','FLOAT',OUTL,{near:1});gl.enable(gl.BLEND);gl.blendEquation(gl.MIN);gl.blendFunc(gl.ONE,gl.ONE);const U={uOl:TX.ol,uIc:Gc,uIq:Gq,uL:L,uPg:[VW,CH],uFz:fz};
      K.use(P.sha,{...U,uM:0});gl.drawArraysInstanced(gl.TRIANGLES,0,504,32);K.use(P.sha,{...U,uM:1});gl.drawArraysInstanced(gl.TRIANGLES,0,504,4);if(g.c.length>4&&!(st.set>.5)){K.use(P.sha,{...U,uM:2});gl.drawArrays(gl.TRIANGLES,0,288)}gl.blendEquation(gl.FUNC_ADD);gl.disable(gl.BLEND)}
    tick('shadow',shf);
    // photons
    let glow=0;    K.to(ca);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);
    if(g&&TX.S&&!(st.set>.5)){const tx=st.tx&&maps[st.tx.a]&&maps[st.tx.b]&&st.tx.w>.001?st.tx:null;const lt=!tx&&st.stone&&st.stone.polish&&fz>1;const pw=tx?GW:lt?LW:NW,ph_=tx?GH:lt?LH:NH,pr=tx?ph:lt?ph1:ph0,S0=tx?TX.S:lt?TX.S1:TX.S0;const el=-L[2];const N=pw*ph_;K.to(pr);K.use(P.pho,{...gu(g.c.map((_,i)=>i),fz),uL:L,uS:S0,uTa:tx?maps[tx.a]:S0,uTb:tx?maps[tx.b]:S0,uGl:2.24*2.24*.56/N/el,uTx:tx?[tx.x,tx.y,tx.tw,tx.w]:[0,0,1,0],uTy:tx?[tx.m,tx.df,tx.ph,70*v]:[0,0,0,0],uTz:[.36/N,1],uPj:[j[0]*2.24/pw,j[1]*2.24/ph_]});K.tri();tick('photon',pr);
      K.to(ca);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE);const q9=v*v;K.use(P.spl,{uP:pr.ts[0],uD:pr.ts[1],uMap:[2/VW,2/CH,0,0],uMax:tx?24:14,uK:CS*CS,uW:tx?tx.w:0,uCull:[(tx?150:lt?330:190)*q9,(tx&&tx.w>.02&&tx.w<.99?170:lt?150:120)*v,tx&&tx.w>.02&&!st.split?1:0]});gl.uniform2i(P.spl.u.uN.l,pw,ph_);gl.drawArraysInstanced(gl.TRIANGLES,0,(pw-1)*(ph_-1)*6,3);gl.disable(gl.BLEND);
      K.to(cb);K.use(P.blu,{uT:ca,uS:[.8,0]});K.tri();K.to(ca);K.use(P.blu,{uT:cb,uS:[0,.8]});K.tri();if(tx){K.to(g1);K.use(P.dwn,{uT:ca});K.tri();for(const r of [1,2.2,3.6]){K.to(g2);K.use(P.blu,{uT:g1,uS:[r,0]});K.tri();K.to(g1);K.use(P.blu,{uT:g2,uS:[0,r]});K.tri()}glow=.14*tx.w}}
    tick('splat',g&&TX.S?ca:null);
    // table with print
    const ro=st.rod;let rl=null;if(ro){rl=rodLut(L,ro.r,lut);if(!lutT)lutT=K.tex(512,1,'RGBA16F','RGBA','FLOAT',lut);else{gl.bindTexture(gl.TEXTURE_2D,lutT.t);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,512,1,gl.RGBA,gl.FLOAT,lut)}}
    const gu0={...lit,uSh:sh,uS2:s2,uCa:ca,uVp:vp,uPage:page,uCam:cam,uBase:COL.base,uI0:COL.i0,uI1:COL.i1,uI2:COL.i2,uBlue:COL.blue,uJ0:COL.j0,uJ1:COL.j1,uJ2:COL.j2,uGw:g1,uCaG:[...st.cag,glow],uRoll:st.roll||[0,0,0,0],uDev:st.dev,uRod:ro?[ro.x,ro.y,ro.hl,ro.r]:[0,0,0,0],uRodL:rl?[rl.y0,rl.len]:[0,1],uRodC:lutT||TX.ag};
    K.to(gr);gl.enable(gl.SCISSOR_TEST);const TH=ink.TH,sy=SY-MG,k0=Math.floor(sy/TH),k1=Math.floor((sy+CH-.01)/TH);for(let k=k0;k<=k1;k++){const y0=IQ>1?(k*TH-sy)*DP:Math.round((k*TH-sy)*DP),a=Math.max(0,Math.ceil(y0-.5)),b=Math.min(gr.h,IQ>1?Math.ceil(y0+TH*DP-.5):y0+Math.round(TH*DP));if(b<=a)continue;gl.scissor(0,a,gr.w,b-a);const t=ink.get(k);K.use(P.gro,{...gu0,uInk:t.tex,uInkR:[y0,__DEV__&&BARE?0:1,0,IQ]});K.tri()}
    tick('ground',gr);
    // things lying on it
    gl.enable(gl.BLEND);gl.blendFuncSeparate(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ZERO,gl.ONE);
    for(const r of st.rel){const t=TX[r.k],e=t.w*r.U*.72+30;const b=box(r.x-e,r.y-e,r.x+e,r.y+e);if(!b)continue;sc(b,gr);K.use(P.rel,{...lit,...hf(t,r),uSh:sh,uCa:ca,uEnv:TX.env,uVp:vp,uPage:page,uCam:cam,uJ:j,uEG:.75,uTv:[1,0]});K.tri()}
    if(st.stone&&TX.stone){const r=st.stone,e=1.22*r.U+40;const b=box(r.x-e,r.y-e,r.x+e,r.y+e);if(b){sc(b,gr);K.use(P.sto,{...lit,...hf(TX.stone,r),uSh:sh,uCa:ca,uEnv:TX.env,uLA:TX.LA,uAg:TX.ag,uVp:vp,uPage:page,uCam:cam,uJ:j,uEG:.75,uShape:SHAPE,uSf:[.088+(L[0]/L[2]+.886)*.11,-.060+(L[1]/L[2]+.798)*.11,.050,.082],uCut:[r.cut,CR,CZ,r.polish]});K.tri()}}
    gl.disable(gl.BLEND);gl.disable(gl.SCISSOR_TEST);
    tick('relief',gr);gl.bindFramebuffer(gl.READ_FRAMEBUFFER,gr.f);gl.bindFramebuffer(gl.DRAW_FRAMEBUFFER,fr.f);gl.blitFramebuffer(0,0,gr.w,gr.h,0,0,gr.w,gr.h,gl.COLOR_BUFFER_BIT,gl.NEAREST);K.to(fr);
    if(ro){const e=box(persp(ro.x-ro.hl-4,ro.r),persp(ro.y-ro.r-3,ro.r)-4,persp(ro.x+ro.hl+4,ro.r),persp(ro.y+ro.r+3,ro.r)+4);if(e){sc(e,fr);K.use(P.rod,{uG:gr,uEnv:TX.env,uVp:vp,uPage:page,uCam:cam,uJ:j,uRod:[ro.x,ro.y,ro.hl,ro.r],uEG:.75});K.tri()}}
    for(const r of st.blk){const t=TX['p'+r.i];if(!t)continue;const e=Math.max(r.w,r.h)*1.25+20;const b=box(r.x-e,r.y-e,r.x+e,r.y+e);if(!b)continue;sc(b,fr);const pi_=Math.min(r.w,r.h)*.135,pw=t.w/t.h,bw=(r.w-pi_)/(r.h-pi_);let cr=[0,0,1,1];if(pw>bw){const f=bw/pw/2;cr=[.5-f,0,.5+f,1]}else{const f=pw/bw;cr=[0,0,1,f]}K.use(P.blk,{uG:gr,uEnv:TX.env,uPh:t,uSh:sh,uCa:ca,uVp:vp,uPage:page,uCam:cam,uJ:j,uB:[r.x,r.y,r.w,r.h],uBr:[Math.cos(r.rot),Math.sin(r.rot),r.H,13*v],uCrop:cr,uIn:Math.min(r.w,r.h)*.135,uEG:.75,uKA:[st.ka[0]*1,st.ka[1]],uL:L});K.tri()}
    tick('rodblk',fr);const tops=[.075,.165,.185,.16];
    for(const ids of groups){if(!ids.length)continue;const b0=gbox(g,ids),b=box(...b0);if(!b)continue;sc(b,fr);const one=st.split&&ids.length===1&&ids[0]<4;const z=one?tops[ids[0]]*an['s'+ids[0]].w/2*st.land[ids[0]]:fz;const sA=st.ka[1]+st.ka[0]*.6;K.use(P.vie,{...gu(ids,z),uG:gr,uVp:vp,uPage:page,uCam:cam,uJ:j,uFrost:[.86*sA,.90*sA,.95*sA],uSet:[st.stone?st.stone.x:0,st.stone?st.stone.y:0,st.stone?st.stone.U:1,st.set||0],uL:L,uKA:st.ka});K.tri()}
    gl.disable(gl.SCISSOR_TEST);tick('glass',fr)}
  function present(t){K.to(null);if(t.w!==cv.width)K.use(P.prl,{uT:t,uRes:[cv.width,cv.height]});else K.use(P.pre,{uT:t,uN1:1});K.tri()}
  // a moving frame: on a machine that cannot keep up it is drawn smaller, the resting picture is always full size
  function moving(st){if(!lv){draw(st,[0,0]);present(fr);return}const q=LV[lv],w=Math.round(VW*DP*q),h=Math.round(CH*DP*q);if(!lo||lo.gr.w!==w){if(lo){lo.gr.free();lo.fr.free()}lo={gr:K.rt(w,h),fr:K.rt(w,h)}}const o=[DP,gr,fr];DP*=q;gr=lo.gr;fr=lo.fr;IQ=1/q;draw(st,[0,0]);present(fr);[DP,gr,fr]=o;IQ=1}
  // frame pacing: raises or lowers the size of moving frames
  const pace={d:[],ok:0,wait:3,base:16.7,seen:[],hold:__DEV__&&Q.has('fix')?1e9:0,test:null,log:[]};
  function pacing(dt,cont){if(dt>2&&dt<250){pace.seen.push(dt);if(pace.seen.length>90)pace.seen.shift();if(pace.seen.length>=12){const a=[...pace.seen].sort((x,y)=>x-y);pace.base=clamp(a[Math.floor(a.length*.15)],6.5,17.5)}}
    if(!cont){pace.d.length=0;return}pace.d.push(dt);if(pace.d.length<12)return;const a=pace.d.reduce((x,y)=>x+y,0)/pace.d.length;pace.d.length=0;if(__DEV__)pace.log.push(lv);
    // a smaller frame that is not faster is not worth it: something else is holding the machine
    if(pace.test){const q=pace.test;q.s+=a;if(++q.n<2)return;pace.test=null;if(q.s/q.n>q.a*.87){lv=q.from;pace.hold=60;return}}
    if(pace.hold>0){pace.hold--;return}
    if(a>Math.max(pace.base*1.55,12.5)){if(lv<2){if(pace.ok<0)pace.wait=Math.min(40,pace.wait*2);pace.test={from:lv,a,s:0,n:0};lv++}pace.ok=0}else if(lv&&a<pace.base*1.18){if(++pace.ok>=pace.wait){lv--;pace.ok=-3}}else if(pace.ok>0)pace.ok=0}
  let acc=0;const J=i=>[((i*.7548776662+.5)%1)-.5,((i*.5698402910+.5)%1)-.5];
  function still(st){draw(st,J(acc));K.to(ac);if(acc===0)gl.disable(gl.BLEND);else{gl.enable(gl.BLEND);gl.blendColor(0,0,0,1/(acc+1));gl.blendFunc(gl.CONSTANT_ALPHA,gl.ONE_MINUS_CONSTANT_ALPHA)}K.use(P.cop,{uT:fr});K.tri();gl.disable(gl.BLEND);acc++}
  // ---- interaction
  const ray=(px,py)=>{const x=px-VW/2,y=py-VH/2,l=Math.hypot(x,y,CAM);return[x/l,y/l,-CAM/l]};
  function hitGlass(px,py){const g=ST&&ST.G;if(!g)return -1;const d=ray(px,py);let best=-1,bz=-1e9;g.c.forEach((c,i)=>{if(i>3)return;const o=rot(qc(g.q[i]),[-c[0],-c[1],CAM-c[2]]),e=rot(qc(g.q[i]),d);const t=(.18*c[3]-o[2])/e[2];const x=(o[0]+e[0]*t)/c[3],y=(o[1]+e[1]*t)/c[3];if(((x-.53)/.55)**2+(y/.56)**2<1&&c[2]>bz){best=i;bz=c[2]}});return best}
  const hitBlk=(px,py)=>{if(!ST)return -1;for(const r of ST.blk){const x=px-VW/2,y=py-VH/2;if(Math.abs(x-r.x)<r.w*1.03&&Math.abs(y-r.y)<r.h*1.03)return r.i}return -1};
  const hitStone=(px,py)=>{const r=ST&&ST.stone;return r&&r.polish&&Math.hypot(px-VW/2-r.x,py-VH/2-r.y)<r.U*1.03};
  let drag=null,ST=null;const uiEl=e=>e.target.closest&&e.target.closest('a,button,input,select,textarea,label,form');
  // a finger scrolls the page as usual; a sideways move that starts on glass, stone or a portrait takes that object
  let cand=null;
  addEventListener('pointermove',e=>{if(!VW||!VH)return;const tc=e.pointerType==='touch';
    if(tc){if(cand&&!drag&&e.pointerId===cand.id){const dx=Math.abs(e.clientX-cand.x),dy=Math.abs(e.clientY-cand.y);if(dx>7&&dx>dy)grab(cand.k,e);else if(dy>10)cand=null}if(!drag)return}
    else{ptr.x=e.clientX;ptr.y=e.clientY;if(!M||e.pointerType==='mouse'){lamp.tx=clamp((e.clientX/VW-.5)*2,-1,1);lamp.ty=clamp((e.clientY/VH-.5)*2,-1,1)}}
    if(drag){const dx=e.clientX-drag.x,dy=e.clientY-drag.y;drag.x=e.clientX;drag.y=e.clientY;const now=performance.now(),dt=Math.max(4,now-drag.t);drag.t=now;
      if(drag.k==='spin'){const a=[-dy*.0072,dx*.0072,0];const w=Math.hypot(a[0],a[1]);if(w>1e-5){spin.q=norm(qm(qa(a[0]/w,a[1]/w,0,w),spin.q));spin.w=[a[0]/dt*1000,a[1]/dt*1000,0]}}
      else if(drag.k==='turn'){const r=ST.stone,X=e.clientX-VW/2-(r?r.x:0),Y=e.clientY-VH/2-(r?r.y:0),l2=Math.max(X*X+Y*Y,4000);const da=(X*dy-Y*dx)/l2;turn.a+=da;turn.v=da/dt*1000}
      else{const o=drag.o;o.x+=dx;o.y+=dy;o.vx=dx/dt*1000;o.vy=dy/dt*1000;if(drag.k==='lens')clampLens(drag.i)}}
    else hover(e);kick()},{passive:true});
  const norm=q=>{const l=Math.hypot(...q);return q.map(x=>x/l)};
  const clampLens=i=>{const a=an['s'+i],l=lens[i],m=a.w*.46;l.x=clamp(l.x,-m,m);l.y=clamp(l.y,-m,m)};
  function hover(e){const ui=uiEl(e);const g=ui?-1:hitGlass(e.clientX,e.clientY),b=ui||g>=0?-1:hitBlk(e.clientX,e.clientY);root.style.cursor=g>=0&&!(ST&&ST.set>0)||b>=0||!ui&&hitStone(e.clientX,e.clientY)?'grab':'';over=g;if(g>=0&&ST&&ST.p&&!ST.split){const p=ST.p,k=CAM/(CAM-p.c[2]);tilt.tx=clamp((e.clientX-VW/2-p.c[0]*k)/(p.R*k),-1,1)*.11;tilt.ty=clamp((e.clientY-VH/2-p.c[1]*k)/(p.R*k),-1,1)*.11}else tilt.tx=tilt.ty=0;
    const po=e.target.closest&&e.target.closest('.po');post.forEach((p,i)=>p.t=po&&po.classList.contains('p'+(i+1))?1:0)}
  const grab=(k,e)=>{if(k.k==='turn')turn.v=0;drag={...k,x:e.clientX,y:e.clientY,t:performance.now()};spin.hold=k.k==='spin';root.style.cursor='grabbing';document.body.style.userSelect='none';kick()};
  addEventListener('pointerdown',e=>{if(e.button||uiEl(e))return;const g=hitGlass(e.clientX,e.clientY);let k=null;if(g>=0){if(ST.split&&ST.land[g]>.9)k={k:'lens',i:g,o:lens[g]};else if(!(ST.set>0))k={k:'spin'}}else{const b=hitBlk(e.clientX,e.clientY);if(b>=0)k={k:'blk',o:blk[b]}}
    if(!k&&hitStone(e.clientX,e.clientY))k={k:'turn'};
    if(!k)return;if(e.pointerType==='touch'){cand={k,id:e.pointerId,x:e.clientX,y:e.clientY};return}e.preventDefault();grab(k,e)});
  addEventListener('mousedown',e=>{if(drag)e.preventDefault()});
  // once a finger holds an object the page under it stays where it is
  addEventListener('touchmove',e=>{if(drag&&e.cancelable)e.preventDefault()},{passive:false});
  const end=()=>{cand=null;if(!drag)return;if(performance.now()-drag.t>90){spin.w=[0,0,0];turn.v=0;if(drag.o)drag.o.vx=drag.o.vy=0}spin.hold=false;spin.k=0;drag=null;root.style.cursor='';document.body.style.userSelect='';kick()};addEventListener('pointerup',end);addEventListener('pointercancel',end);addEventListener('blur',end);
  // services
  const sl=$('#sl');sl.addEventListener('pointerover',e=>{const b=e.target.closest('button');if(b){rod.hover=[...sl.children].indexOf(b.parentElement);kick()}},{signal});sl.addEventListener('pointerleave',()=>{rod.hover=-1;kick()},{signal});sl.addEventListener('focusin',e=>{const b=e.target.closest('button');if(b){rod.hover=[...sl.children].indexOf(b.parentElement);kick()}},{signal});sl.addEventListener('focusout',()=>{rod.hover=-1;kick()},{signal});
  // the name written with light
  let nt=0,busy=false,want=null;async function name(s){want=s;if(busy)return;busy=true;while(want!==null){const w=want;want=null;const rt=K.rt(GW,GH,'RGBA32F','RGBA','FLOAT',{near:1});await light.text(w,rt,{fill:.92,hfill:.60});if(nm.m<1&&nm.a){maps[nm.a].free&&0}const old=nm.b;const key='nm'+(++nt);maps[key]=rt;if(nm.a&&nm.a!==old&&maps[nm.a]){maps[nm.a].free();delete maps[nm.a]}nm={a:old,b:key,m:old?0:1,df:.0,t:0};kick()}busy=false}
  const fi=$('#fm [name=first]');fi.addEventListener('input',()=>name((fi.value.trim()||'CloverStone').slice(0,14)),{signal});
  // ---- step
  const near=(a,b,e=.002)=>Math.abs(a-b)<e;
  function step(dt){let live=false;
    if(glide){glide.t+=dt/glide.d;const t=clamp(glide.t),e=t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;setS(mix(glide.a,glide.b,e));cur=tgt=scrollY;if(t>=1)glide=null;live=true}
    else if(wheel){cur+=(tgt-cur)*(1-Math.exp(-dt*11));if(Math.abs(tgt-cur)<.3){cur=tgt;wheel=false}setS(cur);live=true}
    if(M&&!ptr.in){lamp.tx=Math.sin(scrollY/VH*1.15)*.6;lamp.ty=Math.cos(scrollY/VH*.85)*.45-.1}const k=1-Math.exp(-dt*6);if(!near(lamp.x,lamp.tx)||!near(lamp.y,lamp.ty)){lamp.x+=(lamp.tx-lamp.x)*k;lamp.y+=(lamp.ty-lamp.y)*k;live=true}lampL();{const h=1-Math.exp(-dt*7);if(!near(tilt.x,tilt.tx,.0006)||!near(tilt.y,tilt.ty,.0006)){tilt.x+=(tilt.tx-tilt.x)*h;tilt.y+=(tilt.ty-tilt.y)*h;live=true}}
    if(!spin.hold){const w=Math.hypot(...spin.w);if(w>.02){spin.q=norm(qm(qa(spin.w[0]/w,spin.w[1]/w,0,w*dt),spin.q));const f=Math.exp(-dt*2.1);spin.w=spin.w.map(x=>x*f);live=true}
      spin.k=Math.min(1,spin.k+dt*.9);const a=2*Math.acos(clamp(Math.abs(spin.q[3]),0,1));if(a>.0008){spin.q=slerp(spin.q,[0,0,0,1],1-Math.exp(-dt*3.4*spin.k*spin.k));live=true}else spin.q=[0,0,0,1]}else live=true;
    if(drag)live=true;else if(Math.abs(turn.v)>.01){turn.a+=turn.v*dt;turn.v*=Math.exp(-dt*1.9);live=true}else turn.v=0;
    for(const o of [...lens,...blk]){if(drag&&drag.o===o)continue;const w=Math.hypot(o.vx,o.vy);if(w>4){o.x+=o.vx*dt;o.y+=o.vy*dt;const f=Math.exp(-dt*5.5);o.vx*=f;o.vy*=f;live=true}else o.vx=o.vy=0}blk.forEach((b,i)=>{const X=M?(VW-an['t'+i].w)*.5+20*m:300*u,Y=M?90*m:230*v;if(Math.abs(b.x)>X){b.x=clamp(b.x,-X,X);b.vx=0}if(Math.abs(b.y)>Y){b.y=clamp(b.y,-Y,Y);b.vy=0}});lens.forEach((l,i)=>{clampLens(i);const t=drag&&drag.o===l?1:over===i&&ST&&ST.split?.32:0;if(!near(l.h,t,.004)){l.h+=(t-l.h)*(1-Math.exp(-dt*12));live=true}else l.h=t});
    post.forEach(p=>{if(!near(p.h,p.t,.003)){p.h+=(p.t-p.h)*(1-Math.exp(-dt*9));live=true}else p.h=p.t});
    {const r=R.rows,rh=r.h/r.n;const auto=clamp(Math.floor((scrollY+VH*(M?.36:.47)-r.t)/rh),0,r.n-1);const t=rod.hover>=0?rod.hover:auto;if(t!==act){act=t;show(t)}if(rod.y===null)rod.y=t;if(!near(rod.y,t,.0015)){rod.y+=(t-rod.y)*(1-Math.exp(-dt*11));live=true}else rod.y=t}
    if(nm.m<1){nm.t+=dt;nm.m=s5(nm.t,0,.62);nm.df=.30*Math.sin(Math.PI*nm.m);live=true}
    if(intro<1){intro=Math.min(1,intro+dt/1.9);live=true}
    return live}
  let lastS=-1,rafOn=false,pt=0,first=true;const phs=$$('#ph li');let phi=-1;
  function phases(st){const p=st.p6===undefined?-1:st.p6;const i=p<0?-1:Math.min(5,Math.floor(lin(p,0,.80)*6.0001));if(i!==phi){phi=i;phs.forEach((l,k)=>l.className=k<i?'d':k===i?'o':'')}}
  let wasMv=false;function frame(t){rafOn=false;const raw=t-pt;const dt=Math.min(.05,Math.max(.001,(t-pt)/1000));pt=t;const live=step(dt);const s=Math.round((M?clamp(scrollY,0,maxS()):scrollY)*DP)/DP;const mv=live||s!==lastS;lastS=s;
    pacing(raw,mv&&wasMv);wasMv=mv;if(mv){acc=0;ST=scene(s);ST.G=glass(ST);phases(ST);moving(ST);place(s);if(first){first=false;root.classList.add('gl');if(__DEV__&&RUNQ)window.__first=Math.round(performance.now())}}
    else if(acc<24){still(ST);if(acc>1)present(ac)}
    pre(s);if(mv||acc<24)kick();else idle()}
  // tiles just outside the window are printed ahead of time
  function pre(s){const k=Math.floor((s+VH+MG)/ink.TH)+1,j=Math.floor((s-MG)/ink.TH)-1;if(!ink.has(k))ink.get(k);else if(!ink.has(j))ink.get(j)}
  function idle(){}
  let RUN=null;kick=()=>{if(!rafOn&&ready){rafOn=true;requestAnimationFrame(t=>{if(!ready){rafOn=false;return}if(t-pt>60)pt=t-16;if(!__DEV__||!RUN)return frame(t);const a=performance.now(),y=scrollY;frame(t);RUN.push([performance.now()-a,y,t])})}};let ready=false;
  // ---- go
  try{await document.fonts.load('500 40px HG')}catch(e){}await document.fonts.ready;if(lost())throw 0;resize();lampL();
  ph=K.rt(GW,GH,'RGBA32F','RGBA','FLOAT',{near:1},2);ph0=K.rt(NW,NH,'RGBA32F','RGBA','FLOAT',{near:1},2);ph1=K.rt(LW,LH,'RGBA32F','RGBA','FLOAT',{near:1},2);
  await Promise.all([leaf(),env(),stone()]);
  const built=async n=>{while(!n.every(k=>P[k].done()))await new Promise(r=>setTimeout(r,12));if(lost())throw 0};await built(['pho','spl','blu','bl4','sha','hsh','gro','sto','vie','pre','cop','dwn']);
  if(__DEV__)window.__lose=(ms=800)=>{const x=gl.getExtension('WEBGL_lose_context');x.loseContext();setTimeout(()=>x.restoreContext(),ms)};
  if(__DEV__)window.__live=()=>({ST,raf:rafOn,acc,maps:Object.keys(maps),tx:Object.keys(TX),tilt,spin:spin.q,hs:$('#hd').className,rod,act,lens,blk,nm:{a:nm.a,b:nm.b,m:nm.m},lv,pace,dbg:[lamp,intro,turn,glide,wheel,tgt,cur,scrollY,lastS,post,spin.w,spin.k,DP]});
  if(__DEV__&&TEST){await Promise.all([relief('paper',2.24,.10),relief('wool',2.24,.14),relief('card',2.24,.225),relief('bis',2.24,.20),relief('bag',2.24,.12),relief('key',2.9,.17),relief('box',2.24,.50),photos()]);for(const [k,s] of jobs())await mapFor(k,s);await name(__DEV__&&Q.get('name')||'CloverStone');nm.m=1;
    window.__draw=(s,n=1,o={})=>{if(o.lx!==undefined){lamp.x=o.lx;lamp.y=o.ly||0}else if(M){lamp.x=Math.sin(s/VH*1.15)*.6;lamp.y=Math.cos(s/VH*.85)*.45-.1}lampL();if(o.rod!==undefined)rod.y=o.rod;else{const r=R.rows;rod.y=clamp(Math.floor((s+VH*(M?.36:.47)-r.t)/(r.h/r.n)),0,r.n-1)}show(Math.round(rod.y));if(o.q)spin.q=norm(o.q);if(o.intro!==undefined)intro=o.intro;acc=0;const t0=performance.now();ST=scene(s);place(s);BARE=o.bare||0;if(BARE>1){ST.p=null;ST.stone=null}ST.G=glass(ST);phases(ST);if(o.lv){lv=o.lv;moving(ST);lv=0}else{for(let i=0;i<n;i++)still(ST);present(ac)}gl.finish();const px=new Uint8Array(4);gl.readPixels(0,0,1,1,gl.RGBA,gl.UNSIGNED_BYTE,px);root.classList.add('gl');return{ms:Math.round(performance.now()-t0),err:gl.getError()}};window.__st=()=>ST;window.__prof=(s)=>{ST=scene(Math.round(s));ST.G=glass(ST);draw(ST,[0,0]);PF={};pf0=performance.now();draw(ST,[0,0]);const r=PF;PF=null;delete r.x;for(const k in r)r[k]=Math.round(r[k]);return r};window.__sec=()=>({sec,an,VH,max:maxS()});document.title='ready';if(__DEV__&&PERF)await perf();if(Q.has('grid')){const V=sec,out=[],w=cv.width,h=cv.height,px=new Uint8Array(w*h*4),GX=16,GY=9;for(const y of [0,V.about.t+.2*VH,V.value.t-.3*VH,V.value.t+.12*VH,V.process.t+1.2*VH,V.process.t+2.3*VH,V.process.t+3.05*VH,V.industries.t+.5*VH,V.industries.t+1.75*VH,V.cases.t+.42*VH,V.team.t+.4*VH,V.blog.t+.6*VH,V.contact.t+.3*VH,maxS()]){const r=__draw(Math.round(y),1);gl.bindFramebuffer(gl.FRAMEBUFFER,null);present(ac);gl.readPixels(0,0,w,h,gl.RGBA,gl.UNSIGNED_BYTE,px);let q='';for(let j=0;j<GY;j++)for(let i=0;i<GX;i++){let a=0,n=0;const x0=Math.floor(i*w/GX),x1=Math.floor((i+1)*w/GX),y0=Math.floor((GY-1-j)*h/GY),y1=Math.floor((GY-j)*h/GY);for(let yy=y0;yy<y1;yy+=7)for(let xx=x0;xx<x1;xx+=7){const o=(yy*w+xx)*4;a+=px[o]*.6+px[o+2]*.4;n++}q+='ABCDEFGHIJKLMNOPQRSTUVWXYZabcdefghijklmnopqrstuvwxyz0123456789+-'[Math.min(63,Math.round(a/n/4))]}out.push(q+(r.err||''))}document.title='GRID '+w+'x'+h+' '+out.join('.')+' end'}return}
  async function perf(){const out=[];const V=sec;const L_=[['hero',0],['val0',V.value.t-.35*VH],['val',V.value.t+.1*VH],['stone',V.process.t+.6*VH],['agate',V.process.t+2.2*VH],['lift',V.process.t+3*VH],['ind',V.industries.t+.9*VH],['case',V.cases.t+.4*VH],['team',V.team.t+.4*VH],['foot',maxS()]];if(M)L_.splice(0,99,['hero',0],['about',.75*VH],['val0',an.value.y-.72*VH],['val',an.value.y-.45*VH],['stone',V.process.t+.9*VH],['agate',V.process.t+2*VH],['lift',V.process.t+V.process.h-an.stone.ph],['m3',V.industries.t-.35*VH],['ind',an.s1.y-.5*VH],['hop',an.c1.y-.95*VH],['case',an.c1.y-.6*VH],['team',an.t1.y-.5*VH],['foot',maxS()]);
    for(const [n,s0] of L_){const m={};let best=1e9;const t1=performance.now();let c=0;while(performance.now()-t1<2200||c<14){c++;ST=scene(Math.round(s0));ST.G=glass(ST);PF={};tick('x',shf);pf0=performance.now();const t=performance.now();if(M&&Q.has('lv')){lv=+Q.get('lv');moving(ST)}else draw(ST,[0,0]);const a=performance.now()-t;best=Math.min(best,a);for(const k in PF)m[k]=Math.min(m[k]===undefined?1e9:m[k],PF[k]);PF=null;if(c%6===0)await new Promise(r=>setTimeout(r,0))}
      const sum=Object.entries(m).filter(([k])=>k!=='x').reduce((a,[k,q])=>a+q,0);out.push(n+' '+sum.toFixed(1)+'='+Object.entries(m).filter(([k,q])=>k!=='x'&&q>.15).map(([k,q])=>k.slice(0,2)+q.toFixed(1)).join('+'));document.title='... '+n}
    if(parent!==window)setTimeout(()=>parent.postMessage(document.title,'*'),50);document.title='PERF '+VW+'x'+VH+'@'+DP+' '+out.join(' ')+' end'}
  await mapFor('value','$750M+');
  if(lost())throw 0;ready=true;pt=performance.now();kick();
  function jobs(){return[['value','$750M+'],...window.__cases.map((c,i)=>['c'+i,c[0]])]}
  async function mapFor(k,s){const rt=K.rt(GW,GH,'RGBA32F','RGBA','FLOAT',{near:1});await light.text(s,rt);maps[k]=rt}
  async function photos(){for(let i=0;i<5;i++){try{const b=await img('t'+i+'.avif');TX['p'+i]=up(b,'SRGB8_ALPHA8',4)}catch(e){}}}
  const rest=async()=>{await new Promise(r=>window.requestIdleCallback?requestIdleCallback(r,{timeout:300}):setTimeout(r,16));if(lost())throw 0};
  for(const [k,t] of jobs().slice(1)){await rest();await mapFor(k,t)}
  await rest();await name('CloverStone');nm.m=1;
  for(const a of [['paper',2.24,.10],['wool',2.24,.14],['card',2.24,.225],['bis',2.24,.20]]){await rest();await relief(...a)}await photos();for(const a of [['bag',2.24,.12],['key',2.9,.17],['box',2.24,.50]]){await rest();await relief(...a)}
  await built(['rel','rod','blk','bsh','prl']);kick();
  // first use of every scene happens unseen, so nothing hitches while scrolling
  for(const [k,f] of [['process',2.6],['industries',.6],['services',.3],['cases',.4],['team',.5],['blog',.6],['contact',.3]]){await rest();if(!ready)return;const keep=ST,o=SY;const t=scene(Math.round(sec[k].t+f*VH));t.G=glass(t);if(k==='services'&&!t.rod&&rod.y===null)rod.y=0;draw(t,[0,0]);ST=keep;SY=o;acc=0;kick()}
  if(__DEV__&&RUNQ){await new Promise(r=>setTimeout(r,600));const q=(a,p)=>a[Math.min(a.length-1,Math.floor(a.length*p))];const res=[];for(const [a,b] of [[0,maxS()],[maxS(),0]]){RUN=[];const T=Math.abs(b-a)/2600;const t0=performance.now();await new Promise(done=>{const f=()=>{const k=clamp((performance.now()-t0)/1000/T);wheel=true;tgt=mix(a,b,k);cur=tgt;kick();k<1?requestAnimationFrame(f):done()};f()});const R0=RUN;RUN=null;const c=R0.map(r=>r[0]).sort((x,y)=>x-y),d=[];for(let i=1;i<R0.length;i++)d.push(R0[i][2]-R0[i-1][2]);d.sort((x,y)=>x-y);const w=[...R0].sort((x,y)=>y[0]-x[0]).slice(0,4).map(r=>r[0].toFixed(0)+'@'+Math.round(r[1]));res.push('n'+R0.length+' cpu '+q(c,.5).toFixed(1)+' p95 '+q(c,.95).toFixed(1)+' p99 '+q(c,.99).toFixed(1)+' worst '+w.join(' ')+' raf '+q(d,.5).toFixed(1)+' p95 '+q(d,.95).toFixed(1)+' p99 '+q(d,.99).toFixed(1)+' avg '+(d.reduce((x,y)=>x+y,0)/d.length).toFixed(1)+' lv '+pace.log.splice(0).join(''))}document.title='RUN first '+window.__first+' '+res.join(' BACK ')+' end'}
  let rz=0;addEventListener('resize',()=>{clearTimeout(rz);rz=setTimeout(()=>{if(flatOnly()){root.classList.remove('gl');root.classList.add('flat');return}if(root.classList.contains('gl')&&M&&small()&&root.clientWidth===VW&&Math.abs((lvhE.offsetHeight||innerHeight)-VH)<2)return;/* only the browser bars moved */root.classList.remove('flat');root.classList.add('gl');resize();lastS=-1;kick()},120)});
}
