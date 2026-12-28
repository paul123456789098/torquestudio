// the film as one long strip. Scroll says where on the strip we are; three places have a life of their own: the beam, the cradle, the sun
import {clamp,mix,ss} from './mat.js';
export const Z={};            // zones of the page in vh: name -> [from,to]
export const st={X:0,Xv:0,Xt:0,hand:null,ph:0,amp:1,phi:0,day:0,dayH:0,rest:0,orb:0};
let R,strip=[],cuts=new Set(),keys=[],at0={};
const id=(n,i)=>{const s=R.shots.find(q=>q.name===n);return s?s.base+clamp(i,0,s.n-1):-1};
export function cut(reel,plan){ R=reel; strip=[];cuts=new Set();keys=[]; let vh=0; // plan: shot, frames a..b, k: [frame, length in vh, name of the stretch]
  for(const q of plan){ const s=R.shots.find(z=>z.name===q.n); if(!s)continue; const a=q.a??0,b=Math.min(q.b??s.n-1,s.n-1),p0=strip.length; if(q.cut&&p0)cuts.add(p0-1); for(let i=a;i<=b;i++)strip.push(s.base+i); if(!(q.n in at0))at0[q.n]=p0-a; if(!keys.length)keys.push([0,p0]);
    for(const[f,l,z]of q.k){ if(z)Z[z]=[vh,vh+l]; vh+=l; keys.push([vh,p0+Math.min(f,b)-a]) } if(q.hold){ Z[q.hold]=[vh,vh+q.len]; vh+=q.len; keys.push([vh,p0+b-a]) } }
  return vh }
export const place=(n,i)=>(at0[n]??0)+i;
export function where(v){ // vh -> place on the strip
  let i=0; while(i<keys.length-2&&v>keys[i+1][0])i++; const[a,p]=keys[i],[b,q]=keys[i+1]; const t=clamp((v-a)/(b-a||1)); // speeds meet at the keys
  const d=(k)=>k<=0||k>=keys.length-1?0:(()=>{const l=(keys[k][1]-keys[k-1][1])/((keys[k][0]-keys[k-1][0])||1),r=(keys[k+1][1]-keys[k][1])/((keys[k+1][0]-keys[k][0])||1);return l*r<=0?0:2*l*r/(l+r)})(); const h=b-a,m0=i===0?(q-p)/h*.55:d(i),m1=d(i+1),t2=t*t,t3=t2*t; return (2*t3-3*t2+1)*p+(t3-2*t2+t)*h*m0+(-2*t3+3*t2)*q+(t3-t2)*h*m1 }
export const inZone=(z,v)=>Z[z]&&v>=Z[z][0]&&v<Z[z][1];
export const part=(z,v)=>Z[z]?clamp((v-Z[z][0])/(Z[z][1]-Z[z][0])):0;
export function pair(p){ p=clamp(p,0,strip.length-1.0001); const k=Math.floor(p),t=p-k; return{i:strip[k],j:strip[k+1],t,cut:cuts.has(k),k} }
export const states=(n,off,x,m)=>{ const s=R.shots.find(q=>q.name===n); x=clamp(x,0,m-1.0001); const k=Math.floor(x); return{i:s.base+off+k,j:s.base+off+k+1,t:x-k,cut:false,state:true} };
export function near(p,dir,extra=[]){ const o=[...extra],k=Math.floor(p),put=x=>{const g=strip[x];if(g!==undefined&&!o.includes(g))o.push(g)}; const f=dir<0?-1:1; put(k);put(k+1); for(let n=1;n<34;n++){put(k+(f>0?1:0)+n*f);if(n<=9)put(k+(f>0?0:1)-n*f)} return o }
