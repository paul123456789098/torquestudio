import {gl,Prog,rt,into,quad,free,tex} from './gl.js'; import {bitmap} from './assets.js'; import {less} from './layer.js';
/* A shot is a set of grey pictures, one for every lamp on the set. Light adds up, so any balance of the lamps is an exact picture. */
const REL=`in vec2 vU;out vec4 o;uniform sampler2D a,t;uniform vec3 c;uniform float s,tn;void main(){vec2 u=vec2(vU.x,1.-vU.y);float v=pow(texture(a,u).r,2.2)*s;vec3 k=mix(vec3(1.),texture(t,u).rgb,tn);o=vec4(v*c*k,1.);}`;
let P=null;
export class Plates{
  constructor(tag,J,k){this.tag=tag;this.J=J;this.k=k;this.t={};this.out={};this.key={};P||=new Prog(REL)}
  async load(which,groups=Object.keys(this.J.g)){await Promise.all(groups.map(async g=>{if(this.J.g[g][which]===undefined)return;const b=await bitmap(`${this.tag}_${which}${g}.avif`);const t=tex(b,{f:'r8'});(this.t[which]||={})[g]=this.k?less(t,this.k,'r8'):t;b.close?.()}));this.key[which]=null}
  drop(){for(const k in this.out)free(this.out[k]);this.out={};this.key={}}
  async tint(){const b=await bitmap(this.tag+'_t.avif');this.tn=tex(b);b.close?.()}
  // the picture for a balance of lamps; made again only when the balance changes
  mix(which,w){const T=this.t[which];if(!T)return null;const k=Object.keys(T).map(g=>(w[g]||0).toFixed(3)).join();if(this.key[which]===k)return this.out[which];this.key[which]=k;const a=Object.values(T)[0];const o=this.out[which]||=rt(a.w,a.h);into(o);gl.clearColor(0,0,0,1);gl.clear(gl.COLOR_BUFFER_BIT);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE);
    for(const g in T){const x=w[g]||0;if(x<.0008)continue;const q=this.J.g[g];P.use({a:T[g],t:this.tn||T[g],tn:which==='b'&&this.tn&&!g.startsWith('L')?1:0,c:q.c,s:q[which]*x});quad()}gl.disable(gl.BLEND);this.fresh=true;return o}
}
