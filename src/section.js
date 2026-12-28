// a section with a live picture: measures itself, draws only while something moves, then sharpens and stops
import {Stage,ACC} from './stage.js';
export const env={vw:innerWidth,vh:innerHeight,dpr:1,scale:.9,small:false};
export function measure(){env.vw=document.documentElement.clientWidth;env.vh=innerHeight;env.dpr=Math.min(2,window.devicePixelRatio||1);env.small=env.vw<900;document.documentElement.style.setProperty('--vh',env.vh/100+'px')}
export class Section{
  constructor(ctx,el){this.c=ctx;this.el=el;this.cv=el.querySelector('canvas.gl');this.S=ctx?new Stage(ctx.G,this.cv):null;this.host=this.cv.parentElement;this.y=0;this.still=0;this.force=true;this.ready=false;this.key=''}
  layout(Y){const r=this.el.getBoundingClientRect();this.top=r.top+Y;this.H=r.height;const h=this.host.getBoundingClientRect();this.ow=Math.round(h.width);this.oh=Math.round(h.height);this.force=true;this.key=''}
  /** position of the picture in the window */
  get box(){const h=this.host.getBoundingClientRect();return h}
  near(Y,m=.35){return Y+env.vh*(1+m)>this.top&&Y<this.top+this.H+env.vh*m}
  seen(Y){return Y+env.vh>this.top&&Y<this.top+this.H}
  frame(now,dt,Y,moved){if(!this.ready||!this.seen(Y))return false;this.sy=(Y-this.top)/env.vh;const busy=this.update(now,dt,Y)||this.force;const key=this.sy.toFixed(5);const live=busy||key!==this.key;
    if(live){this.key=key;this.still=0;this.force=false;if(ACC.o===this)ACC.o=null}else{if(this.still>=16)return false;const o=ACC.o;if(o&&o!==this&&o.still<16&&o.seen(Y))return false;if(o!==this){ACC.o=this;this.still=0}this.still++}
    this.S.size(Math.round(this.ow*env.dpr),Math.round(this.oh*env.dpr),env.dpr);this.draw(live?0:this.still,live?env.scale:1);this.S.show();this.el.classList.add('live');return true}
}
/** turn by hand with inertia; the object stops exactly where it is left, or eases home */
export class Turn{constructor(el,{home=0,back=true,tilt=.22,can=()=>true}={}){this.a=home;this.home=home;this.v=0;this.t=0;this.tv=0;this.tt=0;this.back=back;this.on=false;this.moved=0;this.el=el;
    el.addEventListener('pointerdown',e=>{if(e.button||!can(e)||e.target.closest('a,button,input,textarea,form,.hl'))return;this.on=true;this.moved=0;this.id=e.pointerId;this.x=e.clientX;this.yy=e.clientY;this.v=0;document.documentElement.classList.add('grab')});
    addEventListener('pointermove',e=>{if(!this.on||e.pointerId!==this.id)return;const dx=e.clientX-this.x,dy=e.clientY-this.yy;this.x=e.clientX;this.yy=e.clientY;this.moved+=Math.abs(dx)+Math.abs(dy);const k=5.2/Math.max(700,env.vw);this.a+=dx*k;this.v=this.v*.6+dx*k/.016*.4;this.tt=Math.max(-tilt,Math.min(tilt,this.tt+dy*.0011));this.last=performance.now()});
    const up=e=>{if(!this.on||(e.pointerId!==undefined&&e.pointerId!==this.id))return;this.on=false;document.documentElement.classList.remove('grab');if(performance.now()-(this.last||0)>70)this.v=0;this.tt=0};addEventListener('pointerup',up);addEventListener('pointercancel',up);addEventListener('blur',()=>up({}))}
  step(dt){let busy=this.on;if(!this.on&&Math.abs(this.v)>.004){this.a+=this.v*dt;this.v*=Math.exp(-dt*2.6);busy=true}else if(!this.on)this.v=0;const d=this.tt-this.t;if(Math.abs(d)>1e-4){this.t+=d*(1-Math.exp(-dt*8));busy=true}else this.t=this.tt;return busy}}
