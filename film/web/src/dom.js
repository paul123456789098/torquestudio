// the words that are set by the browser itself: moved by the same numbers as the picture, never by a clock of their own
import P from './paths.json'; import {T,cl,ss,mix,at_u} from './story.js'; import {paints} from './paint.js'; import {YEARS,GUESS} from './words.js';
const $=s=>document.querySelector(s);
export function dom(E,M,poke){ const root=document.documentElement, run=$('#run'), head=$('.head'), yrs=$('.years'), end=$('.end'), ask=$('.ask'), inp=$('#open'), num=$('.years b'), line=$('.years .l'); let vw=0,vh=0,top=0,ha=0,he=0,paint=null,last=new Map();
  const D={ vw:0,vh:0,top:0, scr:()=>scrollY/vh, go, jump, paint(){ paint=paints(E); poke(); }, async more(w){ await paint.more(w); poke(); }, frame, days, type, wake(){} };
  function size(){ const s=vh?scrollY/vh:0,keep=vh; const bar=$('.tqc-bar'); top=bar?bar.offsetHeight:0; root.style.setProperty('--tqc-h',top+'px'); vw=root.clientWidth; const all=innerHeight-top; vh=Math.min(all,Math.round(vw/1.16)); const off=Math.round((all-vh)/2); root.style.setProperty('--ft',(top+off)+'px'); root.style.setProperty('--fh',vh+'px'); root.style.setProperty('--v',vh/100+'px'); top+=off; D.vw=vw; D.vh=vh; D.top=top; ha=ask.offsetHeight; he=end.offsetHeight; T.sink=Math.max(.6,(he-ha-vh*.045)/vh); T.end=T.word+T.sink; run.style.height=(T.end*vh+innerHeight)+'px'; last.clear(); if(keep&&Math.abs(keep-vh)>1) scrollTo(0,s*vh); poke(); }
  addEventListener('resize',size); size(); document.fonts.ready.then(size);
  const put=(el,x,y,vis)=>{ const v=vis?`translate3d(${x.toFixed(2)}px,${y.toFixed(2)}px,0)`:''; if(last.get(el)===v) return; last.set(el,v); el.classList.toggle('off',!vis); if(vis) el.style.transform=v; };
  // days pass quickly at first look, then stay at the tenth year
  function days(s){ const p=cl((s-T.back+.1)/(T.years-T.back-.25)); return Math.round(1+3651*Math.pow(p,1.75)); }
  let dl=-1,yl=-1;
  function frame(s,st){
    put(head,0,-s*vh,s<.3);
    // ten years, counted over the water in front of the house: comes from below, leaves below
    { const v=s>T.back-.55&&s<T.years+.62,y=vh*(.34*(1-ss(T.back-.55,T.back+.02,s))+.40*ss(T.years+.02,T.years+.6,s)); if(v){ const d=days(s); if(d!==dl){ dl=d; num.textContent=d.toLocaleString('en-US').replace(',',' '); let i=0; YEARS.forEach((q,j)=>{ if(d>=q[0]) i=j; }); if(i!==yl){ yl=i; line.textContent=YEARS[i][1]; } } } put(yrs,0,y,v); }
    // the question under the word, and the address that follows it over the water
    { const v=s>T.dusk-.12,y0=vh-ha-vh*.045,in_=vh*.22*(1-ss(T.dusk-.1,T.dawn+.35,s)); put(end,0,mix(y0,vh-he,cl((s-T.word)/T.sink))+in_,v); }
    if(paint) paint(s,st,M); }
  // ---- the word on the wall: until somebody types, it types by itself
  let gi=0,gc=GUESS[0].length,gt=0,own=false; M.word=M.full=GUESS[0];
  inp.addEventListener('input',()=>{ own=true; M.full=null; M.word=inp.value; poke(); }); inp.addEventListener('focus',()=>{ if(!own){ own=true; M.full=null; M.word=''; } }); inp.addEventListener('blur',()=>{ if(!inp.value) own=false,gc=0,gt=0; }); ask.addEventListener('submit',e=>{ e.preventDefault(); inp.blur(); });
  function type(dt,s){ if(own||s<T.dawn-.1) return; gt+=dt; let w=GUESS[gi]; if(gc>=w.length&&gt>2.8&&s<T.word+.05){ gt=0; gi=(gi+1)%GUESS.length; gc=0; w=GUESS[gi]; } if(gc<w.length&&gt>.14){ gt=0; gc++; } M.full=w; M.word=w.slice(0,gc); }
  // ---- cuts: a jump goes through the light, as in the film
  const place=()=>({top:0,process:T.slit+.31*(T.well-T.slit),day:at_u(0),work:T.L0+.3,years:T.back+.12,contact:T.end}); let tm=0;
  function jump(to){ clearTimeout(tm); const t0=performance.now(),cut=()=>{ M.ahead=null; M.cut=1; tm=setTimeout(()=>{ scrollTo(0,to*vh+1); M.snap=1; tm=setTimeout(()=>{ M.cutt=0; M.cut=2; },70); },190); },see=()=>{ const w=M.look?M.look(to):true; if(w===true) cut(); else{ if(performance.now()-t0>40000) M.hurry=1; M.ahead=w.slice(0,4); poke(); tm=setTimeout(see,60); } }; see(); }
  function go(k){ const p=place()[k]; if(p!=null) jump(p); }
  document.addEventListener('click',e=>{ const a=e.target.closest('[data-go]'); if(a){ e.preventDefault(); go(a.dataset.go); } }); if(place()[location.hash.slice(1)]) setTimeout(()=>go(location.hash.slice(1)),60);
  end.addEventListener('focusin',()=>{ if(D.scr()<T.dusk) jump(T.dawn+.3); else if(document.activeElement!==inp&&D.scr()<T.end-.1) scrollTo({top:T.end*vh,behavior:'smooth'}); });
  return D; }
