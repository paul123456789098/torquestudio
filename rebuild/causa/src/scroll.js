// one smoothing for the whole page: the wheel is eased, keys, anchors and the scrollbar stay native
import {M} from './view.js';
import {clamp} from './lib.js';
export const S={y:0,t:0,v:0,s:0};
let last=-1, max=0, touch=matchMedia('(pointer:coarse)').matches;
export const setMax=()=>{max=document.documentElement.scrollHeight-innerHeight};
export function initScroll(wake){
  setMax(); S.y=S.t=scrollY; S.s=S.y/M.k;
  if(!touch)addEventListener('wheel',e=>{
    if(e.ctrlKey||e.defaultPrevented)return; e.preventDefault();
    let d=e.deltaY; if(e.deltaMode===1)d*=34; else if(e.deltaMode===2)d*=innerHeight*.9;
    S.t=clamp(S.t+d,0,max); wake();
  },{passive:false});
  addEventListener('scroll',()=>{ if(Math.abs(scrollY-last)>1.5){S.y=S.t=scrollY} wake() },{passive:true});
}
export function stepScroll(dt){
  const p=S.y;
  if(!touch){ const d=S.t-S.y; if(Math.abs(d)>.25){S.y+=d*(1-Math.exp(-dt*11))}else S.y=S.t;
    if(Math.abs(S.y-scrollY)>.4){last=Math.round(S.y*4)/4;scrollTo({top:last,behavior:'instant'})} }
  else S.y=scrollY;
  S.v=(S.y-p)/Math.max(dt,.001); S.s=S.y/M.k;
  return Math.abs(S.t-S.y)>.25;
}
