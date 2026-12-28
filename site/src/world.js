// where the eye is, which rooms are open and where the sun stands, for every point of the scroll
import {V} from './gl.js';
const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), ss=(a,b,x)=>{ x=cl((x-a)/(b-a)); return x*x*(3-2*x); };
export {cl,ss};
// monotone cubic through keys [t, v0, v1, ...]: smooth, and never swings past a key, so the eye cannot leave the room
export function track(K){ const n=K.length,d=K[0].length-1,M=[]; for(let c=1;c<=d;c++){ const h=[],s=[]; for(let i=0;i<n-1;i++){ h[i]=K[i+1][0]-K[i][0]; s[i]=(K[i+1][c]-K[i][c])/h[i]; } const m=[0]; for(let i=1;i<n-1;i++){ if(s[i-1]*s[i]<=0) m[i]=0; else { const w1=2*h[i]+h[i-1],w2=h[i]+2*h[i-1]; m[i]=(w1+w2)/(w1/s[i-1]+w2/s[i]); } } m[n-1]=0; M.push(m); }
  return t=>{ t=cl(t,K[0][0],K[n-1][0]); let i=0; while(i<n-2&&t>K[i+1][0]) i++; const h=K[i+1][0]-K[i][0],u=(t-K[i][0])/h,a=(1+2*u)*(1-u)*(1-u),b=u*(1-u)*(1-u),c=u*u*(3-2*u),e=u*u*(u-1); return M.map((m,k)=>a*K[i][k+1]+b*h*m[i]+c*K[i+1][k+1]+e*h*m[i+1]); }; }
export const W={ZC:-20.8,D:2.5/2/Math.tan(20*Math.PI/180),YT:-1.85,XM:-57.2,PITCH:7.4,YB:-3.78,MZ:-16.42,MA:[208,206,207,206,205,205],MS:[1.45,1.5,1.5,1.5,1.36,1.5],MR:[.70,1.06,1.12,.92,.56,1.06],MX:[-.17,0,0,0,-.05,0]};
W.EB=W.YT-.5; W.ZP=W.ZC+W.D; W.XE=W.XM-5*W.PITCH;
const suncol=el=>{ const K=[[-5,[1,.40,.15],3.6],[7,[1,.62,.32],5.2],[14,[1,.72,.45],6.0],[22,[1,.78,.55],6.45],[30,[1,.82,.62],6.7],[45,[1,.87,.70],7],[90,[1,.87,.70],7]]; let i=1; while(K[i][0]<el) i++; const a=K[i-1],b=K[i],k=(el-a[0])/(b[0]-a[0]); return {col:V.mix(a[1],b[1],k),pow:a[2]+(b[2]-a[2])*k}; };
export const sunAt=(az,el)=>({az,el,...suncol(el)});
// ---- lengths of the sections, in screens
export const L={hero:1,fly:11.2,work:5.7,down:1,years:2.5,foot:.50};
export const P0={trib:1}; P0.work=P0.trib+L.fly; P0.workEnd=P0.work+L.work; P0.years=P0.workEnd+1; P0.yearsEnd=P0.years+L.years; P0.last=P0.yearsEnd+1; P0.end=P0.last+L.foot;
//            t     x      y     z      yaw pitch fov  shift ev
const CAM=track([[0,  0,  -5.76, 7.6,   0,  0,  53.13,.18, .95],
 [.62, .35,-5.70, 5.9,   -2, 0,  53.13,.17, .95],
 [1.25,5.2,-4.95,-.6,    -7, 1,  53.5, .10, 1.0],
 [1.70,7.45,-3.35,-5.3,  2,  1,  54,   .05, .95],
 [2.10,7.45,-2.65,-9.4,  12, -5, 56,   0,   .75],
 [2.55,4.7,-2.62,-11.45, 12, -21,58,   0,   .62],
 [3.05,2.9,-2.62,-11.6,  2,  -25,58,   0,   .62],
 [3.50,-.8,-2.65,-11.75, 70, -8, 56,   0,   .72],
 [3.90,-4.4,-2.65,-12.55,89, 0,  55,   0,   1.0],
 [4.45,-8.6,-2.65,-12.85,90, 0,  54,   0,   1.15],
 [4.80,-10.6,-2.65,-13.0,78, 0,  54,   0,   1.15],
 [5.15,-12.35,-2.65,-14.9,25,-6, 56,   0,   1.2],
 [5.50,-12.95,-2.65,-17.6,31,-25,58,   0,   1.35],
 [6.00,-13.05,-2.65,-20.6,27,-24,58,   0,   1.35],
 [6.45,-12.5,-2.65,-25.6,17, -4, 56,   0,   1.3],
 [6.95,-12.1,-2.65,-31.4,4,  0,  54,   0,   1.25],
 [7.35,-12.0,-2.65,-36.6,0,  0,  54,   0,   .8],
 [7.70,-12.1,-2.65,-38.8,6,  -1, 54,   0,   .70],
 [8.10,-14.6,-2.65,-39.1,80, 0,  55,   0,   .88],
 [8.70,-28.5,-2.65,-39.05,89,0,  55,   0,   .92],
 [9.20,-43.2,-2.65,-38.95,90,0,  54,   0,   .98],
 [9.50,-48.0,-2.65,-38.4,128,0,  55,   0,   1.1],
 [9.80,-48.5,-2.65,-35.4,178,-1, 55,   0,   1.25],
 [10.25,-48.45,-2.65,-31.2,181,0,54,   0,   1.25],
 [10.55,-49.5,-2.65,-28.0,140,0, 54,   0,   1.2],
 [10.78,-52.9,-2.65,-27.1,162,0, 53,   0,   1.05],
 [10.98,-54.2,-2.65,-26.8,173,0, 52,   0,   1.0],
 [11.20,-56.4,-2.65,-24.8,179,0, 48,   -.05,.92],
 [11.36,-57.2,-2.64,-22.2,180,0, 45,   -.12,.85],
 [11.60,-57.2,-2.35,-20.8,180,0, 40,   -.262,.80]].map(k=>[k[0]*L.fly/11.6,...k.slice(1)]));
const fk=t=>t*L.fly/11.6;
const SUN=track([[0,18,66],[.7,18,66],[1.7,23,64.5],[2.4,33,62],[3.05,40,60],[3.6,58,55.5],[4.45,76,49],[5.0,85,47.6],[5.75,91.5,46.1],[6.2,93,45.8],[6.9,100,43.5],[7.4,132,30],[8.0,143,26.2],[8.75,148,24.5],[9.3,154,23.6],[9.75,172,23.3],[10.2,178,23],[10.6,180.5,22.4],[11.05,184,21],[11.6,191.5,19]].map(k=>[fk(k[0]),k[1],k[2]]));
const ROOMS=[[0,'a2','z1'],[2.18,'z1','a2'],[2.75,'z1','z2'],[3.62,'z2','z1'],[3.85,'z2','z3'],[5.12,'z3','z2'],[5.4,'z3','z4'],[7.42,'z4','z3'],[7.75,'z4','z5'],[9.62,'z5','z4'],[9.85,'z5','z6','b1'],[10.62,'z6','b1','z5'],[10.98,'z6','b1'],[11.6,'b1',null]].map(r=>[fk(r[0]),...r.slice(1)]);
export const FT=fk;
// doorways: [from,to] -> the four corners of the opening
const door=(x0,x1,y0,y1,z0,z1)=>[[x0,y0,z0],[x1,y0,z1],[x1,y1,z1],[x0,y1,z0]];
const GATE={'a2z1':door(6.2,8.8,-4.35,-1.15,-10.2,-10.2),'z1z2':door(-3,-3,-4.35,-1.05,-12.6,-10.8),'z2z3':door(-13.85,-10.95,-4.35,-1.15,-15.1,-15.1),'z3z4':door(-13.35,-10.65,-4.35,-1.15,-37,-37),'z4z5':door(-50.25,-47.15,-4.35,-1.05,-37.4,-37.4),'z5z6':door(-50.6,-50.6,-4.35,-1.35,-28.25,-25.85),'z6b1':door(-59.45,-54.95,-3.9,-1.40,-22,-22)};
const gateOf=(a,b)=>GATE[a+b]||GATE[b+a];
export const lockB1=i=>[191.5+2.3*i,19-.72*i];
export function heroSun(p,m){ return [5+(9*ss(0,1,p))+m[0]*11*(1-ss(.0,.6,p)),60+16*ss(0,.9,p)-m[1]*3.2*(1-ss(0,.6,p))]; }
export const dirOf=(yaw,pitch)=>{ const a=yaw*Math.PI/180,b=pitch*Math.PI/180; return [-Math.sin(a)*Math.cos(b),Math.sin(b),-Math.cos(a)*Math.cos(b)]; };
const fracA=(yy,eye)=>(yy-(eye-2.432))/7.6;
export const WORK_X=u=>{ // six stops with an unhurried pause at each
  const n=5,k=cl(u*(n+.0)); return k; };
export function workPos(u){ // u 0..1 over the pinned length -> model index as a real number
  const s=u*6-.42, i=cl(Math.floor(s),0,5), f=cl(s,0,5)-i; const g=f<=0?0:f; return cl(i+g*g*g*(g*(g*6-15)+10)*.55+g*.45,0,5); }
// years: 0..1 -> {age, az, el, plate, dim}
export function yearsAt(u){ // three labels; the wall never stops ageing and the light never stops moving
  const B=[0,.335,.70,1], W_=.055, age=u<.335?1+1.6*u/.335:u<.70?2.6+4.2*Math.pow((u-.335)/.365,1.15):6.8+3.2*Math.min(1,(u-.70)/.21); let j=u<B[1]?0:u<B[2]?1:2; const a=B[j],b=B[j+1], c=(a+b)/2; let az=211+(u-c)/(b-a)*(j===2?4.2:7), el=14.4; let sw=0; if(j<2&&u>b-W_){ const v=(u-b+W_)/W_; sw=v; az+=46*Math.pow(v,1.7); el-=5.5*Math.pow(v,1.5); } if(j>0&&u<a+W_){ const v=1-(u-a)/W_; sw=v; az-=46*Math.pow(v,1.7); el-=5.5*Math.pow(v,1.5); } return {age,az,el,j,sw}; }
export function state(p,m,o){ // p scroll in screens, m eased pointer -1..1, o live extras
  if(p<1){ const e=1.84-7.6*p, cut=fracA(-.45,e), [az,el]=heroSun(p,m), T=ss(.25,1,p); return {sec:p<.5?'hero':'trib',cam:{eye:[0,e,7.6],dir:[0,0,-1],fov:53.13,shift:.18,ev:.8+.15*ss(.35,.8,p)},list:[...(cut<1?[{z:'a1',sun:[az,el],sc:[Math.max(0,cut),1]}]:[]),...(cut>0?[{z:'a2',sun:[18+m[0]*2.2*ss(.7,1,p),50+16*T],sc:[0,Math.min(1,cut)]}]:[])]}; }
  if(p<P0.work){ const t=p-P0.trib, c=CAM(t), s=SUN(t), hold=1-ss(0,fk(.9),t), look=ss(fk(.5),fk(1.4),t)*(1-ss(fk(11.0),fk(11.5),t)); let r=ROOMS[0]; for(const q of ROOMS) if(t>=q[0]) r=q; const sn=[s[0]+m[0]*2.2*hold,s[1]]; return {sec:t<fk(.55)?'trib':'fly',t:t*11.6/L.fly,cam:{eye:[c[0],c[1],c[2]],dir:dirOf(c[3]-m[0]*7*look,c[4]+m[1]*3.5*look),fov:c[5],shift:c[6],ev:c[7]},list:r.slice(1).filter(Boolean).map((z,i)=>({z,sun:sn,gate:i?(gateOf(r[1],z)||(z==='b1'?GATE.z6b1:null)):null})),bi:0}; }
  const B=(x,y,ev=.8)=>({eye:[x,y,W.ZC],dir:[0,0,1],fov:40,shift:-.30,ev});
  if(p<P0.workEnd){ const u=(p-P0.work)/L.work, k=workPos(u), x=W.XM-W.PITCH*k; const cw=B(x,W.EB); cw.shift=-.262; return {sec:'work',u,k,cam:cw,list:[{z:'b1',sun:[191.5+2.3*k,19-.72*k]}],bi:Math.min(4,Math.floor(k))}; }
  if(p<P0.years){ const d=p-P0.workEnd, e=W.EB-2.5*d; const cd=B(W.XE,e); cd.shift=-.262-.038*ss(0,.55,d); const cut=(W.YT-2.5-.28-(e-2.0))/2.5-(cd.shift+.30); return {sec:d<.5?'work':'years',u:1,k:5,cam:cd,list:[...(cut<1?[{z:'b1',sun:lockB1(5),sc:[Math.max(0,cut),1]}]:[]),...(cut>0?[{z:'b2',sun:[196+(yearsAt(0).az-196)*ss(.1,1,d),14.4],sc:[0,Math.min(1,cut)],y:yearsAt(0)}]:[])],bi:4}; }
  if(p<P0.yearsEnd){ const u=(p-P0.years)/L.years, y=yearsAt(u); return {sec:'years',u,cam:B(W.XE,W.EB-2.5),list:[{z:'b2',sun:[y.az,y.el],sc:[0,.888],y},{z:'b1',sun:lockB1(5),sc:[.888,1]}],y,bi:4}; }
  const d=Math.min(p,P0.end)-P0.yearsEnd, e=W.EB-2.5-2.5*d, cut=(W.YT-5.0-.28-(e-2.0))/2.5, y=yearsAt(1); const c=B(W.XE,e,.8+.25*ss(.3,.9,d)); const kk=ss(.2,.9,d); c.cdl=[1.04,-.03,1.70-.08*kk,1.34-.20*kk]; return {sec:d<.5?'years':'contact',d,cam:c,list:[...(cut<1?[{z:'b2',sun:[y.az,y.el],sc:[Math.max(0,cut),Math.min(1,.888+d)],y}]:[]),...(d<.112?[{z:'b1',sun:lockB1(5),sc:[.888+d,1]}]:[]),...(cut>0?[{z:'b3',warm:[1,.76,.50],sun:[353+m[0]*7+1.5*ss(.2,1,d),27.5-m[1]*3-9*(1-ss(.1,1,d))],sc:[0,Math.min(1,cut)]}]:[])]};
}
// boxes: b = what the shadow map must hold, e = room for reflections [eye, min, max]
export const ROOM={
 a1:{box:[[-14,-.3,-10.2],[13.5,6.8,3.8]],slab:0,join:[.4,.3,0,6.2],refl:[-5,6.3,7.2,1],gnd:[.55,.50,.43]},
 a2:{box:[[-9.9,-7.7,-10.7],[9.9,.0,.1]],slab:-7.6,join:[.1,-7.6,-7.6,0],amb:1.18,bnc:1.5,view:[[0,-4.4,-3.5],[-9.5,-7.6,-10.2],[9.5,-.45,3]]},
 z1:{box:[[-3.4,-7.0,-22.6],[9.7,1.2,-10.4]],join:[.2,-6.4,-6.4,0],view:[[3,-3.4,-15],[-3,-6.4,-20],[9.2,9,-10.6]],gnd:[.42,.34,.24]},
 z2:{box:[[-15.5,-4.5,-15.6],[-3.0,-.6,-10.3]],join:[.0,-4.3,-4.3,0],amb:1.7,bnc:2.0,view:[[-9.2,-2.8,-12.85],[-15,-4.3,-15.1],[-3.35,-1.0,-10.6]]},
 z3:{box:[[-33.6,-7.7,-37.5],[-9.8,.8,-15.2]],join:[.3,-7.6,-7.6,0],amb:1.6,bnc:2.05,view:[[-15,-3.2,-26],[-33,-7.6,-37],[-10,.4,-15.5]]},
 z4:{box:[[-51,-4.5,-41.8],[-9.2,.2,-37.1]],focus:c=>[[Math.max(-51,c[0]-17),-4.4,-41.8],[Math.min(-9.2,Math.max(-34,c[0])+4),.2,-37.1]],join:[.0,-4.3,-4.3,0],amb:1.12,bnc:1.35,view:[[-20,-2.6,-39.2],[-50.6,-4.3,-60],[-9.4,-.3,-37.4]]},
 z5:{box:[[-51.2,-4.5,-37.4],[-46.0,-.5,-25.2]],join:[.0,-4.3,-4.3,0],amb:1.6,bnc:1.9,view:[[-48.4,-2.75,-30.6],[-50.6,-4.3,-37],[-46.2,-.8,-25.6]]},
 z6:{box:[[-66,-4.6,-29.6],[-48.5,-.7,-17.2]],join:[.0,-4.3,-4.3,0],amb:1.15,bnc:1.5,view:[[-56.6,-2.7,-25.8],[-61.6,-4.3,-29.3],[-51.1,-.95,-22]]},
 b1:{box:[[W.XE-5.4,-4.5,-20],[W.XM+5.2,.4,-15]],join:[.0,-4.35,-4.35,0],slab:-4.35,gnd:[.5,.4,.3]},
 b2:{box:[[W.XE-3.2,-6.95,-20.2],[W.XE+3.6,-4.3,-16.5]],prog:'aged',join:[W.XE+.35,-6.85+.29,-6.85,0],slab:-6.85,view:[[W.XE,-5.6,-18.3],[W.XE-4,-6.85,-24],[W.XE+4,-1,-16.9]]},
 b3:{box:[[W.XE-6.2,-9.3,-17.6],[W.XE+5.4,-6.4,-12.6]],prog:'hole',join:[.0,-8.97,-8.97,0],slab:50,gnd:[.20,.17,.14]}};
// painted on the concrete: room, corner, reading direction, height of the block, colour
export const PAINT={
 a2:[{o:[-8.5,-1.35,-10.19],u:[1,0,0],w:9.4,h:2.3,c:[1.75,1.72,1.64],t:[['Sixty-two buildings since 2014,',.40],['in eleven cities. Twenty-two people,',.40],['one workshop, one saw bench.',.40]]}],
 z1:[{o:[-.55,-4.74,-19.59],u:[1,0,0],w:8.7,h:1.5,c:[.045,.043,.042],t:[['The ground decides first.',.43],['',.05],['Eighteen metres of set-back, one shadow line, the first metre of stone. The site settles the plan before we draw a single wall.',.27]]}],
 z2:[{o:[-14.99,-3.18,-10.92],u:[0,0,-1],w:3.85,h:.96,c:[2.1,2.05,1.95],t:[['Concrete is a drawing you pour once.',.175],['',.05],['The shuttering is drawn at 1:5 before a board is cut. Every joint you will still see in ten years is decided here, in plywood.',.118]]}],
 z3:[{o:[-22.6,-1.55,-36.99],u:[1,0,0],w:7.6,h:2.3,c:[2.0,1.97,1.9],t:[['Volume you can hear.',.52],['',.14],['Eight metres of air and hard surfaces. The frame is tuned to speech before anything is clad: you can talk across it without raising your voice.',.27]]}],
 z4:[{o:[-50.59,-1.55,-37.72],u:[0,0,-1],w:2.9,h:1.9,c:[.05,.05,.05],t:[['Rhythm you walk through.',.205],['',.07],['Nine columns, four metres apart, one bay of sunlight between each. The skin sets your pace, so you arrive already slowed down.',.128]]}],
 z5:[{o:[-46.62,-2.98,-25.61],u:[-1,0,0],w:3.7,h:.9,c:[2.0,1.93,1.80],t:[['One material carries it.',.17],['',.05],['Local stone does the work. Oak and brass are here only for the joints, and nothing else is added.',.112]]}],
 z6:[{o:[-51.62,-2.32,-22.01],u:[-1,0,0],w:2.95,h:1.2,c:[2.0,1.95,1.86],t:[['The last room is the quiet one.',.165],['',.05],['One deep window, nothing on the walls. What you notice is the light, the stone underfoot, and how quiet it is.',.108]]}]};
