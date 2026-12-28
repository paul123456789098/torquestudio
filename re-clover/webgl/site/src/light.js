// transport maps: uniform light -> any density (Moser flow). Poisson: DCT along x + tridiagonal along y, runs in a worker.
function core(){
  let N=0,co,si,rev;
  function plan(n){if(n===N)return;N=n;co=new Float64Array(n/2);si=new Float64Array(n/2);for(let i=0;i<n/2;i++){co[i]=Math.cos(2*Math.PI*i/n);si[i]=Math.sin(2*Math.PI*i/n)}rev=new Uint32Array(n);const b=Math.log2(n);for(let i=0;i<n;i++){let r=0;for(let k=0;k<b;k++)if(i>>k&1)r|=1<<(b-1-k);rev[i]=r}}
  function fft(re,im){const n=N;for(let i=0;i<n;i++){const j=rev[i];if(j>i){let t=re[i];re[i]=re[j];re[j]=t;t=im[i];im[i]=im[j];im[j]=t}}for(let s=2;s<=n;s<<=1){const h=s>>1,st=n/s;for(let i=0;i<n;i+=s)for(let k=0;k<h;k++){const a=i+k,b=a+h,c=co[k*st],d=-si[k*st],x=re[b]*c-im[b]*d,y=re[b]*d+im[b]*c;re[b]=re[a]-x;im[b]=im[a]-y;re[a]+=x;im[a]+=y}}}
  // g: Float32Array density W*H -> RGBA32F (g, dpsi/dx, dpsi/dy, 0)
  return function(g,W,H){plan(W);let m=0;for(let i=0;i<g.length;i++)m+=g[i];m/=g.length;const C=new Float64Array(W*H),re=new Float64Array(W),im=new Float64Array(W),cw=new Float64Array(W),sw=new Float64Array(W);for(let k=0;k<W;k++){cw[k]=Math.cos(Math.PI*k/(2*W));sw[k]=Math.sin(Math.PI*k/(2*W))}
    for(let y=0;y<H;y++){const o=y*W;for(let i=0;i<W/2;i++){re[i]=g[o+2*i]/m-1;re[W-1-i]=g[o+2*i+1]/m-1}im.fill(0);fft(re,im);for(let k=0;k<W;k++)C[o+k]=2*(re[k]*cw[k]+im[k]*sw[k])}
    const cp=new Float64Array(H),dp=new Float64Array(H);
    for(let k=0;k<W;k++){const l=2*Math.cos(Math.PI*k/W)-2;if(k===0){// integrate twice
        let s=0,p=0;for(let y=0;y<H;y++){const r=C[y*W];C[y*W]=p;s+=r;p+=s}continue}
      const e=l-1,d=l-2;cp[0]=1/e;dp[0]=C[k]/e;for(let y=1;y<H;y++){const b=(y===H-1?e:d)-cp[y-1];cp[y]=1/b;dp[y]=(C[y*W+k]-dp[y-1])/b}C[(H-1)*W+k]=dp[H-1];for(let y=H-2;y>=0;y--)C[y*W+k]=dp[y]-cp[y]*C[(y+1)*W+k]}
    const P=new Float32Array(W*H);
    for(let y=0;y<H;y++){const o=y*W;// inverse dct via fft
      for(let k=0;k<W;k++){const a=C[o+k],b=k?C[o+W-k]:0;re[k]=.5*(a*cw[k]+b*sw[k]);im[k]=-.5*(a*sw[k]-b*cw[k]);im[k]=-im[k]}
      fft(re,im);for(let i=0;i<W/2;i++){P[o+2*i]=re[i]/W;P[o+2*i+1]=re[W-1-i]/W}}
    const R=new Float32Array(W*H*4);for(let y=0;y<H;y++)for(let x=0;x<W;x++){const i=y*W+x,q=i*4,xl=x?i-1:i,xr=x<W-1?i+1:i,yu=y?i-W:i,yd=y<H-1?i+W:i;R[q]=g[i]/m;R[q+1]=(P[xr]-P[xl])*.5/W;R[q+2]=(P[yd]-P[yu])*.5/H;R[q+3]=1}
    return R}}
const src='const solve=('+core.toString()+')();onmessage=e=>{const{id,g,W,H}=e.data;const r=solve(g,W,H);postMessage({id,r,W,H},[r.buffer])}';
export function makeLight(K){const gl=K.gl;let w=null,n=0;const cb=new Map();let local=null;
  const here=(g,W,H)=>({r:(local=local||core())(g,W,H),W,H});
  // no worker allowed (strict preview): everything that was waiting is solved here
  const drop=()=>{if(!w)return;w=null;for(const [,q] of cb)setTimeout(()=>q.f(here(q.g,q.W,q.H)),0);cb.clear()};
  try{w=new Worker(URL.createObjectURL(new Blob([src],{type:'text/javascript'})));w.onmessage=e=>{const q=cb.get(e.data.id);cb.delete(e.data.id);q&&q.f(e.data)};w.onerror=e=>{e.preventDefault&&e.preventDefault();drop()}}catch(e){w=null}
  const solve=(g,W,H)=>new Promise(f=>{if(w){const id=++n;cb.set(id,{f,g,W,H});w.postMessage({id,g,W,H})}else setTimeout(()=>f(here(g,W,H)),0)});
  const ADV=`precision highp float;precision highp sampler2D;uniform sampler2D uF;uniform vec2 uN;uniform int uSt;uniform vec4 uM;out vec4 o;
  vec2 v(vec2 p,float t){vec3 f=texture(uF,p).rgb;return -f.yz/(1.+t*(f.x-1.));}
  void main(){vec2 p=gl_FragCoord.xy/uN;float n=float(uSt),a=0.;for(int i=1;i<=uSt;i++){float s=1.-float(i)/n,b=1.-s*s,h=b-a;vec2 k1=v(p,a),k2=v(p+h*.5*k1,a+h*.5),k3=v(p+h*.5*k2,a+h*.5),k4=v(p+h*k3,b);p=clamp(p+h/6.*(k1+2.*k2+2.*k3+k4),0.,1.);a=b;}o=vec4((p+uM.xy)*uM.zw,0.,1.);}`;
  const prog=K.prog(ADV);
  async function map(g,W,H,rts,M,steps=64){const f=await solve(g,W,H);const t=K.tex(W,H,'RGBA16F','RGBA','FLOAT',f.r);gl.disable(gl.BLEND);gl.disable(gl.SCISSOR_TEST);for(const rt of [].concat(rts)){K.to(rt);K.use(prog,{uF:t,uN:[rt.w,rt.h],uSt:steps,uM:M});K.tri()}gl.deleteTexture(t.t);return rts}
  const blur=(a,W,H,s)=>{const r=Math.ceil(s*3),k=[];let m=0;for(let i=-r;i<=r;i++){const e=Math.exp(-i*i/(2*s*s));k.push(e);m+=e}const b=new Float32Array(W*H),c=new Float32Array(W*H);for(let y=0;y<H;y++)for(let x=0;x<W;x++){let v=0;for(let i=-r;i<=r;i++)v+=k[i+r]*a[y*W+Math.min(W-1,Math.max(0,x+i))];b[y*W+x]=v/m}for(let y=0;y<H;y++)for(let x=0;x<W;x++){let v=0;for(let i=-r;i<=r;i++)v+=k[i+r]*b[Math.min(H-1,Math.max(0,y+i))*W+x];c[y*W+x]=v/m}return c};
  let oc=null;
  return{map,blur,stop(){if(w)w.terminate();w=null;cb.clear()},
    // text -> rt ; coordinates: x in -.5...5 , y in -.5/asp ... ; returns ink box width
    async text(s,rt,{asp=2.4,fill=.93,hfill=.66,floor=.045,font='700',track=-.035}={}){const W=1024,H=Math.round(W/asp);oc=oc||document.createElement('canvas');oc.width=W;oc.height=H;const c=oc.getContext('2d',{willReadFrequently:true});c.fillStyle='#000';c.fillRect(0,0,W,H);c.fillStyle='#fff';c.textBaseline='alphabetic';
      c.font=font+' 400px HG';c.letterSpacing=(track*400)+'px';let m=c.measureText(s),z=c.measureText('0');const hh=z.actualBoundingBoxAscent;const w=m.width-track*400;const k=Math.min(W*fill/w,H*hfill/hh),fs=400*k;c.font=font+' '+fs+'px HG';c.letterSpacing=(track*fs)+'px';c.fillText(s,(W-w*k)/2,H/2+hh*k/2);
      const d=c.getImageData(0,0,W,H).data,a=new Float32Array(W*H);for(let i=0;i<a.length;i++)a[i]=d[i*4]/255;const g=blur(a,W,H,1.05);for(let i=0;i<g.length;i++)g[i]=floor+(1-floor)*g[i];await map(g,W,H,rt,[-.5,-.5,1,1/asp]);return w*k/W},
    // rounded bar
    async bar(rt,{asp=8,r=.5,floor=.01}={}){const W=1024,H=Math.round(W/asp),a=new Float32Array(W*H);for(let y=0;y<H;y++)for(let x=0;x<W;x++){const hx=W*.46,hy=H*.32,q=Math.min(hy,hx)*r,dx=Math.abs(x-W/2)-hx+q,dy=Math.abs(y-H/2)-hy+q;const d=Math.hypot(Math.max(dx,0),Math.max(dy,0))+Math.min(Math.max(dx,dy),0)-q;a[y*W+x]=Math.max(0,Math.min(1,.5-d))}const g=blur(a,W,H,1.5);for(let i=0;i<g.length;i++)g[i]=floor+(1-floor)*g[i];await map(g,W,H,rt,[-.5,-.5,1,1/asp])}
  }}
