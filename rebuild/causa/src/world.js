// everything solid on the page and where it is right now
import * as THREE from 'three';
import {M,X,Y,EYE,D} from './view.js';
import {G,P,W,SK,solid,col,tex,layers,boxGeo} from './engine.js';
import {A,R,Z1,sec,DOM,COL,WALL,wallWay,PORT,coin,auto} from './story.js';
import {engrave,font,wrap} from './engrave.js';
import SYS from './systems.json';
import {clamp,lerp,seg,smooth,smoother,RAD,rng} from './lib.js';
const m4=new THREE.Matrix4(),q4=new THREE.Quaternion(),e3=new THREE.Euler(),p3=new THREE.Vector3(),s3=new THREE.Vector3(1,1,1);
export const O={}; export const spin={}; // name -> yaw state, every loose stone can be turned
const sp=n=>spin[n]||(spin[n]={a:0,v:0,t:0,held:false,dip:0,dv:0});
export function stepSpin(dt){ let b=false; for(const n in spin){const s=spin[n]; const k=s.held?90:22,c=s.held?16:4.2; s.v+=((s.t-s.a)*k-s.v*c)*dt; s.a+=s.v*dt; s.dv+=(-s.dip*120-s.dv*9)*dt; s.dip+=s.dv*dt; if(!s.held)s.t=0; if(Math.abs(s.a)+Math.abs(s.v)*.2+Math.abs(s.dip)+Math.abs(s.dv)*.1>.0006||s.held)b=true; else {s.a=s.v=s.dip=s.dv=0}} return b}
const C0=new THREE.Vector3(0,EYE,D);
// z moves a body towards the viewer without changing its place or size on the screen
const comp=(o,x,y,z)=>{const k=1-z/D; o.position.set(x*k,EYE+(y-EYE)*k,z); o.scale.setScalar(k)};
const put=(o,x,sy,z=0,n)=>{ let y=Y(sy); if(n){const s=sp(n);o.rotation.y=s.a;y-=s.dip} comp(o,X(x),y,z) };
// bodies whose front carries text: the face lies exactly in the plane of the page
const face=(o,x,sy,hd,n)=>{ let y=Y(sy); if(n){const q=sp(n);o.rotation.y=(o.userData.ry||0)+q.a;y-=q.dip} o.position.set(X(x),y,-hd) };
const near=(o,z)=>{const k=1-z/D; o.scale.setScalar(k); o.position.set(0,EYE*(1-k),z)}; // a whole file of instances laid out around z = 0
const see=(o,top,h)=>{ o.visible=top<M.Hd+90&&top+h>-160; return o.visible };
const setM=(o,i,x,y,z,rz=0,sx=1,ry=0,rx=0)=>{ e3.set(rx,ry,rz); q4.setFromEuler(e3); p3.set(x,y,z); s3.set(sx,1,1); m4.compose(p3,q4,s3); o.setMatrixAt(i,m4) };
const INKED='#2b2926';
export const wall={blocks:[],cat:-1,hot:-1,word:-1,cats:SYS.map(c=>[c[0],c[1].length])};
function buildWall(){
  // stones of a real wall: every one as wide as the name on it
  const c=new OffscreenCanvas(8,8).getContext('2d'); font(c,30); const names=[]; SYS.forEach(([,l],k)=>l.forEach(n=>names.push([n,k]))); const r=rng(17); for(let i=names.length-1;i>0;i--){const j=Math.floor(r()*(i+1));[names[i],names[j]]=[names[j],names[i]]}
  const lines=n=>{font(c,30); if(c.measureText(n).width<=330)return[n]; const w=n.split(' '); let best=[n],bw=1e9; for(let i=1;i<w.length;i++){const a=w.slice(0,i).join(' '),b=w.slice(i).join(' '),m=Math.max(c.measureText(a).width,c.measureText(b).width);if(m<bw){bw=m;best=[a,b]}} return best};
  const items=names.map(([n,k])=>{const l=lines(n);font(c,l.length>1?25:30);return{n,k,l,w:clamp(Math.max(...l.map(t=>c.measureText(t).width))/2+30,78,212)}});
  const N=WALL.rows,X0=WALL.from,total=Array.from({length:N},(_,y)=>WALL.w-X0(y)).reduce((q,v)=>q+v,0),k0=total/items.reduce((q,i)=>q+i.w+2.4,0); const rows=[]; let pool=items.slice(),debt=0; for(let y=0;y<N;y++){const x0=X0(y),width=WALL.w-x0; const row=[];let sum=debt; while(pool.length&&(y===N-1||sum+(pool[0].w+2.4)*k0*.5<width)){const it=pool.shift();row.push(it);sum+=(it.w+2.4)*k0} debt=sum-width; rows.push([row,x0,width])}
  const G0=[]; rows.forEach(([row,x0,width],y)=>{const sum=row.reduce((s,q)=>s+q.w,0),k=(width-(row.length-1)*2.4)/sum; let x=WALL.x0+x0; row.forEach(it=>{const w=it.w*k; G0.push({...it,x:x+w/2,y:y*WALL.row,w,z:0,v:0,push:0}); x+=w+2.4})});
  // names the headline goes through stand along the way of the disc
  const way=['SAP','Oracle','Sage','DATEV','Gmail','Stripe','Odoo','Xero','QuickBooks','Lexware Office','MYOB','Revolut Business','bunq']; way.forEach((n,i)=>{const [tx,ty]=wallWay((i+.5)/way.length*816); const a=G0.find(b=>b.n===n); let t=null,bd=1e9; for(const b of G0){if(way.indexOf(b.n)>=0&&way.indexOf(b.n)<i)continue;const d=Math.hypot(b.x-tx,(b.y+26-ty)*1.6)+Math.abs(b.w-a.w)*1.2;if(d<bd){bd=d;t=b}} if(t!==a){const A1=[a.n,a.k,a.l];[a.n,a.k,a.l]=[t.n,t.k,t.l];[t.n,t.k,t.l]=A1} t.word=i});
  // every stone is cut again to the name it ended up with
  {const by={}; G0.forEach(b=>(by[b.y]=by[b.y]||[]).push(b)); for(const y in by){const row=by[y],x0=X0(y/WALL.row),width=WALL.w-x0; row.forEach(b=>{font(c,b.l.length>1?25:30);b.w=clamp(Math.max(...b.l.map(t=>c.measureText(t).width))/2+30,78,230)}); const k=(width-(row.length-1)*2.4)/row.reduce((s,b)=>s+b.w,0); let x=WALL.x0+x0; row.forEach(b=>{b.w*=k;b.x=x+b.w/2;x+=b.w+2.4})}}
  // atlas
  const AW=2048,cw=v=>Math.ceil(v*2.6),ch=136; let ax=0,ay=0; for(const b of G0){const w=cw(b.w); if(ax+w>AW){ax=0;ay+=ch} b.ax=ax;b.ay=ay;b.aw=w; ax+=w+4} const AH=Math.ceil((ay+ch)/256)*256;
  const t=engrave(AW,AH,g=>{g.textAlign='center'; for(const b of G0){const two=b.l.length>1; let px=two?31:38; font(g,px,600,-.2); const m=Math.max(...b.l.map(q=>g.measureText(q).width)); if(m>b.aw-34){px*=(b.aw-34)/m;font(g,px,600,-.2)} b.l.forEach((q,i)=>g.fillText(q,b.ax+b.aw/2,b.ay+ch/2+px*.34+(two?(i-.5)*px*1.05:0)))}},{blur:.9});
  const kinds=[['wbA',96],['wbB',128],['wbC',172],['wbD',96],['wbE',128],['wbF',172]]; const by=kinds.map(()=>[]); G0.forEach((b,i)=>{const m=b.w<112?0:b.w<150?1:2; b.m=m+(i%2?3:0); b.i=by[b.m].length; by[b.m].push(b)});
  O.wb=kinds.map(([n,w0],k)=>{const L=by[k],e=new Float32Array(L.length*4); L.forEach((b,i)=>{b.sx=b.w/w0; e.set([b.ax/AW,1-(b.ay+ch)/AH,b.aw/AW,ch/AH],i*4)}); return solid('lime',n,{count:L.length,dry:1,einst:e,sx:L.map(b=>b.sx),engrave:{t,r:[-w0/2,-52,w0/2,0],px:[1/AW,1/AH],k:1.2,ink:.92}})});
  {const q=rng(5); for(const b of G0){b.jz=(q()-.5)*.045;b.jx=(q()-.5)*.018;b.jy=(q()-.5)*.022;b.ax_=b.ay_=b.vx=b.vy=b.ptx=b.pty=0}} wall.blocks=G0; O.wbase=solid('lime','wbase',{verm:[-640,-52,640,-14]});
}
const MANI=['It’s 4:45 PM on a Friday. One company is chasing an approval. The other is chasing the payment. AI won’t make this simpler. It will multiply it. Tools for one side won’t end the chase. So we built agents for both.','Because in the end, it should be simple. You do the work. The money moves. No one chases anything.','We just made sure the second part actually works.'];
function buildMano(){
  const S=2.3,w=Math.round(1130*S),h=Math.round(690*S); let words=[]; const c=new OffscreenCanvas(8,8).getContext('2d'); const px=47*S; font(c,px,500,-.9); let y=px*.95,n=0; MANI.forEach((p,i)=>{for(const l of wrap(c,p,w-20)){let x=0;for(const q of l.split(' ')){const ww=c.measureText(q+' ').width;words.push([q,x,y,ww,n++]);x+=ww}y+=px*1.17}y+=px*.62});
  const t=engrave(w,h,g=>{font(g,px,500,-.9);words.forEach(q=>g.fillText(q[0],q[1],q[2]))},{blur:1.6,order:g=>{words.forEach(q=>{const v=Math.round(8+q[4]/n*240);g.fillStyle=`rgb(${v},${v},${v})`;g.fillRect(q[1]-4,q[2]-px*.95,q[3]+4,px*1.3)})}});
  O.mono=solid('lime','mono',{order:1,engrave:{t,r:[-565,-742,565,-52],px:[1/w,1/h],k:1.5,ink:.86}}); O.mono.userData.main.uniforms.uInk.value=0;
}
export function buildWorld(photos){
  O.plinth=solid('lime','plinth',{verm:[-205,-78,205,-20]}); O.ful=solid('gilt','ful',{dry:1}); O.beam=solid('wood','beam',{dry:1}); O.disc=solid('disc','disc',{dry:1});
  O.pil=['pilA','pilB','pilC','pilD','pilE'].map((n,i)=>solid('lime',n,{engrave:{t:tex('logos'),r:[-104,-112,104,-60],px:[1/1024,1/1280],k:1.5,ink:.78,a:[0,1-(i+1)*.2,1,.2]}}));
  O.plat=solid('lime','plat',{verm:[-480,-56,480,-14]}); O.stele=solid('lime','stele',{dry:1}); O.lift=solid('lime','lift',{verm:[-108,-84,108,-20]}); O.cause=solid('lime','cause',{});
  // invoices: ours in stone, theirs in the stone of the coin
  {const W0=64*15,H0=512,rows=['Matched','Matched','Approved','Cleared','Matched','Approved','Matched','Cleared','Mismatch','Matched','Approved','Matched','Cleared','Matched','Approved']; const t=engrave(W0,H0,g=>{for(let i=0;i<15;i++){g.save();g.translate(i*64+32,H0-22);g.rotate(-Math.PI/2);font(g,34,500);g.fillText('INV-0'+String(14+i),0,12);font(g,30,400);g.textAlign='right';g.fillText(rows[i],H0-44,11);g.textAlign='left';g.restore()}},{blur:.8});
   O.dom=['slabA','slabB','slabC'].map((n,k)=>{const e=new Float32Array(20);for(let j=0;j<5;j++)e.set([(j*3+k)/15,0,1/15,1],j*4);return solid('lime',n,{count:5,dry:1,einst:e,engrave:{t,r:[-13,-206,13,0],px:[1/W0,1/H0],k:1.1,ink:.78}})}); O.dom2=['slabA','slabB','slabC'].map(n=>solid('disc',n,{count:5,dry:1}));}
  // the bowl and its scale: a discount is an angle
  {const S=2,w=980*S,h=640*S; const t=engrave(w,h,g=>{const X0=420*S; g.lineCap='round'; for(let q=0;q<=12;q++){const v=3-q*.25,a=(2-v)*35*RAD,big=q%4===0,mid=q%2===0; const r0=446,r1=big?476:mid?464:457; g.lineWidth=(big?4.4:2.6)*S; g.beginPath();g.moveTo(X0+Math.sin(a)*r0*S,Math.cos(a)*r0*S);g.lineTo(X0+Math.sin(a)*r1*S,Math.cos(a)*r1*S);g.stroke(); if(big){g.save();g.translate(X0+Math.sin(a)*506*S,Math.cos(a)*506*S);g.rotate(-a);font(g,38*S,500,-1);g.textAlign='center';g.fillText(v+'%',v?0:-19*S,(v?14:9)*S);g.restore()}}},{blur:1.2}); O.arc=solid('lime','arc',{engrave:{t,r:[-420,-640,560,0],px:[1/w,1/h],k:1.4,ink:.8}});}
  O.col=['colA','colB','colC'].map(n=>solid('lime',n,{count:10})); O.lev=solid('wood','lever',{dry:1}); O.fulS=solid('gilt','fulS',{dry:1}); O.levP=solid('lime','lift',{verm:[-108,-84,108,-20],seed:[.4,.7,.2]});
  buildWall();
  // proof: what the agents changed, as three bodies
  {const S=2.2,w=Math.round(1000*S),h=Math.round(150*S); const t=engrave(w,h,g=>{g.textAlign='center'; [['86%','touchless (from 34%)',160],['€1.6M','in discounts',500],['11 → 2','days cycle time',840]].forEach(([a,b,x])=>{font(g,92*S,500,-7);g.fillText(a,x*S,86*S);font(g,25*S,400);g.fillText(b,x*S,132*S)})},{blur:1.3}); O.pbase=solid('lime','pbase',{engrave:{t,r:[-500,-180,500,-30],px:[1/w,1/h],k:1.5,ink:.84}});}
  O.post=solid('lime','ped',{dry:1,verm:[-54,-236,54,-20]}); O.sph=solid('gilt','sph',{dry:1}); O.cs=['csA','csB','csC'].map(n=>solid('lime',n,{count:6,dry:1})); O.dia=['diaA','diaB'].map(n=>solid('disc',n,{count:6,dry:1}));
  buildMano();
  O.portal=solid('lime','portal',{}); boxGeo('film',1010,568,4); O.film=solid('marble','film',{dry:1,cast:false,photo:{t:photos.poster,r:[-505,-284,505,284]}}); O.film.userData.main.uniforms.uGlow.value=.62;
  O.ste=['steA','steB','steC'].map((n,i)=>solid('lime',n,{dry:0,photo:{t:photos[['maex','henrik','philip'][i]],r:[-139,-361,139,-28]}}));
  O.fleet=['prA','prB','prC','prB','prA'].map((n,i)=>{ // headlines are cut into the stones that carry them
    const a=document.querySelectorAll('#fleet a')[i],S=2.5,w=380*S,h=200*S,px=[25,23,25,34,34][i]*S; const t=engrave(w,h,g=>{font(g,16.5*S,400);g.fillText(a.querySelector('span').textContent,2*S,17*S);font(g,px,500,-.022*px);wrap(g,a.querySelector('b').textContent,w-8*S).forEach((l,k)=>g.fillText(l,0,40*S+px*.86+k*px*1.12))},{blur:1.1});
    return solid('lime',n,{seed:[i*.31,i*.17,i*.23],engrave:{t,r:[-180,-228,200,-28],px:[1/w,1/h],k:1.3,ink:.96}})}); O.faq=['faqA','faqB','faqC','faqA','faqB'].map((n,i)=>{const o=solid('lime',n,{dry:1,seed:[i*.27,i*.41,i*.13]});o.userData.ry=i>2?Math.PI:0;return o});
}
export const dom={faq:null}; // measured places of things that live in the document
export function placeWorld(){
  const th=A.beam.th*RAD, by=A.beam.y; const on=see(O.beam,by-60,520); O.ful.visible=O.plinth.visible=on; if(on){const py=Y(by); O.beam.position.set(-Math.sin(th)*.44,py+Math.cos(th)*.44,0); O.beam.rotation.z=th; O.ful.position.set(0,py,0); put(O.plinth,756,by+170)}
  O.pil.forEach((o,i)=>{const p=A.pil[i]; if(see(o,p.top,420))put(o,p.x,p.top,0,'pil'+i)});
  if(see(O.plat,A.plat.top,330))put(O.plat,A.plat.x,A.plat.top,0); if(see(O.stele,A.plat.top-650,700)){const a=A.plat.tilt*RAD; O.stele.rotation.x=a; O.stele.position.set(X(905),Y(A.plat.top)+6.42*Math.cos(a),-.17+6.42*Math.sin(a))}
  if(see(O.lift,A.lift.top,330))put(O.lift,A.lift.x,A.lift.top,A.lift.z,'lift'); if(see(O.cause,A.cause.top,330))put(O.cause,A.cause.x,A.cause.top,A.cause.z);
  {const vis=A.cause.top<M.Hd+260&&A.cause.top>-160; for(const L of [O.dom,O.dom2])L.forEach(o=>{o.visible=vis;near(o,Z1)}); if(vis){ const y0=Y(A.cause.top); for(let i=0;i<DOM.n;i++){const bx=DOM.x0+i*DOM.pitch+DOM.w/2,a=auto.a[i],hx=DOM.w/2,hy=DOM.h; const px=X(bx+hx)+(-hx*Math.cos(a)+hy*Math.sin(a))/100,py=y0+(hx*Math.sin(a)+hy*Math.cos(a))/100,k=i%3,j=(i/3)|0; setM(O.dom[k],j,px,py,.62,-a); setM(O.dom2[k],j,px,py,-.62,-a);} for(const L of [O.dom,O.dom2])L.forEach(o=>o.instanceMatrix.needsUpdate=true) }}
  if(see(O.arc,A.arc.cy+40,760))put(O.arc,A.arc.x,A.arc.cy,0);
  {let any=false; for(let i=0;i<COL.n;i++){const c=A.col[i]; if(c.top<M.Hd+60&&c.top>-700)any=true; c.dip=(c.dip||0); setM(O.col[i%3],(i/3)|0,X(c.x),Y(c.top+c.dip),0)} O.col.forEach(o=>{o.visible=any;o.instanceMatrix.needsUpdate=true});}
  {const l=A.lev,a=l.th*RAD,v=see(O.lev,l.y-60,460); O.fulS.visible=O.levP.visible=v; if(v){O.lev.position.set(X(l.x)+Math.sin(a)*.44,Y(l.y)+Math.cos(a)*.44,0); O.lev.rotation.z=-a; O.fulS.position.set(X(l.x),Y(l.y),0); put(O.levP,l.x,l.y+130,0)}}
  // the wall gives way where the disc goes behind it
  {const t=A.wall.top,vis=t<M.Hd+60&&t+WALL.h>-120; O.wb.forEach(o=>o.visible=vis); if(see(O.wbase,t+WALL.h,220))put(O.wbase,756,t+WALL.h,-.28); if(vis){ for(const b of wall.blocks){ e3.set(b.jx+b.ax_,b.jy+b.ay_,0); q4.setFromEuler(e3); p3.set(0,-.26,.28).applyQuaternion(q4); p3.set(X(b.x)-p3.x,Y(t+b.y)-.26-p3.y,b.jz+b.z-p3.z); s3.set(b.sx,1,1); m4.compose(p3,q4,s3); O.wb[b.m].setMatrixAt(b.i,m4); } O.wb.forEach(o=>o.instanceMatrix.needsUpdate=true) }}
  {const t=A.proof.top,vis=t<M.Hd+500&&t>-380&&A.s>sec.proof.top-60; O.pbase.visible=O.post.visible=O.sph.visible=vis; O.cs.forEach(o=>o.visible=vis); O.dia.forEach(o=>o.visible=vis); if(vis){ const x0=A.proof.x,u=A.pu; put(O.pbase,x0,t,0); const k1=smoother(seg(.06,.36,u)),h=lerp(85,215,k1); put(O.post,x0-340,t-h,.35,'post'); put(O.sph,x0-340,t-h-84,.35); O.sph.rotation.set(0,k1*1.4+sp('post').a,0);
     const cnt=[0,0,0]; for(let i=0;i<16;i++){const f=seg(.30+i*.021,.36+i*.021,u); if(f<=0)continue; const k=i%3; setM(O.cs[k],cnt[k]++,X(x0+((i*7)%5-2)*1.6),Y(t-i*16-16-(1-f*f)*420*(1-f*.15)),.35,0,1,((i*37)%11-5)*.022+sp('cs').a)} O.cs.forEach((o,k)=>{o.count=cnt[k];o.instanceMatrix.needsUpdate=true});
     const k3=smoother(seg(.68,.97,u)),sink=k3*9*46; const cn=[0,0]; for(let i=0;i<11;i++){const y=t-i*46-23+sink; if(y>t+70)continue; setM(O.dia[i%2],cn[i%2]++,X(x0+340),Y(y),.35,0,1,sp('dia').a*(1+i*.03)+k3*1.57)} O.dia.forEach((o,k)=>{o.count=cn[k];o.instanceMatrix.needsUpdate=true}); }}
  if(see(O.mono,A.mono.top-60,960)){face(O.mono,A.mono.x,A.mono.top,.65); O.mono.userData.main.uniforms.uInk.value=A.ink||0}
  {const v=see(O.portal,A.portal.top-60,940); O.film.visible=v; if(v){face(O.portal,A.portal.x,A.portal.top,.95); O.film.position.set(X(A.portal.x),Y(A.portal.top+PORT.c),-1.14)}}
  O.ste.forEach((o,i)=>{const p=A.ste[i]; if(see(o,p.top,600))face(o,p.x,p.top,.48,'ste'+i)});
  O.fleet.forEach((o,i)=>{const p=A.fleet[i]; o.visible=p.top<M.Hd+80&&p.x>-260&&p.x<M.Wd+260+(M.Wd-1512)/2; if(o.visible)face(o,p.x,p.top,.55,'fl'+i)});
  {const f=dom.faq; O.faq.forEach((o,i)=>{o.visible=!!f&&f[i]<M.Hd+90&&f[i]>-140; if(o.visible)face(o,950,f[i],1.15,'fq'+i)})}
  comp(O.disc,X(coin.x),Y(coin.y),coin.z); O.disc.rotation.z=-coin.rot; O.disc.visible=coin.y>-R-80&&coin.y<M.Hd+R+40;
}
export function stepWall(dt){ // the wall is loose: it bulges over the disc like cloth, every stone leans the way the surface does
  if(!(A.wall.top<M.Hd+60&&A.wall.top+WALL.h>-120))return false; let busy=false; const inside=coin.z<-.3&&coin.z>-1&&coin.c>sec.steer.top+520&&coin.c<sec.integ.top+856; const cx=coin.x,cy=coin.y-A.wall.top; let best=1e9,w=-1;
  const B0=50,B1=232,H=.86; dt=Math.min(dt,.033);
  for(const b of wall.blocks){ let t=0,tx=0,ty=0; if(inside){const dx=b.x-cx,dy=b.y+26-cy,d=Math.hypot(dx,dy); if(d<B1){const k=clamp((B1-d)/(B1-B0)); t=H*smooth(k); const g=d>B0?H*6*k*(1-k)/((B1-B0)*.01):0; ty=Math.atan(g*dx/d)*.72; tx=Math.atan(g*dy/d)*.62} if(b.word!==undefined&&d<best){best=d;w=b.word}}
    if(wall.cat>=0)t+=b.k===wall.cat?.36:-.05; t-=b.push; tx-=b.ptx; ty-=b.pty; b.v+=((t-b.z)*150-b.v*15)*dt; b.z+=b.v*dt; b.vx+=((tx-b.ax_)*150-b.vx*15)*dt; b.ax_+=b.vx*dt; b.vy+=((ty-b.ay_)*150-b.vy*15)*dt; b.ay_+=b.vy*dt; {const q=Math.exp(-dt*6); b.push*=q; b.ptx*=q; b.pty*=q}
    if(Math.abs(t-b.z)+Math.abs(tx-b.ax_)+Math.abs(ty-b.ay_)>.0012||Math.abs(b.v)+Math.abs(b.vx)+Math.abs(b.vy)>.006)busy=true; else{b.z=t;b.ax_=tx;b.ay_=ty;b.v=b.vx=b.vy=0} }
  if(inside&&best<170)wall.word=w; return busy;
}
// weather --------------------------------------------------------------------
const c3=(h,k)=>{const v=col(h,k);return[v.x,v.y,v.z]};
const MOOD=[ // place on the page, then light
 {at:['hero',0],  sk:[0,756,1],sun:[-.72,.42,.55],sc:c3('#ffe3bd',4.4),up:c3('#8fb4e6',1),hor:c3('#f3e6d6',1.02),gnd:c3('#a9b7b8',.62),zen:c3('#6fa0de',1),fog:c3('#efe6da',1),fp:[30,.0045,1,.0],cl:.85,deep:c3('#5f8590',.7),shal:c3('#b9cbc6',.8),wv:.35,ex:1,sh:0,cs:c3('#cfd6e4',1.05)},
 {at:['back',-200],sk:[0,756,1],sun:[-.70,.46,.55],sc:c3('#ffeacd',4.2),up:c3('#a9c2e2',1.02),hor:c3('#f3ece2',1.05),gnd:c3('#b8c3c3',.68),zen:c3('#9dbce6',1),fog:c3('#f1ebe2',1.03),fp:[26,.012,1,.35],cl:.5,deep:c3('#7d9ba1',.76),shal:c3('#c6d3ce',.85),wv:.35,ex:1,sh:.72,cs:c3('#dfe3ea',1.05)},
 {at:['plat',-300],sk:[.44,945,.8],sun:[-.66,.52,.55],sc:c3('#fff0dc',4.0),up:c3('#c3d3e8',1.02),hor:c3('#f4f1ea',1.06),gnd:c3('#c2cbca',.72),zen:c3('#c0d2ec',1.02),fog:c3('#f3f0ea',1.05),fp:[24,.02,1,.6],cl:.25,deep:c3('#92abad',.8),shal:c3('#cfd9d4',.88),wv:.35,ex:1,sh:1,cs:c3('#e8eaee',1.05)},
 {at:['auto',300],sk:[.44,945,.8],sun:[-.62,.55,.56],sc:c3('#fff2e2',4.1),up:c3('#b4cdec',1.02),hor:c3('#f2f0ea',1.05),gnd:c3('#b9c7c9',.7),zen:c3('#a6c4ee',1.02),fog:c3('#f1efe9',1.04),fp:[26,.014,1,.4],cl:.45,deep:c3('#7fa0a8',.76),shal:c3('#c4d4d3',.86),wv:.4,ex:1,sh:1,cs:c3('#e4e8ee',1.05)},
 {at:['fore',0],  sk:[.70,756,-1],sun:[-.60,.56,.57],sc:c3('#fff1de',4.4),up:c3('#8fb8ec',1.02),hor:c3('#edf0f0',1.03),gnd:c3('#9fb6bf',.66),zen:c3('#7fb0f0',1.02),fog:c3('#ecefee',1.02),fp:[30,.008,1,.15],cl:.75,deep:c3('#4f8296',.68),shal:c3('#a9c8cd',.82),wv:.45,ex:1,sh:1,cs:c3('#d5deea',1.05)},
 {at:['integ',0], sk:[.70,756,-1],sun:[-.70,.60,.34],sc:c3('#fff0da',5.6),up:c3('#7fb0ee',1.0),hor:c3('#e4ecf2',1.0),gnd:c3('#8fabb8',.62),zen:c3('#6ba5f0',1.02),fog:c3('#e6edf0',1),fp:[32,.006,1,.05],cl:.88,deep:c3('#3c768f',.64),shal:c3('#9cc2cd',.8),wv:.48,ex:1,sh:1,cs:c3('#d2dded',1.05)},
 {at:['proof',0], sk:[.70,756,-1],sun:[-.55,.58,.60],sc:c3('#fff0da',4.6),up:c3('#6fa6ee',1.02),hor:c3('#dfeaf4',1.0),gnd:c3('#86a6b4',.62),zen:c3('#5c9af0',1.02),fog:c3('#e2ebf2',1),fp:[34,.005,1,.0],cl:.95,deep:c3('#2f6f8c',.62),shal:c3('#8fbccb',.8),wv:.5,ex:1,sh:1,cs:c3('#cfdcec',1.05)},
 {at:['mani',-150],sk:[.16,880,.86],sun:[-.90,.27,.36],sc:c3('#ffd6a3',5.6),up:c3('#9dbbe8',.98),hor:c3('#fbe3c6',1.04),gnd:c3('#aaaca4',.58),zen:c3('#78a4e4',1),fog:c3('#f6e0c6',1),fp:[30,.006,1,.1],cl:.72,deep:c3('#4d7186',.62),shal:c3('#c9bfaa',.76),wv:.4,ex:1.02,sh:1,cs:c3('#dfd3d6',1.02)},
 {at:['film',0],  sk:[.16,880,.86],sun:[-.86,.28,.42],sc:c3('#ffd09a',5.8),up:c3('#9db4e4',.96),hor:c3('#ffdfbe',1.05),gnd:c3('#aea69c',.56),zen:c3('#7a9fe0',.98),fog:c3('#f9dcbe',1),fp:[30,.006,1,.1],cl:.72,deep:c3('#506f86',.60),shal:c3('#d0bca4',.74),wv:.4,ex:1.03,sh:1,cs:c3('#e4d0d2',1.02)},
 {at:['found',0], sk:[.52,822,-.92],sun:[-.78,.32,.52],sc:c3('#ffd2a0',5.6),up:c3('#a0b6e6',.98),hor:c3('#ffdec0',1.05),gnd:c3('#b0a89e',.58),zen:c3('#7ea0e0',.98),fog:c3('#f9dcc0',1),fp:[30,.005,1,.05],cl:.72,deep:c3('#546f88',.60),shal:c3('#d2bca6',.74),wv:.4,ex:1.03,sh:1,cs:c3('#e6d0d4',1.02)},
 {at:['press',200], sk:[.52,822,-.92],sun:[-.80,.29,.50],sc:c3('#ffc892',5.8),up:c3('#a2b0e4',.94),hor:c3('#ffd6b2',1.05),gnd:c3('#b29e94',.55),zen:c3('#8099dc',.95),fog:c3('#fbd3b2',.99),fp:[30,.005,1,.05],cl:.74,deep:c3('#576a88',.58),shal:c3('#d8b49c',.72),wv:.4,ex:1.03,sh:1,cs:c3('#e8c6cc',1.0)},
 {at:['final',0], sk:[.86,945,-.8],sun:[-.86,.22,.44],sc:c3('#ffbd80',6.0),up:c3('#a3a8e0',.88),hor:c3('#ffcda2',1.06),gnd:c3('#b4958c',.52),zen:c3('#8490d4',.90),fog:c3('#fdcaa0',.98),fp:[34,.004,1,.0],cl:.80,deep:c3('#5a6288',.56),shal:c3('#dfa98c',.70),wv:.4,ex:1.03,sh:0,cs:c3('#eab6be',.98)}];
export const mood={sh:0};
export function weather(s){
  let i=0; const pos=k=>sec[MOOD[k].at[0]].top+MOOD[k].at[1]; while(i<MOOD.length-2&&s>pos(i+1))i++; const a=MOOD[i],b=MOOD[i+1],k=smoother(clamp((s-pos(i))/Math.max(1,pos(i+1)-pos(i))));
  const L=(n,t)=>{t.value.set(lerp(a[n][0],b[n][0],k),lerp(a[n][1],b[n][1],k),lerp(a[n][2],b[n][2],k))}; L('sun',G.uSun); G.uSun.value.normalize(); L('sc',G.uSunC); L('up',G.uUp); L('hor',G.uHor); L('gnd',G.uGnd); L('fog',G.uFog); L('zen',SK.uZen); L('cs',SK.uClS); L('deep',W.deep); L('shal',W.shal);
  SK.uSkA.value.set(...a.sk,0);SK.uSkB.value.set(...b.sk,0);SK.uSkM.value=k; const F=n=>lerp(a[n],b[n],k); G.uFogP.value.set(lerp(a.fp[0],b.fp[0],k),lerp(a.fp[1],b.fp[1],k),1,lerp(a.fp[3],b.fp[3],k)); SK.uSky.value.set(s*.0000052,F('cl'),.05,720); {const c=G.uSunC.value,m=Math.max(c.x,.01),q=.42; SK.uCl.value.set(1.42,1.42*lerp(1,c.y/m,q),1.42*lerp(1,c.z/m,q)); SK.uClS.value.multiplyScalar(.86);} W.wav.value.z=F('wv'); P.exp.value.set(F('ex'),.5,.4,1.05); {const c=G.uSunC.value,w=clamp((c.x/Math.max(c.z,.1)-1.6)/2.2); if(O.disc)O.disc.userData.main.uniforms.uTint.value.set(lerp(1,.74,w),lerp(1,.93,w),lerp(1,1.42,w),1);} mood.sh=F('sh'); if(layers[0]){const near=s<sec.auto.top; layers[0].on=near; layers[0].fog=mood.sh; layers[1].on=!near&&s>sec.press.top; layers[1].fog=mood.sh;}
}
