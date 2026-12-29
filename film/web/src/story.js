// the film as numbers: which set, where the camera stands, what the sun does, for every point of the page (in screens)
import P from './paths.json'; import {proj,look} from './engine.js'; import {mul4,V} from './gl.js';
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)), mix=(a,b,t)=>a+(b-a)*t, ss=(a,b,x)=>{ const t=cl((x-a)/(b-a)); return t*t*(3-2*t); }, D2=Math.PI/180;
export const T={ hero:.85, hall:2.3, card:3.75, slit:5.8, well:10.1, court:12.1, hold:12.25, push:12.95, step:.34, lan:4.3, sink:1.45 };
T.L0=T.push+16*T.step; T.L1=T.L0+T.lan; T.bend=T.L1+7*T.step; T.back=T.bend+.95; T.years=T.back+2.7; T.dusk=T.years+.75; T.dawn=T.dusk+.9; T.word=T.dawn+.75; T.end=T.word+T.sink;
export const at_u=u=>u<=16?T.push+u*T.step:T.L1+(u-16)*T.step;          // where on the page a frame of the day stands
export const u_at=s=>cl(s<T.L0?(s-T.push)/T.step:s<T.L1?16:16+(s-T.L1)/T.step,0,23);
export const HRS=[...Array(24)].map((_,i)=>(6+i)%24);
// stops of light for the hours, as a photographer would set them
export const EV={6:1.75,7:.55,8:-.12,9:-.5,10:-.75,11:-.75,12:-.7,13:-.6,14:-.6,15:-.55,16:-.45,17:-.25,18:.3,19:1.45,20:1.0,21:.85,22:.95,23:1.0,0:1.25,1:1.1,2:.95,3:1.2,4:.9,5:.7};
const at=(s,t)=>{ const a=P[s].p,x=cl(t)*(a.length-1),i=Math.min(a.length-2,x|0),f=x-i,A=a[i],B=a[i+1],r=A.map((v,j)=>v+(B[j]-v)*f); return {p:r.slice(0,3),d:V.norm(r.slice(3,6)),f:r[6],sh:r[7]}; };
const ease=(X,Y)=>x=>{ let i=X.findIndex(v=>v>=x)-1; i=Math.max(0,Math.min(X.length-2,i<-1?X.length-2:i)); const n=X.length,d=k=>(Y[k+1]-Y[k])/(X[k+1]-X[k]),m=k=>k===0?d(0):k===n-1?d(n-2):2/(1/d(k-1)+1/d(k)),h=X[i+1]-X[i],u=cl((x-X[i])/h); return (2*u**3-3*u*u+1)*Y[i]+(u**3-2*u*u+u)*h*m(i)+(3*u*u-2*u**3)*Y[i+1]+(u**3-u*u)*h*m(i+1); };
const DOWN=ease([0,.15,.72,1],[0,.20,.45,1]);          // the lens waits in the sky for the line to be read
const sd=(el,az)=>{ const e=el*D2,a=az*D2; return [Math.sin(a)*Math.cos(e),Math.cos(a)*Math.cos(e),Math.sin(e)]; };
const near=(K,t)=>{ // the frames round a point of the path, in the order in which they are laid
  if(!K||!K.length) return []; let i=K.findIndex(k=>k.t>=t); if(i<0) i=K.length-1; if(i===0) return [...(K[1]?[{k:K[1],w:.001}]:[]),{k:K[0],w:1}]; const a=K[i-1],b=K[i],u=ss(.15,.85,(t-a.t)/(b.t-a.t)); return [...(K[i+1]?[{k:K[i+1],w:.001}]:[]),...(K[i-2]?[{k:K[i-2],w:1}]:[]),{k:a,w:1},{k:b,w:u}]; };
const names=(K,t,n)=>{ if(!K||!K.length) return []; return K.map(k=>[Math.abs(k.t-t),k.nm]).sort((a,b)=>a[0]-b[0]).slice(0,n).map(a=>a[1]); };
const iris=(K,t)=>{ const r=near(K,t).slice(-2); let s=0,w=0; if(r.length>1) r[0].w=1-r[1].w+1e-4; for(const x of r){ s+=Math.log(x.k.x)*x.w; w+=x.w; } return w?Math.exp(s/w):1; };
const lean=(c,mx,my,ax,ay,dist)=>{ const r=V.norm(V.cross(c.d,[0,0,1])),u=V.cross(r,c.d),o=V.add(V.mul(r,mx*ax),V.mul(u,my*ay)),q=V.add(c.p,V.mul(c.d,dist)); c.p=V.add(c.p,o); c.d=V.norm(V.sub(q,c.p)); return c; };
const shake=(c,x,y)=>{ if(!x&&!y) return c; const r=V.norm(V.cross(c.d,[0,0,1])),u=V.cross(r,c.d); c.d=V.norm(V.add(c.d,V.add(V.mul(r,x),V.mul(u,y)))); return c; };
const BM=mul4(proj(P.bay.f),look([0,P.bay.y,P.bay.z],[0,1,0])), LIGHT=[1,.985,.95];
// pulled like film in a gate: quick between, calm on the frame
export const gate=u=>{ const i=Math.floor(u),f=u-i,q=f<.5?.5*Math.pow(2*f,2.4):1-.5*Math.pow(2-2*f,2.4); return i+q; };
const spot=u=>{ const i=cl(Math.floor(u),0,23),j=Math.min(23,i+1),f=u-i,a=P.bay.c[i],b=P.bay.c[j]; return [mix(a[0],b[0],f),mix(a[1],b[1],f)]; };
export const LEDGE={y:-28.6,top:2.755};
export function state(E,s,m){ // m: mx,my (soft pointer), sx,sy (sun offset), time, turn (lantern), typed field
  const K=E.sets, A=E.all, st={time:m.time,shut:m.shut,s}, light=w=>{ st.set='card'; st.keys=null; st.flat={at:[.62+m.mx*.10,.66+m.my*.08,1.5,0],hot:[3.6,3.3,2.8],far:[.72,.64,.53]}; st.vig=.03; st.con=.1; st.fade=null; if(w) st.want=w; return st; }, on=(set,mesh)=>K[set]&&K[set].length&&E.mesh[mesh||set], c=(set,t,ax=.35,ay=.22,dist=9)=>{ const q=shake(lean(at(set,t),m.mx,m.my,ax,ay,dist),st.s<T.dusk?m.hx:0,st.s<T.dusk?m.hy:0); Object.assign(st,q); };
  const hall=(set,typed,el,az)=>{ const L=E.live[set]; st.set='hall'; st.mode=1; st.draw=[[typed?'hallS':'hall']]; st.live=L; st.S=sd(el,az); st.sun=[12,9.5,6.5]; st.ie=[1,.93,.82]; st.sdf=typed?m.tsdf:E.tex['s:hall']; st.sdfR=[-15,0,30,17.4]; st.sdfK=.8; st.man=typed?[0,0,0,0]:[-2.6,-13.,0,1.76];
    // light that has bounced was counted for nine places of the sun
    const EL=[20,32,46],AZ=[-10,14,38],i=el<32?0:1,j=az<14?0:1,u=cl((el-EL[i])/(EL[i+1]-EL[i])),v=cl((az-AZ[j])/24),io=new Float32Array(16); [[i,j],[i+1,j],[i,j+1],[i+1,j+1]].forEach(([a,b],n)=>io.set([b/3,a/3,1/3,1/3],n*4)); if(L){ L.io=io; L.iw=[(1-u)*(1-v),u*(1-v),(1-u)*v,u*v]; }
    st.wat=[1,.55,.030+.02*m.stir,0]; st.wet=1; st.hz=[.024,62,.52,.010]; st.hc=[12,9.3,6.2]; st.box=[0,0,0,0]; st.sky=E.skyH; st.typed=typed; st.E=1.35; st.warm=[1.055,.972,.955]; st.sat=.94; st.vig=.12; st.a0k=L&&L.k!=null?L.k:-1; };
  // ---- 1. the sun writes the name on the floor
  if(s<T.hero+.004&&E.live.hall_a){ const u=cl(s/T.hero),k=1-ss(.72,1,u),w=u*(2-u)*.55+ss(0,1,u)*.45,el=mix(23,36,w)+m.sy*6*k,az=mix(-7,14,w)+m.sx*17*k; c('hall',0,.24,.10,26); hall('hall_a',false,el,az); if(m.man) st.draw.push(['man',m.manM]); else st.man[3]=0; st.want=names(A.hall_d,0,6); return st; }
  // ---- 2. over the ledge, across the hall, through the letter I and into the light
  if(s<T.hall){ if(!on('hall_d','hall')) return light(names(A.hall_d,0,6)); const t=cl((s-T.hero)/(T.hall-T.hero)),q=t*t*(1.6-.6*t); c('hall',q,.24*(1-q),.10*(1-q),mix(26,20,q)); st.set='hall'; st.mode=0; st.draw=[['hall']]; if(m.man&&q<.5) st.draw.push(['man',m.manM]); st.keys=near(K.hall_d,q); st.S=sd(36,14); st.sun=[12,9.5,6.5]; st.sdf=E.tex['s:hall']; st.sdfR=[-15,0,30,17.4]; st.man=q<.6?[-2.6,-13,0,1.76]:[0,0,0,0]; st.hz=[.024,62,.52,.010]; st.hc=[12,9.3,6.2]; st.sky=E.skyH; st.hmode=1; st.box=[0,0,0,0]; st.wat=q<.5?[1,.55,.03,0]:null; st.wet=q<.5; st.warm=[1.055,.972,.955]; st.sat=.94; st.E=mix(1.35,3.4,ss(.5,1,q)); st.fade=[...LIGHT,ss(.80,.985,q)]; st.vig=.12; st.want=[...names(A.hall_d,q,5),...(q>.4?names(A.slit,0,4):[])]; return st; }
  // ---- 3. inside the light
  if(s<T.card) return light(names(A.slit,0,6));
  // ---- 4. the canyon
  if(s<T.slit){ if(!on('slit')) return light(names(A.slit,0,6)); const t=cl((s-T.card)/(T.slit-T.card)); c('slit',t,.30,.22,12); st.sky={a:[1.7,1.9,2.1],b:[.35,.62,1.15],g:1}; st.set='slit'; st.draw=[['slit']]; st.keys=near(K.slit,t); st.S=P.sun.slit; st.shade='slit'; st.hz=[.026,60,.45,.012]; st.hc=[13,11.0,8.4]; st.box=[0,0,0,0]; st.wat=[1,1.3,.030,-.045]; st.wet=1; st.E=.86*Math.exp(1.35*t)*mix(6,1,ss(0,.17,t)); st.con=.18; st.sat=.92; st.fade=[...LIGHT,1-ss(0,.07,t)]; const e=ss(.93,.995,t); if(e>0){ st.E*=mix(1,4,e); st.fade=[...LIGHT,e]; } st.want=[...names(A.slit,t,6),...(t>.62?names(A.well,0,4):[])]; return st; }
  // ---- 5. the well: scroll down, go up
  if(s<T.well){ if(!on('well')) return light(names(A.well,cl((s-T.slit)/(T.well-T.slit)),6)); const t=cl((s-T.slit)/(T.well-T.slit)); c('well',t,.45,.35,10); st.wt=t; st.sky={t:'eve',r:.5,g:E.skyE*1.7}; st.set='well'; st.draw=[['well']]; st.keys=near(K.well,t); st.S=P.sun.well; st.shade='well'; st.hz=[.024*mix(1,.62,ss(.35,.8,t)),50,.42,.010]; st.hc=[21,18,14.3]; st.box=[0,0,0,0]; st.wat=t<.34?[1,1.,.03,-.06]:null; st.wet=t<.34; st.E=1.55*Math.pow(iris(K.well,t),1.02)*mix(1,.76,ss(.36,.45,t)); st.sat=.86; st.E*=mix(4,1,ss(0,.05,t)); st.fade=[...LIGHT,1-ss(0,.028,t)]; st.E=mix(st.E,1,ss(.85,.945,t)); st.want=[...names(A.well,t,7),...(t>.88?names(A.court,0,3):[])]; return st; }
  if(s<T.dusk&&!on('court')) return light(names(A.court,1,3));
  // ---- the frames in the front: each window shows an hour; shift runs the film through all of them
  const bays=(shift)=>{ const B=new Float32Array(96),X=new Float32Array(96),F=K.bay||[],i0=Math.floor(shift),fr=shift-i0,pick=j=>{ j=((j%24)+24)%24; const k=F.find(q=>q.t===j)||F.find(q=>q.t===(j===16?15:j)); return [k,k?Math.pow(2,EV[HRS[j]])/k.e:0]; }; for(let i=0;i<24;i++){ const [k,g]=pick(i+i0),[k2,g2]=fr>0?pick(i+i0+1):[k,g]; B.set([P.bay.c[i][0],P.bay.c[i][1],k?k.hi:-1,k?k.lo:0],i*4); X.set([g,g2,k2?k2.lo:0,fr],i*4); } st.bay=B; st.bex=X; st.bm=BM; };
  st.sky={t:'eve',r:0,g:E.skyE*1.7}; st.set='court'; st.draw=[['court']]; st.mode=2; const Ec=.68*Math.pow(iris(K.court,1),.5);
  // ---- 6. the house of twenty-four rooms, from the sky down; and once more, for ten years
  if(s<T.push||(s>T.bend&&s<T.dusk)){
    let t=1,k=0,to=0; if(s<T.court) t=DOWN(cl((s-T.well)/(T.court-T.well))); else if(s<T.push) k=ss(T.hold,T.push,s); else{ k=1-ss(T.bend,T.back,s); to=23; }
    c('court',t,.9,.5,40); bays(m.reel); const K1=K.court; st.keys=near(K1,t); st.ct=t; if(k>0){ const q=spot(to),a=st.p,b=[q[0]+m.mx*.12,P.bay.y,q[1]+P.bay.z+m.my*.08],w=k*k*(3-2*k); st.p=[mix(a[0],b[0],w),mix(a[1],b[1],k),mix(a[2],b[2],w)]; st.d=V.norm([mix(st.d[0],0,w),1,mix(st.d[2],0,w)]); st.f=mix(st.f,P.bay.f,k); st.bv=[ss(.45,.95,k),0,0,0]; } st.k=k; const E0=.68*Math.pow(iris(K1,t),.5); st.keys=st.keys.map(q=>({...q,g:E0})); st.E=1; st.shade='court'; st.S=P.sun.court; if(s>T.back-.05&&E.live.old){ st.live=E.live.old; st.og=[m.days/3652,ss(20,520,m.days),0,0]; st.live.e[0]=E0*E.live.old.g; } st.hz=[.0045,120,.3,.006]; st.hc=[10,6.9,4.2]; st.wat=[1,.7,.022,-.05]; st.wet=1; if(s>T.years){ const n=(s-T.years)/(T.dusk-T.years); st.E=mix(1,9,n*n*n); st.sky={...st.sky,g:st.sky.g*mix(1,2.5,n)}; st.fade=[...LIGHT,ss(.55,.97,n)]; } const F=A.bay||[]; st.want=[...names(A.court,t,t<1?5:2),...(k>0||t>.8?F.filter(q=>Math.abs(q.t-to)<=2).map(q=>q.nm):[])]; return st; }
  // ---- 7. twenty-four frames a day; at ten in the evening the lamp with the six buildings
  if(s<=T.bend){ const u=m.u??u_at(s),g=gate(u),q=spot(g),lan=Math.abs(g-16)<1.4&&E.live.bay16a; st.u=u; st.g=g; st.p=[q[0]+m.mx*.13,P.bay.y-.35*Math.sin(Math.min(1,Math.abs(g-Math.round(g))*2)*Math.PI/2),q[1]+P.bay.z+m.my*.09]; st.d=V.norm([-m.mx*.13/12,1,-m.my*.09/12]); st.f=P.bay.f; bays(0); st.bv=[1,0,0,0]; st.keys=near(K.court,1).map(q=>({...q,g:Ec})); st.E=1; st.warm=[1.04,.968,.97]; st.sat=.92; const F=A.bay||[]; st.want=F.map(k=>[Math.abs(k.t-u),k.nm]).filter(a=>a[0]<4.5).sort((a,b)=>a[0]-b[0]).slice(0,8).map(a=>a[1]);
    if(lan){ const X=Math.pow(2,EV[22]); st.live=E.live.bay16a; st.live.e[3]=X; st.lampX=X; st.lamp=[P.bay.c[16][0]+P.lan[0],P.lan[1],P.bay.c[16][1]+P.lan[2]+.13,30]; st.lr=[m.turn,.0040]; st.draw=[['court'],['lantern',m.lanM]]; st.amb=[.02,.028,.05]; st.hmode=3; st.hz=[.011,16,.3,.02]; st.hc=[30*X,22.2*X,14.4*X]; st.box=[P.bay.c[16][1],0,0,0]; st.want=F.filter(k=>Math.abs(k.t-16)<=3).map(k=>k.nm); }
    return st; }
  if(!E.live.hall_s) return light([]);
  // ---- 8. the hall at the next dawn, with the word of the visitor; then down behind the ledge
  { const u=cl((s-T.dusk)/(T.dawn-T.dusk)),el=mix(17,26,ss(0,1,u))+m.sy*6,az=14+m.sx*19,k=1-cl((s-T.word)/.3); c('hall',0,.24*k,.10*k,26); hall('hall_s',true,el,az); st.sun=[12,8.3,5.0]; st.hc=[12,8.0,4.6]; st.ie=[1,.86,.70]; st.E=1.42*mix(7,1,ss(0,.62,u)); st.fade=[...LIGHT,1-ss(0,.30,u)]; const z=cl((s-T.word)/T.sink,0,1.02)*m.drop; if(z>0) st.p=[st.p[0],st.p[1],st.p[2]-z]; st.keys=near(K.hall_e,0); if(E.live.hall_s) E.live.hall_s.e[2]=mix(1,.74,ss(0,.7,z)); st.want=(K.hall_e||[]).map(k=>k.nm); st.sinkz=z; return st; }
}
