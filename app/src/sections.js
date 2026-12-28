import {lin,setH,orbitCam} from './render.js';import {textPath,rrPath,circPath,strokePath,fontCap} from './font.js';import {World,R0,quat,rotQ} from './phys.js';
export const C={coral:lin('#FF7563'),white:lin('#F7F5F2'),navy:lin('#001E50'),navyP:lin('#07245C'),paper:lin('#EEF1F3'),steel:[.66,.66,.67],black:lin('#101318')};
export const u=n=>`calc(${(+n).toFixed(2)}*var(--u))`;
export const rnd=(a,b)=>a+Math.random()*(b-a);export const gauss=()=>{let s=0;for(let i=0;i<6;i++)s+=Math.random();return (s-3)/1.0;};
export const ease=t=>t<0?0:t>1?1:t*t*(3-2*t);export const clamp=(x,a=0,b=1)=>x<a?a:x>b?b:x;export const seg=(p,a,b)=>clamp((p-a)/(b-a));
// the joint between two plates: a steel strip with screws, shapes 30 and 31
export const SP={p:252};
export function seam(S,y=0,x0=S.lx0,x1=S.lx0+S.lw){S.shapes[30]={h:5,bev:2.2,rough:.34,metal:.45,color:[.50,.50,.52]};S.shapes[31]={h:5.8,bev:1.5,rough:.3,metal:.4,color:[.74,.74,.75]};S.geo.push({id:30,c:rrPath(x0-20,y-6,x1-x0+40,22,2)});const p=SP.p;for(let x=Math.ceil(x0/p)*p+p/2;x<x1;x+=p){const a=Math.sin(x*12.9)*3;S.geo.push({id:31,c:circPath(x,y+8,5.4,28)});const cx=Math.cos(a),sx=Math.sin(a);S.geo.push({id:30,c:[[[-4.2,-.75],[4.2,-.75],[4.2,.75],[-4.2,.75]].map(q=>[x+q[0]*cx-q[1]*sx,y+8+q[0]*sx+q[1]*cx])]});}}
// ---------------------------------------------------------------- 1 hero: the headline is the pin field, the lanes hold the bell
export const hero={id:'hero',need:['basket_c','basket_n','soccer_c','soccer_n','tennis_c','tennis_n'],h:V=>Math.max(V.S,760),
 metrics(S,V){const H=S.h;const size=S.size=clamp((H-300)/3.86,104,134);S.pitch=size*.955;S.y0=H-196-52-S.pitch*3;S.ty=S.y0-size*.7+2;},
 build(S,V){const H=S.h;S.lw=Math.max(V.W,1512)+160;S.lx0=-S.lw/2;S.lh=H;S.ds=1.25;S.plate=[...C.coral,.46];const p=24,L=S.L_={p,top:H-196,n:Math.ceil(S.lw/2/p)};
  const {size,pitch,y0}=S;
  S.shapes=[null];const rows=[['TxODDS'],['Sports','Data','Platform'],['Powering','the','World’s'],['Leading','Sportsbooks']];const sp=size*.235;S.words=[];let id=1;
  rows.forEach((r,ri)=>{const w=r.map(t=>textPath(t,{size,track:.6}).width);let x=-(w.reduce((a,b)=>a+b,0)+sp*(r.length-1))/2;r.forEach((t,i)=>{const c=textPath(t,{size,track:.6,align:'left',x,y:y0+ri*pitch});S.geo.push({id,c});S.shapes[id]={h:44,bev:2.8,rough:.26,color:C.white};S.words.push({id,x:x+w[i]/2,row:ri});x+=w[i]+sp;id++;});});
  S.fin=id;S.shapes[id]={h:12,bev:.9,rough:.2,metal:1,color:C.steel};for(let i=-L.n;i<=L.n;i++)S.geo.push({id,c:rrPath(i*p+p/2-1.5,L.top,3,H-L.top+40,1.5)});
  S.pins=[];for(let r=0;r<2;r++)for(let i=-Math.ceil(S.lw/88);i<=Math.ceil(S.lw/88);i++)S.pins.push([i*48+(r%2?24:0),L.top-46+r*24,3.8,30]);},
 setup(S,V){const w=S.w=new World(S,1500);const L=S.L_;w.awakeAbove=L.top-30;w.vib=330;w.fr=.02;w.laneP=L.p;w.laneY=L.top+11;w.laneB=S.h+36;w.bigL=-V.W/2+4;w.bigR=V.W/2-4;S.sig=S.sg||9.6;S.peak=S.pk||8.6;S.floorY=new Float32Array(L.n*2+2).fill(S.h+6);
  S.target=i=>S.peak*Math.exp(-.5*(i/S.sig)**2)+.4*Math.exp(-.5*(i/(S.sw||22))**2);S.lane=x=>Math.round(x/L.p);S.open=0;
  w.floor=(x,i)=>S.open?1e9:(S.floorY[S.lane(x)+L.n]||S.h+6);
  this.bell(S);S.cnt=0;if(S.big0)w.big.push(...S.big0.map(b=>({vx:0,vy:0,...b,q:b.q.slice()})));else w.big.push({type:'basket',x:-648,y:L.top-94.8,vx:0,vy:0,r:58,q:[-.42,-.825,.362,-.112]},{type:'soccer',x:600,y:L.top-90.6,vx:0,vy:0,r:52,q:[-.952,-.252,-.003,.176]},{type:'tennis',x:694,y:L.top-64.6,vx:0,vy:0,r:25,q:[.487,.044,.743,-.457]});S.t=0;S.fill=1;
  // fast-forward so the first frame is already alive
  for(let i=0;i<(V.fast||0);i++){this.feed(S,1/60,16);w.step(1/60);this.drain(S,1/60);}},
 bell(S){const w=S.w,L=S.L_;w.n=0;let a=S.seen?0:7;S.seen=1;const rnd=(p,q)=>{if(a){a=(a*16807)%2147483647;return p+(a/2147483647)*(q-p);}return p+Math.random()*(q-p);};for(let i=-L.n+1;i<L.n;i++){const n=Math.round(S.target(i)*.86+rnd(-.5,.5));for(let k=0;k<n;k++)w.add(i*L.p+rnd(-.3,.3),S.h+6-R0-k*R0*2,0,0);}w.sl.fill(1,0,w.n);},
 feed(S,dt,rate){const w=S.w;S.acc=(S.acc||0)+dt*rate;while(S.acc>1){S.acc--;w.add(Math.random()<.45?gauss()*(S.gw||120):rnd(-(S.fw||560),S.fw||560),-14-rnd(0,30),rnd(-120,120),rnd(60,200));}},
 drain(S,dt){const w=S.w,L=S.L_;for(let i=w.n-1;i>=0;i--)if(w.y[i]>S.h+90||Math.abs(w.x[i])>S.lw/2+40)w.del(i);
  if(S.open)return;S.dt_=(S.dt_||0)+dt;if(S.dt_<.12)return;S.dt_=0;const cn=S.cn||(S.cn=new Int16Array(L.n*2+2)),lo=S.lo||(S.lo=new Int32Array(L.n*2+2));cn.fill(0);lo.fill(-1);
  for(let i=0;i<w.n;i++){if(w.y[i]<L.top+6)continue;const k=S.lane(w.x[i])+L.n;if(k<0||k>=cn.length)continue;cn[k]++;if(lo[k]<0||w.y[i]>w.y[lo[k]])lo[k]=i;}
  const dl=[];for(let k=0;k<cn.length;k++)if(cn[k]>S.target(k-L.n)+.9)dl.push(lo[k]);dl.sort((a,b)=>b-a);for(const i of dl){const k=S.lane(w.x[i]);w.del(i);for(let q=0;q<w.n;q++)if(S.lane(w.x[q])===k)w.sl[q]=0;}},
 tick(S,dt,V){S.t+=dt;const w=S.w;const d=(V.off-S.y)/V.H;if(!S.open&&(S.d0||0)<.16&&d>=.16){S.open=1;w.wake();}if(S.open&&(d>1.04||d<.08)){S.open=0;if(d>1.04)this.bell(S);else S.fill=5;}S.d0=d;
  if(!S.open){const r=S.fill>1?(S.fill-=dt,120):(V.idle>20?0:V.idle>14?5:11);this.feed(S,dt,r*(S.rk||1));}w.step(dt);this.drain(S,dt);},
 dom:(S,V)=>`<h1 class="sr">TxODDS Sports Data Platform Powering the World’s Leading Sportsbooks</h1><p class="t navy" style="left:${u(64)};top:${u(S.ty)};width:${u(330)}">25 years of verified sports data, ultra-low-latency odds, and mission-critical trading infrastructure.</p><a class="key" data-key href="#contact" style="right:${u(64)};top:${u(S.ty)}"><span>Get Started</span></a>`};
// ---------------------------------------------------------------- 2 eight milliseconds: time stops, the camera walks along the numbers
const NUM=[['8','ms','Avg. feed latency',0],['99.9','%','Uptime SLA',985],['5','M+','Historical fixtures',1935],['25','yrs','In the industry',2700]];
export const ms8={id:'speed',need:['basket_c','basket_n','soccer_c','soccer_n','tennis_c','tennis_n','race_c'],h:V=>Math.max(V.T,760),pin:()=>2.5,dx:()=>0,exitX:2700,
 build(S,V){S.lx0=-1000;S.lw=2700+2000;S.lh=S.h;S.ds=1;S.plate=[...C.navyP,.36];S.geo.length=0;S.shapes=[null,{h:104,bev:5,rough:.24,color:C.coral},{h:60,bev:4,rough:.24,color:C.white},{h:9,bev:1.9,rough:.3,color:C.white}];const y=S.h*.5+150;
  for(const [a,b,c,x] of NUM){const w1=textPath(a,{size:560}).width,w2=textPath(b,{size:210}).width,g=26;const x0=x-(w1+g+w2)/2;S.geo.push({id:1,c:textPath(a,{size:560,align:'left',x:x0,y})},{id:2,c:textPath(b,{size:210,align:'left',x:x0+w1+g,y})},{id:3,c:textPath(c,{size:66,align:'left',x:x0+6,y:y+92,track:.5})});}seam(S);},
 setup(S,V){const w=S.w=new World(S,900);S.free=1;w.free=1;S.rate=1;for(let i=0;i<520;i++)this.drop(S,rnd(-900,3600),rnd(-200,S.h+100));w.free=1;[['basket',-345,.27,150,62],['tennis',470,.60,128,27],['soccer',1475,.74,190,60],['race',1440,.20,120,34,0],['basket',2990,.36,170,58],['tennis',2275,.30,110,27],['race',560,.16,100,32,4]].forEach(([t,x,y,z,r,k])=>w.big.push({type:t,k:k||0,x,y:S.h*y,z,r,vx:rnd(-30,30),vy:rnd(300,600),q:quat(),noGrab:1,sx:rnd(-3,3),sy:rnd(-3,3)}));},
 drop(S,x,y){const w=S.w;const i=w.add(x,y,rnd(-50,50),rnd(260,900));if(i<0)return;w.z[i]=R0+Math.pow(Math.random(),1.6)*150;w.ux[i]=rnd(-1,1);},
 take(S,x){const w=S.w;if(w.n<860){const i=w.add(x+rnd(-20,20),-rnd(0,320),rnd(-60,60),rnd(300,800));if(i>=0)w.z[i]=R0+Math.pow(Math.random(),1.6)*150;}return false;},pass:false,
 tick(S,dt,V){const p=S.p||0,w=S.w;const sk=1-ease(seg(p,0,.06))*(1-ease(seg(p,.94,1)));if(S.sk!==sk){S.sk=sk;for(const [i,h,c] of [[30,5,[.50,.50,.52]],[31,5.8,[.74,.74,.75]]]){setH(S,i,sk>.001?h*sk:-1);S.shC.set(c.map((v,q)=>S.plate[q]+(v-S.plate[q])*sk),i*4);S.shA[i*4+3]=.45*sk;}}const k=p<=0?1:p<.10?1-ease(p/.10):p>.90?ease((p-.90)/.10):0;S.slow=clamp((S.slow??1)+(V.idle<20?dt*2:-dt*.6));S.rate=k*S.slow;const d=dt*S.rate;w.live=d<1e-5?0:1;if(d<1e-5)return false;
  for(let i=0;i<w.n;i++){w.vy[i]+=1500*d;let x=w.x[i]+w.vx[i]*d,y=w.y[i]+w.vy[i]*d;const s=w.samp(x,y);if(s<R0){const h=w.hAt();if(w.z[i]<h+R0*.6){let gx=w._gx,gy=w._gy;const l=Math.hypot(gx,gy)||1;gx/=l;gy/=l;x+=gx*(R0-s);y+=gy*(R0-s);const vn=w.vx[i]*gx+w.vy[i]*gy;if(vn<0){w.vx[i]-=gx*vn*1.42;w.vy[i]-=gy*vn*1.42;w.vx[i]+=rnd(-14,14);}}}
   w.x[i]=x;w.y[i]=y;if((p<=0||p>=1)&&y>S.h+4){const N=V.by.stack;if(p>=1&&N.w&&N.w.n<110&&Math.random()<.35)N.w.add(x+S.x-N.x,0,w.vx[i],w.vy[i]*.7);y=1e5;}if(y>S.h+260){w.x[i]=rnd(S.xa??-900,S.xb??3600);w.y[i]=-rnd(20,420);w.vx[i]=rnd(-50,50);w.vy[i]=rnd(260,700);w.z[i]=R0+Math.pow(Math.random(),1.6)*150;}}
  for(const b of w.big){b.vy+=900*d;b.y+=b.vy*d;b.x+=b.vx*d;rotQ(b.q,1,0,0,b.sx*d);rotQ(b.q,0,1,0,b.sy*d);if(b.y>S.h+300){b.y=-300-rnd(0,300);b.vy=rnd(200,500);}}
  return true;},
 cam(S,V){const p=S.p||0;if(p<=0||p>=1)return null;const a=ease(seg(p,0,.17))*(1-ease(seg(p,.84,1)));const b=ease(seg(p,.80,1));const t=seg(p,.10,.86);const tx=2700*(t*.86+.14*ease(t))+0;
  const dist=1500+40*a;const yaw=-.66*a,pit=-.17*a;const x=clamp(tx,0,2700);const D0=V.D;const lead=a*120;
  return {cam:orbitCam(0,0,40*a,V.W*dist/D0,V.H*dist/D0,dist,yaw,pit,V.ex*(1-a)+V.ex*.25*a,V.ey*(1-a)+V.ey*.25*a),org:[S.x+x+lead*0,V.org[1]+a*30],ext:4200,steps:64,margin:1500,lens:15};},
 dom:()=>`<h2 class="sr">Every piece of the data stack. One provider.</h2><ul class="sr"><li>8 ms Avg. feed latency</li><li>99.9% Uptime SLA</li><li>5M+ Historical fixtures</li><li>25 yrs In the industry</li></ul>`};
import {MORE} from './products.js';
import {TAIL} from './tail.js';
export const SECTIONS=[hero,ms8,...MORE,...TAIL];
