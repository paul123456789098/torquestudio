// stand-in light room for look development (replaced by the Blender panorama)
export function room(W=1024,H=512){const o=new Float32Array(W*H*4);const B={x0:-3.6,x1:4.4,y0:-1.7,y1:2.6,z1:6.2};
 const win=(u,v,nu,nv,b)=>{const fu=u*nu%1,fv=v*nv%1;return fu>b&&fu<1-b&&fv>b*1.3&&fv<1-b*1.3;};
 for(let j=0;j<H;j++)for(let i=0;i<W;i++){const ph=((i+.5)/W-.5)*2*Math.PI,th=(j+.5)/H*Math.PI;const y=Math.cos(th),s=Math.sin(th),x=Math.sin(ph)*s,z=Math.cos(ph)*s;let c=[.02,.02,.025];
  let t=1e9,f='';const T=(tt,n)=>{if(tt>1e-4&&tt<t){t=tt;f=n;}};if(x<0)T(B.x0/x,'l');if(x>0)T(B.x1/x,'r');if(y<0)T(B.y0/y,'f');if(y>0)T(B.y1/y,'c');if(z>0)T(B.z1/z,'b');if(z<0)T(-.02/z,'w');
  const X=x*t,Y=y*t,Z=z*t;
  if(f==='l'){const u=(Z-.5)/4.6,v=(Y+.7)/2.9;if(u>0&&u<1&&v>0&&v<1&&win(u,v,4,2,.045)){const g=.75+.5*v;c=[9.5*g,10.2*g,11.5*g];}else c=[.20,.19,.18];}
  else if(f==='r'){const d=Math.exp(-((Z-2.6)**2)/3-((Y-.2)**2)/2);c=[.34+.5*d,.32+.46*d,.30+.42*d];}
  else if(f==='b'){const u=(X+2.2)/2.0,v=(Y+1.2)/2.6;if(u>0&&u<1&&v>0&&v<1&&win(u,v,2,2,.05))c=[3.2,3.5,4.0];else c=[.12,.12,.13];}
  else if(f==='c'){const k=Math.abs(((Z+.3)%1.6)-.8);const l=Math.abs(X-1.2)<.09||Math.abs(X+1.4)<.09;c=l?[7,6.4,5.6]:(k<.07?[.05,.05,.05]:[.42,.41,.40]);}
  else if(f==='f'){const sun=Math.exp(-((X+.6)**2)*1.2-((Z-2.4)**2)*.6);c=[.10+.95*sun,.07+.70*sun,.05+.5*sun];}
  else c=[.9,.22,.17];
  const p=(j*W+i)*4;o[p]=c[0];o[p+1]=c[1];o[p+2]=c[2];o[p+3]=1;}
 return {W,H,data:o};}
export function shIrr(e){const {W,H,data:d}=e;const c=Array.from({length:9},()=>[0,0,0]);
 for(let j=0;j<H;j+=1)for(let i=0;i<W;i+=1){const ph=((i+.5)/W-.5)*2*Math.PI,th=(j+.5)/H*Math.PI;const y=Math.cos(th),s=Math.sin(th),x=Math.sin(ph)*s,z=Math.cos(ph)*s;const w=(2*Math.PI/W)*(Math.PI/H)*s;const p=(j*W+i)*4;
  const B=[.282095,.488603*y,.488603*z,.488603*x,1.092548*x*y,1.092548*y*z,.315392*(3*z*z-1),1.092548*x*z,.546274*(x*x-y*y)];for(let k=0;k<9;k++)for(let q=0;q<3;q++)c[k][q]+=Math.min(d[p+q],40)*B[k]*w;}
 const A=[Math.PI,2.094395,2.094395,2.094395,.785398,.785398,.785398,.785398,.785398],Y=[.282095,.488603,.488603,.488603,1.092548,1.092548,.315392,1.092548,.546274];
 const out=new Float32Array(27);for(let k=0;k<9;k++)for(let q=0;q<3;q++)out[k*3+q]=c[k][q]*A[k]*Y[k]/Math.PI;return out;}
export function powder(n=1024){ // tiling micro relief of powder paint: rg normal, b height, a slow unevenness
 const h=new Float32Array(n*n);let seed=7;const R=()=>(seed=(seed*16807)%2147483647)/2147483647;
 const oct=(f,a)=>{const g=new Float32Array(f*f);for(let i=0;i<g.length;i++)g[i]=R();const X=new Int32Array(n),X1=new Int32Array(n),F=new Float32Array(n);for(let x=0;x<n;x++){const u=x/n*f;X[x]=u|0;X1[x]=((u|0)+1)%f;const t=u-(u|0);F[x]=t*t*(3-2*t);}for(let y=0;y<n;y++){const j=X[y]*f,j1=X1[y]*f,b=F[y];for(let x=0;x<n;x++){const a=F[x];h[y*n+x]+=a_*((g[j+X[x]]*(1-a)+g[j+X1[x]]*a)*(1-b)+(g[j1+X[x]]*(1-a)+g[j1+X1[x]]*a)*b);}}};let a_=0;const O=(f,a)=>{a_=a;oct(f,a);};
 O(150,1);O(256,.55);O(512,.16);const H=h.slice();h.fill(0);O(4,.5);O(9,.3);O(23,.2);const o=new Uint8Array(n*n*4);
 for(let y=0;y<n;y++)for(let x=0;x<n;x++){const p=y*n+x;const dx=H[y*n+(x+1)%n]-H[y*n+(x+n-1)%n],dy=H[((y+1)%n)*n+x]-H[((y+n-1)%n)*n+x];o[p*4]=128-dx*230;o[p*4+1]=128+dy*230;o[p*4+2]=H[p]*120;o[p*4+3]=Math.max(0,Math.min(255,h[p]*255));}
 return {n,data:o};}
