import{lerp,clamp,ss,camera}from'./projector.js';import*as M from'./lib3.js';import{X}from'./store.js';
const N3=[1,1,1];
export const NIGHT={ev:.95,halo:.13,bloom:.09,vig:.34,ca:.0008,con:1.15,sat:1.05,grain:.030,fade:1,wb:N3,tint:[0,0,.006],weave:.5},DAY={ev:.35,halo:.10,bloom:.08,vig:.18,ca:.0007,con:1.4,sat:1.08,grain:.026,fade:1,wb:[1.02,1,.97],tint:[0,.001,.005],weave:.5};
const moon={dens:.0105,dir:[-.0403,-.923,-.3827],col:[1.2,1.68,2.62],g:.62,pen:.0045,win:[8.8,6,12.2,1.1],win2:[54,9],mode:0,amb:[.009,.015,.026],amb2:[.045,.075,.13],wcol:[.17,.025,.002]};
const sunny={dens:.0065,dir:[-.7472,.3808,-.5446],col:[9.,6.7,4.3],g:.42,pen:.0052,win:[2.75,10.4,16.4,.4583],win2:[13.3,9],mode:1,amb:[.055,.052,.048],amb2:[.10,.095,.085],wcol:[0,0,0]};
const LAMP=(k=1)=>({lamp:new Float32Array([1.03,12.37,.86,k,0,0,0,0,0,0,0,0,0,0,0,0]),lampc:new Float32Array([14,7,2.6,0,0,0,0,0,0,0,0,0])});
const ZE=[60,34,25.5,18.5,12.5,7.2,-9];
// piecewise smooth curve through [x,y] points, no overshoot
export const curve=P=>x=>{if(x<=P[0][0])return P[0][1];const n=P.length-1;if(x>=P[n][0])return P[n][1];let i=0;while(x>P[i+1][0])i++;const m=k=>k<=0||k>=n?0:(d=>d[0]*d[1]<=0?0:2*d[0]*d[1]/(d[0]+d[1]))([(P[k][1]-P[k-1][1])/(P[k][0]-P[k-1][0]),(P[k+1][1]-P[k][1])/(P[k+1][0]-P[k][0])]);const h=P[i+1][0]-P[i][0],t=(x-P[i][0])/h,a=t*t,b=a*t;return(2*b-3*a+1)*P[i][1]+(b-2*a+t)*h*m(i)+(-2*b+3*a)*P[i+1][1]+(b-a)*h*m(i+1)};
export const SERV=[['edge',4190],['gateway',4184],['checkout-api',4176],['auth',19],['cart',43],['pricing',49],['receipts',19],['payments',4040],['ledger-db',3912]];
const SP=[0,...SERV.map(s=>s[1]*.00014)];
const U_=curve([[0,0],[.10,.10],[.44,.97],[.80,1.955],[1.16,2.045],[1.52,3.],[1.95,4]]),E_=curve([[.22,66],[.45,31],[.75,20],[1.05,13],[1.45,7.5],[1.95,-14]]),Z_=[[.60,0],[.70,1],[1.0,39],[1.36,60]];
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
night:{keys:['h0','h1','h2','h3','h4','o4','h35','h25','h15','h05'].filter(n=>X[n]),mode:'hall',push:SP.map(()=>0),lamp:1,
  frame(s,x,c){const y=Math.max(0,x-1),K=s.K;let top=0;while(top<4&&K['h'+(top+1)])top++;const L=STOP.filter(q=>q[0]<=top&&K[q[1]]),u=clamp(settle(s,Math.min(U_(y),top),L,c),0,top);let i=0;while(i<L.length-2&&u>=L[i+1][0])i++;const n=L[Math.min(i+1,L.length-1)],f=n===L[i]?0:(u-L[i][0])/(n[0]-L[i][0]),A=K[L[i][1]],B=K[n[1]];if(K.h4&&!K.h4.ids)K.h4.ids=SP.map(()=>0);if(K.o4&&!K.o4.ids)K.o4.ids=SP;
    let a=A,b=B===A?null:B,k=clamp(f*f*(3-2*f),.015,.985);const e=E_(y),D=lerp(12,2.6,ss(.5,3.8,u)),[bx,by]=breathe(c.t,.004);let any=0,all=1;const sl=SP.map((v,j)=>{if(!j)return 0;s.push[j]+=((s.hov===j?-.05:0)-s.push[j])*(1-Math.exp(-c.dt*11));const q=v*ss(0,1,(y-2.02-(j-1)*.03)/(.1+v*.85)),r=q>.02?Math.max(0,q+s.push[j]):q;any=Math.max(any,q/v);all=Math.min(all,q/v);return r});
    const out=any>0&&K.o4&&u>3.99;let still=false;if(out){a=K.h4;b=K.o4;still=all>.9995&&!s.push.some(v=>Math.abs(v)>.0008);k=still?.985:lerp(.5,.93,ss(0,1,(any+all)/2))}
    const v=camera(A,out?K.h4:B,out?1:f,c.w,c.h,{x:c.hx*lerp(.022,.026,u/4)+bx,y:c.hy*lerp(.012,.013,u/4)+by,yaw:-c.hx*.030,pitch:c.hy*.016,D,px:lerp(.17,-.17,ss(2.6,3.9,u))}),al=clamp((66-e)/20);s.lamp+=((s.off?0:1)-s.lamp)*(1-Math.exp(-c.dt*9));const g=1+.10*Math.sin(c.t*.31)+.07*Math.sin(c.t*.77+1);s.view=v;
    return{a,b,k,same:out,view:v,W:[lerp(1,.82,al),s.lamp*(1+.015*Math.sin(c.t*9.)),.8,1.9],wave:[e,6,al,0],zw:ZE.slice(0,6).map((z,j)=>lerp(4.2,1.7,ss(1.4,3.8,u))*al*clamp((z-e)/(z-ZE[j+1]))),slide:out&&!still?sl:null,bre:[.022,c.t,1],air:{...moon,...LAMP(s.lamp),dens:lerp(.0088,.0060,ss(.5,3.6,u))*c.haze,col:moon.col.map(q=>q*g*lerp(1,.62,al)),wcol:[1.5,.33,.03].map(q=>q*lerp(1,.16,ss(1.2,3.6,u)))},film:{...NIGHT,ev:lerp(.88,1.32,ss(1,4,u)),nd:[...[-.94,.34].map((q,i)=>lerp(q,[-.30,.954][i],ss(2.6,3.9,u))),lerp(.02,.06,ss(2.6,3.9,u)),lerp(.9,1.15,ss(.2,1,y))],nd2:[.70,-.714,.02,1.15*ss(2.2,3.9,u)]}}}},
zero:{keys:['zero'],mode:'clip',
  frame(s,x,c){const K=s.K.zero,n=s.clip?s.clip.length:0,cv=curve(Z_);if(s.kick){s.kick+=c.dt*.5;if(s.kick>1.38)s.kick=0}const fr=n?Math.min(n-1,cv(s.kick||x)*(n-1)/60):0,end=!n||fr>=n-1.02;s.want=Math.floor(fr);let t1=null,t2=null;if(!end){t1=s.clip.at(s.want);t2=s.clip.at(s.want+1)||t1}const[bx,by]=breathe(c.t,.00025),v=camera(K,K,0,c.w,c.h,{x:c.hx*.0032+bx,y:c.hy*.002+by,yaw:-c.hx*.02,pitch:c.hy*.011,D:.36,px:.26});s.view=v;
    return{a:K,k:0,view:v,W:[1,1,0,0],t1,t2,u:{ck:end||!t1?0:1,cf:fr%1>.5?1:0},air:null,film:{...NIGHT,ev:1.2,bloom:.10,grain:.032,nd:[-.9,.43,.05,.8]}}}},
fix:{keys:['fix'],mode:'sum',lamp:1,
  frame(s,x,c){const K=s.K.fix,q=1-ss(.9,1.5,x),f=q*(.9+.1*Math.sin(c.t*6.3)*Math.sin(c.t*2.9)),on=s.off||x>1.86?0:1;s.lamp+=(on-s.lamp)*(1-Math.exp(-c.dt*(on?9:5)));const[bx,by]=breathe(c.t,.0009),v=camera(K,K,0,c.w,c.h,{x:c.hx*.007+bx,y:c.hy*.004+by,yaw:-c.hx*.02,pitch:c.hy*.011,D:.95,px:.24});s.view=v;return{a:K,k:0,view:v,W:[1,s.lamp*(1+.012*Math.sin(c.t*8.)),1.5*f,0],air:null,film:{...NIGHT,ev:.85,halo:.15}}}},
morn:{keys:[]},
board:{keys:['board'],mode:'board',
  frame(s,x,c){const K=s.K.board,[bx,by]=breathe(c.t,.005),v=camera(K,K,0,c.w,c.h,{x:c.hx*.016+bx,y:c.hy*.008+by,yaw:-c.hx*.034,pitch:c.hy*.018,D:15});s.view=v;const g=1+.12*Math.sin(c.t*.23)+.08*Math.sin(c.t*.61+2);return{a:K,k:0,view:v,W:[1,0,0,0],st:s.st,u:{X0:[5.45,0,0,0]},air:{...sunny,cloud:[.35,c.t*.12,0,0],col:sunny.col.map(q=>q*g*.9),dens:sunny.dens*.5*c.haze,amb:[.022,.021,.020],amb2:[.04,.038,.034]},film:{...DAY,ev:.95+cloud(c.t),con:1.35,nd:[0,-1,-.06,2.3]}}}},
wall:{keys:['wall1','wall2'],mode:'wall',
  frame(s,x,c){const A=s.K.wall1,B=s.K.wall2,f=ss(0,1,(x-.45)/1.75),[bx,by]=breathe(c.t,.003),v=camera(A,B,f,c.w,c.h,{x:c.hx*.030+bx,y:c.hy*.017+by,yaw:-c.hx*.02,pitch:c.hy*.012,D:3.6});s.view=v;const m=(x-1)*.13+c.t*.0052,o=[.05-m*.9,.44+m*.8,.10-m*1.1,.52+m*.95,.03-m*.75],R=s.rows||[0,0,0,0,0],on=s.lit||(s.lit=[0,0,0,0,0]);for(let i=0;i<5;i++){const w=x>[.72,.82,1.05,1.20,1.34][i]?(i&&x>1.80+(4-i)*.03?.07:1):0;on[i]+=(w-on[i])*(1-Math.exp(-c.dt*(w>on[i]?7:5)))}
    return{a:A,b:B,k:clamp(ss(.1,.9,f),.015,.985),view:v,W:[1,1,0,0],st:s.st,u:{X0:[8.2,c.w-(c.w>c.h?285:190)*c.k,c.w-(c.w>c.h?215:140)*c.k,0],X1:[v.C[0],v.C[1],v.C[2],0],so:{v1:o.map((q,i)=>q+R[i])},po:{v1:on}},air:null,film:{...DAY,ev:1.1+cloud(c.t),con:1.2,halo:.15,nd2:[0,1,.35,2.4]}}}},
desk:{keys:['desk'],mode:'desk',
  frame(s,x,c){const K=s.K.desk,[bx,by]=breathe(c.t,.0012),v=camera(K,K,0,c.w,c.h,{x:c.hx*.014+bx,y:c.hy*.008+by,yaw:-c.hx*.02,pitch:c.hy*.011,D:1.45});s.view=v;return{a:K,k:0,view:v,W:[1,0,0,0],st:s.st,air:null,film:{...DAY,ev:1.12+cloud(c.t),con:1.25,nd:[0,1,-.02,1.9]}}}},
cart:{keys:['cart'],mode:'screen',
  frame(s,x,c){const K=s.K.cart,[bx,by]=breathe(c.t,.0012),v=camera(K,K,0,c.w,c.h,{x:c.hx*.014+bx,y:c.hy*.008+by,yaw:-c.hx*.02,pitch:c.hy*.011,D:1.2,px:-.2});s.view=v;return{a:K,k:0,view:v,W:[1,0,0,0],st:s.st,u:{em:1.15,X0:[.18,1.33,.64,.36]},air:null,film:{...DAY,ev:.92+cloud(c.t),con:1.32,halo:.12,nd:[-1,0,-.10,2.1]}}}},
price:{keys:['price0','price1'],mode:'units',pos:[0,0,0,0],lit:[.15,.1,.1,.1],hov:-1,bh:-1,sel:1,
  frame(s,x,c){const A=s.K.price0,B=s.K.price1;A.ids=[0,0,0,0];B.ids=[0,.57,.57,.57];const en=ss(.60,1.02,x);for(let i=1;i<4;i++){const on=s.sel===i-1,h=s.hov===i-1&&!on?.03:0;s.pos[i]+=(((on?.57:.515+h)*en)-s.pos[i])*(1-Math.exp(-c.dt*8));s.lit[i]+=((on?1.1:.10)-s.lit[i])*(1-Math.exp(-c.dt*8))}const m=Math.max(s.pos[1],s.pos[2],s.pos[3])/.57,[bx,by]=breathe(c.t,.0016),v=camera(A,B,1,c.w,c.h,{x:c.hx*.022+bx,y:c.hy*.012+by,yaw:-c.hx*.02,pitch:c.hy*.011,D:2.1});s.view=v;return{a:A,b:B,k:lerp(.55,.94,m),view:v,W:[1,1,0,0],slide:s.pos,st:s.st,u:{lit:{v1:s.lit},X0:[7.324,.606,0,0]},air:null,film:{...DAY,ev:lerp(.72,-.6,ss(1.45,2.1,x))+cloud(c.t),nd:[0,-1,.02,1.5]}}}},
final:{keys:['final'],mode:'lamps',
  frame(s,x,c){const K=s.K.final,[bx,by]=breathe(c.t,.006),v=camera(K,K,0,c.w,c.h,{x:c.hx*.03+bx,y:c.hy*.015+by,yaw:-c.hx*.034,pitch:c.hy*.018,D:15,px:.1});s.view=v;const g=1+.10*Math.sin(c.t*.31)+.07*Math.sin(c.t*.77+1);return{a:K,k:0,view:v,bre:[.026,c.t,2],W:[1,1,0,0],st:s.st,u:{X0:[-7.76,2.97,3.35,2.9],X1:[s.sum||0,0,0,0]},air:{...moon,dens:.0092*c.haze,col:moon.col.map(q=>q*g),...LAMP(0)},film:{...NIGHT,ev:.95,nd:[-.8,.6,.12,.7],nd2:[0,-1,.31,3.2]}}}}
};
export const ORDER=['night','zero','fix','morn','board','wall','desk','cart','price','final'];
