// the film as one long strip. Scroll says where on the strip we are; three places have a life of their own: the beam, the cradle, the sun
import {clamp,mix,ss} from './mat.js';
export const Z={};            // zones of the page in vh: name -> [from,to]
export const st={X:0,Xv:0,Xt:0,hand:null,ph:0,amp:1,phi:0,day:0,dayH:0,rest:0,orb:0};
let R,strip=[],cuts=new Set(),soft=new Set(),keys=[],at0={},stops=[];
// some pictures of a shot may be missing: the two that are nearest hold the place between them
export const shot=n=>R.shots.find(q=>q.name===n);
const around=(s,x)=>{ let a=s.at[Math.floor(x)],b=s.at[Math.floor(x)]; let i=Math.floor(x),j=i+1; while(i>=0&&s.at[i]===undefined)i--; while(j<s.N&&s.at[j]===undefined)j++; if(i<0){i=j} if(j>=s.N)j=i; return[i,j] };
export function cut(reel,plan){ R=reel; strip=[];cuts=new Set();keys=[];stops=[]; let vh=0; // plan: shot, frames a..b, k: [frame, length in vh, name of the stretch]
  for(const q of plan){ const s=shot(q.n); if(!s)continue; const a=q.a??0,b=Math.min(q.b??s.N-1,s.N-1),p0=strip.length; if(q.cut&&p0){cuts.add(p0-1);if(q.soft)soft.add(p0-1)} for(let i=a;i<=b;i++)strip.push(s.at[i]===undefined?-1:s.base+s.at[i]); if(!(q.n in at0))at0[q.n]=p0-a; for(const[f,l]of q.s||[])stops.push([p0+f-a,l]); if(!keys.length)keys.push([0,p0]);
    for(const[f,l,z]of q.k){ if(z)Z[z]=[vh,vh+l]; vh+=l; keys.push([vh,p0+Math.min(f,b)-a]) } if(q.hold){ Z[q.hold]=[vh,vh+q.len]; vh+=q.len; keys.push([vh,p0+b-a]) } }
  return vh }
export const place=(n,i)=>(at0[n]??0)+i;
export function where(v){ // vh -> place on the strip
  let i=0; while(i<keys.length-2&&v>keys[i+1][0])i++; const[a,p]=keys[i],[b,q]=keys[i+1]; const t=clamp((v-a)/(b-a||1)); // speeds meet at the keys
  const d=(k)=>k<=0||k>=keys.length-1?0:(()=>{const l=(keys[k][1]-keys[k-1][1])/((keys[k][0]-keys[k-1][0])||1),r=(keys[k+1][1]-keys[k][1])/((keys[k+1][0]-keys[k][0])||1);return l*r<=0?0:2*l*r/(l+r)})(); const h=b-a,m0=i===0?(q-p)/h*1.15:d(i),m1=d(i+1),t2=t*t,t3=t2*t; return (2*t3-3*t2+1)*p+(t3-2*t2+t)*h*m0+(-2*t3+3*t2)*q+(t3-t2)*h*m1 }
export const inZone=(z,v)=>Z[z]&&v>=Z[z][0]&&v<Z[z][1];
export const part=(z,v)=>Z[z]?clamp((v-Z[z][0])/(Z[z][1]-Z[z][0])):0;
export function pair(p){ p=clamp(p,0,strip.length-1.0001); let a=Math.floor(p),b=a+1; if(cuts.has(a)){ while(strip[a]<0)a--; while(strip[b]<0)b++; return{i:strip[a],j:strip[b],t:p%1,cut:true,k:a} } while(a>0&&strip[a]<0&&!cuts.has(a-1))a--; while(b<strip.length-1&&strip[b]<0&&!cuts.has(b))b++; if(strip[a]<0)a=b; if(strip[b]<0)b=a; return{i:strip[a],j:strip[b],t:b>a?clamp((p-a)/(b-a)):0,cut:false,k:a} }
// the nearest picture that really was taken: that is where the film comes to rest
export function whole(p){ if(soft.has(Math.floor(p)))return p; /* the same wall at night and in the morning: any light between them is a picture */ const n=strip.length-1,c=clamp(Math.round(p),0,n),cutIn=(a,b)=>{for(let k=a;k<b;k++)if(cuts.has(k))return true;return false}; if(strip[c]>=0)return c; for(let d=1;d<6;d++){ const l=c-d,r=c+d,L=l>=0&&strip[l]>=0&&!cutIn(l,c),R_=r<=n&&strip[r]>=0&&!cutIn(c,r); if(L&&R_)return p-l<=r-p?l:r; if(L)return l; if(R_)return r } return c }
// a phone in the hand: let go between two scenes, and the camera ends its step in front of the next one, or goes back if that is where the hand was going. A stop that is linked to the one before has nothing between them to stand at
export let link=false; // is this a stretch the film goes through to its end
export function rest(p,dir=1){ link=false; if(soft.has(Math.floor(p)))return p; let n=0; while(n<stops.length&&stops[n][0]<p)n++; const A=stops[n-1],B=stops[n],y=inv(p),by=s=>s&&Math.abs(s[0]-p)<1.6&&Math.abs(inv(s[0])-y)<8; /* a touch that moved less than a finger's width is no step */ if(by(A))return A[0]; if(by(B))return B[0]; if(A&&B&&B[1]){link=true;return dir<0?A[0]:B[0]} return whole(p) }
export const states=(n,off,x,m)=>{ const s=shot(n); x=off+clamp(x,0,m-1.0001); const[i,j]=around(s,x); return{i:s.base+s.at[i],j:s.base+s.at[j],t:j>i?clamp((x-i)/(j-i)):0,cut:false,state:true} };
export const ids=(n,a,b)=>{ const s=shot(n),o=[]; if(s)for(let i=a;i<=b;i++)if(s.at[i]!==undefined)o.push(s.base+s.at[i]); return o };
// what is known at a place between two pictures of a shot
export const known=(n,x)=>{ const s=shot(n); if(!s)return null; const[i,j]=around(s,clamp(x,0,s.N-1)); return[s.meta[s.at[i]],s.meta[s.at[j]],j>i?clamp((x-i)/(j-i)):0] };
export function near(p,dir,extra=[]){ const o=[...extra],k=Math.floor(p),put=x=>{const g=strip[x];if(g!==undefined&&g>=0&&!o.includes(g))o.push(g)}; const f=dir<0?-1:1; for(let n=0;n<4;n++){put(k-n);put(k+1+n)} for(let n=1;n<48;n++){put(k+(f>0?1:0)+n*f);if(n<=9)put(k+(f>0?0:1)-n*f)} return o }
// which place of the page shows this frame
export const inv=p=>{ for(let k=1;k<keys.length;k++)if(keys[k][1]>=p&&keys[k][1]>keys[k-1][1]){ let a=keys[k-1][0],b=keys[k][0]; for(let q=0;q<24;q++){const m=(a+b)/2; where(m)<p?a=m:b=m} return b } return 0 };
export const vhOf=(n,i)=>inv(place(n,i));
