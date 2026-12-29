import {gl,Prog} from '../gl.js'; import {json} from '../assets.js'; import {Layer,CARD,card} from '../layer.js'; import {cl,lerp,s2,seg} from '../m.js';
/* Between the first shot and the second the camera goes down behind the guard rail of the pit lane: over the rail the grid is still to be seen, under it the lane where the things stand. */
const EDGE=187,FAST=2.2;                                                                                  // half the height of the rail in design pixels; it is near, so it moves faster than the page
export class Rail{
  constructor(ph){this.ph=ph}
  async load(){const J=this.J=await json('ra.json');this.L=new Layer('ra','r',J);await this.L.load();this.p=new Prog(`in vec2 q;out vec4 o;uniform sampler2D a;void main(){o=texture(a,vec2(q.x,1.-q.y));}`,CARD);return this}
  // a: scroll at which its upper edge comes in at the foot of the window
  layout(W,H,k0,a){this.W=W;this.H=H;this.k=this.ph?.60*Math.max(1,W/420):k0;this.a=a;this.e=EDGE*this.k;this.b=a+(H+2*this.e+12)/FAST}
  // where it is in the window: upper edge, middle, lower edge
  at(y){const t=this.H-(y-this.a)*FAST;return[t,t+this.e,t+2*this.e]}
  drop(){this.L?.drop()}
  // the light on it changes as it goes up past the lamps; to be called before anything is clipped
  light(y){const[t,c,b]=this.at(y),H=this.H;this.on=t<H&&b>-10;if(!this.on)return;const u=cl(c/H);this.pic=this.L.mix({K:lerp(.55,.90,s2(seg(u,1.1,.35))),W:lerp(.70,1.05,u),R:lerp(.62,.26,u),L:lerp(.10,.42,u)})}
  draw(cx,y){if(!this.on)return;const{W,H,k}=this,c=this.at(y)[1],a=this.pic,B=this.J.box;gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);this.p.use({a,bx:B,vw:[this.ph?235:0,0,k,0],win:[W,H],of:[0,(c-H/2)/k]});card();gl.disable(gl.BLEND)}
}
