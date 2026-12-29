// the whole film: which shot is on the screen at a given place of the page and what lives in it
import {boot} from './gl.js';import {Post} from './post.js';import {Shots,camera,mixCam} from './shot.js';import {Wall} from './wall.js';import {bitmap,upload,json,loopTex,bytes,MEM} from './load.js';
const cl=(x,a=0,b=1)=>x<a?a:x>b?b:x,ss=x=>(x=cl(x),x*x*(3-2*x)),seg=(x,a,b)=>cl((x-a)/(b-a)),mix=(a,b,k)=>a+(b-a)*k;
const hs=(i,p)=>{const x=Math.sin(i*127.1+p*311.7)*43758.5453;return x-Math.floor(x)},wob=(s,p)=>{const a=Math.floor(s),f=s-a;return hs(a,p)*(1-f)+hs(a+1,p)*f};
export const T={push:1.25,boom:2.02,lit:2.62,g0:2.72,gs:.2,ng:16};T.g1=T.g0+(T.ng-1)*T.gs;T.pin1=T.g1+.22;
T.p0=T.pin1+1;T.ps=.24;T.p1=T.p0+9*T.ps;T.n0=T.p1+1;T.n1=T.n0+2.75;T.k0=T.n1+1;T.k1=T.k0+1.45;T.cut=T.k1+.24;T.h0=T.cut+.10;T.h1=T.h0+1.9;T.f0=T.h1+1;
export async function Film(cv,{onload}={}){
  const G=boot(cv);if(!G) return null;const {gl}=G,post=Post(G),S=Shots(G),wall=Wall(G,S),RS=[{},{}],F={G,S,post,ptr:[0,0],gz:[0,0],hover:-1,rs:1,pt:0};
  // two films of one night: wide (0) and tall (1); R is the one on the screen
  let R=RS[0];Object.defineProperty(F,'R',{get:()=>R});
  let rt,W=0,H=0;
  // while the film is already running the rest arrives a picture per frame, so the arrival is not felt
  const tick=()=>RS[F.pt].hero?Promise.race([new Promise(r=>requestAnimationFrame(r)),new Promise(r=>setTimeout(r,120))]):0;
  const shot=async(n,modes={},P=F.pt)=>{const m=(P?'p_':'')+n,j=await json(m+'.json'),q=MEM.lean&&!P?.5:1,a=await bitmap(m+'_aux.avif',null,0,q),L=[];const b=await Promise.all(j.layers.map(k=>bitmap(`${m}_${k}.avif`,null,0,q)));const s={j,cam:camera(j),aux:upload(G,a),layers:[],by:{}};for(let i=0;i<j.layers.length;i++){await tick();const k=j.layers[i],l={k,tex:upload(G,b[i]),w:1,m:modes[k]||0};s.layers.push(l);s.by[k]=l}await tick();S.prep(s);RS[P][n]=s;return s};
  const tex=async(n,o={})=>{const b=await bitmap(n,null,o.keep,o.k||(MEM.lean&&!/^(p_|boom)/.test(n)?.5:1));await tick();return upload(G,b,o)};
  F.tex=tex;F.shot=shot;F.loop=n=>loopTex(G,n);F.bytes=bytes;
  // the living camera fills the window with the photograph and never leaves it
  const live=(c,v,o=1)=>{const b=Math.tan(c.fov*Math.PI/360)/(c.over||1),tw=b*c.asp,mt=Math.tan(c.fov*Math.PI/360)*.985,mw=mt*c.asp;let th=Math.max(tw/v,b*.918);th=Math.min(th,mt,mw/v);return {...c,fov:Math.atan(th*o)*360/Math.PI,asp:v}};
  F.size=(w,h,d)=>{const X=Math.round(w*d),Y=Math.round(h*d);if(X===W&&Y===H&&F._rs===F.rs) return;W=X;H=Y;F._rs=F.rs;if(cv.width!==W||cv.height!==H){cv.width=W;cv.height=H}const k=Math.min(1,2560/W)*F.rs;G.del(rt);rt=G.rt(Math.round(W*k),Math.round(H*k));post.size(rt.w,rt.h)};
  const glow=()=>post.levels()[4][0],neutral=(s,w)=>s.layers.forEach(l=>l.w=w??1);
  const flick=(t,p=1)=>.78+.29*wob(t*13,p)+.12*wob(t*29,p+1);
  const look=(c,gx,gy,a=1)=>{const r=camera(c);return camera({...c,at:c.at.map((v,i)=>v+r.r[i]*gx*a+r.u[i]*gy*a)})};
  const shake=(t,k)=>[k*(wob(t*31,3)-.5),k*(wob(t*27,8)-.5)];
  // ---------------------------------------------------------------- shots
  const ENDS=[{at:[.34,-3.75,.50],to:[.42,0,.80],fov:28.4,focus:3.0,ap:.040},{at:[-.50,-4.45,.42],to:[-.60,-.30,.70],fov:40,focus:3.75,ap:.036}],EA=[1800/984,640/1360];
  F.bomb=()=>F.pt?[-.62,-.30,.64,.615]:[.58,-.34,.76,.735];
  const D={};
  D.hero=(p,V)=>{const s=R.hero;if(!s) return;const v=W/H,t=V.t,A=live(s.j,v),k=ss((p-.20)/.80),END=ENDS[F.pt];const B={...END,asp:v,zn:s.j.zn,fov:Math.atan(Math.tan(END.fov*Math.PI/360)*Math.min(1,EA[F.pt]/v)*.985)*360/Math.PI};const cam=look(mixCam(A,B,Math.pow(k,1.25),v),F.gz[0]*.05+(wob(t*.5,1)-.5)*.012,-F.gz[1]*.022+(wob(t*.43,2)-.5)*.008);
    const fl=flick(t),b=s.by,P=s.j.path,u=p<.45?p/.45*.60:.60+(cl((p-.45)/.53))*.40,n=s.j.nf||1;for(const l of s.layers) l.w=1;
    const lm=['bB','bO','bM'];lm.forEach((q,i)=>{if(!b[q])return;const on=F.lamps?F.lamps[i]:1,h=F.hover===i?1.7+.35*wob(t*16,i):1;b[q].w=(b[q].hw=mix(b[q].hw??1,h,.14))*on*(.97+.05*wob(t*9,i+5))});
    if(b.left)b.left.w=cl(1-F.gz[0]*.8,.15,2);if(b.right)b.right.w=cl(1+F.gz[0]*.8,.15,2);
    const L=s.layers.filter(l=>!/^f\d+$/.test(l.k)&&l.k!=='fuse');if(b.f0){const f=u*(n-1),i=Math.min(n-2,Math.floor(f)),q=f-i;const a=b['f'+i],z=b['f'+(i+1)];a.w=(1-q)*fl*F.spark;z.w=q*fl*F.spark;L.push(a,z)}else if(b.fuse){b.fuse.w=fl*F.spark;L.push(b.fuse)}
    const at=P?P.p[Math.min(P.p.length-1,Math.round(u*(P.p.length-1)))]:s.j.fire,fs=P?mix(P.s0,1,u):-9;
    S.plate({...s,layers:L,burn:u-.012},cam,{...V,mist:1,rip:1,nd:[F.pt?0:.68*(1-ss(p*2.4)),0,.52],ndb:[-1.1,1.1,1.52,-1.28]},rt,glow(),{fire:fs,rope:s.rope});
    if(R.smoke&&F.spark>.02) S.smoke(s,cam,V,rt,{...R.smoke,at,box:[-1.12,.36,-.076,2.024],k:.62*F.spark*(1-ss(seg(p,.55,.9))*.75),fire:[83*fl,40*fl,16*fl],amb:[.05,.034,.11]});
    S.rain(s,cam,V,rt,glow(),2600,1);if(F.spark>.02&&p<1) S.sparks(s,cam,V,rt,{at,dir:s.j.dir,k:F.spark,n:1,water:at[2]<.5?1:0});F.heroCam=cam};
  D.boom=(q,V)=>{const B=R.boom;if(!B) return;const n=B.f.length,x=cl(q)*(n-1.001),i=Math.floor(x),s=shake(V.t,.016*Math.exp(-q*3.2)),v=W/H,a=B.j.asp,fit=v>a?[1,a/v]:[v/a,1],m=.965,mid=B.crop[2]<1?.106:0;
    S.clip(rt,{a:B.f[i],b:B.f[i+1],flow:B.flow,i,f:x-i,cells:B.j.cells,range:B.j.range[i],fit:[fit[0]*m,fit[1]*m],mid,crop:B.crop,off:s,flash:V.flash||0});
    const own=F.pt&&B.crop[2]===1,K=own?B.j.ks:1,C=own?[-.62,-.30,.639]:[.58,-.34,.76],[c,vv,g]=B.j.front||[[.50,-.93,.76],[-2,-8.6,3.4],19.6],tq=(x+.5)/120,e=(1-Math.exp(-1.1*tq))/1.1;
    S.embers(camera({...B.j,asp:v,to:own||!F.pt?B.j.to:[.58,-.34,.755]}),V,rt,{at:C,age:q*.62,k:1,speed:13*K,n:F.pt?700:1100,fp:[c[0]+vv[0]*e,c[1]+vv[1]*e,c[2]+vv[2]*e-g*.5*tq*tq]})};
  F.pos=0;F.spin=0;
  D.games=(o,V)=>{const s=R.games;if(!s) return;const v=W/H,t=V.t,c0=live(s.j,v),cam=look(c0,F.gz[0]*.16+(wob(t*.4,1)-.5)*.02,-F.gz[1]*.05,1);S.art.begin(rt.w>>1,rt.h>>1);[0,1,2].forEach(i=>{const d=[0,-1,1][i];S.art.drum(cam,V,{win:s.j.win[i],atlas:R.ring.tex,grid:[4,4],N:16,pos:F.pos+d+(i?F.lag[i]:0),spin:F.spin*(i?1.25:1)})});const art=S.art.end();
    const L=o.lit??1,b=s.by,ph=t*3.1+F.pos*1.2,run=i=>{const x=((ph+i)%3+3)%3;return .28+1.25*Math.exp(-x*1.6)};for(const l of s.layers) l.w=1;b.env.w=.85;['run0','run1','run2'].forEach((k,i)=>{if(b[k])b[k].w=ss(seg(L,.25+i*.1,.45+i*.1))*mix(1,run(i),.72)*(1+F.jack*1.6)});if(b.sign)b.sign.w=ss(seg(L,.05,.16))*(.93+.1*wob(t*7,3))*(hs(Math.floor(t*20),9)>.985?.35:1);['reelC','reelL','reelR'].forEach((k,i)=>{if(b[k]){const q=seg(L,.55+i*.09,.72+i*.09);b[k].w=(q<1&&q>0?(hs(Math.floor(t*22),i)>.4?1:.2):q)*(1+F.jack*.8);b[k].m=2}});
    S.plate(s,cam,{...V,mist:mix(4.5,1,ss(L)),rip:1},rt,glow(),{art});S.rain(s,cam,V,rt,glow(),2200,1);F.gamesCam=cam};
  D.coins=(k,V)=>{const s=R.coins;if(!s) return;const v=W/H,t=V.t,c0=live(s.j,v),dx=F.pt?0:-.13,c={...c0,at:[c0.at[0]+dx,c0.at[1],c0.at[2]],to:[c0.to[0]+dx,c0.to[1],c0.to[2]]},cam=look(c,F.gz[0]*.10+(k-4)*.012,-F.gz[1]*.05-(k-4)*.008),b=s.by;for(const l of s.layers) l.w=1;const e=1-ss((V.out||0)*1.9),z=1-ss(((V.out||0)-.42)/.5);b.env.w=.78*e;b.warm.m=4;b.warm.w=1;const w=i=>Math.exp(-Math.pow((k-i)*1.5,2))*z;const pool=new Float32Array(36);s.j.coins.forEach((q,i)=>pool.set([q[0],q[1],.64,w(i)*1.75+(F.coin===i?.8:0)],i*4));for(let g=0;g<3;g++){const l=b['s'+g];if(l){l.m=1;l.w=[w(g*3)*1.6,w(g*3+1)*1.6,w(g*3+2)*1.6]}}
    S.plate(s,cam,{...V,mist:.5,rip:.8,tri:[1.,.80,.56],nd:F.pt?[.90,1,0]:[.80,0,.52],ndb:F.pt?[0,-.04,.42,.62]:[1.05,-1.6,-1.02,-9],air:[.018*e,.011*e,.05*e]},rt,glow(),{pool,pb:.42*e});S.rain(s,cam,V,rt,glow(),1200,.8*e);F.coinsCam=cam};
  D.news=(p,V)=>{const s=R.wall;if(!s) return;const v=W/H,t=V.t,j=s.j,h=j.vh/2,x0=j.x0+h*v,x1=j.x1-h*v,wk=V.wake??1,up=V.crane||0,cx=mix(x0,x1,cl(p))+F.gz[0]*.04,fx=mix(j.f0,j.f1,p),fz=j.rope(fx),fl=flick(t,4);F.fire=[fx,fz];const on=j.news.map((n,i)=>{const d=fx-n[0]+.12,h=F.box===i?1.3:0;if(d<0)return h;return d<.22&&!h?(hs(Math.floor(t*24),i)>.45?1:.15):Math.max(1,h)});
    wall(s,rt,V,{x:cx,z:j.cz+up-F.gz[1]*.015,h,yaw:0,kf:fl,fire:[fx,fz,V.jump??1],on,art:j.art,grid:[4,4],atlas:R.ring.tex,dim:1,wake:wk,over:up>0});F.wallUp=up;
    const cam=camera({at:[cx,-5,j.cz+up],to:[cx,0,j.cz+up],fov:Math.atan(h/5)*360/Math.PI,asp:v,focus:4.83,ap:.02,zn:1});S.sparks({cam,aux:S.white},cam,V,rt,{at:[fx,-.19,fz],dir:[-.8,-.5,.5],k:.9*(V.jump??1),n:.8,water:0});if(!up)S.rain({cam,aux:S.black},cam,{...V},rt,glow(),700,.6*wk);F.newsCam=cam};
  D.sky=(p,V)=>{const s=R.sky;if(!s) return;const v=W/H,c=live(s.j,v),cam=look(c,F.gz[0]*.25,-F.gz[1]*.10),b=s.by;for(const l of s.layers) l.w=1;b.env.w=.9;for(let i=0;i<5;i++)if(b['fw'+i])b['fw'+i].w=[0,0,0];const now=V.t;F.shells=F.shells.filter(q=>now-q.t<3.8);for(const q of F.shells){const a=now-q.t;if(a<0)continue;const e=Math.exp(-a*2.3)*(a<.06?a/.06:1)*1.25+(q.kind?.35*Math.exp(-a*.9):0);let best=0,bd=1e9;s.j.fw.forEach((f,i)=>{const d=Math.hypot(f[0]-q.at[0],f[2]-q.at[2]);if(d<bd){bd=d;best=i}});const l=b['fw'+best];if(l)l.w=l.w.map((x,i)=>x+q.col[i]*e)}
    S.plate(s,cam,{...V,mist:.35,rip:1},rt,glow());S.fireworks(s,cam,V,rt,[...F.shells.filter(q=>now>=q.t-.62).slice(-5).map(q=>({at:q.at,age:now-q.t,col:q.col,kind:q.kind})),...(V.rocket!==undefined?[{at:F.salute(),age:-.62*(1-V.rocket),col:[1,.62,.26],kind:1}]:[])]);F.skyCam=cam};
  F.salute=()=>F.skyAt(F.pt?.66:.79,F.pt?.335:.17);F.shells=[];F.launch=(at,kind=0,col,delay=0)=>{const C=[[1.,.10,.20],[1.,.62,.22],[.52,.26,1.],[1.,.30,.42],[1.,.80,.48]];F.shells.push({at,kind,col:col||C[Math.floor(Math.random()*C.length)],t:F.now+delay+.42});if(F.shells.length>9)F.shells.shift()};
  D.hall=(d,V)=>{const K=R.hall;if(!K) return;const v=W/H,t=V.t,n=K.length,pit=K[0].j.pit,cyc=d/pit,fr=(cyc%1+1)%1,per=Math.floor(cyc),y=fr*pit,i=Math.min(n-1,Math.floor(fr*n)),k=fr*n-i;const A=K[i],B=i+1<n?K[i+1]:K[0],shB=i+1<n?0:pit;const c=live(K[0].j,v),mk=y0=>look({...c,at:[c.at[0],c.at[1]+y0,c.at[2]],to:[c.to[0],c.to[1]+y0,c.to[2]]},F.gz[0]*.06,-F.gz[1]*.03);
    const cam=mk(y);S.art.begin(rt.w>>1,rt.h>>1);S.art.quads(cam,V,{geo:K.geo,n:K.nq,atlas:R.field.tex,grid:[8,8],N:64,hot:F.hot,ids:per*4});const art=S.art.end();const w=(s,q)=>{for(const l of s.layers){const u=l.k;let a=1;if(u==='screens'){l.m=2;a=1}if(/^arch/.test(u)){const x=((t*2.6-+u[4])%3+3)%3;a=.35+1.1*Math.exp(-x*1.5)}l.w=a*q}};
    const m=ss(k);const rows=V.out?15.5*Math.pow(1-V.out,1.35)-.2:-9;w(A,1-m);S.plate(A,cam,{...V,mist:0,rip:0},rt,glow(),{art,rows:V.out?Math.max(rows,-.9):-9});if(m>.002){w(B,m);const cb=shB?mk(y-shB):cam;S.plate(B,cb,{...V,mist:0,rip:0},rt,glow(),{art,add:1,rows:V.out?Math.max(rows,-.9):-9})}F.hallCam=cam;F.hallPer=per};
  D.after=(p,V)=>{const s=R.after;if(!s) return;const v=W/H,t=V.t,c=live(s.j,v),cam=look(c,F.gz[0]*.05,-F.gz[1]*.02),b=s.by;const wk=V.wake??1,ev=ss(wk/.55),lt=i=>{const q=(wk-.42-i*.17)/.12;return q<=0?0:q>=1?1:(hs(Math.floor(t*19),i+3)>.45?1.1:.06)};for(const l of s.layers) l.w=1;b.env.w=.60*ev;if(b.gold)b.gold.w=ss((wk-.25)/.5);if(b.ember)b.ember.w=(.7+.6*wob(t*2.2,3))*(.35+.65*ev);['bB','bO','bM'].forEach((k,i)=>{if(b[k])b[k].w=lt([0,2,1][i])*(hs(Math.floor(t*[11,17,13][i]),i)>[.965,.6,.985][i]?.12:1)*(i===1?.55+.45*wob(t*3,4):1)*(F.hover===10+i?1.8:1)});if(b.left)b.left.w=cl(1-F.gz[0]*.7,.2,2)*ev;if(b.right)b.right.w=cl(1+F.gz[0]*.7,.2,2)*ev;
    S.plate(s,cam,{...V,mist:1.1*ev,rip:1,air:[.018*ev,.011*ev,.05*ev],nd:F.pt?[.90,0,.70]:[.86,0,.60],ndb:F.pt?[0,1.05,9,-1.42]:[0,1.05,9,-1.35]},rt,glow());if(R.smoke) S.smoke(s,cam,V,rt,{...R.smoke,at:s.j.ember,box:[-.80,.26,-.05,1.50],k:.42*(.3+.7*ev),fire:[9,4,1.4],amb:[.045*ev,.032*ev,.095*ev]});S.rain(s,cam,V,rt,glow(),2400,ev);F.afterCam=cam};
  // ---------------------------------------------------------------- the cut
  F.restCam=()=>look(live(R.hero.j,W/H),0,0);F.skyAt=(x,y)=>{const c=F.skyCam||(R.sky?look(live(R.sky.j,W/H),0,0):null);if(!c)return [(x-.5)*20,30,14-10*y];const X=(x*2-1)*c.tw,Y=(1-2*y)*c.th,D=33;return c.p.map((p,i)=>p+D*(c.f[i]+c.r[i]*X+c.u[i]*Y))};F.cut=null;F.cutTo=f=>{F.cut={t:F.now,f}};
  F.vel=0;F.was=0;F.wt=0;F.sal=0;F.wallUp=0;F.craneTop=()=>{const j=R.wall&&R.wall.j;return j?j.ZB+.13-(j.cz-j.vh/2):2.7};F.spark=1;F.jack=0;F.born=-1e3;F.fl=-1e3;F.side=null;F.lag=[0,0,0];F.D=D;F.rt=()=>rt;
  const strike=(a,s)=>a<0?0:a<.34?(hs(Math.floor(a*31),s)>.46?1.15:.08):1+.5*Math.exp(-(a-.34)*9);
  F.draw=(y,t)=>{if(F.born===null)F.born=t;F.now=t;const V={t,fit:[1,1],off:[0,0]},b=t-F.born;post.fade=b<1?ss(b/.8):1;if(b<4){F.lamps=[strike(b-.25,1),strike(b-.52,2),strike(b-.80,3)];F.spark=b<1.15?0:Math.min(1,(b-1.15)*5)*(1+1.6*Math.exp(-(b-1.15)*4))}else{F.lamps=null;F.spark=1}const clear=()=>{G.to(rt);gl.clearColor(0,0,0,1);gl.clear(gl.COLOR_BUFFER_BIT)};
    // two shots at once while the page moves from one stage to the next: the camera cranes down
    const pan=(k,a,b)=>{clear();const s=.34*Math.min(1,Math.min(k,1-k)*5);if(k<1)a({...V,off:[0,2*k],box:[-1,-1+2*k,1,1],shade0:s});if(k>0)b({...V,off:[0,2*k-2],box:[-1,-1,1,-1+2*k],shade1:s})};
    if(y<T.push) D.hero(y/T.push,V);
    else if(y<T.boom){const q=(y-T.push)/(T.boom-T.push);D.boom(q,V);V.flash=0;post.fade=(1+8*Math.exp(-q*26))*(1-.94*ss(seg(q,.80,1)))}
    else if(y<T.pin1){const l=seg(y,T.boom-.02,T.lit);D.games({lit:l},{...V,dim:ss(seg(l,0,.12))})}
    else if(y<T.p0){const k=y-T.pin1;if(k<.03&&F.was<T.pin1)F.jack=1;pan(k,v=>D.games({lit:1},v),v=>D.coins(0,v)); // the machine pays: the camera falls with the money
      if(R.games&&R.coin&&F.gamesCam){const c=F.gamesCam,dz=2*k*c.th*Math.hypot(c.p[1]),cm={...c,p:[c.p[0],c.p[1],c.p[2]-dz]},sp=cl(Math.abs(F.vel)*.012,.002,.02);S.coinsFly(cm,V,rt,{sheet:R.coin,n:F.pt?64:110,org:[0,-.12,F.pt?.40:.36],sp:F.pt?[2.6,8.6,4.6]:[5.4,6.6,4.2],tau:k*1.62+.10*ss(k/.08),dv:sp,k:1.25,bx:F.pt?.5:.98})}}
    else if(y<T.p1) D.coins(cl((y-T.p0)/T.ps-.5,0,8),V);
    else if(y<T.n0){const k=y-T.p1;if(k<.46) D.coins(8,{...V,out:seg(k,.05,.44)});else D.news(-.075*(1-ss(seg(k,.46,1))),{...V,wake:ss(seg(k,.56,.96))})} // the last lamp dies, a spark comes along the wall
    else if(y<T.n1) D.news(seg(y,T.n0,T.n1),V);
    else if(y<T.k0){const k=y-T.n1,r=seg(k,.05,.86);clear();D.sky(0,{...V,off:[0,-.13*(1-ss(k))],rocket:r>0&&r<1?r:undefined});if(r>=1&&F.was<y&&!F.sal){F.sal=1;F.shells.push({at:F.salute(),kind:1,col:[1,.62,.26],t})}if(r<.9)F.sal=0;D.news(1,{...V,crane:Math.max(.0001,F.craneTop()*k),jump:1-ss(seg(k,.02,.10))})} // up over the wall after the rocket
    else if(y<T.cut) D.sky(seg(y,T.k0,T.k1),V);
    else if(y<T.h1) D.hall((y-T.cut)*3.4,V);
    else{const k=cl(y-T.h1);if(k<.52) D.hall((T.h1-T.cut)*3.4+k*1.6,{...V,out:Math.max(.0001,seg(k,.03,.46))});else D.after(0,{...V,wake:seg(k,.56,.98)})} // lamps go out row by row
    F.vel=mix(F.vel,(y-F.was)/Math.max(.004,t-F.wt),.35);F.was=y;F.wt=t;
    const sd=y>=T.cut;if(F.side!==null&&sd!==F.side&&y>T.k0-.5&&y<T.h1+.5)F.fl=t;F.side=sd;const q=t-F.fl;if(q<1.2)post.fade*=1+11*Math.exp(-q*7);
    if(F.cut){const a=t-F.cut.t;if(a>.16&&F.cut.f){F.cut.f();F.cut.f=null}post.fade*=a<.16?1-ss(a/.16):ss((a-.2)/.34);if(a>.55)F.cut=null}
    post.run(rt,null,t)};
  const share=(k,v)=>RS.forEach(x=>x[k]=v),once={};
  F.load=async(P=F.pt)=>{const X=RS[P],pre=P?'p_':'',st=(k,v)=>{onload&&onload(k,P,v)},ONLY=globalThis.__only,want=k=>!ONLY||ONLY.includes(k),tryto=async(k,f)=>{if(want(k))try{await f();st(k)}catch(e){console.log(pre+k,e&&e.message)}};if(X.busy)return X.busy;return X.busy=(async()=>{
    await shot('hero',{norope:3},P);try{X.hero.mesh=S.mesh(await bytes(pre+'hero.msh'));X.hero.rope=await tex(pre+'hero_rope.avif');X.hero.bg=await tex(pre+'hero_bg.avif')}catch(e){}st('hero');once.smoke=once.smoke||loopTex(G,'smoke.avif').then(x=>share('smoke',x)).catch(()=>{});once.coin=once.coin||bitmap('coin.avif').then(b=>share('coin',upload(G,b,{mip:true}))).catch(()=>{});
    if((want('games')||want('news'))&&!X.ring){const ring=await bitmap('ring.avif',null,0,MEM.lean?.75:1);share('ring',{tex:upload(G,ring,{mip:true})})}
    await tryto('games',()=>shot('games',{},P));
    await tryto('boom',async()=>{let own=P,j;if(P)try{j=await json('p_boom.json',1);if(!j.n)throw 0}catch(e){own=0}if(!own)j=await json('boom.json',1);const bn=own?'p_boom':'boom',[bw,bh]=j.size,cr=P&&!own?[Math.round(bw*.376),Math.round(bw*.353)]:[0,0],n=j.n,f=new Array(n);let i=0;const one=async()=>{while(i<n){const q=i++;const b=await bitmap(`${bn}_${String(q).padStart(2,'0')}.avif`,cr[1]?[cr[0],0,cr[1],bh]:null,1,MEM.lean?.85:1);await tick();f[q]=upload(G,b)}};await Promise.all([one(),one(),one(),one()]);X.boom={j,f,crop:cr[1]?[cr[0]/bw,0,cr[1]/bw,1]:[0,0,1,1],flow:await tex(bn+'_flow.avif',{keep:1})}});
    await tryto('coins',()=>shot('coins',{},P));
    await tryto('news',async()=>{const j=await json(pre+'wall.json'),s={j,ext:[j.X0,j.X1,j.ZA,j.ZB],nb:new Float32Array(j.news.flatMap(n=>[n[0],n[1],j.pw/2+.135,j.ph/2+.135])),ps:[j.pw,j.ph]};for(const k of['env','boxes','bulbs','alb','nor','rope']) s[k]=await tex(`${pre}wall_${k}.${k==='rope'?'webp':'avif'}`,{mip:false});const Q=j.ropeline;j.rope=x=>{const i=cl((x-Q.x0)/Q.dx,0,Q.z.length-1.001),a=Math.floor(i);return mix(Q.z[a],Q.z[a+1],i-a)};X.wall=s;st('wall')});
    await tryto('sky',()=>shot('sky',{},P));
    await tryto('hall',async()=>{if(!X.field)share('field',{tex:await tex('field.avif',{mip:true,k:MEM.lean?.75:1})});const K=[],me=once.hall=once.hall||S.mesh(await bytes('hall.msh'));for(let i=0;i<2;i++){const s=await shot('hall'+i,{},P);s.mesh=me;K.push(s)}const far=s=>s.p.reduce((u,p)=>u+p[1],0),q=[...K[0].j.screens].sort((u,v)=>far(v)-far(u)),a=new Float32Array(q.length*16);/* far ones first: a near machine covers the next */q.forEach((s,i)=>s.p.forEach((p,k)=>a.set([...p,s.id],(i*4+k)*4)));const g=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D,g);gl.texImage2D(gl.TEXTURE_2D,0,gl.RGBA32F,4,q.length,0,gl.RGBA,gl.FLOAT,a);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MIN_FILTER,gl.NEAREST);gl.texParameteri(gl.TEXTURE_2D,gl.TEXTURE_MAG_FILTER,gl.NEAREST);K.geo={t:g};K.nq=q.length;X.hall=K});
    await tryto('after',()=>shot('after',{},P));
    X.done=1;st('all')})()};
  // the window turned: the other film is fetched and takes over as soon as its first shot is here
  const drop=async P=>{const X=RS[P];if(X.busy)await X.busy;if(F.pt===P)return;const seen=new Set([X.ring,X.field,X.smoke,X.coin,once.hall]),walk=o=>{if(!o||typeof o!=='object'||seen.has(o)||ArrayBuffer.isView(o))return;seen.add(o);if(o.t instanceof WebGLTexture){G.del(o);o.t=null;return}if(o instanceof Promise)return;for(const k in o)walk(o[k])};walk(X);const keep={};for(const k of['ring','field','smoke','coin'])if(X[k])keep[k]=X[k];RS[P]=keep;if(F.pt===P)R=RS[P]};
  F.turn=async P=>{if(P===F.want)return;F.want=P;const go=()=>{if(F.want===P){F.pt=P;R=RS[P];onload&&onload('turn',P);if(MEM.lean)drop(1-P)}};if(RS[P].hero)return go();const L=F.load(P);while(!RS[P].hero)await new Promise(r=>setTimeout(r,60));go();return L};F.want=0;F.start=P=>{F.pt=F.want=P;R=RS[P];return F.load(P)};
  return F}
