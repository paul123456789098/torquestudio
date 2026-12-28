import Lenis from 'lenis';import {Film,env} from './film.js';import {bytes} from './reel.js';import {ui} from './ui.js';
if('scrollRestoration'in history)history.scrollRestoration='manual';const D=document.documentElement,$=q=>document.querySelector(q);
const lenis=new Lenis({lerp:matchMedia('(prefers-reduced-motion: reduce)').matches?1:.115,wheelMultiplier:1,anchors:false,autoRaf:false}),app={lenis};
const takes={};for(const e of document.querySelectorAll('script[data-take]'))takes[e.dataset.take]={meta:JSON.parse(e.textContent),get:()=>bytes($('#b-'+e.dataset.take).textContent.trim())};
// phones and browsers without the decoder get the same page on stills
const flag=v=>{try{if(v)sessionStorage.vera=v;return sessionStorage.vera}catch{return''}},can=async()=>{try{return(await VideoDecoder.isConfigSupported({codec:'av01.0.12M.10',codedWidth:2560,codedHeight:1440})).supported}catch{return false}};
const plain=matchMedia('(max-width:900px),(orientation:portrait) and (max-width:1200px)').matches||flag()==='plain'||!await can();
if(plain)D.classList.add('nogl');else try{app.film=new Film($('#film'),takes);D.classList.add('gl');app.film.r.dead=()=>{if(flag()!=='plain'){flag('plain');location.reload()}};$('#film').addEventListener('webglcontextlost',e=>e.preventDefault());$('#film').addEventListener('webglcontextrestored',()=>location.reload())}catch(e){console.warn(e);app.film=null;D.classList.add('nogl')}
let last=performance.now(),py=-1;const lay=app.lay=()=>{app.pre&&app.pre();if(app.film)app.film.layout();else{env.vw=innerWidth;env.vh=innerHeight;env.f=.94}app.post&&app.post()};
ui(app);lay();let t=0;addEventListener('resize',()=>{clearTimeout(t);t=setTimeout(lay,60)});document.fonts.ready.then(lay);
// where the lens travels with the page, the wheel comes to rest on a real frame: less than half a step, inside its own ease
let wheel=0,sn=1;lenis.on('virtual-scroll',()=>{wheel=performance.now();sn=0});const rest=now=>{if(sn||!app.film||now-wheel<90)return;sn=1;const T=lenis.targetScroll,K=app.film.frameAt(T);if(K!=null&&Math.abs(K-T)>.5)lenis.scrollTo(K,{lerp:.115})};
function loop(now){requestAnimationFrame(loop);const dt=Math.min(.05,Math.max(0,(now-last)/1000));last=now;rest(now);lenis.raf(now);const Y=lenis.isSmooth!==false&&lenis.animatedScroll!=null?Math.max(0,Math.min(lenis.limit,lenis.animatedScroll)):scrollY;app.tick&&app.tick(now,dt,Y);if(app.film&&!document.hidden)app.film.frame(now,dt,Y,Math.abs(Y-py)>.01);py=Y}
if(!window.__hold)requestAnimationFrame(loop);app.step=(now,dt=.016,moved=true)=>{app.tick&&app.tick(now,dt,scrollY);app.film&&(app.film.wake=1,app.film.frame(now,dt,scrollY,moved))};window.__v=app;
