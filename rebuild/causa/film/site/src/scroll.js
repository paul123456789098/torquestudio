// one smoothing for the whole page: the wheel is eased, fingers, keys, anchors and the scrollbar stay native
import {clamp} from './mat.js';
export const S={y:0,t:0,v:0}; let max=0,k=9,own=false,ly=0; const touch=matchMedia('(pointer:coarse)').matches||matchMedia('(prefers-reduced-motion:reduce)').matches;
export const setMax=()=>{max=document.documentElement.scrollHeight-innerHeight}; export const top=()=>max;
export function jump(y,slow=0,now=0){ if(now){scrollTo({top:y,behavior:'instant'});S.y=S.t=ly=scrollY;own=false;return} y=clamp(y,0,max); if(slow){k=slow;S.t=y;own=true}else if(!touch&&Math.abs(y-S.y)<innerHeight*3.2){k=3.2;S.t=y;own=true}else{scrollTo({top:y,behavior:'instant'});S.y=S.t=scrollY;own=false} }
export function nudge(d){ S.t=clamp(S.t+d,0,max); own=true; k=9 }
export function initScroll(wake,yOf){ setMax(); S.y=S.t=ly=scrollY;
  if(!touch)addEventListener('wheel',e=>{ if(e.ctrlKey||e.defaultPrevented||Math.abs(e.deltaX)>Math.abs(e.deltaY)||document.documentElement.classList.contains('menu-on'))return; e.preventDefault(); let d=e.deltaY; if(e.deltaMode===1)d*=34; else if(e.deltaMode===2)d*=innerHeight*.9; nudge(d); wake() },{passive:false});
  document.addEventListener('click',e=>{ const a=e.target.closest&&e.target.closest('a[href^="#"]'); if(!a||a.classList.contains('skip'))return; const y=yOf(a.hash); if(y==null)return; e.preventDefault(); try{history.replaceState(null,'',a.hash==='#top'?location.pathname+location.search:a.hash)}catch(_){} jump(y); wake() });
  addEventListener('scroll',()=>{ if(!own||Math.abs(scrollY-S.y)>1.5){S.y=S.t=scrollY;own=false} wake() },{passive:true});
  addEventListener('keydown',e=>{ if(own&&/^(ArrowUp|ArrowDown|PageUp|PageDown|Home|End| )$/.test(e.key)){S.t=S.y=scrollY;own=false} }) }
export function stepScroll(dt){ const p=ly; if(own){ const d=S.t-S.y; if(Math.abs(d)>.25)S.y+=d*(1-Math.exp(-dt*k)); else{S.y=S.t;own=false} if(Math.abs(S.y-scrollY)>.4)scrollTo({top:Math.round(S.y*4)/4,behavior:'instant'}) } else S.y=S.t=scrollY; S.v=(S.y-p)/Math.max(dt,.001); ly=S.y; return Math.abs(S.t-S.y)>.25||Math.abs(S.v)>4 }
