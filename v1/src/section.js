// a section with a live picture: measures itself, draws only while something moves, then sharpens and stops
import {Stage,ACC} from './stage.js';
export const env={vw:innerWidth,vh:innerHeight,dpr:1,scale:.9,small:false};
/** vertical angle that shows w centimetres across a picture of this shape */
export const fitW=(w,D,asp)=>2*Math.atan(w/(2*D*asp))*180/Math.PI;
export function measure(){env.vw=document.documentElement.clientWidth;env.vh=innerHeight;env.dpr=Math.min(2,window.devicePixelRatio||1);env.small=env.vw<900;document.documentElement.style.setProperty('--vh',env.vh/100+'px')}
export class Section{
  constructor(ctx,el){this.c=ctx;this.el=el;this.cv=el.querySelector('canvas.gl');this.S=ctx?new Stage(ctx.G,this.cv):null;this.host=this.cv.parentElement;this.y=0;this.still=0;this.force=true;this.ready=false;this.key=''}
  layout(Y){const r=this.el.getBoundingClientRect();this.top=r.top+Y;this.H=r.height;const h=this.host.getBoundingClientRect(),p=this.host.parentElement.getBoundingClientRect();this.ow=Math.round(h.width);this.oh=Math.round(h.height);const cs=getComputedStyle(this.host);this.sk=cs.position==='sticky';this.ct=this.sk?p.top+Y:h.top+Y;this.cH=p.height-(parseFloat(cs.marginBottom)||0);this.force=true;this.key=''}
  /** the part of the picture that is really on the screen, 0..1 from the lower left corner: nothing else is drawn */
  crop(Y){const t=(this.sk?Math.max(this.ct,Math.min(Y,this.ct+this.cH-this.oh)):this.ct)-Y,a=Math.max(0,-t)/this.oh,b=Math.min(this.oh,env.vh-t,this.top+this.H-Y-t)/this.oh;return[0,Math.max(0,1-b),1,Math.min(1,1-a)]}
  /** light and draw only the sheets that can be seen in that part; r: reach of the body from its axis */
  levels(B,r=9){const v=this.S.vis;if(!v||v[1]<=.001&&v[3]>=.999){B.cl=null;B.T.vis=null;return}const T=B.T,n=T.n,P=this.S.PV,ny=(y,z)=>(P[5]*y+P[9]*z+P[13])/(P[7]*y+P[11]*z+P[15]),lo=v[1]*2-1,hi=v[3]*2-1;let a=0,b=n-1;while(a<b&&Math.max(ny(T.y(a),r),ny(T.y(a),-r))<lo)a++;while(b>a&&Math.min(ny(T.y(b),r),ny(T.y(b),-r))>hi)b--;a=Math.max(0,a-2);b=Math.min(n-1,b+2);B.clip(a,b);T.vis=[a,b]}
  /** position of the picture in the window */
  get box(){const h=this.host.getBoundingClientRect();return h}
  /** how the light is renewed in this frame: 0 nothing has changed, 1 whole, n a share of it */
  fresh(still,parts,vals){if(still)return still<2?1:0;if(env.scale<.72)parts*=2;const g=vals.map(x=>x.toFixed(4)).join()+this.S.vis;if(g!==this.sg){this.sg=g;this.sn=0}else this.sn++;return this.sn>parts?0:parts}
  near(Y,m=.35){return Y+env.vh*(1+m)>this.top&&Y<this.top+this.H+env.vh*m}
  seen(Y){return Y+env.vh>this.top&&Y<this.top+this.H}
  /** first drawing while nobody looks: shaders, targets and light are ready before the section comes into view */
  warm(Y){if(!this.ready||this.warmed||this.seen(Y))return;this.warmed=true;const S=this.S,y=this.top-env.vh*.45;this.sy=-.45;S.vis=[0,0,1,1];S.sst=0;S.size(Math.round(this.ow*env.dpr),Math.round(this.oh*env.dpr),env.dpr);try{this.update(performance.now(),.016,y);this.draw(0,.5);S.drop()}catch(e){console.warn(e)}this.force=true;this.key=''}
  frame(now,dt,Y,moved){if(!this.ready)return false;if(!this.seen(Y)){if(this.shown&&(Y+env.vh*2.4<this.top||Y>this.top+this.H+env.vh*1.4)){this.shown=false;this.force=true;this.S.clear()}return false}const v=this.crop(Y);if(v[3]-v[1]<.002||v[2]-v[0]<.002){if(!this.keep)this.force=true;return false}this.S.vis=v;this.sy=(Y-this.top)/env.vh;/* a finished scene does not change any more, however far the page goes */const end=this.max&&this.sy>=this.max;if(end)this.sy=this.max;const mv=Math.abs(Y-(this.pY??Y))>.2;this.pY=Y;const busy=this.update(now,dt,Y)||this.force;const key=this.sy.toFixed(5)+(end?v.join():'');const live=busy||key!==this.key;if(!live&&mv&&env.scale<.99)return false;
    if(live){this.key=key;this.still=0;this.force=false;if(ACC.o===this)ACC.o=null}else{if(this.still>=16)return false;const o=ACC.o;if(o&&o!==this&&o.still<16&&o.seen(Y))return false;if(o!==this){ACC.o=this;this.still=0}this.still++}
    this.S.sst=live?0:this.still;this.warmed=this.shown=true;this.S.size(Math.round(this.ow*env.dpr),Math.round(this.oh*env.dpr),env.dpr);this.draw(live?0:this.still,live?env.scale:1);this.S.show();this.el.classList.add('live');return true}
}
/** turn by hand with inertia; the object stops exactly where it is left, or eases home */
export class Turn{constructor(el,{home=0,back=true,tilt=.22,can=()=>true}={}){this.a=home;this.home=home;this.v=0;this.t=0;this.tv=0;this.tt=0;this.back=back;this.on=false;this.moved=0;this.el=el;
    el.addEventListener('pointerdown',e=>{if(e.button||!can(e)||e.target.closest('a,button,input,textarea,form,.hl'))return;this.on=true;this.moved=0;this.id=e.pointerId;this.x=e.clientX;this.yy=e.clientY;this.v=0;document.documentElement.classList.add('grab')});
    addEventListener('pointermove',e=>{if(!this.on||e.pointerId!==this.id)return;const dx=e.clientX-this.x,dy=e.clientY-this.yy;this.x=e.clientX;this.yy=e.clientY;this.moved+=Math.abs(dx)+Math.abs(dy);const k=5.2/Math.max(700,env.vw);this.a+=dx*k;this.v=this.v*.6+dx*k/.016*.4;this.tt=Math.max(-tilt,Math.min(tilt,this.tt+dy*.0011));this.last=performance.now()});
    const up=e=>{if(!this.on||(e.pointerId!==undefined&&e.pointerId!==this.id))return;this.on=false;document.documentElement.classList.remove('grab');if(performance.now()-(this.last||0)>70)this.v=0;this.tt=0};addEventListener('pointerup',up);addEventListener('pointercancel',up);addEventListener('blur',()=>up({}))}
  step(dt){let busy=this.on;if(!this.on&&Math.abs(this.v)>.004){this.a+=this.v*dt;this.v*=Math.exp(-dt*2.6);busy=true}else if(!this.on)this.v=0;const d=this.tt-this.t;if(Math.abs(d)>1e-4){this.t+=d*(1-Math.exp(-dt*8));busy=true}else this.t=this.tt;return busy}}
