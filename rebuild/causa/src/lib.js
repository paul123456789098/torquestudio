export const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x;
export const lerp=(a,b,t)=>a+(b-a)*t;
export const seg=(a,b,x)=>clamp((x-a)/(b-a));
export const smooth=t=>t*t*(3-2*t);
export const smoother=t=>t*t*t*(t*(t*6-15)+10);
export const outCubic=t=>1-Math.pow(1-t,3);
export const outQuart=t=>1-Math.pow(1-t,4);
export const inOut=t=>t<.5?4*t*t*t:1-Math.pow(-2*t+2,3)/2;
export const smin=(a,b,k)=>{const h=clamp(.5+.5*(b-a)/k);return lerp(b,a,h)-k*h*(1-h)};
export const TAU=Math.PI*2, RAD=Math.PI/180;
export const $=(q,r=document)=>r.querySelector(q), $$=(q,r=document)=>[...r.querySelectorAll(q)];
export function rng(seed){let s=seed>>>0;return()=>{s=(s+0x6D2B79F5)|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296}}
