import {THREE,R,Pass} from './core.js';
/* a small real fluid: velocity, pressure, dye. x runs across the can, y up, one unit = one domain width */
export class Fluid{
  constructor(w,h,dw,dh){ this.w=w;this.h=h;this.dw=dw;this.dh=dh; const t=(a,b,f)=>new THREE.WebGLRenderTarget(a,b,{type:THREE.HalfFloatType,format:f,depthBuffer:false,minFilter:THREE.LinearFilter,magFilter:THREE.LinearFilter,wrapS:THREE.ClampToEdgeWrapping,wrapT:THREE.ClampToEdgeWrapping});
    this.v=[t(w,h,THREE.RGFormat),t(w,h,THREE.RGFormat)]; this.p=[t(w,h,THREE.RedFormat),t(w,h,THREE.RedFormat)]; this.d=t(w,h,THREE.RedFormat); this.c=[t(dw,dh,THREE.RGFormat),t(dw,dh,THREE.RGFormat)]; const asp=h/w;
    const U=()=>({v:{value:null},c:{value:null},p:{value:null},d:{value:null},px:{value:new THREE.Vector2(1/w,1/h)},dt:{value:.016},asp:{value:asp},e:{value:Array.from({length:8},()=>new THREE.Vector4())},f:{value:Array.from({length:8},()=>new THREE.Vector4())},n:{value:0},buoy:{value:0},dis:{value:1}});
    const H='uniform sampler2D c,p,d;uniform sampler2D v_;uniform vec2 px;uniform float dt,asp,buoy,dis;uniform vec4 e[8],f[8];uniform int n;\n#define VEL(u) texture(v_,u).xy\n';
    const mk=fs=>{ const u=U(); u.v_=u.v; delete u.v; return new Pass(H+fs,u); };
    this.adv=mk('void main(){vec2 u=v-VEL(v)*dt*vec2(1.,1./asp);vec2 a=VEL(u)*dis;float q=texture(c,v).x;a.y-=buoy*q*dt;for(int i=0;i<8;i++){if(i>=n)break;vec2 r=(v-e[i].xy)*vec2(1.,asp);a+=f[i].xy*exp(-dot(r,r)/e[i].z);}vec2 b=smoothstep(vec2(0.),px*2.5,v)*smoothstep(vec2(0.),px*2.5,1.-v);a.x*=b.x;a.y*=b.y;o=vec4(a,0.,1.);}');
    this.div=mk('void main(){float l=VEL(v-vec2(px.x,0.)).x,r=VEL(v+vec2(px.x,0.)).x,b=VEL(v-vec2(0.,px.y)).y,t=VEL(v+vec2(0.,px.y)).y;o=vec4(.5*(r-l+t-b),0.,0.,1.);}');
    this.jac=mk('void main(){float l=texture(p,v-vec2(px.x,0.)).x,r=texture(p,v+vec2(px.x,0.)).x,b=texture(p,v-vec2(0.,px.y)).x,t=texture(p,v+vec2(0.,px.y)).x;o=vec4((l+r+b+t-texture(d,v).x)*.25,0.,0.,1.);}');
    this.grd=mk('void main(){float l=texture(p,v-vec2(px.x,0.)).x,r=texture(p,v+vec2(px.x,0.)).x,b=texture(p,v-vec2(0.,px.y)).x,t=texture(p,v+vec2(0.,px.y)).x;o=vec4(VEL(v)-.5*vec2(r-l,t-b),0.,1.);}');
    this.dye=mk('void main(){vec2 u=v-VEL(v)*dt*vec2(1.,1./asp);vec2 a=texture(c,u).xy;a.x*=dis;for(int i=0;i<8;i++){if(i>=n)break;vec2 r=(v-e[i].xy)*vec2(1.,asp);a.x+=f[i].z*exp(-dot(r,r)/e[i].z);}a.x=min(a.x,2.2);o=vec4(a,0.,1.);}');
    this.clear(); }
  clear(){ const c=R.getRenderTarget(); for(const t of[...this.v,...this.p,...this.c,this.d]){ R.setRenderTarget(t); R.setClearColor(0,0); R.clear(true,false,false);} R.setRenderTarget(c); }
  /* em: [{x,y,r,fx,fy,q}] */
  step(dt,em,buoy){ const n=Math.min(8,em.length), S=(P,o)=>{ for(const k in o) P.u[k].value=o[k]; P.u.dt.value=dt; P.u.n.value=n; for(let i=0;i<n;i++){ const m=em[i]; P.u.e.value[i].set(m.x,m.y,m.r*m.r,0); P.u.f.value[i].set(m.fx||0,m.fy||0,m.q||0,0);} };
    S(this.adv,{v_:this.v[0].texture,c:this.c[0].texture,buoy,dis:Math.exp(-dt*.42)}); this.adv.run(this.v[1]); this.v.reverse();
    S(this.div,{v_:this.v[0].texture}); this.div.run(this.d);
    for(let i=0;i<18;i++){ S(this.jac,{p:this.p[0].texture,d:this.d.texture}); this.jac.run(this.p[1]); this.p.reverse(); }
    S(this.grd,{v_:this.v[0].texture,p:this.p[0].texture}); this.grd.run(this.v[1]); this.v.reverse();
    S(this.dye,{v_:this.v[0].texture,c:this.c[0].texture,dis:Math.exp(-dt*.045)}); this.dye.run(this.c[1]); this.c.reverse(); }
  get tex(){ return this.c[0].texture } get vel(){ return this.v[0].texture }
}
