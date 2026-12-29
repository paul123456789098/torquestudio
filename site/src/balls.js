// the balls of the first scene: where each of them is at any moment, from the same physics that was filmed
import d from './balls.json';
const raw=Uint8Array.from(atob(d.b),c=>c.charCodeAt(0)),H=new Int16Array(raw.buffer),N=d.k*d.hk;export const MAX=96;
// only three of the twelve streams are left in the frames, see pipe/fewer.py
const FEW=[3,4,8];export const clock=f=>f<=0?f/80:f/80+11.5*Math.pow(Math.min(1,f/64),2.5);
export function at(f,n,o){if(f>=74)return null;const k=Math.floor(n/d.k),i=n%d.k,x=(clock(f)+d.hph[i]+k*d.per)*d.fps,j=Math.trunc(x);if(j<1||j>=d.n-1)return null;const a=(j*d.k+i)*3,b=a+d.k*3,t=x-j;o[0]=(H[a]+(H[b]-H[a])*t)/d.q;o[1]=(H[a+1]+(H[b+1]-H[a+1])*t)/d.q;o[2]=(H[a+2]+(H[b+2]-H[a+2])*t)/d.q;return o;}
const p=[0,0,0],q=[0,0,0],e=[0,0,0];const F=()=>new Float32Array(MAX*4),now=F(),A=F(),B=F(),MA=F(),MB=F();
// the biggest ones in the frame at film time f, with their places in the two frames next to it; blur is the part of a frame the shutter was open
export function list(f,fa,fb,cam,vw,blur=0,most=MAX,R=.46){const L=[];
 // a ball counts if it is in the picture now or was in one of the two frames next to it
 for(let n=0;n<N;n++){if(!FEW.includes(n%d.k))continue;let r=0;for(const g of [f,fa,fb]){if(!at(g,n,p))continue;const e=[p[0]-cam.p[0],p[1]-cam.p[1],p[2]-cam.p[2]],c=cam.R,z=-(e[0]*c[6]+e[1]*c[7]+e[2]*c[8]);if(z<.6)continue;const x=(e[0]*c[0]+e[1]*c[1]+e[2]*c[2])/z,y=(e[0]*c[3]+e[1]*c[4]+e[2]*c[5])/z,q=R/z;if(Math.abs(x-vw[0])>vw[2]+q*1.4||Math.abs(y-vw[1])>vw[3]+q*1.4)continue;r=Math.max(r,q);}if(r)L.push([r,n]);}
 L.sort((a,b)=>b[0]-a[0]);let m=0;const put=(T,M,g,n)=>{if(!at(g,n,q)){T.set([0,0,-90,R],m*4);M.set([0,0,0,0],m*4);return 0;}const h=blur&&at(g+1,n,e)&&Math.abs(e[2]-q[2])<4?blur:0,d=h?[e[0]-q[0],e[1]-q[1],e[2]-q[2]].map(v=>v*h):[0,0,0];T.set([q[0]+d[0]/2,q[1]+d[1]/2,q[2]+d[2]/2,R],m*4);M.set([...d,0],m*4);return 1;};
 for(const [,n] of L){if(m>=most)break;if(!at(f,n,p)){p[0]=0;p[1]=0;p[2]=-90;}const a=put(A,MA,fa,n),b=put(B,MB,fb,n);if(!a&&!b)continue;now.set([p[0],p[1],p[2],R],m*4);m++;}return {n:m,now,a:A,b:B,ma:MA,mb:MB};}
