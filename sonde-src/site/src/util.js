export const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), lerp=(a,b,t)=>a+(b-a)*t, ss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*(3-2*x)}, sss=(a,b,x)=>{x=clamp((x-a)/(b-a));return x*x*x*(x*(x*6-15)+10)}, damp=(a,b,l,dt)=>lerp(a,b,1-Math.exp(-l*dt)), seg=(a,b,x)=>clamp((x-a)/(b-a));
export const $=(s,r=document)=>r.querySelector(s), $$=(s,r=document)=>[...r.querySelectorAll(s)];
export const b64=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0)).buffer;
export const rnd=s=>()=>{s|=0;s=s+0x6D2B79F5|0;let t=Math.imul(s^s>>>15,1|s);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296};
