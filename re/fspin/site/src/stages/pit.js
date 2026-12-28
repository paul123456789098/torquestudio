import * as THREE from 'three'; import {pit,AX,PITCH,RIG,LAMP} from '../gl/pit.js'; import {aim} from '../gl/engine.js'; import {boxOf,project} from '../gl/view.js'; import {U} from '../gl/mat.js'; import {bitmap} from '../gl/assets.js'; import {GAMES,link} from '../games.js';
export const cl=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,t)=>a+(b-a)*t,sm=t=>{t=cl(t);return t*t*t*(t*(t*6-15)+10)},s2=t=>{t=cl(t);return t*t*(3-2*t)},seg=(x,a,b)=>cl((x-a)/(b-a));
export const SYM=['seven','bar','cherry','bell','star','coin','gem','bolt','fs'];
const HERO=[[0,3,5,1,2,4],[0,6,2,5,7,1],[0,4,1,3,8,2]],TAU=2*Math.PI,H3=[36,3.42,.92,-.27,0,.47,40,0,-.022];
export const KEY={hero:H3,front:[0,2.5,.60,0,0,.455,40,0,0],gain:[41,3.05,.84,3.06,0,.43,44,0,-.012]};
const mixK=(a,b,t)=>a.map((x,i)=>x+(b[i]-x)*t),toV=k=>({yaw:k[0],dist:k[1],h:k[2],tgt:[k[3],k[4],k[5]],lens:k[6],shift:[k[7],k[8]]});
export class PitStage{
  constructor(A,view,el){this.A=A;this.view=view;this.el=el;this.S=pit(A);this.cam=new THREE.PerspectiveCamera();this.cam.matrixAutoUpdate=true;this.rig0=RIG();this.rigK=RIG();
    this.spin=[0,1,2].map(()=>({a:0,v:0,run:null,scroll:0,prev:0}));this.lamp=[1,1,1,1,1];this.want=[1,1,1,1,1];this.par=[0,0];this.pw=[0,0];this.hover=-1;this.nudge=[0,0,0];this.ex=0;this.focus=-1;this.foc=[0,0,0,0];this.ready=false;this.canKeep=true;this.hold=0;this.mode='';this.cardT=0;
    this.pool=GAMES.map((_,i)=>i).slice(18);this.cov=[0,1,2].map(r=>[0,1,2,3,4,5].map(k=>k*3+r));this.show=[0,1,2].map(()=>[0,0,0,0,0,0]);this.bms=new Map();
    this.names=[...el.querySelectorAll('.names a')];this.li=[...el.querySelectorAll('.gain li')];this.holds=[...document.querySelectorAll('[data-hold]')];this.sl=el.querySelector('.slots');this.ga=el.querySelector('.gain');
    this.tl=HERO.map(h=>new Int32Array(h));this.bind()}
  async loadTiles(){const T=this.A.T.tiles;await Promise.all(SYM.map(async(k,i)=>T.put(i,await bitmap('s_'+k+'.webp'))));T.done()}
  async loadCovers(){const T=this.A.T.tiles,job=[];for(let r=0;r<3;r++)for(let k=0;k<6;k++)job.push((async()=>{const b=await bitmap('c_'+GAMES[this.cov[r][k]][0]+'.webp');T.put(9+r*6+k,b);b.close()})());await Promise.all(job);T.done();this.covers=true;this.view.wake()}
  layout(W,H){this.W=W;this.H=H;const t=this.el.offsetTop;this.top=t;this.h=this.el.offsetHeight;this.s0=this.sl.offsetTop;this.s1=this.s0+this.sl.offsetHeight-H;this.g0=this.ga.offsetTop;this.g1=this.g0+this.ga.offsetHeight-H;this.nameX()}
  // where the three reels stand in the frontal view
  nameX(){const q={x:0,y:0,w:this.W,h:this.H};aim(this.cam,toV(KEY.front),this.W,this.H);this.names.forEach((n,i)=>{const p=project(this.cam,{x:(i-1)*PITCH,y:-.36,z:.2},q);n.style.left=p[0]+'px'})}
  bind(){const el=this.el,at=e=>[e.clientX,e.clientY];
    const pick=(x,y)=>{const r=this.ray(x,y);let b=null;for(let i=0;i<3;i++){const h=this.hit(r,i);if(h&&(!b||h.t<b.t))b={...h,i}}return b};
    addEventListener('pointermove',e=>{if(!this.vis)return;this.pw=[e.clientX/this.W*2-1,e.clientY/this.H*2-1];this.px=at(e);
      if(this.drag){const d=this.drag,h=this.hit(this.ray(...at(e)),d.i),s=this.spin[d.i];let a;if(h){a=d.a0+d.th-h.th;d.last=[h.th,e.clientY];d.la=a}else{a=d.la-(e.clientY-d.last[1])/(.36*TAU*this.H*.95)}const now=performance.now();s.v=lerp(s.v,(a-s.a)/Math.max(.004,(now-d.t)/1000),.5);d.t=now;s.a=a;d.moved+=Math.abs(e.movementY)+Math.abs(e.movementX);this.view.wake()}
      else{const over=e.target.closest?.('a,button,input,textarea,header,li');const b=over||e.pointerType==='touch'?null:pick(...at(e));const i=b?b.i:-1;if(i!==this.hover){this.hover=i;this.el.style.cursor=i>=0?'grab':''}this.view.wake()}});
    el.addEventListener('pointerdown',e=>{if(e.button||e.target.closest('a,button,li'))return;const b=pick(...at(e));if(!b)return;if(e.pointerType!=='mouse')return;const s=this.spin[b.i];s.run=null;this.drag={i:b.i,th:b.th,a0:s.a,la:s.a,last:[b.th,e.clientY],t:performance.now(),moved:0};s.v=0;document.documentElement.style.cursor='grabbing';e.preventDefault()});
    const up=()=>{if(!this.drag)return;const d=this.drag,s=this.spin[d.i];if(performance.now()-d.t>70)s.v=0;s.v=cl(s.v,-7,7);if(d.moved<4&&this.at==='slots'){const g=this.gameAt(d.i);if(g)window.open(link(g),'_blank','noopener')}this.drag=null;document.documentElement.style.cursor='';this.view.wake()};addEventListener('pointerup',up);addEventListener('pointercancel',up);
    this.li.forEach((l,i)=>{l.addEventListener('pointerenter',()=>{this.focus=i;this.view.wake()});l.addEventListener('pointerleave',()=>{this.focus=-1;this.view.wake()});l.addEventListener('click',()=>{this.kick=i;this.spin[2].v+=1.6;this.view.wake()})});
    // hold: lamps come on one by one, letting go puts them out and the reels run
    this.holds.forEach(b=>{const dn=e=>{if(e.type==='keydown'&&(e.repeat||(e.key!==' '&&e.key!=='Enter')))return;if(e.type==='keydown')e.preventDefault();if(this.mode==='run')return;this.mode='hold';this.hold=0;this.btn=b;b.setPointerCapture?.(e.pointerId);this.view.wake()},u=e=>{if(e.type==='keyup'&&e.key!==' '&&e.key!=='Enter')return;if(this.mode==='hold'){this.mode='auto';this.view.wake()}};b.addEventListener('pointerdown',dn);b.addEventListener('keydown',dn);for(const k of['pointerup','pointercancel','keyup','blur'])b.addEventListener(k,u)})}
  ray(x,y){const q=this.q||{x:0,y:0,w:this.W,h:this.H},c=this.cam,v=new THREE.Vector3(((x-q.x)/q.w)*2-1,1-((y-q.y)/q.h)*2,.5).unproject(c);return{o:c.position.clone(),d:v.sub(c.position).normalize()}}
  hit(r,i){const g=this.S.wheels[i].o.position,o=[r.o.y,r.o.z-AX],d=[r.d.y,r.d.z],a=d[0]*d[0]+d[1]*d[1],b=o[0]*d[0]+o[1]*d[1],c=o[0]*o[0]+o[1]*o[1]-.36*.36,D=b*b-a*c;if(D<0)return null;const t=(-b-Math.sqrt(D))/a,x=r.o.x+r.d.x*t-g.x;if(t<0||Math.abs(x)>.203)return null;return{t,th:Math.atan2(o[0]+d[0]*t,o[1]+d[1]*t)/TAU}}
  total(i){const s=this.spin[i];return s.a+s.scroll}
  gameAt(i){const k=((Math.round(this.total(i)*6)%6)+6)%6;return this.show[i][k]?GAMES[this.cov[i][k]]:null}
  go(n){ // send every reel to a stop; hero lands on a line of three, the games stage anywhere
    const hero=this.at==='hero',line=hero?[[0,0,0],[0,0,0],[2,2,4],[1,5,5]][Math.random()*4|0]:[0,1,2].map(()=>Math.random()*6|0);   // tile numbers: sevens, cherries (4,2,5), bars (3,5,2)
    const L=hero?[[0,0,0],[4,2,5],[3,5,2]][[0,0,1,2][Math.random()*4|0]]:line;
    this.mode='run';this.left=3;this.spin.forEach((s,i)=>{const from=s.a,base=Math.ceil((from+s.scroll)*1-1e-4),to=base+3+i+L[i]/6-s.scroll;s.run={t:0,T:1.55+i*.62,from,to:to-from<2?to+1:to,v0:0}})}
  tick(dt,y,t){const H=this.H,s=y-this.top,{S,spin}=this;this.q={x:0,y:Math.min(0,this.h-H-Math.max(0,s)),w:this.W,h:H,clip:{x:0,y:0,w:this.W,h:Math.max(0,Math.min(H,this.h-s))}};
    if(s<=this.h-H)this.q.y=0;const ps=this.ps??s,jump=Math.abs(s-ps)>H*1.5;this.ps=s;let mv=false;
    const A=sm(seg(s,.02*H,this.s0)),B=sm(seg(s,this.s1,this.g0)),X=seg(s,this.g0-.45*H,this.g0+.75*H);this.at=s<.05*H?'hero':s<this.s0-.12*H?'go':s<this.s1+.12*H?'slots':'gain';
    // --- reels driven by the scroll, each stops at its own place
    const stop=[.06,.24,.42].map(k=>this.s0+k*H),st0=.03*H;for(let i=0;i<3;i++){const p=seg(s,st0,stop[i]),e=p<1?.80*sm(p)+.20*(1-Math.pow(1-p,3)):1,q=i+2;const w=spin[i],n=e*q;if(n!==w.scroll){w.scroll=n;mv=true}}
    // --- hold button
    if(this.mode==='hold'||this.mode==='auto'){this.hold+=dt*(this.mode==='auto'?7.5:3.4);const n=Math.floor(this.hold);this.want=[0,1,2,3,4].map(j=>j<n?1:0);this.btn&&this.btn.style.setProperty('--h',Math.min(5,this.hold));this.btn?.toggleAttribute('data-on',this.hold>2.6);spin.forEach((w,i)=>{if(!w.run)this.nudge[i]=Math.sin(t*.055+i*2.1)*.0016*Math.min(5,this.hold)/5});mv=true;
      if(this.hold>5.4&&this.mode==='auto'){this.want=[0,0,0,0,0];this.btn?.style.setProperty('--h',0);this.btn?.removeAttribute('data-on');this.go()}else if(this.hold>5.4)this.hold=5.39}
    // --- free running, drag, detents
    for(let i=0;i<3;i++){const w=spin[i];if(w.run){const r=w.run;r.t+=dt;const k=cl(r.t/r.T),D=r.to-r.from,e=k<.16?k*k/.16*.5/(.92):null;const pos=k<1?this.reel(k):1;w.a=r.from+D*pos;mv=true;if(k>=1){w.a=r.to;w.v=0;w.run=null;w.bump=1;if(--this.left===0){this.mode='win';this.winT=0}}}
      else if(!(this.drag&&this.drag.i===i)){const g=Math.round((w.a+w.scroll)*6)/6-w.scroll,d=g-w.a;if(this.at==='go'){w.v*=Math.exp(-3*dt);w.a+=w.v*dt;if(Math.abs(w.v)<.02)w.a+=(Math.round(w.a*6)/6-w.a)*Math.min(1,dt*6)}else if(Math.abs(w.v)>.55){w.v*=Math.exp(-1.15*dt);w.a+=w.v*dt;mv=true}else if(Math.abs(d)>1e-5||Math.abs(w.v)>1e-4){const n=Math.max(1,Math.ceil(dt/.004)),h=dt/n;for(let j=0;j<n;j++){const G=Math.round((w.a+w.scroll)*6)/6-w.scroll;w.v+=((G-w.a)*210-w.v*17)*h;w.a+=w.v*h}if(Math.abs(d)<2e-5&&Math.abs(w.v)<2e-4){w.a=g;w.v=0}mv=true}}else mv=true}
    if(this.mode==='win'){this.winT+=dt;const k=Math.floor(this.winT/.13);this.want=k<9?[0,1,2,3,4].map(j=>(j+k)%2?0:1):[1,1,1,1,1];if(k>=9)this.mode='';mv=true}
    else if(this.mode===''){const n=s<.03*H?5:s<stop[0]?0:s<stop[1]?1:s<stop[2]?3:s<this.s1+.25*H?5:0;this.want=[0,1,2,3,4].map(j=>j<n?1:0)}
    for(let j=0;j<5;j++){const d=this.want[j]-this.lamp[j];if(Math.abs(d)>.004){const slow=this.mode===''&&this.want[j]&&s<.03*H;this.lamp[j]+=d*(1-Math.exp(-dt*(slow?7-j:34)));mv=true}else this.lamp[j]=this.want[j]}
    // --- prints change on the far side only
    const wantCov=s>.10*H&&this.covers;for(let i=0;i<3;i++){const T=this.total(i),bl=Math.abs(T-spin[i].prev);for(let k=0;k<6;k++){const f=(((k/6-T)%1)+1)%1,back=f>.36&&f<.66;if(!!this.show[i][k]!==!!wantCov&&(back||jump||!this.drawn||bl>.33||(wantCov&&this.at!=='go'&&this.at!=='hero')||(!wantCov&&s<=0&&bl===0))){this.show[i][k]=wantCov?1:0;this.tl[i][k]=wantCov?9+i*6+k:HERO[i][k];mv=true}
        else if(this.show[i][k]&&back&&w8(this,i,k)){}}}
    // --- camera and pointer
    const pk=.09;for(let a=0;a<2;a++){const d=this.pw[a]-this.par[a];if(Math.abs(d)>.0015){this.par[a]+=d*(1-Math.exp(-dt*5.5));this.cmv=true;mv=true}}
    let K=mixK(KEY.hero,KEY.front,A);if(B>0)K=mixK(K,KEY.gain,B);const calm=1-.35*A;K=K.slice();K[0]+=this.par[0]*-2.6*calm;K[2]+=this.par[1]*.055*calm;if(A>0&&A<1)K[1]+=Math.sin(A*Math.PI)*.12;this.K=K;const key=K.map(x=>x.toFixed(5)).join()+this.q.y;if(key!==this.lk){this.lk=key;this.cmv=true;mv=true}
    // --- the right wheel comes off and opens along its axle
    const out=B*2.30,ex=X;this.ex=ex;const F=this.focus>=0?this.focus:-1,auto=X>=1?-1:Math.min(3,Math.floor(seg(X,.42,1)*4.2));for(let i=0;i<4;i++){const g=F>=0?(F===i?1:0):(X<1&&X>.42?(auto===i?1:0):0),d=g-this.foc[i];if(Math.abs(d)>.002){this.foc[i]+=d*(1-Math.exp(-dt*9));mv=true}const k=this.li[i];const kk=Math.max(s2(seg(X,.30+i*.12,.52+i*.12))*(F<0?1:F===i?1:.0),this.foc[i]);if(k._k!==kk){k._k=kk;k.style.setProperty('--k',kk.toFixed(3))}}
    if(ex!==this.lex||out!==this.lout){this.lex=ex;this.lout=out;mv=true}this.place(ex,out);
    // --- hover: the reel under the pointer leans a little towards it
    for(let i=0;i<3;i++){const g=this.hover===i&&!this.drag&&!spin[i].run&&this.mode===''?this.pw[1]*-.010:0,d=g-this.nudge[i];if(Math.abs(d)>1e-5){this.nudge[i]+=d*(1-Math.exp(-dt*10));mv=true}}
    for(let i=0;i<3;i++){const T=this.total(i)+this.nudge[i],v=(T-spin[i].prev)/Math.max(dt,.004);spin[i].prev=T;S.st.turn[i]=T;S.st.blur[i]=jump?0:Math.min(.075,Math.abs(v)*.0085);if(this.at==='slots'&&!spin[i].run)this.label(i)}
    for(let i=0;i<3;i++)S.wheels[i].u.uTile.value=this.tl[i];{const f=S.floor.material.uniforms;f.uWordS.value.set(-.45,2.47,.95,1);f.uWord.value.set(-.4253,-1.4850,0,36*Math.PI/180);f.uFa.value.set(0,0,9,1);f.uRefl.value=1}S.fz.value.set(90,91);for(let j=0;j<5;j++)S.st.lamps[j]=this.lamp[j];S.sync();this.A_=A;this.B_=B;this.lampKey=this.lamp.map(x=>x.toFixed(2)).join();if(this.lampKey!==this.ll){this.ll=this.lampKey;this.cmv=true}return mv}
  reel(k){const a=.14,b=.80;const v=1/(a/2+(b-a)+(1-b)/3);if(k<a)return v*k*k/(2*a);let p=v*(a/2+Math.min(k,b)-a);if(k>b){const u=(k-b)/(1-b);p+=v*(1-b)*(1-Math.pow(1-u,3))/3}const z=k>b?Math.sin((k-b)/(1-b)*Math.PI)*.012*(k-b)/(1-b):0;return p+z}
  label(i){const g=this.gameAt(i),n=this.names[i];if(g&&n._g!==g){n._g=g;n.textContent=g[1].replace(': Hold to Win','');n.href=link(g)}}
  place(e,out){const S=this.S,P=S.P,c=PITCH+out,E=(a,b)=>sm(seg(e,a,b)),f=this.foc;S.hub.position.x=c;const b=E(0,.62),r=E(.06,.70),n=E(.12,.82);
    const px={rim:.64*r+.05*f[2],nut:1.10*n+.05*f[3],disc:-1.0*b,bell:-1.0*b,bobbins:-1.0*b,axle:-1.17*b,caliper:-1.24*b};for(const k in px)P[k].position.x=px[k]-(k==='disc'||k==='bell'||k==='bobbins'||k==='caliper'?.05*f[0]:0);P.axle.visible=true;
    S.wheels[2].o.position.x=c;S.wheels[2].b.visible=out<.002;S.liner&&(S.liner.position.x=c,S.liner.visible=out>.002);S.free&&(S.free.value=sm(seg(out,.02,.6)));for(const k in P)P[k].material.uniforms.uEx&&(P[k].material.uniforms.uEx.value=k==='shaft'?0:Math.max(E(.05,.5),0));
    S.rest.position.x=S.restM.position.x=-1.1*out;S.rest.visible=S.restM.visible=out<2.28;this.c=c}
  box(cx){aim(this.cam,toV(this.K),this.q.w,this.q.h,[0,0]);const L=[];const w=this.S.wheels;for(let i=0;i<3;i++){const x=w[i].o.position.x+(i<2?this.S.rest.position.x:0);if(i<2&&!this.S.rest.visible)continue;L.push([x-.21,-.362,.03,x+.21,.362,.76])}L.push([-.75,-.25,0,.43,.25,.45]);if(this.ex>0||this.B_>0){const c=this.c;L.push([c-1.34,-.21,.17,c+1.42,.21,.66])}return boxOf(this.cam,L,this.q,4)}
  draw(cx){const{R,view}=cx,S=this.S,q=this.q;aim(this.cam,toV(this.K),q.w,q.h,cx.jit.map(x=>x/view.pr));U.uCam.value.copy(this.cam.position);S.floor.material.uniforms.uRes.value.set(view.w,view.h);S.floor.material.uniforms.tRef.value=view.rf.texture;
    const dim=1-.985*this.B_,G=U.uG.value,gz=G.z;for(let i=0;i<6;i++)U.uK.value[i]=this.rig0[i];
    if(!cx.keep){G.set(dim,1-.35*this.B_,gz);view.aimAt(view.rf,q);R.setClearColor(0,1);R.setRenderTarget(view.rf);R.clear();U.uCam.value.z*=-1;R.render(S.mr,this.cam);U.uCam.value.z*=-1;view.aimAt(view.bg,q);R.setRenderTarget(view.bg);R.render(S.bg,this.cam)}
    // the light rig follows the wheel
    const dx=this.c-PITCH;for(let i=0;i<4;i++){this.rigK[i].c.copy(this.rig0[i].c);this.rigK[i].c.x+=dx;U.uK.value[i]=this.rigK[i]}G.set(1,1-.35*this.B_,gz);view.fg.viewport.copy(view.bg.viewport);view.aimAt(view.fg,q);const B=view.box;view.fg.scissor.set(B.x,Math.max(B.y,view.fg.scissor.y),B.z-B.x,Math.max(0,Math.min(B.w,view.fg.scissor.y+view.fg.scissor.w)-Math.max(B.y,view.fg.scissor.y)));R.setRenderTarget(view.fg);R.render(S.fg,this.cam);
    for(let i=0;i<6;i++)U.uK.value[i]=this.rig0[i];this.drawn=true;
    for(let j=0;j<5;j++)if(this.lamp[j]>.01){const p=project(this.cam,{x:(j-2)*LAMP.x,y:LAMP.y-.02,z:LAMP.z},q),r=project(this.cam,{x:(j-2)*LAMP.x,y:LAMP.y-.02,z:LAMP.z+.117},q);cx.glow.push([p[0],p[1],Math.hypot(p[0]-r[0],p[1]-r[1])*1.15,this.lamp[j]*.55])}}
}
// a tile that is out of sight may take the next game of the catalogue
function w8(s,i,k){if(s.busy||!s.pool.length||s.mode!=='run'||s.at!=='slots')return false;const T=performance.now();if(T-s.cardT<220)return false;const key=i*6+k;s.seen??=new Set();const id=key+':'+Math.round(s.total(i));if(s.seen.has(id))return false;s.seen.add(id);if(s.seen.size>400)s.seen.clear();s.cardT=T;s.busy=true;const n=s.pool.shift(),old=s.cov[i][k],hid=()=>{const f=(((k/6-s.total(i))%1)+1)%1;return f>.32&&f<.68};
  bitmap('c_'+GAMES[n][0]+'.webp').then(b=>s.A.T.tiles.swap(9+key,b)).then(put=>{const go=t=>{if(hid()){put();s.cov[i][k]=n;s.pool.push(old);s.busy=false}else if(t<80)requestAnimationFrame(()=>go(t+1));else{s.pool.unshift(n);s.busy=false}};go(0)});return true}
