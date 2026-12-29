// the words that are set by the browser itself: moved by the same numbers as the picture, never by a clock of their own
import P from './paths.json'; import {T,cl,ss,mix,at_u,LEDGE} from './story.js'; import {paints} from './paint.js'; import {YEARS,GUESS} from './words.js';
const AS=1512/827, $=s=>document.querySelector(s);
export function dom(E,M,poke){ const root=document.documentElement, run=$('#run'), head=$('.head'), card=$('.card'), sky=$('.sky'), corn=$('.corn'), end=$('.end'), inp=$('#open'), num=$('.corn b'), line=$('.corn .l'), cv=$('#film'); let vw=0,vh=0,top=0,hb=0,hs=0,ow=null,paint=null,last=new Map();
  const D={ vw:0,vh:0,top:0, scr:()=>scrollY/vh, go, jump, paint(){ paint=paints(E); poke(); }, async more(w){ await paint.more(w); poke(); }, frame, days, type, wake(){} };
  function size(){ const s=vh?scrollY/vh:0,keep=vh; const bar=$('.tqc-bar'); top=bar?bar.offsetHeight:0; root.style.setProperty('--tqc-h',top+'px'); vw=root.clientWidth; const all=innerHeight-top; vh=Math.min(all,Math.round(vw/1.16)); const off=Math.round((all-vh)/2); root.style.setProperty('--ft',(top+off)+'px'); root.style.setProperty('--fh',vh+'px'); root.style.setProperty('--v',vh/100+'px'); top+=off; D.vw=vw; D.vh=vh; D.top=top; const as=vw/vh,f0=P.hall.p[0][6],f=f0*Math.min(1,as/AS),sh=P.hall.p[0][7],half=f/as*2.4; M.drop=3.3+2*f0*sh*2.4+half-LEDGE.top; D.ppm=vw/(2*f*2.4); T.sink=M.drop*D.ppm/vh; T.end=T.word+T.sink; run.style.height=(T.end*vh+innerHeight)+'px'; hb=card.offsetHeight; hs=sky.offsetHeight; last.clear(); if(keep&&Math.abs(keep-vh)>1) scrollTo(0,s*vh); poke(); }
  addEventListener('resize',size); size(); document.fonts.ready.then(size);
  const put=(el,x,y,k,vis)=>{ const v=vis?`translate3d(${x.toFixed(2)}px,${y.toFixed(2)}px,0)${k?` scale(${k.toFixed(5)})`:''}`:''; if(last.get(el)===v) return; last.set(el,v); el.classList.toggle('off',!vis); if(vis) el.style.transform=v; };
  // days pass quickly at first look, then stay at the tenth year
  function days(s){ const p=cl((s-T.back+.1)/(T.years-T.back-.25)); return Math.round(1+3651*Math.pow(p,1.75)); }
  let dl=-1,yl=-1;
  function frame(s,st){ const as=vw/vh, f=st.f?st.f*Math.min(1,as/AS):1, half=vh/2;
    put(head,0,-s*vh,0,s<.3); { const a=T.hall-.17,b=T.card+.06; put(card,0,vh-(s-a)/(b-a)*(vh+hb),0,s>a&&s<b); }
    // a line written in the sky: stays at its height above the horizon while the lens comes down
    { let y=0,v=false; if(st.ct!=null&&s<T.court&&!st.k){ const tilt=Math.asin(cl(st.d[2],-1,1)),d=1.02-tilt; v=Math.abs(d)<1.2; y=half-Math.tan(cl(d,-1.2,1.2))/(f/as)*half-hs/2; v=v&&y<vh&&y>-hs; } put(sky,0,y,0,v); }
    // the cornice of the house
    { const v=s>T.back-.12&&s<T.dusk; let x=0,y=0,k=0; if(v){ const m=half/(f/as)/(-st.p[1]); k=m*1.42/100; x=vw/2+(-26.6-st.p[0])*m; y=half-(23.42-st.p[2]-0)*m-(st.d[2]/st.d[1])*-1*half/(f/as)-50*k; const d=days(s); if(d!==dl){ dl=d; num.textContent=d.toLocaleString('en-US').replace(',',' '); let i=0; YEARS.forEach((q,j)=>{ if(d>=q[0]) i=j; }); if(i!==yl){ yl=i; line.textContent=YEARS[i][1]; } } corn.style.opacity=1-ss(T.years+.2,T.years+.5,s); } put(corn,x,y,k,v); }
    // the ledge and what is written on it
    { const v=s>T.dusk+.4; let x=0,y=0; if(v){ const m=half/(f/as)/2.4; x=-(st.p[0])*m; y=half+(2*P.hall.p[0][6]*(st.sh||0))/(f/as)*half-(LEDGE.top-st.p[2])*m; } end.style.opacity=ss(T.dusk+.45,T.dusk+.7,s); put(end,x,y,0,v); }
    if(paint) paint(s,st,M); }
  // ---- the word on the wall: until somebody types, it types by itself
  let gi=0,gc=0,gt=0,own=false; M.word=GUESS[0];
  inp.addEventListener('input',()=>{ own=true; M.word=inp.value; poke(); }); inp.addEventListener('focus',()=>{ if(!own){ own=true; M.word=''; } }); inp.addEventListener('blur',()=>{ if(!inp.value) own=false,gc=0,gt=0; }); $('.ask').addEventListener('submit',e=>{ e.preventDefault(); inp.blur(); });
  function type(dt,s){ if(own||s<T.dawn-.1){ return; } gt+=dt; const w=GUESS[gi]; if(gc<w.length){ if(gt>.13){ gt=0; gc++; M.word=w.slice(0,gc); } } else if(gt>2.6){ gt=0; gi=(gi+1)%GUESS.length; gc=1; M.word=GUESS[gi].slice(0,1); } if(gc===w.length&&M.word!==w) M.word=w; }
  // ---- cuts: a jump goes through the light, as in the film
  const place=()=>({top:0,process:T.card+.16,day:at_u(0),work:T.L0+.3,years:T.back+.12,contact:T.end}); let tm=0;
  function jump(to){ clearTimeout(tm); M.cut=1; tm=setTimeout(()=>{ scrollTo(0,to*vh+1); M.snap=1; tm=setTimeout(()=>{ M.cutt=0; M.cut=2; },70); },190); }
  function go(k){ const p=place()[k]; if(p!=null) jump(p); }
  document.addEventListener('click',e=>{ const a=e.target.closest('[data-go]'); if(a){ e.preventDefault(); go(a.dataset.go); } }); if(place()[location.hash.slice(1)]) setTimeout(()=>go(location.hash.slice(1)),60);
  $('.end').addEventListener('focusin',()=>{ if(D.scr()<T.dusk) jump(T.dawn+.3); else if(document.activeElement!==inp&&D.scr()<T.end-.1) scrollTo({top:T.end*vh,behavior:'smooth'}); });
  return D; }
