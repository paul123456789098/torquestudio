// the same board hung upright: every section laid out again for a narrow screen. Design width 420, text column 372.
import {hero,ms8,C,u,rnd,gauss,ease,clamp,seg,seam,SP as SCREW} from './sections.js';
import {MORE,at,vis,rise,spineRails,modeP,cst,setLane} from './products.js';import {TAIL,modeT,T} from './tail.js';
import {lin,setH,orbitCam} from './render.js';import {textPath,rrPath,circPath,strokePath} from './font.js';import {World,R0,quat,rotQ} from './phys.js';
const [stack,scores,soccer,history,racing,line]=MORE,[years,trusted,build,faq,contact,foot]=TAIL;
const ext=(b,o)=>Object.defineProperties(Object.create(b),Object.getOwnPropertyDescriptors(o));
const L=-186,CW=372;const W100=(t,f)=>textPath(t,{size:100,font:f||'c7'}).width;const fit=(t,w)=>Math.min(...[].concat(t).map(q=>w/W100(q)*100));
const wide=(S,V)=>{S.lw=V.W+160;S.lx0=-S.lw/2;S.lh=S.h;S.ds=1.7;};
const lines=(S,id,ts,size,y,p,o={})=>ts.forEach((t,i)=>S.geo.push({id:Array.isArray(id)?id[i]:id,c:textPath(t,{size,align:'left',x:o.x??L,y:y+i*p,track:o.track||0})}));
const p17=n=>n*24.6; // height of n lines of running text
export function mode(m){modeP(m);modeT(m);SCREW.p=m?140:252;}
// ---------------------------------------------------------------- 1
// the sports balls never hide the button: they stop under it
function solidKey(S,V){S.w.cons.push(w=>{const q=S.keys&&S.keys[0];if(!q||!q.hw)return;for(const b of w.big){const c=(b.x>q.cx-q.hw-b.r*.5?q.cy+q.hh:V.barH)+b.r+3;if(b.y<c)b.y=c;}});}
const ZF=R0+38;const HT=['TxODDS','Sports Data','Platform','Powering the','World’s Leading','Sportsbooks'];
const M={};
M.hero=ext(hero,{need:['basket_c','basket_n','tennis_c','tennis_n'],h:V=>Math.max(V.sH,680),
 metrics(S,V){const H=S.h;const B=V.barH;S.size=Math.min(fit(HT,CW),(H-B-18-94-188)/(5*.95+.7));S.pitch=S.size*.95;S.y0=B+22+S.size*.7;S.ty=S.y0+S.pitch*5+S.size*.2+16;S.lt=Math.max(S.ty+p17(3)+54,H-310);S.sg=3.7;S.sw=9;S.pk=Math.min(13.4,(H-S.lt)/20-1.1);S.gw=46;S.fw=196;S.rk=.55;
  const z=S.size/65.97;S.big0=[{type:'basket',x:150,y:S.y0+S.pitch*3-S.size*.7-14.8*z,r:42,q:[-.42,-.825,.362,-.112]},{type:'tennis',x:L+327.9*z,y:S.y0+S.pitch*4-S.size*.7-5.85,r:18,q:[.487,.044,.743,-.457]}];},
 build(S,V){const H=S.h;wide(S,V);S.plate=[...C.coral,.46];const p=24,Q=S.L_={p,top:S.lt,n:Math.ceil(S.lw/2/p)};S.shapes=[null];
  HT.forEach((t,i)=>{S.geo.push({id:i+1,c:textPath(t,{size:S.size,align:'left',x:L-2,y:S.y0+i*S.pitch,track:.2})});S.shapes[i+1]={h:36,bev:2.2,rough:.26,color:C.white};});
  S.shapes[7]={h:12,bev:.9,rough:.2,metal:1,color:C.steel};for(let i=-Q.n;i<=Q.n;i++)S.geo.push({id:7,c:rrPath(i*p+p/2-1.4,Q.top,2.8,H-Q.top+40,1.4)});
  S.pins=[];for(let r=0;r<2;r++)for(let i=-6;i<=6;i++)S.pins.push([i*48+(r%2?24:0),Q.top-42+r*22,3.4,26]);},
 setup(S,V){hero.setup.call(this,S,V);S.w.bigL=-190;S.w.bigR=192;solidKey(S,V);},
 // one half of the stream runs over the face of the letters straight to the lanes, the other half goes between the letters and waits when they are full
 tick(S,dt,V){const w=S.w;w.lay=1;hero.tick.call(this,S,dt,V);const y=S.ty-26;for(let i=0;i<w.n;i++)if(w.z[i]>R0&&w.y[i]>y)w.z[i]=Math.max(R0,w.z[i]-dt*190);},
 feed(S,dt,rate){const w=S.w,T=S.L_.top-50;let up=0;for(let i=0;i<w.n;i++)if(w.y[i]<T&&w.z[i]<R0+1)up++;S.acc=(S.acc||0)+dt*rate;while(S.acc>1){S.acc--;if(Math.random()<.55){const i=w.add(clamp(gauss()*62,-190,190),-20-rnd(0,40),rnd(-50,50),rnd(60,200));if(i>=0)w.z[i]=ZF;continue;}if(up++>22)continue;const x=Math.random()<.45?gauss()*40-40:rnd(-192,46);w.add(Math.min(46,x),-14-rnd(0,30),rnd(-90,60),rnd(60,200));}},
 dom:(S,V)=>`<h1 class="sr">TxODDS Sports Data Platform Powering the World’s Leading Sportsbooks</h1><p class="t navy" ${at(L,S.ty,CW)}>25 years of verified sports data, ultra-low-latency odds, and mission-critical trading infrastructure.</p><a class="key" data-key href="#contact" ${at(54,S.y0-S.size*.7-2,132)}><span>Get Started</span></a>`});
// ---------------------------------------------------------------- 2 the fall along the numbers: the page itself moves, the board tips away
const NM=[['8','ms','Avg. feed latency'],['99.9','%','Uptime SLA'],['5','M+','Historical fixtures'],['25','yrs','In the industry']];
M.speed=ext(ms8,{exitX:0,pin:undefined,prog:1,
 metrics(S,V){let y=96;S.nm=NM.map(([a,b,c])=>{const g=5,k=W100(a)+g+W100(b)*.375;const s=Math.min(CW/k*100,392);y+=s*.7;const o={a,b,c,s,x:-(k*s/100)/2,w1:W100(a)*s/100,g:g*s/100,y};y+=62+132;return o;});S.nh=y-132+70;},
 h:(V,S)=>Math.max(S.nh||1600,V.H*1.7),
 build(S,V){wide(S,V);S.ds=1.5;S.plate=[...C.navyP,.36];S.shapes=[null,{h:58,bev:4,rough:.24,color:C.coral},{h:34,bev:3,rough:.24,color:C.white},{h:8,bev:1.7,rough:.3,color:C.white}];
  for(const o of S.nm)S.geo.push({id:1,c:textPath(o.a,{size:o.s,align:'left',x:o.x,y:o.y})},{id:2,c:textPath(o.b,{size:o.s*.375,align:'left',x:o.x+o.w1+o.g,y:o.y})},{id:3,c:textPath(o.c,{size:46,align:'left',x:Math.max(L,o.x),y:o.y+60,track:.4})});seam(S);},
 setup(S,V){const w=S.w=new World(S,420);S.free=1;w.free=1;w.bigL=-158;w.bigR=158;S.rate=1;S.xa=-330;S.xb=330;for(let i=0;i<300;i++)this.drop(S,rnd(-330,330),rnd(-200,S.h+100));[['basket',-120,.17,96,46],['tennis',128,.33,84,20],['soccer',104,.52,112,42],['race',-138,.45,72,24,0],['basket',150,.80,110,42],['tennis',-150,.70,80,20],['race',40,.93,70,24,4]].forEach(([t,x,y,z,r,k])=>w.big.push({type:t,k:k||0,x,y:S.h*y,z,r,vx:rnd(-20,20),vy:rnd(240,480),q:quat(),noGrab:1,sx:rnd(-3,3),sy:rnd(-3,3)}));},
 drop(S,x,y){const w=S.w;const i=w.add(x,y,rnd(-40,40),rnd(260,800));if(i<0)return;w.z[i]=R0+Math.pow(Math.random(),1.6)*96;},
 take(S,x){const w=S.w;if(w.n<400){const i=w.add(x+rnd(-20,20),-rnd(0,320),rnd(-50,50),rnd(300,700));if(i>=0)w.z[i]=R0+Math.pow(Math.random(),1.6)*96;}return false;},
 cam(S,V){const p=S.p||0;if(p<=0||p>=1)return null;const a=ease(seg(p,0,.17))*(1-ease(seg(p,.83,1)));const D=V.D*(1+.06*a);return {cam:orbitCam(0,0,24*a,V.W*D/V.D,V.H*D/V.D,D,-.20*a,.60*a,V.ex*(1-a),V.ey*(1-a)),org:[S.x,V.org[1]],ext:1700,steps:64,margin:900,lens:8,solo:S};}});
// ---------------------------------------------------------------- 3
const ST=['Every piece','of the data','stack. One','provider.'];
M.stack=ext(stack,{h:(V,S)=>S.H0||1230,
 metrics(S,V){S.s1=fit(ST,CW-4);S.p1=S.s1*.94;S.y1=34+S.s1*.7;S.y2=S.y1+S.p1*3+S.s1*.2+18;const b=S.b0=S.y2+p17(3)+64;S.b1=b+66;S.b2=b+148;S.b3=S.b2+58;S.s4=fit(['Tx FUSION'],326);S.y4=S.b3+42+S.s4*.7;S.y5=S.y4+S.s4*.94+28;S.y6=S.y5+p17(5)+16;S.H0=S.y6+58+20+66+38;S.ww=196;S.fw=188;S.cap=90;S.rk=.5;S.t2=S.y4-60;},
 build(S,V){wide(S,V);S.plate=[...C.paper,.42];S.shapes=[null,{h:0,bev:2.2,rough:.24,color:C.navyP},{h:0,bev:2.2,rough:.24,color:C.navyP},{h:24,bev:1.7,rough:.18,metal:1,color:C.steel},{h:0,bev:2.4,rough:.24,color:C.coral},{h:0,bev:2.4,rough:.24,color:C.coral}];
  lines(S,[1,1,2,2],ST,S.s1,S.y1,S.p1);
  const lv=(y,n,s,d)=>{for(let i=0;i<n;i++){const c=(i-(n-1)/2)*2*s;for(const k of [-1,1])S.geo.push({id:3,c:strokePath([[c+k*(s-4),y-20],[c+k*(s-4),y-4],[c+k*(s-10),y],[c+k*16,y+d]],5.6)});}};lv(S.b0,4,49,13);lv(S.b1,2,98,26);
  const X=cst.SP.x;S.geo.push({id:3,c:strokePath([[-192,S.b2-20],[-192,S.b2-4],[-186,S.b2],[X-16,S.b3-8],[X-16,S.b3+6]],5.6)});S.geo.push({id:3,c:strokePath([[X+16,S.b2-20],[X+16,S.b3+6]],5.6)});
  spineRails(S,3,S.b3,S.h+30);seam(S);lines(S,[4,5],['Tx FUSION','ODDS'],S.s4,S.y4,S.s4*.94);},
 dom:(S,V)=>`<h2 class="sr">Every piece of the data stack. One provider.</h2><p class="t navy" ${at(L,S.y2,CW)}>Live odds, verified scores, historical depth, racing, and on-chain access. One system, no gaps.</p><h3 class="sr">Tx FUSION ODDS</h3><p class="t navy" ${at(L,S.y5,322)}>The fastest live odds feed in the market. 8–10ms latency. Real-time updates. Built for trading teams who can’t afford to be second.</p><a class="key" data-key href="https://txodds.net/our-products/tx-fusion-odds/" ${at(L,S.y6)}><span>Find out more</span></a><p class="t navy sm" ${at(L,S.y6+76,322)}>Aggregated from 250+ bookmakers across 30+ sports and 100+ market types.</p>`});
// ---------------------------------------------------------------- 4
M.scores=ext(scores,{need:['m_court_c','m_court_p','basket_c','basket_n'],
 tap(S,X,Y){const b=S.ball,h=cst.HOOP;if(Math.hypot(X-b.x,Y-b.y)<b.r*1.7||Math.abs(X-h.x)<150&&Math.abs(Y-h.y)<190){if(Math.hypot(b.vx,b.vy)<90)this.shoot(S,S.w,h.y-170);return true;}return false;},
 h:()=>1010,
 build(S,V){const b=cst.HOOP;wide(S,V);S.plate=[...lin('#C9935A'),.3];S.bx=-118;S.br=48;S.bL=-V.W/2+3;S.bR=cst.SP.x-20;S.tex={a:'m_court_c',b:'m_court_p',k:1,x:b.x-392,y:b.y-350,w:784,h:1000,m:[1,1,1,.16]};
  S.shapes=[null,{h:24,bev:1.7,rough:.18,metal:1,color:C.steel},{h:0,bev:2.4,rough:.24,color:C.white},{h:20,bev:3,rough:.22,color:C.white},{h:26,bev:1.5,rough:.3,color:C.coral},{h:0,bev:1,rough:.3,color:C.white}];spineRails(S,1,-30,S.h+30);seam(S);
  const s=fit(['Tx SCORES'],326);S.geo.push({id:2,c:textPath('Tx SCORES',{size:s,align:'left',x:L-1,y:50+s*.7})},{id:5,c:rrPath(S.lx0-10,b.y-199,S.lw+20,11,1)});S.geo.push({id:3,c:rrPath(b.x-138,b.y-178,276,186,14)});
  S.geo.push({id:4,c:rrPath(b.x-62,b.y-104,124,5,2)},{id:4,c:rrPath(b.x-62,b.y-104,5,96,2)},{id:4,c:rrPath(b.x+57,b.y-104,5,96,2)},{id:4,c:rrPath(b.x-62,b.y-13,124,5,2)});S.tb=50+s*.7;},
 dom:(S,V)=>`<h3 class="sr">Tx SCORES</h3><p class="t navy" ${at(L,136,326)}>The only verified, in-venue play-by-play data for US college football and basketball. Accuracy that comes from being in the building.</p><a class="key" data-key="white" href="https://txodds.net/our-products/tx-scores/" ${at(L,136+p17(5)+10)}><span>Find out more</span></a>`});
// ---------------------------------------------------------------- 5
M.soccer=ext(soccer,{need:['m_grass_a','m_grass_s','soccer_c','soccer_n'],
 tap(S,X,Y){const b=S.ball,x=(X-b.x)/b.r,y=(Y-b.y)/b.r;if(x*x+y*y>1)return false;b.w=[y*6,x*6+(x<0?-2:2),0];return true;},
 h:(V,S)=>S.H0||880,
 metrics(S,V){S.br=140;S.bx=-26;S.by=206;S.bz=128;S.s1=fit(['Tx SOCCER'],326);S.y1=S.by+S.br+52+S.s1*.7;S.y2=S.y1+S.s1*.94+28;S.y3=S.y2+p17(6)+14;S.H0=S.y3+58+48;},
 build(S,V){wide(S,V);S.plate=[.05,.12,.02,.8];S.tex={a:'m_grass_a',b:'m_grass_s',k:2,x:-392,y:S.by+4-222,w:784,h:857,m:[2.6,2.0,1,0]};
  S.shapes=[null,{h:24,bev:1.7,rough:.18,metal:1,color:C.steel},{h:0,bev:2.4,rough:.24,color:C.white},{h:0,bev:2.4,rough:.24,color:C.white}];spineRails(S,1,-30,S.h+30);seam(S);seam(S,S.h-16);lines(S,[2,3],['Tx SOCCER','ELITE'],S.s1,S.y1,S.s1*.94);},
 dom:(S,V)=>`<h3 class="sr">Tx SOCCER ELITE</h3><p class="t w" ${at(L,S.y2,322)}>Lacerta-powered soccer pricing across 350+ leagues. Sharper margins, market-leading latency, and coverage from La Liga to the lower tiers.</p><a class="key" data-key href="https://txodds.net/our-products/tx-soccer-elite/" ${at(L,S.y3)}><span>Find out more</span></a>`});
// ---------------------------------------------------------------- 6
M.history=ext(history,{h:V=>Math.max(V.H*1.02,760),touch:'free',tap(S,X,Y){S.imp.push([X,Y,0]);return true;},
 build(S,V){S.lw=V.W+60;S.lx0=-S.lw/2;S.lh=S.h;S.ds=.5;S.plate=[.01,.02,.05,.4];S.shapes=[null];const p=11.6,rp=p*.866;const nx=Math.ceil(S.lw/p)+1,ny=Math.ceil(S.h/rp)+1;S.nx=nx;S.ny=ny;S.hp=new Float32Array(nx*ny);S.hv=new Float32Array(nx*ny);S.tg=null;S.st=undefined;S.up=36;S.r2=4200;
  S.wall={p,rp,x0:S.lx0,y0:0,q:[0,S.h-146,192,116],qc:C.navyP,hm:50,ph:40};
  const mk=d=>{const c=new OffscreenCanvas(nx*8,ny*8),x=c.getContext('2d');x.scale(8/p,8/rp);x.translate(-S.lx0,0);x.fillStyle='#fff';d(x);const im=x.getImageData(0,0,nx*8,ny*8).data;const o=new Float32Array(nx*ny);for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){let s=0;for(let b=0;b<8;b++)for(let a=0;a<8;a++){const X=Math.min(nx*8-1,i*8+a+(j&1?4:0));s+=im[((j*8+b)*nx*8+X)*4+3];}o[j*nx+i]=clamp((s/64/255-.12)*1.5);}return o;};
  const tx=(x,t,s,Y)=>{const P=new Path2D();for(const c of textPath(t,{size:s,x:0,y:Y})){c.forEach((q,i)=>i?P.lineTo(q[0],q[1]):P.moveTo(q[0],q[1]));P.closePath();}x.fill(P);};const Y=V.barH+(S.h-250-V.barH)*.5+78;
  S.masks=[mk(x=>tx(x,'5M+',fit(['5M+'],380),Y)),mk(x=>tx(x,'800+',fit(['800+'],384),Y)),mk(x=>{x.beginPath();x.moveTo(-300,S.h);for(let q=-300;q<=300;q+=5)x.lineTo(q,S.h-30-S.h*.74*Math.exp(-.5*(q/72)**2));x.lineTo(300,S.h);x.fill();})];S.flat=new Float32Array(nx*ny);},
 dom:(S,V)=>`<h3 class="sr">Tx HISTORICAL ODDS</h3><div class="plq" ${at(L+18,S.h-240,CW-40)}><b>Tx HISTORICAL ODDS</b><p>Five million fixtures. Three decades of betting model intelligence. The historical data archive serious quants actually use.</p><a href="https://txodds.net/our-products/tx-lab/">Find out more</a></div>`});
// ---------------------------------------------------------------- 7 the race still goes sideways
M.racing=ext(racing,{need:['m_sand_a','m_sand_s','race_c'],h:V=>Math.max(V.H,640),get exitX(){return cst.RL;},
 metrics(S,V){const H=S.h,two=S.two=H>=790;S.s2=two?fit(['SPORTED'],326):fit(['Tx ALL SPORTED'],CW);S.s3=two?112:98;const tb=two?S.s2*1.6+72:S.s3*.7+76;S.y0=V.barH+tb;S.ln=clamp((H-S.y0-158)/6,44,66);S.y1=S.y0+6*S.ln;setLane(S.ln);},
 build(S,V){const RL=cst.RL,LN=S.ln;S.lx0=-260;S.lw=RL+520;S.lh=S.h;S.ds=1.4;S.plate=[.36,.225,.13,.95];S.br=LN*.42;S.st0=-142;S.end=RL+92;S.spr=.42;const y0=S.y0,y1=S.y1;S.mid=(y0+y1)/2;S.tex={a:'m_sand_a',b:'m_sand_s',k:2,x:-300,y:(S.h-1000)/2,w:2480,h:1000,m:[2.7,1.18,1,1]};
  S.shapes=[null,{h:28,bev:3.4,rough:.25,color:C.white},{h:0,bev:2.4,rough:.24,color:C.white},{h:38,bev:2.6,rough:.26,color:C.navyP},null,{h:0,bev:2.4,rough:.24,color:C.white}];
  for(const y of [y0-22,y1+22])S.geo.push({id:1,c:rrPath(S.lx0-10,y-5,S.lw+20,10,5)});
  for(let i=0;i<=6;i++)S.geo.push({id:3,c:rrPath(-182,y0+i*LN-4,96,8,3)});S.geo.push({id:3,c:rrPath(-196,y0-4,22,6*LN+8,5)});
  const s=S.s2;if(S.two)lines(S,2,['Tx ALL','SPORTED'],s,y0-50-s*.9,s*.9);else lines(S,2,['Tx ALL SPORTED'],s,y0-50,s);
  [['SIX PRODUCTS.',330],['ONE FEED.',1010],['EVERY EDGE.',RL-186]].forEach(([t,x],i)=>{const z=i===2?fit(['EVERY EDGE.'],CW):S.s3;S.geo.push({id:i===1?7:5,c:textPath(t,{size:z,align:'left',x,y:y0-50})});});
  const fx=S.fx=RL-104;S.shapes[8]={h:3,bev:.8,rough:.3,color:C.white};S.shapes[9]={h:3,bev:.8,rough:.3,color:C.navyP};S.shapes[7]={h:0,bev:2.4,rough:.24,color:C.coral};const q=LN/2;for(let a=0;a<3;a++)for(let b=0;b<12;b++)S.geo.push({id:(a+b)%2?8:9,c:rrPath(fx+a*q+.6,y0+b*q+.6,q-1.2,q-1.2,1.4)});seam(S);},
 dom:(S,V)=>`<h3 class="sr">Tx ALL SPORTED</h3><p class="sr">SIX PRODUCTS. ONE FEED. EVERY EDGE.</p><div class="slide"><p class="t navy" ${at(L,S.y1+42,CW)}>Horse and greyhound racing, fully integrated. Odds, pre-race content, and live updates in one unified feed so you’re not juggling three providers.</p><a class="key" data-key href="https://txodds.net/our-products/tx-all-sported/" ${at(cst.RL+L,S.y1+48)}><span>Find out more</span></a></div>${[0,1,2,3,4,5].map(()=>'<span class="od"></span>').join('')}`});
// ---------------------------------------------------------------- 8
M.line=ext(line,{grabZ:78,h:(V,S)=>S.H0||800,
 metrics(S,V){S.lth=46;S.lay=[58,78,98];S.s1=fit(['LINE'],376);S.top=96;S.by=S.top+34+S.s1*1.62;S.y2=S.by+58;S.H0=S.y2+p17(5)+16+58+62;},
 // three strands at three depths: they swing past each other and never tangle
 setup(S,V){line.setup.call(this,S,V);S.w.solo=1;S.st.forEach((s,k)=>{for(let i=0;i<s.n;i++)S.w.z[s.i0+i]=S.lay[k];});},
 build(S,V){wide(S,V);S.plate=[...C.navyP,.36];S.shapes=[null,{h:0,bev:3.4,rough:.22,color:C.coral},{h:0,bev:3.4,rough:.22,color:C.white},...S.lay.map(z=>({h:z+7,bev:3,rough:.18,metal:1,color:C.steel}))];S.geo.push({id:2,c:textPath('Tx',{size:S.s1,align:'left',x:-188,y:S.by-S.s1*.86})},{id:1,c:textPath('LINE',{size:S.s1,align:'left',x:-188,y:S.by})});
  S.hk=[[177,S.by+26],[126,S.by-96],[70,S.by-206]];S.hk.forEach(([q],i)=>{for(const k of [-1,1])S.geo.push({id:3+i,c:circPath(k*q,S.top,8)});});seam(S);},
 dom:(S,V)=>`<h3 class="sr">Tx LINE</h3><p class="t w" ${at(L,S.y2,CW)}>Blockchain-ready betting data with immutable odds feeds and on-chain audit trails. For operators who need provably fair infrastructure.</p><a class="key" data-key href="https://txodds.net/our-products/tx-line/" ${at(L,S.y2+p17(5)+6)}><span>Find out more</span></a>`});
// ---------------------------------------------------------------- 9 one plate at a time: from the left, from the right, from above
const JM=74,XA=98; // XA: how far a plate reaches over the middle
M.years=ext(years,{h:V=>Math.max(V.H,660),pin:()=>3.1,
 metrics(S,V){S.fl=S.h-3;const z=S.s1=Math.min(fit(['25 years','of getting','it right.'],CW),S.h*.128);S.sig=4.2;S.ty=JM+16+z*2.56+z*.2+14;S.N=Math.round(clamp((S.fl-S.ty-p17(4)-50)/20,9,15)*S.sig*2.5066)+8;S.hb=S.N/(V.W/20.4)*17.4;S.pt=JM;S.pb=S.fl-S.hb-3;},
 build(S,V){wide(S,V);S.plate=[...C.coral,.46];const p=24;S.peak=(S.N-8)/(S.sig*2.5066);const Q=S.L_={p,top:S.fl-S.peak*20-26,n:Math.ceil(S.lw/2/p)};S.shapes=[null,{h:36,bev:2.4,rough:.26,color:C.white},{h:36,bev:2.4,rough:.26,color:C.white},{h:12,bev:.9,rough:.2,metal:1,color:C.steel}];
  const z=S.s1;S.y1=JM+16+z*.7;S.geo.push({id:1,c:textPath('25 years',{size:z,align:'left',x:L-2,y:S.y1})},{id:2,c:textPath('of getting',{size:z,align:'left',x:L-2,y:S.y1+z*.93})},{id:2,c:textPath('it right.',{size:z,align:'left',x:L-2,y:S.y1+z*1.86})});
  for(let i=-Q.n;i<=Q.n;i++)S.geo.push({id:3,c:rrPath(i*p+p/2-1.4,Q.top,2.8,S.fl-Q.top,1.4)});seam(S);},
 setup(S,V){S.K=Math.floor((V.W/2-8)/24);years.setup.call(this,S,V);S.xl=-V.W/2-34;S.xr=V.W/2+34;},
 bell(S){const w=S.w,L=S.L_;w.n=0;const T=[];let sum=0;for(let i=-S.K;i<=S.K;i++){const t=S.peak*Math.exp(-.5*(i/S.sig)**2)+.3;T.push([i,t]);sum+=t;}let e=0;for(const [i,t] of T){e+=t*S.N/sum;const n=Math.round(e);e-=n;for(let k=0;k<n;k++)w.add(i*L.p+rnd(-.3,.3),S.fl-R0-k*R0*2,0,0);}w.sl.fill(1,0,w.n);},
 pack(S){const w=S.w,X=S.lw/2-80;w.n=0;let y=S.fl-R0,r=0;while(w.n<S.N&&y>JM){const o=r&1?R0:0;for(let x=-X+R0+o;x<=X-R0+.01&&w.n<S.N;x+=2*R0)w.add(x+rnd(-.1,.1),y,0,0);y-=R0*1.732;r++;}w.sl.fill(1,0,w.n);},
 tick(S,dt,V){const w=S.w,p=S.p||0,W2=V.W/2;const d=(V.off-S.y)/V.H;if(p>=1&&!S.open&&S.d0<.08&&d>=.08){S.open=1;w.wake();}if(S.open&&(d>1.03||d<.03)){S.open=0;this.pack(S);}S.d0=d;
  const k=1-ease(seg(p,.012,.08));setH(S,1,k>.001?36*k:-1);setH(S,2,k>.001?36*k:-1);T.tint(S,1,C.coral,C.white,k);T.tint(S,2,C.coral,C.white,k);const f=S.form||S.mess&&p<.07?0:1-ease(seg(p,.02,.07));setH(S,3,f>.001?12*f:-1);T.tint(S,3,C.coral,C.steel,f);S.shA[15]=f>.02?1:0;if(f<.7&&!S.mess&&!S.form){S.mess=1;w.wake();}
  const out=W2+34,qa=ease(seg(p,.03,.18))*(1-ease(seg(p,.37,.48))),qb=ease(seg(p,.39,.54))*(1-ease(seg(p,.72,.82)));const tl=-out+(out+XA)*qa,tr=out-(out+XA)*qb;const x0=S.xl,x1=S.xr,y0=S.yb;S.xl=T.step(S.xl,tl,1500*dt);S.xr=T.step(S.xr,tr,1500*dt);w.wallL=Math.max(S.xl,-W2-1);w.wallR=Math.min(S.xr,W2+1);
  if(S.mess&&!S.form&&p<.06&&p<=(S.p0||0)&&S.xl<-W2+60)this.gather(S);S.p0=p;
  if(S.form){const q=S.form;if(p>.08){S.form=null;w.wake();}else{q.t+=dt/.62;const e=ease(q.t);for(let i=0;i<w.n;i++){w.x[i]=q.a[i*2]+(q.b[i*2]-q.a[i*2])*e;w.y[i]=q.a[i*2+1]+(q.b[i*2+1]-q.a[i*2+1])*e-Math.sin(e*Math.PI)*q.c[i];w.vx[i]=w.vy[i]=0;w.sl[i]=1;}if(q.t>=1){S.form=null;S.mess=0;}}}
  // the plate from above lies down on whatever is left
  const Y=S._y||(S._y=new Float32Array(1200));for(let i=0;i<w.n;i++)Y[i]=w.y[i];let top=S.fl;if(w.n>12){const q=Y.subarray(0,w.n);q.sort();top=q[3]-R0;}const go=ease(seg(p,.76,.95));S.keys[2]&&(S.keys[2].el.style.visibility=go>0?'visible':'hidden');const TY=-14+(Math.min(Math.max(top+1.5,S.pb-22),S.pb+4)+14)*go;S.yb=T.step(S.yb,go>0?TY:-14,1500*dt);w.ceil=go>.02?S.yb:null;
  const mv=Math.abs(S.xl-x0)+Math.abs(S.xr-x1)+Math.abs(S.yb-y0)>.05;if(mv)w.wake();if(!S.form)w.step(dt);
  const K=S.keys;if(K.length>2){K[0].ox=S.xl-XA;K[1].ox=S.xr+XA;K[2].oy=S.yb-S.pb;K[2].h=30*Math.min(1,go*24);K[0].h=30*Math.min(1,qa*24);K[1].h=30*Math.min(1,qb*24);for(const [i,q] of [[0,qa],[1,qb]])K[i].el.style.visibility=q>.001?'visible':'hidden';}if(S.par){const o=1-ease(seg(p,.008,.05));S.par.style.opacity=o.toFixed(3);S.par.style.visibility=o<.01?'hidden':'visible';}
  let act=mv||!!S.form;if(!act)for(let i=0;i<w.n;i++)if(w.sl[i]<=.45){act=true;break;}w.live=act?1:0;return act;},
 dom(S,V){const W2=V.W/2,jw=W2+XA+40,jh=S.fl-JM;return `<h2 class="sr">25 years of getting it right.</h2><p class="t navy par" ${at(L,S.ty,CW)}>Since 2000, TxODDS has been streaming fast, reliable odds to every corner of the world. Global teams, 24/7 support, zero tolerance for downtime.</p>
<div class="jaw" data-key="navy" data-slab data-h="30" data-r="10" ${at(XA-jw,JM,jw,`height:${u(jh)}`)}><div class="in" style="left:${u(jw-XA+L)};width:${u(XA-L-22)}"><h3>Price faster, hold more margin.</h3><p>At 8-10ms, your feeds update before the market moves. That speed translates directly into margin your competitors leave behind.</p></div></div>
<div class="jaw" data-key="navy" data-slab data-h="30" data-r="10" ${at(-XA,JM,jw,`height:${u(jh)}`)}><div class="in" style="left:${u(24)};width:${u(XA-L-24)}"><h3>Tighter lines, less exposure.</h3><p>Consensus pricing from multiple sources closes the spread before it can be exploited. Your book stays balanced without manual intervention.</p></div></div>
<div class="jaw prs" data-key="white" data-slab data-h="30" data-r="10" ${at(-W2+7,S.pt,V.W-14,`height:${u(S.pb-S.pt)}`)}><div class="in" style="left:${u(W2-7+L)};width:${u(CW-10)}"><h3>Settle every bet with certainty.</h3><p>Scout-verified, blockchain-confirmed results mean zero ambiguity at settlement. When a result is on-chain, there is nothing left to dispute.</p></div></div>`;}});
// ---------------------------------------------------------------- 10
const TM=[[-98,300,.82,62],[104,344,.86,96],[-102,440,.86,74],[96,482,.80,70],[-96,580,.80,72],[102,622,.86,76],[-104,722,.84,78],[94,760,.80,72],[-94,862,.86,76],[104,902,.86,78],[-104,1000,.80,72],[94,1040,.84,74],[-98,1138,.84,74],[102,1176,.80,72]];
M.trusted=ext(trusted,{h:()=>1276,
 build(S,V){wide(S,V);S.tgs=TM;S.plate=[...C.paper,.42];S.shapes=[null,{h:0,bev:2.4,rough:.24,color:C.navyP},{h:32,bev:2.2,rough:.18,metal:1,color:C.steel}];const s=fit(['THE INDUSTRY'],CW);S.hy=46+s*1.66;S.fw=190;S.cap=70;S.rk=.45;lines(S,1,['TRUSTED BY','THE INDUSTRY'],s,46+s*.7,s*.94);for(const [x,y,,l] of TM)S.geo.push({id:2,c:circPath(x,y-l,5)});seam(S);}});
// ---------------------------------------------------------------- 11
M.build=ext(build,{h:(V,S)=>S.H0||1400,
 metrics(S,V){S.s1=fit(['the teams'],CW-10);S.y1=40+S.s1*.7;S.y2=S.y1+S.s1*1.88+30;S.jy=S.y2+p17(3)+22;const k=S.js=30.5;S.jh=6*47+44;S.y3=S.jy+S.jh+38;S.y4=S.y3+526;S.H0=S.y4+58+92;S.f0=-196;S.f1=196;S.cap=60;S.rk=.45;S.hb=44;S.hj=18;S.vb=.7;S.vj=.8;S.vz=S.H0/V.H+.9;},
 build(S,V){wide(S,V);S.ds=2;S.plate=[...C.navyP,.36];S.shapes=[null,{h:0,bev:2.8,rough:.22,color:C.coral},{h:0,bev:2.4,rough:.24,color:C.white},{h:24,bev:1.7,rough:.18,metal:1,color:C.steel}];S.geo.push({id:1,c:T.brace(-194,S.jy,42,S.jh,15,1)},{id:1,c:T.brace(194,S.jy,42,S.jh,15,-1)});
  T.JS.forEach(([k,v],i)=>{S.shapes[4+i*2]={h:0,bev:1.4,rough:.24,color:C.white};S.shapes[5+i*2]={h:0,bev:1.4,rough:.24,color:C.coral};const y=S.jy+44+i*47;const a=textPath(`"${k}": `,{size:S.js,align:'left',x:-142,y,track:.3});S.geo.push({id:4+i*2,c:a},{id:5+i*2,c:textPath(`"${v}"`,{size:S.js,align:'left',x:-142+a.width+6,y,track:.3})});});
  lines(S,2,['Built for','the teams','who build.'],S.s1,S.y1,S.s1*.94);S.geo.push({id:3,c:strokePath([[-S.lw/2-10,S.h-56],[S.lw/2+10,S.h-38]],6.4)});seam(S);},
 dom:(S,V)=>`<h2 class="sr">Built for the teams who build.</h2><p class="t w" ${at(L,S.y2,CW)}>Everything you need to integrate, validate, and ship. The details are in the hub.</p><div class="dv w" ${at(L,S.y3,CW)}><div><h3>For developers</h3><p><b>Clean APIs. No legacy friction.</b> Every TxODDS product delivers via JSON. Documented, versioned, and ready to plug into your existing stack without an onboarding call.</p></div><div><h3>For quants</h3><p><b>5M+ fixtures. Model-ready.</b> Backtest across three decades of verified historical data. Stress-test pricing strategies before you go live. The archive is deep enough to trust.</p></div><div><h3>For every stack</h3><p><b>Sportsbook, prediction market, or HFT desk.</b> Whether you’re pricing markets or building dApps, the infrastructure adapts. One integration. Every use case.</p></div></div><a class="key" data-key href="https://txodds.net/developer-hub/" ${at(L,S.y4)}><span>Visit the developer hub</span></a>`});
// ---------------------------------------------------------------- 12
M.faq=ext(faq,{build(S,V){wide(S,V);S.lh=T.FY+60;S.plate=[...C.paper,.42];S.shapes=[null,{h:0,bev:2.4,rough:.24,color:C.coral}];const s=fit(['Frequently','Questions'],CW);lines(S,1,['Frequently','Asked','Questions'],s,40+s*.7,s*.92);seam(S);}});
// ---------------------------------------------------------------- 13
M.contact=ext(contact,{h:()=>T.PY+T.PH+56,
 build(S,V){contact.build.call(this,S,V);wide(S,V);S.geo=S.geo.filter(g=>g.id===2);S.shapes[1].bev=2.6;const s=fit(['Contact'],CW-14);lines(S,1,['Contact','TxODDS'],s,40+s*.7,s*.92);seam(S);S.yc=40+s*1.62+30;},
 dom(S,V){const s=fit(['Contact'],CW-14);return contact.dom.call(this,S,V).replace(/<div class="ct navy" style="[^"]*"/,`<div class="ct navy" ${at(L,40+s*1.62+42,CW)}`);}});
// ---------------------------------------------------------------- 14
M.foot=ext(foot,{h:()=>1190,
 build(S,V){wide(S,V);S.plate=[...C.navyP,.36];S.shapes=[null,{h:48,bev:3.6,rough:.22,color:C.white}];S.bl=S.h-126;const z=S.sz=fit(['ODDS'],388);S.fr=46;S.fw=196;S.geo.push({id:1,c:textPath('Tx',{size:z,align:'left',x:-194,y:S.bl-z*.80})},{id:1,c:textPath('ODDS',{size:z,align:'left',x:-194,y:S.bl})});seam(S);},
 setup(S,V){const w=S.w=new World(S,420);w.fr=.05;w.wallL=-V.W/2;w.wallR=V.W/2;w.bigL=-192;w.bigR=192;w.floor=()=>S.bl;S.acc=0;S.left=130;[['basket',90,46],['soccer',150,40],['tennis',60,19],['race',176,24,0],['race',120,24,4]].forEach(([t,x,r,k],i)=>w.big.push({type:t,k:k||0,x,y:-60-i*74,vx:0,vy:rnd(100,400),r,q:quat(),e:.5,hide:1}));},
 dom:()=>foot.dom().replace(/<div class="br" style="[^"]*"/,`<div class="br" ${at(L,62,CW)}`).replace(/<nav style="[^"]*"><h4>Our/,`<nav ${at(L,262,190)}><h4>Our`).replace(/<nav style="[^"]*"><h4>Useful/,`<nav ${at(34,262,152)}><h4>Useful`).replace(/<nav style="[^"]*"><h4>Legal/,`<nav ${at(L,540,CW)}><h4>Legal`)});
export const MOB=M;
