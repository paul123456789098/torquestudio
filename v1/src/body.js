// first screen and story: a heart cut out of five medical books, opened by the wheel, its pages pulled out as sources, then lungs built from the ground up
import {Section,Turn,env,fitW} from './section.js';import {lights,paperU,flat} from './ctx.js';import {m4,hex,Spring,ss,lin,clamp,lerp,hash,io,outC} from './engine/math.js';import {LEVELS,PAGES} from './geo.js';
const N=LEVELS.length,D2R=Math.PI/180;
// bundles of six pages; covers stay with their own pages
const GR=LEVELS.map(l=>l.b*9+Math.min(8,Math.floor(Math.max(0,Math.min(PAGES-1,l.i-1))/6))),NG=45,GC=Array.from({length:NG},(_,g)=>{const q=LEVELS.map((l,i)=>i).filter(i=>GR[i]===g);return(q[0]+q[q.length-1])/2});
const SRC=[30,49,70,86,98,122,137,152,177,192,205,232],TOP=[70,122,152,205],CASE=177;
const BK=.8,BT=3.2*BK,BOX={uBxN:4,uBxC:flat([[0,1.6*BK,-.1,.1],[0,3.06*BK,0,.06],[0,.14*BK,0,.06],[0,BT+1.6,0,.16]]),uBxH:flat([[8.34*BK,1.33*BK,5.7*BK,0],[8.75*BK,.14*BK,6.62*BK,0],[8.75*BK,.14*BK,6.62*BK,0],[.17,1.7,.17,0]])},OBJ=m4.trs([0,0,0],[0,0,0],BK);
export class BodyStage extends Section{
  constructor(ctx,el){super(ctx,el);this.turn=new Turn(el,{home:0,can:e=>this.sy<5.2});this.hov=new Spring(0,10);this.hc=new Spring(150,12);this.band=Array.from({length:5},()=>new Spring(0,9));this.pull=new Map();this.beat=null;this.mx=-1;this.my=-1;
    this.tags=el.querySelector('#tags');this.mk();this.k={a:1,r:2,g:3.3,f:4.4,l:5.9};
    el.addEventListener('pointermove',e=>{if(e.pointerType==='touch')return;this.mx=e.clientX;this.my=e.clientY;this.poke=true});el.addEventListener('pointerleave',()=>{this.mx=-1;this.poke=true});
    el.addEventListener('click',e=>{if(e.target.closest('a,button,form,textarea,.leafpin'))return;if(this.turn.moved>6)return;const l=this.pick(e.clientX,e.clientY);if(l>=0&&this.sy<.7){const p=this.pull.get(l)||new Spring(0,8);const open=p.t<.5;for(const q of this.pull.values())q.t=0;if(open)p.t=1;this.pull.set(l,p)}})}
  mk(){const t=(c,h)=>{const d=document.createElement('div');d.className='tag '+c;d.innerHTML=h;this.tags.append(d);return d};
    this.tg={found:t('cnt','<span><em style="font-style:normal">12</em><small>sources found</small></span>'),prio:t('cnt','<span><em style="font-style:normal">4</em><small>sources prioritized</small></span>'),rct:t('flag','RCT<b>High</b>'),meta:t('flag','Meta-analysis<b>Strong</b>'),kase:t('flag','Case report<b>Low</b>'),lay:['Specialty','Local standard','Patient profile','Clinical goal','Case-specific answer'].map((n,i)=>{const d=t('lay',`<span>${n}</span>`);d.style.setProperty('--c',['#20305a','#4d5b68','#24493c','#6d2432','#1d2027'][i]);return d})};
    this.tg.rct.style.cssText='--c:#2f9e62;--t:#fff';this.tg.kase.style.cssText='--c:#d8402f;--t:#fff'}
  async load(font){[this.H1,this.book,this.pr]=await Promise.all([this.c.organ('heart'),this.c.mesh('book').then(p=>p.inst()),this.c.print('heart',font)]);this.ready=true;this.force=true;this.beat=performance.now();this.c.organ('lungs').then(async b=>{this.pl=await this.c.print('lungs',font);this.L1=b;this.force=true})}
  layout(Y){super.layout(Y);const q=id=>{const e=document.getElementById(id);return(e.getBoundingClientRect().top+Y-this.top)/env.vh};this.k={a:q('how'),r:q('retrieve'),g:q('grade'),f:q('refine'),l:q('run')};this.max=this.k.f+.97;this.keep=true}
  /** which sheet is under the pointer (closed or nearly closed heart) */
  pick(x,y){if(!this.X||this.sy>.75)return-1;const b=this.box,nx=(x-b.left)/b.width*2-1,ny=1-(y-b.top)/b.height*2,a=m4.pt(this.S.iPV,[nx,ny,-1]),c=m4.pt(this.S.iPV,[nx,ny,1]),d=[c[0]-a[0],c[1]-a[1],c[2]-a[2]],t=(2.5-a[2])/d[2],px=a[0]+d[0]*t,py=a[1]+d[1]*t;if(Math.abs(px)>5.4)return-1;const T=this.H1.T;if(py<T.yr[0]+.5||py>T.yr[1])return-1;let l=0;while(l<N-1&&T.y(l+1)<=py)l++;if(LEVELS[l].bd)l+=LEVELS[l].i?-1:1;return T.has[l]?l:-1}
  /** nothing to draw while flat paper hides the studio */
  crop(Y){const v=super.crop(Y);if(window.__v.cover===0)v[2]=0;return v}
  update(now,dt,Y){let busy=this.turn.step(dt);const s=this.sy;
    if(this.poke){this.poke=false;const l=this.turn.on||s>.6?-1:this.pick(this.mx,this.my);if(l>=0){if(this.hov.t===0)this.hc.snap(l);this.hc.t=l;this.hov.t=1}else this.hov.t=0;const h=l>=0;if(h!==this.cur){this.cur=h;this.el.style.cursor=h?'grab':''}}
    for(const q of[this.hov,this.hc,...this.band])if(!q.rest){q.step(dt);busy=true}else q.v=0;
    for(const[l,p]of this.pull){if(!p.rest){p.step(dt);busy=true}else if(p.t===0)this.pull.delete(l)}
    if(s>.75)for(const p of this.pull.values())p.t=0;
    if(this.beat){this.bt=(now-this.beat)/1000;if(this.bt>3.2)this.beat=null;else if(this.bt>.5)busy=true}
    return busy}
  heart(s){const k=this.k,ux=Math.cos(this.yaw),uz=Math.sin(this.yaw);const open=ss(.015,k.a-.05,s)*(1-ss(k.r-.42,k.r-.02,s)),fo=lerp(41,3,io(lin(.06,k.r-.25,s))),gm=1.75*open;
    const gp=new Float32Array(NG+1);let acc=0;const hv=this.hov.x*.62;for(let g=0;g<NG;g++){gp[g]=acc;const d=(g-fo)/2.3;acc+=gm*Math.exp(-d*d)+.05*open;const e=(GC[g]-this.hc.x)/26;acc+=hv*.70*Math.exp(-e*e*3.6)}
    let bw=()=>0;if(this.beat&&this.bt>.5){const t=this.bt-.5,p=(t0,a)=>i=>{const x=(t-t0)*1.55-i/N*.42;return x>0&&x<1?a*Math.sin(Math.PI*x)*(1-x)*1.5:0},A=p(0,.055),B=p(.34,.036),C=p(1.12,.05),D=p(1.46,.032);bw=i=>A(i)+B(i)+C(i)+D(i)}
    const up=lin(k.f-.34,k.f+.30,s),found=lin(k.r-.02,k.r+.52,s),pri=ss(k.r+.62,k.r+.92,s),low=ss(k.g+.10,k.g+.36,s),gone=ss(k.f-.52,k.f-.30,s),y0=BT+.86;let lift=0;
    this.H1.T.fill((i,o)=>{const L=LEVELS[i];lift+=bw(i)*(L.bd?0:1)*.16;let y=y0+L.y+gp[GR[i]]+lift;if(up>0){const a=clamp((up-.42*(1-i/N))/.58);y+=70*a*a}o[0]=y;let dx=0,dz=0;const b=this.band[L.b].x;if(b>.001&&!L.bd){dx+=b*(1.15+.35*Math.sin(L.i*.7));dz+=b*.5}
      const j=SRC.indexOf(i);if(j>=0&&found>0){const a=outC(clamp(found*2.1-hash(j+3)*1.1)),t=TOP.includes(i),bk=t?0:i===CASE?low:pri;const r=a*(1-bk)*(1-gone);const w=env.small?.36:1;dx+=r*w*(6.7+1.6*hash(j+9)+(t?2.1*pri:0));dz+=r/w*(1.2+1.3*hash(j+20));if(r>.02)o[5]=i===205&&s>k.g-.25||i===122&&s>k.g-.10?2:i===CASE&&s>k.g-.05?4:1}
      const p=this.pull.get(i);if(p){const e=p.x;dz+=e*8.8;dx+=e*2.2}
      o[1]=dx*ux-dz*uz;o[2]=dx*uz+dz*ux;o[4]=this.hy})}
  lungs(s){const k=this.k,v=lin(k.f+.02,k.f+.90,s),n=N,A=2.1;this.L1.T.fill((i,o)=>{const L=LEVELS[i],x=clamp(i/n*A+1-v*(1+A),0,1.2),d=x*x*(1.3-.2*x)*46,c=Math.min(1,d/9);o[0]=BT+.06+L.y+d;o[1]=(hash(i+11)-.5)*5*c;o[2]=(hash(i+23)-.5)*4*c;o[4]=(hash(i+37)-.5)*2.2*c})}
  /** the camera always holds the whole object between two lines of the window: height of the target and distance for a given tilt */
  fit(el,yt,zt,zb,m1,m2=-m1,t=Math.tan(12.5*D2R)){const c=Math.cos(el),s=Math.sin(el),p=m1*t,q=m2*t,a1=-c-p*s,e1=-yt*c+zt*s-p*yt*s-p*zt*c,a2=-c-q*s,e2=zb*s-q*zb*c,d=a2*p-a1*q;return[(e2*p-e1*q)/d,(a1*e2-a2*e1)/d]}
  cam(s){const k=this.k,a=ss(.03,k.a+.1,s),b=ss(k.r-.35,k.r+.25,s),c=ss(k.f-.3,k.f+.55,s);let el=lerp(7.5,31,a);el=lerp(el,25,b);el=lerp(el,9,c);
    if(env.small){const w=ss(.25,.85,s),[ty,D]=this.fit(el*D2R,this.htop(s),-4,10.5,lerp(.33,.25,w),lerp(-.55,-.96,w),Math.tan(this.fov*D2R/2));return{el:el*D2R+this.turn.t,D:Math.max(57,D),ty,sx:0}}
    const f=ss(.0,.42,s);let D=57,ty=this.ty0;if(f>0&&c<1){const q1=this.fit(el*D2R,this.htop(s),-4,9.8,.93),q2=this.fit(el*D2R,20.65,-14,9.8,.94),[y,d]=q1[1]>q2[1]?q1:q2;D=lerp(57,Math.max(57,d),f);ty=lerp(ty,y,f)}D=lerp(D,68,b);ty=lerp(ty,10.1,b);D=lerp(D,57,c);ty=lerp(ty,9.6,c);
    let sx=lerp(-.0366*env.vh/env.vw,.27,a);sx=lerp(sx,.14,b);sx=lerp(sx,.25,c);let pl=0;for(const p of this.pull.values())pl=Math.max(pl,Math.min(1,p.x));pl*=1-ss(.3,.8,s);el=lerp(el,25,pl);D=lerp(D,66,pl);ty=lerp(ty,10.3,pl);return{el:el*D2R+this.turn.t,D,ty,sx:-sx}}
  /** height of the opened heart */
  htop(s){const k=this.k,open=ss(.015,k.a-.05,s)*(1-ss(k.r-.42,k.r-.02,s)),fo=lerp(41,3,io(lin(.06,k.r-.25,s)));let h=0;for(let g=0;g<NG;g++){const d=(g-fo)/2.3;h+=1.75*open*Math.exp(-d*d)+.05*open}return BT+.86+LEVELS.H+h}
  draw(still,scale){const S=this.S,s=this.sy,k=this.k,C=this.c;this.ty0=9.0;this.yaw=this.turn.a;this.hy=0;const fov=this.fov=env.small?Math.max(32,fitW(17.8,57,this.ow/this.oh)):25,m=this.cam(s),tg=[0,m.ty,0],eye=[0,m.ty+Math.sin(m.el)*m.D,Math.cos(m.el)*m.D];S.camera(eye,tg,fov,4,700,[m.sx,0]);
    const by=-13*D2R+this.yaw,M=m4.trs([0,0,0],[0,by,0]),pos=[0,0,0];this.hy=13*D2R;const X=this.X={M,toL:m4.rot3inv(M),pos,eyeL:m4.pt(m4.inv(M),eye)};const op=ss(.12,k.a,s)*(1-ss(k.f+.1,k.f+.6,s));const L=lights({front:.42*op,ringP:[0,10.7,-14],ringR:9.7,key:1.16});
    const useH=s<k.f+.32,useL=this.L1&&s>k.f-.02;this.yaw=by;const Bs=[];if(!still){if(useH)this.heart(s);if(useL)this.lungs(s)}if(useH)Bs.push([this.H1,this.pr]);if(useL)Bs.push([this.L1,this.pl]);
    if(still<2)for(const[b]of Bs)b.light(L,X,still?1:env.scale<.72?4:2);const main=(useL?this.L1:this.H1),uni={...L,...BOX,...main.T.u(),uSdf:main.sdf,uSR:main.sr,uToL:X.toL,uPos:pos};
    if(!still||still===1)S.bg({...uni,uWall:hex('#5295d0'),uSweep:-24,uFall:.75},still?.4:.17);
    if(!this.pts||!still){const P=[];for(const x of[-9.2,9.2])for(const z of[-7,7])for(const y of[0,3.4])P.push(m4.pt(M,[x*BK,y*BK,z*BK]));P.push(m4.pt(M,[-5.6*BK,0,11*BK]));const r=useH&&s>k.r-.1||this.pull.size||useL?11.5:7.4;let top=0;for(const[b]of Bs)top=Math.max(top,b.T.yr[1]);top=Math.min(top,60);for(const x of[-r,r])for(const z of[-r*.8,r*.8])for(const y of[3,top])P.push([x,y,z]);if(s>k.r-.1&&s<k.f)P.push([17,3,4],[17,20,4]);this.pts=P}
    const pl=[{p:this.book,U:{...uni,uM:M,uObj:OBJ,uEye:X.eyeL,uCloth1:hex('#1b2743'),uFoilC:[.55,.8,.95],uCloth:C.cloth,uFoil:C.none,uFoilM:[.05,.05,.5,.5],uExp:1,uSelf:0,uHide:0}}];if(still<2)S.plight(pl,still?1:2);
    S.obj(S.rect(this.pts),PV=>{for(const[b,p]of Bs)b.draw(L,{...X,PV},paperU(C,p));S.pdraw(pl,PV)},still,scale);
    S.comp({uRingC:L.uRingC,uRingP:L.uRingP,uRingR:L.uRingR,uRingOn:1,uExp:1});if(!still)this.labels(s)}
  put(e,p,a,ax=0,ay=-.5){if(a<=.004){if(e._o){e.style.opacity=0;e._o=0}return}const q=m4.pt(this.S.PV,p),x=(q[0]*.5+.5)*this.ow,y=(.5-q[1]*.5)*this.oh;e.style.opacity=a;e._o=1;e.style.transform=`translate3d(${x.toFixed(1)}px,${y.toFixed(1)}px,0) translate(${ax*100}%,${ay*100}%)`}
  labels(s){const k=this.k;/* on a phone a text shows once it has passed over the book */if(env.small||this.sm){this.sm=env.small;[['how',k.a],['retrieve',k.r],['grade',k.g],['refine',k.f+1.04]].forEach(([id,v])=>{const e=(this.tx||(this.tx={}))[id]||(this.tx[id]=document.querySelector('#'+id+' .tx'));e.style.opacity=env.small?ss(v-.40,v-.14,s).toFixed(3):''})}
    const g=this.tg,T=this.H1.T,M=this.X.M,at=(l,ex=0)=>{const n=T.n,o=l*4,p=m4.pt(M,[T.d[o+1],T.d[o],T.d[o+2]]);return[p[0]+this.half(l)+ex,p[1],p[2]]};const pri=ss(k.r+.62,k.r+.92,s),out=1-(env.small?ss(k.f-.70,k.f-.58,s):ss(k.f-.5,k.f-.34,s)),f=env.small?ss(k.g-.05,k.g+.03,s):ss(k.r+.18,k.r+.4,s);
    const cp=env.small?[-7.6,19.4,3]:[10.2,20.6,3];this.put(g.found,cp,f*(1-ss(k.g+.16,k.g+.26,s)),0,-.5);this.put(g.prio,cp,ss(k.g+.27,k.g+.38,s)*out,0,-.5);const n=Math.round(12*clamp(lin(k.r+.02,k.r+.5,s)));if(n!==this.nn){this.nn=n;g.found.querySelector('em').textContent=n}
    const gr=i=>ss(k.g-.34+i*.1,k.g-.16+i*.1,s)*out;const ax=env.small?-.75:0;this.put(g.rct,at(205,-1.5),gr(0),ax);this.put(g.meta,at(152,-1.2),gr(1),ax);this.put(g.kase,at(CASE,-1.2),gr(2)*(1-ss(k.g+.24,k.g+.34,s)),ax);
    g.lay.forEach((e,b)=>{const y=BT+.1+LEVELS[b*54].y+LEVELS.H/10;this.put(e,env.small?[-7.8,y,5]:[8.5,y,0],this.L1?ss(k.f+.30+b*.13,k.f+.44+b*.13,s):0,0)})}
  half(l){const p=this.H1.hw||(this.H1.hw=new Map());if(p.has(l))return p.get(l);let m=4.2;if(l<70)m=2.6;else if(l<110)m=3.6;p.set(l,m);return m}
}
