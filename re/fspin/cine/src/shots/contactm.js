import {gl} from '../gl.js'; import {Grid} from './grid.js'; import {cl,lerp,sm,s2,seg,TAU} from '../m.js'; import {typ} from '../type.js';
/* The last shot on a phone: the tower again, now it spells the heading. It stands still while the shutter goes up, then leaves with the page. */
const TL=[[29,4,6,3,5,6],[28,6,3,4,5,3],[27,3,5,6,4,5]];
export class ContactM{
  constructor(g,view,el){this.g=g;this.view=view;this.wrap=el;this.form=1;this.el=el.querySelector('.lane');this.G=new Grid(g.tag,view,document.createElement('div'),{last:1,cut:1,ph:0});this.lamp=[0,0,0,0,0];this.a=[0,0,0];this.v=[0,0,0];this.prev=[0,0,0];this.run=null;this.cut=null;this.top=9e9;this.touch()}
  async load(){const G=this.G;G.share(this.g);G.sk=this.g.sk;['US','TACT','CON'].forEach((w,i)=>{const c=document.createElement('canvas');c.width=640;c.height=768;const g=c.getContext('2d');typ(g,780,300,'expanded',-8);const m=g.measureText(w).width,k=Math.min(1,600/m);g.fillStyle='#f3efe6';g.translate(320,384);g.scale(k,Math.min(k*2.6,1.55));g.textAlign='center';g.textBaseline='middle';g.fillText(w,4,14);this.view.word(29-i,c)});G.tl=TL.map(t=>new Int32Array(t));G.show=[0,1,2].map(()=>[0,0,0,0,0,0]);this.ready=true}
  held(y){return y<=this.top}
  layout(W,H,Hs=H){this.W=W;this.H=H;this.Hs=Hs;const n=this.wrap.previousElementSibling;this.top=n.offsetTop+n.offsetHeight;this.h=this.el.offsetHeight+H;this.cut=null;this.out();const G=this.G,J=this.g.J;G.W=W;G.H=H;G.Hs=Hs;G.top=0;G.h=9e9;G.s0=G.s1=9e9;const[dw,dh]=J.design,p=J.plate;G.k0=Math.max(Math.min(W/dw,H/dh),W/(p[2]-p[0]),H/(p[3]-p[1]));G.vis=false}
  out(v=this.H){if(v!==this.cut){this.cut=v;this.el.style.clipPath=v>0?`inset(${v}px 0 0 0)`:'none'}}
  drop(){this.G.P?.drop()}
  marks(){return[this.top]}
  rest(){this.out(this.H)}
  touch(){const E=this.el;let d=null,mv=0;const pick=e=>this.G.vw&&!e.target.closest('form,a,button,footer')?this.G.hit(e.clientX,e.clientY):null;E.addEventListener('pointerdown',e=>{if(e.button)return;const h=pick(e);if(h)d={i:h.i,x:e.clientX,a:this.a[h.i],t:performance.now(),on:0,id:e.pointerId}});
    addEventListener('pointermove',e=>{if(!d||e.pointerId!==d.id)return;const dx=e.clientX-d.x;if(!d.on){if(Math.abs(dx)<7)return;d.on=1;d.x=e.clientX;this.drag=d;return}const n=performance.now(),a=d.a+dx/(TAU*.36*this.G.px(d.i));this.v[d.i]=lerp(this.v[d.i],(a-this.a[d.i])/Math.max(.004,(n-d.t)/1000),.5);d.t=n;this.a[d.i]=a;this.view.wake()});
    for(const k of['pointerup','pointercancel'])addEventListener(k,()=>{if(d?.on){mv=performance.now();if(mv-d.t>80)this.v[d.i]=0}d=null;this.drag=null;this.view.wake()});E.addEventListener('click',e=>{if(performance.now()-mv<350||this.run)return;if(pick(e))this.spin()})}
  spin(){this.run={t:0,from:this.a.slice()};this.G.shake=1;this.view.wake()}
  tick(dt,y,t){const H=this.H,s=y-this.top,G=this.G,Y=Math.max(0,Math.round(-s));this.out(Math.min(H,Y));this.Y=Y;this.up=Math.max(0,s);if(!G.J)return;
    const p=seg(s,-.84*H,-.10*H);this.sc??=[0,0,0];for(let i=0;i<3;i++){const e=s2(seg(p,(2-i)*.08,.76+(2-i)*.12));this.sc[i]=(1-e)*(1.5+(2-i)*.5);if(this.run){const r=this.run,T=1.9+(2-i)*.7,k=cl(r.t/T);this.a[i]=lerp(r.from[i],Math.ceil(r.from[i]-1e-4)+3+(2-i),G.way(k));this.v[i]=0;if(i===0&&k>=1){this.run=null;this.won=0}}
      else if(!(this.drag&&this.drag.i===i)){if(Math.abs(this.v[i])>.55){this.v[i]*=Math.exp(-1.0*dt);this.a[i]+=this.v[i]*dt}else{const n=Math.max(1,Math.ceil(dt/.004)),h=dt/n;for(let j=0;j<n;j++){const g=Math.round(this.a[i]*6)/6;this.v[i]+=((g-this.a[i])*150-this.v[i]*11)*h;this.a[i]+=this.v[i]*h}}}
      const T=this.a[i]+this.sc[i],v=(T-this.prev[i])/Math.max(dt,.004);this.prev[i]=T;G.spin[i].a=T;G.spin[i].scroll=0;G.spin[i].v=v;G.spin[i].b=lerp(G.spin[i].b,Math.min(.16,Math.abs(v)/48),.6)}if(this.run)this.run.t+=dt;
    let w=[0,1,2,3,4].map(j=>s>(-.50+.085*j)*H?1:0);if(this.run)w=[0,0,0,0,0];else if(this.won!=null){this.won+=dt;const k=Math.floor(this.won/.13);if(k<11)w=w.map((_,j)=>(j+k)%2?0:1);else this.won=null}for(let j=0;j<5;j++)this.lamp[j]+=(w[j]-this.lamp[j])*(1-Math.exp(-dt*22));G.lamp=this.lamp;
    const o=sm(seg(s,-.92*H,-.25*H)),dk=this.run?.6:0;this.dark=lerp(this.dark||0,dk,1-Math.exp(-dt*(dk?5:2.2)));const K=o*(1-this.dark),W=G.w,Z=[0,.09,.19,.31,.45,.62,.83,1.10],open=lerp(.10,.52,o);for(let j=0;j<5;j++)W['L'+j]=this.lamp[j];for(let j=0;j<7;j++)W['D'+j]=cl((open-Z[j])/(Z[j+1]-Z[j]))*.16;W.K=1.9*K;W.B=.46*(.35+.65*K);W.S=1.05*K;
    G.A=0;G.s=0;G.shake*=Math.exp(-dt*1.7);const T=t/1000,n=(f,q)=>Math.sin(T*f+q)*.6+Math.sin(T*f*2.13+q*1.7)*.3+Math.sin(T*f*4.7+q*.6)*.12,q=G.shake;G.hx=n(.55,0)*.9+n(17,1)*1.5*q;G.hy=n(.47,2)*.8+n(21,3)*1.9*q;return true}
  draw(cx){const G=this.G,H=this.H,Y=this.Y,up=this.up;if(Y>=H||!G.J||up>H*1.02)return;const k=G.k0*1.02;G.o.k=1.02;G.o.off=[0,(this.Hs*.02)/k+up/k];G.o.fall=1;G.draw({...cx,clip:(a,b)=>cx.clip(Math.max(a,Y),Math.min(b,H-up))});gl.disable(gl.SCISSOR_TEST)}
}
