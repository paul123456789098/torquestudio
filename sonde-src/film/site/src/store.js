// everything the page carries lies inside the file as text. This turns it into pictures on the graphics card, a little every frame
import*as M from'./lib3.js';
const el=n=>document.getElementById('a-'+n);
const bytes=n=>{const e=el(n);if(!e)throw new Error('no '+n);const s=e.textContent.trim();let b;if(Uint8Array.fromBase64)b=Uint8Array.fromBase64(s);else{const t=atob(s);b=new Uint8Array(t.length);for(let i=0;i<t.length;i++)b[i]=t.charCodeAt(i)}return b};
export const X=JSON.parse(el('index.json').textContent);
const small=Math.max(screen.width,screen.height)*devicePixelRatio<2000||/iPhone|Android.+Mobile/.test(navigator.userAgent);
const pic=(n,w)=>createImageBitmap(new Blob([bytes(n)],{type:n.endsWith('png')?'image/png':'image/avif'}),{colorSpaceConversion:'none',premultiplyAlpha:'none',...(small&&w?{resizeWidth:Math.round(w/2),resizeQuality:'medium'}:{})});
let mark=0;export const tick=()=>new Promise(r=>requestAnimationFrame(()=>{mark=performance.now();r()}));
// a part of every frame belongs to loading, the rest to the film: a small one while the page moves, a large one while it is read
export const pace={ms:28},breath=()=>performance.now()-mark<pace.ms?null:tick();breath.tick=tick;breath.most=()=>pace.ms>9?3:1;
const U=.1;
// where on the grid each numbered part lies
const boxes=z=>{const B={};for(let y=0,i=0;y<z.h;y++)for(let x=0;x<z.w;x++,i++){const n=z.id[i];if(!n)continue;const b=B[n]||(B[n]=[x,x,y,y]);if(x<b[0])b[0]=x;if(x>b[1])b[1]=x;if(y>b[3])b[3]=y}return Object.entries(B).map(([n,b])=>[+n,Math.max(0,b[0]-3),Math.min(z.w-1,b[1]+3),Math.max(0,b[2]-3),Math.min(z.h-1,b[3]+3)])};
export async function key(P,n,pair){const j=X[n],k=P.k,b=bytes(j.z),wait=[M.unpackz(b.buffer),Promise.all(j.t.map(t=>pic(t,j.w))),...['z0','z1','fog','m'].map(l=>j[l]?pic(j[l]):null),j.pa?Promise.all(j.pa.map(t=>pic(t))):null,j.e&&!small?M.unpacke(bytes(j.e).buffer):null],[z,t,z0,z1,fog,m,pa,e]=await Promise.all(wait);
  const K={W:M.fromBlender(j.mat,U),K:[j.lens/j.sensor,j.h/j.w,j.shift[0],j.shift[1]],pos:j.pos.map(v=>v*U),gain:j.gain,zt:j.zt,C:j.C,t:[],gw:z.w,gh:z.h,idmap:z.id,lamps:j.lamps};K.q=M.quat(K.W);
  if(!e||n==='h4'||n==='s4')K.z=P.depth(z,!!m,pair?null:j,{fix:3,zero:2}[n]);if(e)K.e=await P.tears(m?z:{...z,id:null},e,breath);await breath();if(m){K.m=k.one(m);m.close();K.box=boxes(z)}for(const b of t){K.t.push(await k.pour(b,breath));b.close()}for(const[l,b]of[['z0',z0],['z1',z1],['fog',fog]])if(b){K[l]=await k.pour(b,breath);b.close()}if(pa){K.pa=await k.arr(pa,breath);pa.forEach(b=>b.close())}return K}
// the outline of a thing, as something a plain canvas can cut with
const outline=b=>{const c=document.createElement('canvas'),w=c.width=b.width,h=c.height=b.height,x=c.getContext('2d',{willReadFrequently:true});x.drawImage(b,0,0);const d=x.getImageData(0,0,w,h),q=d.data;for(let i=0;i<q.length;i+=4)q[i+3]=q[i];x.putImageData(d,0,0);const o=document.createElement('canvas');o.width=w;o.height=h;o.getContext('2d').drawImage(c,0,0);return o};
export async function flat(P,n,cut){const j=X[n],[a,b,c]=await Promise.all([pic(j.t[0]),pic(j.t[1]),pic(j.a)]);const o={ga:[j.gain[0],j.gain[1]],as:j.h/j.w};o.ta=await P.k.pour(a,breath);o.tb=await P.k.pour(b,breath);o.al=await P.k.pour(c,breath);if(cut)o.cut=outline(c);[a,b,c].forEach(q=>q.close());return o}
// a run of frames: decoded around the place where it is needed, the farthest ones make room
export function reel(P,n){const L=X[n].clip||[],F=L.map(()=>({x:null,b:null,w:0})),N=L.length;let now=0;return{length:N,at(i){i=Math.max(0,Math.min(N-1,i));for(let d=0;d<9;d++)for(const q of d?[i-d,i+d]:[i])if(F[q]&&F[q].x)return F[q].x;return null},
  want(i,r=7){now=i;for(let d=0;d<=r;d++)for(const s of d?[1,-1]:[1]){const q=i+d*s,f=F[q];if(!f||f.x||f.w)continue;f.w=1;f.b=f.b||new Blob([bytes(L[q])],{type:'image/avif'});createImageBitmap(f.b,{colorSpaceConversion:'none',premultiplyAlpha:'none'}).then(b=>{f.w=0;f.x=P.k.pic(b);b.close();const on=F.map((e,k)=>[e,Math.abs(k-now)]).filter(e=>e[0].x);if(on.length>26){const o=on.sort((a,b)=>b[1]-a[1])[0][0];P.gl.deleteTexture(o.x);o.x=null}})}}}}
