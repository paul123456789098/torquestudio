// the balls of the first scene: where each of them is at any moment, from the same physics that was filmed
import d from './balls.json';
const raw=Uint8Array.from(atob(d.b),c=>c.charCodeAt(0)),H=new Int16Array(raw.buffer),N=d.k*d.hk;export const MAX=44;
export const clock=f=>f<=0?f/80:f/80+11.5*Math.pow(Math.min(1,f/64),2.5);
export function at(f,n,o){if(f>=74)return null;const k=Math.floor(n/d.k),i=n%d.k,x=(clock(f)+d.hph[i]+k*d.per)*d.fps,j=Math.trunc(x);if(j<1||j>=d.n-1)return null;const a=(j*d.k+i)*3,b=a+d.k*3,t=x-j;o[0]=(H[a]+(H[b]-H[a])*t)/d.q;o[1]=(H[a+1]+(H[b+1]-H[a+1])*t)/d.q;o[2]=(H[a+2]+(H[b+2]-H[a+2])*t)/d.q;return o;}
const p=[0,0,0],q=[0,0,0];const now=new Float32Array(MAX*4),A=new Float32Array(MAX*4),B=new Float32Array(MAX*4);
// the biggest ones in the frame at film time f, with their places in the two frames next to it
export function list(f,fa,fb,cam,vw,most=MAX,R=.46){const L=[];for(let n=0;n<N;n++){if(!at(f,n,p))continue;const e=[p[0]-cam.p[0],p[1]-cam.p[1],p[2]-cam.p[2]],c=cam.R,z=-(e[0]*c[6]+e[1]*c[7]+e[2]*c[8]);if(z<.6)continue;const x=(e[0]*c[0]+e[1]*c[1]+e[2]*c[2])/z,y=(e[0]*c[3]+e[1]*c[4]+e[2]*c[5])/z,r=R/z;if(Math.abs(x-vw[0])>vw[2]+r*1.3||Math.abs(y-vw[1])>vw[3]+r*1.3)continue;L.push([r,n]);}
 L.sort((a,b)=>b[0]-a[0]);let m=0;for(const [,n] of L){if(m>=most)break;at(f,n,p);const a=at(fa,n,q)?[...q]:null,b=at(fb,n,q)?[...q]:null;if(!a&&!b)continue;now.set([p[0],p[1],p[2],R],m*4);A.set([...(a||[0,0,-90]),R],m*4);B.set([...(b||[0,0,-90]),R],m*4);m++;}return {n:m,now,a:A,b:B};}
