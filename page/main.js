import Lenis from 'lenis';import {Film,env} from './film.js';import {bytes} from './reel.js';import {ui} from './ui.js';
if('scrollRestoration'in history)history.scrollRestoration='manual';const D=document.documentElement,$=q=>document.querySelector(q);
const lenis=new Lenis({lerp:matchMedia('(prefers-reduced-motion: reduce)').matches?1:.115,wheelMultiplier:1,anchors:false,autoRaf:false}),app={lenis};
const takes={};for(const e of document.querySelectorAll('script[data-take]'))takes[e.dataset.take]={meta:JSON.parse(e.textContent),get:()=>bytes($('#b-'+e.dataset.take).textContent.trim())};
try{app.film=new Film($('#film'),takes);D.classList.add('gl')}catch(e){console.warn(e);D.classList.add('nogl')}
let last=performance.now(),py=-1;const lay=app.lay=()=>{app.pre&&app.pre();if(app.film)app.film.layout();app.post&&app.post()};
ui(app);lay();let t=0;addEventListener('resize',()=>{clearTimeout(t);t=setTimeout(lay,60)});document.fonts.ready.then(lay);
function loop(now){requestAnimationFrame(loop);const dt=Math.min(.05,Math.max(0,(now-last)/1000));last=now;lenis.raf(now);const Y=lenis.isSmooth!==false&&lenis.animatedScroll!=null?Math.max(0,Math.min(lenis.limit,lenis.animatedScroll)):scrollY;app.tick&&app.tick(now,dt,Y);if(app.film&&!document.hidden)app.film.frame(now,dt,Y,Math.abs(Y-py)>.01);py=Y}
if(!window.__hold)requestAnimationFrame(loop);app.step=(now,dt=.016)=>{app.tick&&app.tick(now,dt,scrollY);app.film&&app.film.frame(now,dt,scrollY,true)};window.__v=app;
