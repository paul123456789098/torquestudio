import {gl,Prog,rt,into,quad,free,tex} from './gl.js';
/* Air over the set. A small flow is worked out every frame: tyres drag it, it rises, it curls; the light it catches is the light the renderer measured in the air of this very set. */
const H=`in vec2 vU;out vec4 o;uniform sampler2D v,d;uniform vec2 px;`;
const ADV=H+`uniform vec2 dt;uniform float dis;void main(){vec2 u=vU-texture(v,vU).xy*dt;o=texture(d,u)*dis;}`;
const FORCE=H+`uniform sampler2D n;uniform float t,dt,drift;uniform vec4 tyre[3];uniform vec3 om;uniform float asp;
void main(){vec2 V=texture(v,vU).xy;vec2 e=px;float l=texture(v,vU-vec2(e.x,0.)).y,r=texture(v,vU+vec2(e.x,0.)).y,b=texture(v,vU-vec2(0.,e.y)).x,a=texture(v,vU+vec2(0.,e.y)).x;float w=r-l-a+b;
  float den=texture(d,vU).x;V.y+=den*.30*dt;vec2 N=texture(n,vU*vec2(asp,1.)*1.7+vec2(t*.013,-t*.021)).rg-.5,M=texture(n,vU*vec2(asp,1.)*4.1+vec2(-t*.03,t*.017)).gr-.5;V+=(N*.55+M*.35)*dt*(.10+den*1.8);V.x-=drift*dt;V+=vec2(a-b,-(r-l))*w*0.*dt;
  for(int i=0;i<3;i++){vec2 q=(vU-tyre[i].xy)*vec2(asp,1.)/tyre[i].zw;float m=dot(q,q),s=om[i];float k=exp(-max(m-.75,0.)*5.)*step(.25,m);V+=(vec2(0.,-1.)*s*smoothstep(1.,0.,abs(q.x))*.9*step(q.y,1.)+vec2(sign(q.x)*.25,.35)*abs(s)*smoothstep(.6,1.1,q.y))*k*dt*2.4;}
  V*=exp(-dt*.55);vec2 g=smoothstep(vec2(0.),px*3.,vU)*smoothstep(vec2(0.),px*3.,1.-vU);o=vec4(V*g.x*g.y,0.,1.);}`;
const DIV=H+`void main(){float l=texture(v,vU-vec2(px.x,0.)).x,r=texture(v,vU+vec2(px.x,0.)).x,b=texture(v,vU-vec2(0.,px.y)).y,t=texture(v,vU+vec2(0.,px.y)).y;o=vec4(.5*(r-l+t-b),0.,0.,1.);}`;
const JAC=H+`void main(){float l=texture(v,vU-vec2(px.x,0.)).x,r=texture(v,vU+vec2(px.x,0.)).x,b=texture(v,vU-vec2(0.,px.y)).x,t=texture(v,vU+vec2(0.,px.y)).x;o=vec4((l+r+b+t-texture(d,vU).x)*.25,0.,0.,1.);}`;
const GRD=H+`void main(){float l=texture(d,vU-vec2(px.x,0.)).x,r=texture(d,vU+vec2(px.x,0.)).x,b=texture(d,vU-vec2(0.,px.y)).x,t=texture(d,vU+vec2(0.,px.y)).x;o=vec4(texture(v,vU).xy-.5*vec2(r-l,t-b),0.,1.);}`;
const SRC=H+`uniform sampler2D n;uniform float t,dt,asp,low;uniform vec4 tyre[3];uniform vec3 om;void main(){vec4 c=texture(d,vU);float s=0.;vec2 P=vU*vec2(asp,1.);float nz=texture(n,P*2.6+vec2(t*.11,-t*.07)).r,n2=texture(n,P*7.+vec2(-t*.23,t*.19)).g;
  for(int i=0;i<3;i++){vec2 q=(vU-tyre[i].xy)*vec2(asp,1.)/tyre[i].zw;float a=abs(om[i]);s+=a*smoothstep(.25,.0,abs(q.y-.92))*smoothstep(1.05,.6,abs(q.x))*1.1+a*smoothstep(.22,0.,abs(q.y+1.02))*smoothstep(1.3,.4,abs(q.x))*1.5;}
  s*=smoothstep(.35,.75,nz*.65+n2*.5);s*=.34;s+=low*smoothstep(.09,0.,abs(vU.y-.40-.04*sin(vU.x*9.+t*.2)))*smoothstep(.52,.72,nz)*.055;o=vec4(min(c.x+s*dt,1.1),0.,0.,1.);}`;
export class Smoke{
  constructor(noise){this.n=noise;this.p={adv:new Prog(ADV),force:new Prog(FORCE),div:new Prog(DIV),jac:new Prog(JAC),grd:new Prog(GRD),src:new Prog(SRC)};const V=[224,124],D=[448,248];this.v=[rt(...V),rt(...V)];this.q=[rt(...V),rt(...V)];this.dv=rt(...V);this.d=[rt(...D),rt(...D)];for(const o of[...this.v,...this.q,...this.d,this.dv]){into(o);gl.clearColor(0,0,0,1);gl.clear(gl.COLOR_BUFFER_BIT)}}
  get out(){return this.d[0]}
  step(dt,t,o){dt=Math.min(dt,.034);const{p,v,d,q}=this,px=[1/v[0].w,1/v[0].h],sw=a=>a.reverse(),B={px,t,dt,asp:o.asp,n:this.n,tyre:o.tyre,om:o.om};into(v[1]);p.adv.use({v:v[0],d:v[0],dt:[dt/o.asp,dt],dis:1,px});quad();sw(v);into(v[1]);p.force.use({v:v[0],d:d[0],...B,drift:o.drift||0});quad();sw(v);
    into(this.dv);p.div.use({v:v[0],px});quad();for(let i=0;i<14;i++){into(q[1]);p.jac.use({v:q[0],d:this.dv,px});quad();sw(q)}into(v[1]);p.grd.use({v:v[0],d:q[0],px});quad();sw(v);
    into(d[1]);p.adv.use({v:v[0],d:d[0],dt:[dt/o.asp,dt],dis:Math.exp(-dt*(o.fade||.55)),px});quad();sw(d);into(d[1]);p.src.use({v:v[0],d:d[0],...B,low:o.low||0});quad();sw(d)}
}
