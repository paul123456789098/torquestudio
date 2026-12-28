// the honeycomb as a screen: 66 holes across, 8 rows in each of 8 blades
import * as THREE from 'three'; import { clamp,ss,rnd } from './util.js';
export const LW=66,LH=64,buf=new Uint8Array(LW*LH*4),tex=new THREE.DataTexture(buf,LW,LH); tex.minFilter=tex.magFilter=THREE.NearestFilter;
const R=rnd(9),J=Float32Array.from({length:400},()=>R());
let sig='',sT=-1; const CS=.17; export const stale=()=>{sig=''};
/** ms of p99 latency at second s of the incident; T keeps the line running while the page stands */
export function p99(s,T=0){ const n=J[(Math.floor((s+T)*7)%400+400)%400]-.5; if(s<.8)return 182+n*46; const k=clamp((s-.8)/1.5); const up=k*k*(3-2*k); return 182+up*(4030-0)+n*(46+up*190)+(k>=1?Math.sin((s+T)*1.7)*60:0) }
/** head: seconds into the incident at the right edge; fix: 0..1 the rollback travelling through the same graph; pulse: which blade the request is in */
export function draw(o){
  const k=[o.head.toFixed(2),(o.fix||0).toFixed(3),(o.dim??1).toFixed(2),(o.pulse??-1).toFixed(2)].join(); const T=Math.floor((o.T||0)/CS)*CS,same=k===sig; if(same&&(T===sT||!(o.dim>.01)))return false; sig=k; sT=T; buf.fill(0);
  const put=(c,r,i,a)=>{ if(c<0||c>=LW||r<0||r>=LH)return; const q=(r*LW+c)*4; const v=Math.min(255,i*255); if(v>buf[q]){buf[q]=v;buf[q+1]=a*255} buf[q+3]=255 };
  const dim=o.dim??1; if(dim>.01){ let pr=null; for(let c=0;c<LW;c++){ const s=o.head-(LW-1-c)*.17; let v=p99(s,T); if(o.fix){ const f=o.head+o.fix*13-(LW-1-c)*.17; v=p99(Math.min(f,o.head+1e9),T); if(f>o.head){ const d=(f-o.head)/2.4; v=182+(4200-182)*Math.exp(-d*d*1.6)*(1+.10*Math.sin(d*9)*Math.exp(-d))+ (J[(c*3+Math.round(T/CS)*3)%400]-.5)*40 } }
      const y=clamp(v/4700)*58+1,yi=Math.round(y),bad=clamp((v-500)/500); if(c%3===0)put(c,11,.20*dim,0);
      if(v>800)for(let r=0;r<yi;r++){ const h=r/yi; put(c,r,(.10+.34*h*h+.05*J[(r*31+c*17)%400])*dim,1) }
      const a=pr===null?yi:pr,lo=Math.min(a,yi),hi=Math.max(a,yi); for(let r=lo;r<=hi;r++)put(c,r,1*dim,bad); put(c,yi-1,.45*dim,bad); pr=yi } }
  if(o.pulse!==undefined&&o.pulse>=0){ for(let b=0;b<8;b++){ const d=o.pulse-(7-b); const on=d>=0&&d<1?1:d>=1?.16:0; if(!on)continue; for(let c=0;c<LW;c++)for(let r=0;r<8;r++){ const x=c/LW,h=clamp(d*1.6),e=on===1?Math.exp(-Math.abs(x-h)*9)*1.1+.12:.13; put(c,b*8+r,e*(r>1&&r<6?1:.55),o.hot?1:0) } } }
  tex.needsUpdate=true; return !same }
