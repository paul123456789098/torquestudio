import{lerp,clamp,ss,camera}from'./projector.js';import*as M from'./lib3.js';import{X}from'./store.js';
const N3=[1,1,1];
export const NIGHT={ev:.95,halo:.13,bloom:.09,vig:.34,ca:.0008,con:1.15,sat:1.05,grain:.0035,fade:1,wb:N3,tint:[0,0,.006],weave:0},DAY={ev:.35,halo:.10,bloom:.08,vig:.18,ca:.0007,con:1.4,sat:1.08,grain:.0035,fade:1,wb:[1.02,1,.97],tint:[0,.001,.005],weave:0};
const moon={dens:.0105,dir:[-.0403,-.923,-.3827],col:[1.2,1.68,2.62],g:.62,pen:.0045,win:[8.8,6,12.2,1.1],win2:[54,9],mode:0,amb:[.009,.015,.026],amb2:[.045,.075,.13],wcol:[.17,.025,.002]};
const sunny={dens:.0065,dir:[-.7472,.3808,-.5446],col:[9.,6.7,4.3],g:.42,pen:.0052,win:[2.75,10.4,16.4,.4583],win2:[13.3,9],mode:1,amb:[.055,.052,.048],amb2:[.10,.095,.085],wcol:[0,0,0]};
const LAMP=(k=1)=>({lamp:new Float32Array([1.03,12.37,.86,k,0,0,0,0,0,0,0,0,0,0,0,0]),lampc:new Float32Array([14,7,2.6,0,0,0,0,0,0,0,0,0])});
const ZE=[60,34,25.5,18.5,12.5,7.2,-9];
// piecewise smooth curve through [x,y] points, no overshoot
export const curve=P=>x=>{if(x<=P[0][0])return P[0][1];const n=P.length-1;if(x>=P[n][0])return P[n][1];let i=0;while(x>P[i+1][0])i++;const m=k=>k<=0||k>=n?0:(d=>d[0]*d[1]<=0?0:2*d[0]*d[1]/(d[0]+d[1]))([(P[k][1]-P[k-1][1])/(P[k][0]-P[k-1][0]),(P[k+1][1]-P[k][1])/(P[k+1][0]-P[k][0])]);const h=P[i+1][0]-P[i][0],t=(x-P[i][0])/h,a=t*t,b=a*t;return(2*b-3*a+1)*P[i][1]+(b-2*a+t)*h*m(i)+(-2*b+3*a)*P[i+1][1]+(b-a)*h*m(i+1)};
export const SERV=['edge','gateway','checkout-api','auth','cart','pricing','receipts','payments','ledger-db'];
export const OUT=3912*.00014;
const U_=curve([[0,0],[.34,.10],[1.10,1.96],[1.62,2.98],[2.10,4]]),E_=curve([[.30,66],[.55,31],[.78,20],[1.02,13],[1.35,7.5],[1.8,-4]]),Z_=[[0,0],[1,1]];
const cloud=t=>.07*Math.sin(t*.23)+.045*Math.sin(t*.61+1);
const breathe=(t,k)=>[k*(Math.sin(t*.43)+.6*Math.sin(t*.97+1)),k*.7*(Math.sin(t*.51+2)+.5*Math.sin(t*1.13))];
// the places on the aisle where the camera really stood
const STOP=[[0,'h0'],[.5,'h05'],[1,'h1'],[1.5,'h15'],[2,'h2'],[2.5,'h25'],[3,'h3'],[3.5,'h35'],[4,'h4']];
// the scroll lets go and the dolly rolls on to a spot where the camera really stood: a frame at rest is always a photograph
const settle=(s,u,L,c)=>{if(!s.on||s.u0===undefined){s.u0=u;s.du=s.tq=s.rest=0;s.dir=1}const d=u-s.u0;s.u0=u;if(Math.abs(d)>2e-5){s.dir=Math.sign(d);s.rest=0}else s.rest+=c.dt;
  let T=0;if(s.rest>.1&&!c.free){let m=9;for(const q of L){const g=q[0]-u,k=g*s.dir>=-.001?Math.abs(g):Math.abs(g)*1.8;if(k<m){m=k;T=g}}}
  const r=1-Math.exp(-c.dt*(s.rest?3.2:9));s.tq+=(T-s.tq)*r;let e=(s.tq-s.du)*r;if(!s.rest&&s.du*d>0)e=Math.sign(e)*Math.min(Math.abs(e),Math.abs(d)*.8);s.du+=e;s.go=Math.abs(T-s.du)>.0012;if(!s.go)s.du=s.tq=T;return u+s.du};
// x: how far the section has moved, in screens. 0: its frame touches the bottom edge. 1: it fills the screen
export const SCENES={
night:{keys:['h0','h1','h2','h3','h4','s4','h35','h25','h15','h05'].filter(n=>X[n]),mode:'hall',push:0,lamp:1,
  frame(s,x,c){const y=Math.max(0,x-1),K=s.K;let top=0;while(top<4&&K['h'+(top+1)])top++;const L=STOP.filter(q=>q[0]<=top&&K[q[1]]),u=clamp(settle(s,Math.min(U_(y),top),L,c),0,top);let i=0;while(i<L.length-2&&u>=L[i+1][0])i++;const n=L[Math.min(i+1,L.length-1)],f=n===L[i]?0:(u-L[i][0])/(n[0]-L[i][0]),A=K[L[i][1]],B=K[n[1]];const no=[0,0,0,0,0,0,0,0,0,0];if(K.h4)K.h4.ids=no;if(K.s4)K.s4.ids=[...no.slice(0,9),OUT];
    let a=A,b=B===A?null:B,k=clamp(f*f*(3-2*f),.015,.985);const e=E_(y),D=lerp(12,2.6,ss(.5,3.8,u)),[bx,by]=breathe(c.t,.004),key=ss(1.80,2.25,y),al=clamp((66-e)/20),hot=1-ss(1.62,2.12,y);
    // the server that keeps everybody waiting rides out of the rack
    let q=OUT*ss(0,1,(y-2.12)/.62);s.ride=q;s.push+=((s.hov?-.045:0)-s.push)*(1-Math.exp(-c.dt*10));q=q>.03?Math.max(0,q+s.push):q;const out=q>0&&K.s4&&u>3.985;let still=false;if(out){a=K.h4;b=K.s4;still=Math.abs(q-OUT)<.0006&&y>2.92;k=still?.985:lerp(.125,.93,ss(2.70,2.92,y))}
    const v=camera(A,out?K.h4:B,out?1:f,c.w,c.h,{x:c.hx*lerp(.022,.026,u/4)+bx,y:c.hy*lerp(.012,.013,u/4)+by,yaw:-c.hx*.030,pitch:c.hy*.016,D,px:lerp(.17,-.17,ss(2.6,3.9,u)),py:(s.py||0)-.030*ss(3.2,4,u)});s.lamp+=((s.off?0:1)-s.lamp)*(1-Math.exp(-c.dt*9));s.go=s.go||Math.abs((s.off?0:1)-s.lamp)>.01||Math.abs((s.hov?-.045:0)-s.push)>.001;const g=1+.10*Math.sin(c.t*.31)+.07*Math.sin(c.t*.77+1);s.view=v;const moon_=lerp(1,.30,al)*lerp(1,.17,key);
    return{a,b,k,same:out,view:v,W:[moon_,s.lamp*(1+.015*Math.sin(c.t*9.))*lerp(1,.5,key),.20*(1-key),2.6*hot],wave:[e,6,al*hot,0],zw:ZE.slice(0,6).map((z,j)=>lerp(6.2,3.2,ss(1.4,3.8,u))*al*hot*clamp((z-e)/(z-ZE[j+1]))),slide:out&&!still?[...no.slice(0,9),q]:null,wk:key*2.1,calm_:.85,sil:[v.C[1],lerp(5.5,3.2,u/4),lerp(16,9.5,u/4),lerp(.05,.02,al)+.98*key],bre:[.022,c.t,1],air:{...moon,...LAMP(s.lamp*lerp(1,.4,key)),dens:lerp(.0088,.0060,ss(.5,3.6,u))*c.haze*lerp(1,.5,key),col:moon.col.map(q=>q*g*lerp(1,.26,al)*lerp(1,.16,key)),amb:moon.amb.map(q=>q*lerp(1,.35,al)),amb2:moon.amb2.map(q=>q*lerp(1,.3,al)*lerp(1,.3,key)),wcol:[2.3,.42,.03].map(q=>q*lerp(1,.2,ss(1.2,3.6,u))*hot)},film:{...NIGHT,ev:lerp(.95,1.32,ss(1,4,u))}}}},
sign:{keys:['sign'],mode:'clip',
  // the zero falls while the first title stands, and comes back up, the same way, under the second
  at(x){return ss(.98,1.72,x)*(1-ss(2.02,2.72,x))},
  frame(s,x,c){const K=s.K.sign,n=s.clip?s.clip.length:0;let q=x<1.87?ss(0,1,(x-.98)/.74):1-ss(0,1,(x-2.02)/.70);if(s.kick!==undefined&&s.kick>=0){s.kick+=c.dt*.62;if(s.kick>1)s.kick=-1;else q=s.kick}s.go=s.kick>=0;const fr=n?q*(n-1):0,end=!n||fr>=n-1.02;s.fall=q;s.want=Math.floor(fr);let t1=null,t2=null;if(!end){t1=s.clip.at(s.want);t2=s.clip.at(s.want+1)||t1}const[bx,by]=breathe(c.t,.0009),v=camera(K,K,0,c.w,c.h,{x:c.hx*.022+bx,y:c.hy*.010+by,yaw:-c.hx*.013,pitch:c.hy*.007,D:1.6,px:.26,py:s.py||0});s.view=v;
    return{a:K,k:0,view:v,W:[1,1,0,0],t1,t2,u:{ck:end||!t1?0:1,cf:fr%1>.5?1:0},air:null,film:{...NIGHT,ev:.36,con:1.2,bloom:.05,vig:.12,wb:[1.02,.965,.985]}}}},
fix:{keys:['fix'],mode:'sum',lamp:1,
  frame(s,x,c){const K=s.K.fix,on=s.off||x>1.52?0:1;s.lamp+=(on-s.lamp)*(1-Math.exp(-c.dt*(on?9:5)));s.go=Math.abs(on-s.lamp)>.01;const[bx,by]=breathe(c.t,.0009),v=camera(K,K,0,c.w,c.h,{x:c.hx*.007+bx,y:c.hy*.004+by,yaw:-c.hx*.02,pitch:c.hy*.011,D:.95,px:.24,zoom:clamp((1-156*c.k/c.h)/.745,1.02,1.085)});s.view=v;return{a:K,k:0,view:v,W:[1,s.lamp*(1+.012*Math.sin(c.t*8.)),0,0],air:null,film:{...NIGHT,ev:.85,halo:.17,bloom:.085}}}},
morn:{keys:[]},
board:{keys:['board'],mode:'board',
  frame(s,x,c){const K=s.K.board,[bx,by]=breathe(c.t,.004),v=camera(K,K,0,c.w,c.h,{x:c.hx*.16+bx,y:c.hy*.06+by,yaw:-c.hx*.006,pitch:c.hy*.003,D:14});s.view=v;return{a:K,k:0,view:v,W:[1,1,0,0],st:s.st,u:{X0:[5.45,0,0,0]},air:null,film:{...DAY,ev:.42+cloud(c.t),con:1.42,vig:.10}}}},
stack:{keys:['rk0','rk1'],mode:'names',pos:[0,0,0,0,0,0,0,0,0,0],lit:[0,0,0,0,0,0,0,0,0,0],hov:0,
  // nine servers stand out like stairs and go home one after another; each that is home has its light on
  frame(s,x,c){const A=s.K.rk0,B=s.K.rk1,D=STEP;A.ids=[0,0,0,0,0,0,0,0,0,0];B.ids=D;let any=0;s.go=false;for(let i=1;i<10;i++){const q=1-ss(0,1,(x-.62-.062*i)/.26),to=Math.max(D[i]*q,s.hov===i?.030:0);s.pos[i]+=(to-s.pos[i])*(1-Math.exp(-c.dt*(to>s.pos[i]?9:14)));if(Math.abs(to-s.pos[i])<.0002)s.pos[i]=to;else s.go=true;any=Math.max(any,s.pos[i]/D[i]);const on=s.pos[i]<.012||s.hov===i&&q<.05?1:0;s.lit[i]+=(on-s.lit[i])*(1-Math.exp(-c.dt*(on?16:9)))}const[bx,by]=breathe(c.t,.0009),v=camera(A,B,0,c.w,c.h,{x:c.hx*.030+bx,y:c.hy*.016+by,yaw:-c.hx*.010,pitch:c.hy*.006,D:1.55,px:c.w<c.h*.8?.035:.27,py:.018});s.view=v;const still=any<=0;
    return{a:A,b:still?null:B,k:still?0:lerp(.12,.94,ss(0,.5,any)),same:true,view:v,W:[1,1,0,0],slide:still?null:s.pos,rail:[0,-1,0],u:{lit:{v1:s.lit}},air:null,film:{...DAY,ev:1.12+cloud(c.t)*.7,con:1.3,vig:.10}}}},
desk:{keys:['desk'],mode:'desk',
  frame(s,x,c){const K=s.K.desk,[bx,by]=breathe(c.t,.0010),v=camera(K,K,0,c.w,c.h,{x:c.hx*.026+bx,y:c.hy*.014+by,yaw:-c.hx*.008,pitch:c.hy*.005,D:1.75});s.view=v;return{a:K,k:0,view:v,W:[1,1,0,0],st:s.st,u:{X1:[...K.pos,0]},air:null,film:{...DAY,ev:.72+cloud(c.t)*.7,con:1.22,vig:.10}}}},
cart:{keys:['cart'],mode:'screen',
  frame(s,x,c){const K=s.K.cart,[bx,by]=breathe(c.t,.0012),v=camera(K,K,0,c.w,c.h,{x:c.hx*.014+bx,y:c.hy*.008+by,yaw:-c.hx*.02,pitch:c.hy*.011,D:1.45,px:.165});s.view=v;return{a:K,k:0,view:v,W:[1,0,0,0],st:s.st,u:{em:1.15,X0:[.18,1.33,.64,.36]},air:null,film:{...DAY,ev:.92+cloud(c.t)*.6,con:1.25,halo:.09,vig:.08}}}},
price:{keys:['price0','price1','price2','price3'].filter(n=>X[n]),mode:'units',pos:[0,0,0,0],lit:[.15,.1,.1,.1],hov:-1,bh:-1,sel:1,from:1,
  // every plan has its own photograph of the three drawers. Between two of them the drawers slide, and the picture they stop in is a real one again
  frame(s,x,c){const G=['price2','price1','price3'],N=s.K.price0;N.ids=[0,0,0,0];G.forEach((g,n)=>{if(s.K[g])s.K[g].ids=[0,...[0,1,2].map(i=>i===n?.57:.5)]});const en=ss(.60,1.02,x),T=s.K[G[s.sel]]||s.K.price1,F=s.K[G[s.from]]||s.K.price1;let rest=en>=1,mv=false;
    for(let i=1;i<4;i++){const on=s.sel===i-1,to=((on?.57:.5)+(s.hov===i-1&&!on?.03:0))*en;s.pos[i]+=(to-s.pos[i])*(1-Math.exp(-c.dt*8));if(Math.abs(to-s.pos[i])<.0003)s.pos[i]=to;else mv=true;if(s.pos[i]!==T.ids[i])rest=false;s.lit[i]+=((on?1.1:.10)-s.lit[i])*(1-Math.exp(-c.dt*8))}s.go=mv;if(rest)s.from=s.sel;const m=Math.max(s.pos[1],s.pos[2],s.pos[3])/.57,two=en>=1&&F!==T,[bx,by]=breathe(c.t,.0016),v=camera(N,T,1,c.w,c.h,{x:c.hx*.044+bx,y:c.hy*.024+by,yaw:-c.hx*.0022,pitch:c.hy*.0014,D:8.0});s.view=v;
    return{a:rest?T:two?F:N,b:rest?null:T,k:rest?0:two?lerp(.06,.94,ss(0,1,(s.pos[s.sel+1]-.5)/.07)):lerp(.55,.94,m),view:v,W:[1,0,0,0],slide:rest?null:s.pos,st:s.st,u:{lit:{v1:s.lit},X0:[7.43,.5,0,0]},air:null,film:{...DAY,ev:.62+cloud(c.t)*.7,con:1.25,vig:.10}}}},
final:{keys:['final'],mode:'lamps',
  frame(s,x,c){const K=s.K.final,[bx,by]=breathe(c.t,.006),v=camera(K,K,0,c.w,c.h,{x:c.hx*.03+bx,y:c.hy*.015+by,yaw:-c.hx*.034,pitch:c.hy*.018,D:15,px:.1});s.view=v;const g=1+.10*Math.sin(c.t*.31)+.07*Math.sin(c.t*.77+1);return{a:K,k:0,view:v,bre:[.026,c.t,2],W:[1,1,0,0],st:s.st,u:{X0:[-7.76,2.97,3.35,2.9],X1:[s.sum||0,0,0,0]},air:{...moon,dens:.0092*c.haze,col:moon.col.map(q=>q*g),...LAMP(0)},film:{...NIGHT,ev:.95,nd:[-.8,.6,.12,.7],nd2:[0,-1,.31,3.2]}}}}
};
export const STEP=[0,...[0,1,2,3,4,5,6,7,8].map(k=>.022+.019*k)];
export const ORDER=['night','sign','fix','morn','board','stack','desk','cart','price','final'];
