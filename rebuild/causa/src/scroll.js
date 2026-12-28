// one smoothing for the whole page: the wheel is eased, keys, anchors and the scrollbar stay native
import {M} from './view.js';
import {clamp} from './lib.js';
export const S={y:0,t:0,v:0,s:0};
let max=0, k=11, own=false; /* own: the page is being eased by us right now, otherwise the browser leads */ const touch=matchMedia('(pointer:coarse)').matches||matchMedia('(prefers-reduced-motion:reduce)').matches;
export const setMax=()=>{max=document.documentElement.scrollHeight-innerHeight};
export function initScroll(wake){
  setMax(); S.y=S.t=scrollY; S.s=S.y/M.k;
  if(!touch)addEventListener('wheel',e=>{
    if(e.ctrlKey||e.defaultPrevented||Math.abs(e.deltaX)>Math.abs(e.deltaY))return; e.preventDefault();
    let d=e.deltaY; if(e.deltaMode===1)d*=34; else if(e.deltaMode===2)d*=innerHeight*.9;
    k=11; S.t=clamp(S.t+d,0,max); own=true; wake();
  },{passive:false});
  // links inside the page: near ones are walked, far ones are a cut
  document.addEventListener('click',e=>{ const a=e.target.closest&&e.target.closest('a[href^="#"]'); if(!a||a.classList.contains('skip'))return; const t=a.hash==='#top'?document.body:document.querySelector(a.hash); if(!t)return; e.preventDefault(); const y=clamp(a.hash==='#top'?0:t.getBoundingClientRect().top+scrollY+(+t.dataset.at||0)*M.k,0,max); try{history.replaceState(null,'',a.hash==='#top'?location.pathname+location.search:a.hash)}catch(_){} if(!touch&&Math.abs(y-S.y)<3600*M.k){k=3.4;S.t=y;own=true}else{scrollTo({top:y,behavior:'instant'});S.y=S.t=scrollY;own=false} wake(); });
  addEventListener('scroll',()=>{ if(!own||Math.abs(scrollY-S.y)>1.5){S.y=S.t=scrollY;own=false} wake() },{passive:true});
  addEventListener('keydown',e=>{ if(own&&/^(ArrowUp|ArrowDown|PageUp|PageDown|Home|End| )$/.test(e.key)){S.t=S.y=scrollY;own=false} }); // a key takes over at once
}
export function stepScroll(dt){
  const p=S.y;
  if(own){ const d=S.t-S.y; if(Math.abs(d)>.25)S.y+=d*(1-Math.exp(-dt*k)); else{S.y=S.t;own=false} if(Math.abs(S.y-scrollY)>.4)scrollTo({top:Math.round(S.y*4)/4,behavior:'instant'}) }
  else S.y=S.t=scrollY;
  S.v=(S.y-p)/Math.max(dt,.001); S.s=S.y/M.k;
  return Math.abs(S.t-S.y)>.25;
}
