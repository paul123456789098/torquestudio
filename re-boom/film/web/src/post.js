// the lens and the film: halation, mist, falloff, curve, colour, grain. Same maths as the still photographs were developed with
import {FULL,HEAD} from './gl.js';
export function Post(G){const {gl}=G;let L=[],W=0,H=0;
  const down=G.prog(FULL,HEAD+`in vec2 uv;out vec4 o;uniform sampler2D s;uniform vec2 px;uniform float first;
vec3 q(vec2 d){vec3 c=texture(s,uv+d*px).rgb;if(first>.5){c=min(c,vec3(120.));float l=max(c.r,max(c.g,c.b));c*=clamp((l-1.1)/(l+1e-5),0.,1.);}return c;}
void main(){vec3 a=q(vec2(0))*.25,b=(q(vec2(-1,-1))+q(vec2(1,-1))+q(vec2(-1,1))+q(vec2(1,1)))*.125,c=(q(vec2(-2,0))+q(vec2(2,0))+q(vec2(0,-2))+q(vec2(0,2)))*.0625;o=vec4(a+b+c,1);}`);
  const blur=G.prog(FULL,HEAD+`in vec2 uv;out vec4 o;uniform sampler2D s;uniform vec2 d;uniform float sg;void main(){vec3 c=vec3(0);float t=0.;for(int i=-6;i<=6;i++){float w=exp(-.5*float(i*i)/(sg*sg));c+=w*texture(s,uv+d*float(i)).rgb;t+=w;}o=vec4(c/t,1);}`);
  const out=G.prog(FULL,HEAD+`in vec2 uv;out vec4 o;uniform sampler2D s,b1,b2,b3,b4,gr;uniform vec2 res,gof,weave;uniform float ev,con,sat,hal,mist,vig,ca,grain,gs,fade,zoom;
const mat3 A=mat3(.842479062253094,.0423282422610123,.0423756549057051,.0784335999999992,.878468636469772,.0784336,.0792237451477643,.0791661274605434,.879142973793104);
const mat3 I=mat3(1.19687900512017,-.0528968517574562,-.0529716355144438,-.0980208811401368,1.15190312990417,-.0980434501171241,-.0990297440797205,-.0989611768448433,1.15107367264116);
const vec3 Y=vec3(.2126,.7152,.0722);
vec3 hsv(vec3 c){float M=max(c.r,max(c.g,c.b)),m=min(c.r,min(c.g,c.b)),d=M-m,h=0.;if(d>1e-6){if(M==c.r)h=(c.g-c.b)/d;else if(M==c.g)h=2.+(c.b-c.r)/d;else h=4.+(c.r-c.g)/d;}return vec3(h*60.,M>0.?d/M:0.,M);}
vec3 rgb(vec3 c){vec3 p=abs(fract(c.xxx/360.+vec3(0,2./3.,1./3.))*6.-3.);return c.z*mix(vec3(1),clamp(p-1.,0.,1.),c.y);}
float turn(float h){return h<-12.?0.:h<0.?mix(0.,-7.,(h+12.)/12.):h<8.?mix(-7.,-11.,h/8.):h<16.?-11.:h<24.?mix(-11.,-6.,(h-16.)/8.):h<32.?mix(-6.,0.,(h-24.)/8.):0.;}
vec3 src(vec2 p){vec2 c=p-.5;return vec3(texture(s,c*(1.+ca)+.5).r,texture(s,p).g,texture(s,c*(1.-ca)+.5).b);}
void main(){vec2 p=(uv-.5)/zoom+.5+weave;vec3 x=src(p);vec3 h1=texture(b1,p).rgb,h2=texture(b2,p).rgb,h3=texture(b3,p).rgb,h4=texture(b4,p).rgb;
 x+=hal*(h1*vec3(.050,.016,.008)+h2*vec3(.052,.012,.006))+mist*(h2*.018+h3*.030+h4*.026);x*=ev;
 float ar=res.x/res.y;vec2 q=uv-.5;float r2=(q.x*q.x*ar*ar+q.y*q.y)/(.25*ar*ar+.25);x*=1.-vig*pow(r2,1.15);x*=fade;
 vec3 c=A*x;c=clamp((log2(max(c,1e-10))+12.47393)/(4.026069+12.47393),0.,1.);vec3 x2=c*c,x4=x2*x2;c=15.5*x4*x2-40.14*x4*c+31.96*x4-6.868*x2*c+.4298*x2+.1191*c-.00232;
 c=pow(max(c,0.),vec3(con));float l=dot(c,Y);c=l+(c-l)*sat;c=clamp(I*c,0.,1.);
 vec3 h=hsv(c);float a=h.x>180.?h.x-360.:h.x;h.x=mod(a+turn(a)*clamp((h.y-.45)/.25,0.,1.)+360.,360.);c=rgb(h);
 l=dot(c,Y);float k=1.-l;k*=k*k*k*k;c+=k*vec3(.010,0,.022)+l*l*vec3(.012,.004,-.014);
 vec3 g=texture(gr,gl_FragCoord.xy/(512.*gs)+gof).rgb*8.-4.;g=g*.62+dot(g,vec3(1./3.))*.9;c+=g*grain*(.35+.65*sqrt(clamp(l,0.,1.)))*(1.-l*.55)*.55;
 o=vec4(clamp(c,0.,1.),1);}`);
  // grain: soft noise, one tile
  const N=512,d=new Float32Array(N*N*3),z=()=>{let u=0,v=0;while(!u)u=Math.random();v=Math.random();return Math.sqrt(-2*Math.log(u))*Math.cos(6.2832*v)};for(let i=0;i<d.length;i++)d[i]=z();
  const k=[.054,.244,.404,.244,.054],bl=(a,dx,dy)=>{const o=new Float32Array(a.length);for(let y=0;y<N;y++)for(let x=0;x<N;x++)for(let c=0;c<3;c++){let s=0;for(let i=-2;i<=2;i++)s+=k[i+2]*a[(((y+i*dy)&511)*N+((x+i*dx)&511))*3+c];o[(y*N+x)*3+c]=s}return o};
  let g=bl(bl(d,1,0),0,1),v=0;for(const q of g)v+=q*q;v=Math.sqrt(v/g.length);const u8=new Uint8Array(N*N*4);for(let i=0;i<N*N;i++){for(let c=0;c<3;c++)u8[i*4+c]=Math.max(0,Math.min(255,(g[i*3+c]/v/8+.5)*255));u8[i*4+3]=255}
  const gt=G.tex(N,N,{d:u8,wrap:gl.REPEAT});
  const P={ev:1.6,con:1.24,sat:1.22,hal:1,mist:1,vig:.30,ca:.0011,grain:.045,fade:1,zoom:1.004};
  P.size=(w,h)=>{if(w===W&&h===H) return;W=w;H=h;L.forEach(a=>a.forEach(G.del));L=[];for(let i=1;i<=7;i++){const a=Math.max(2,W>>i),b=Math.max(2,H>>i);L.push([G.rt(a,b),G.rt(a,b)])}};
  P.levels=()=>L;
  P.run=(src,target,t)=>{gl.disable(gl.BLEND);let q=src;down.use();for(let i=0;i<7;i++){const r=L[i][0];G.to(r);down.use().set('px',1/q.w,1/q.h).set('first',i?0:1).tex('s',0,q);G.full();q=r}
    const S=H/827,go=(i,s)=>{const[a,b]=L[i];blur.use().set('sg',s);G.to(b);blur.set('d',1/a.w,0).tex('s',0,a);G.full();G.to(a);blur.set('d',0,1/a.h).tex('s',0,b);G.full();return a};
    const lv=S>1.45?1:0,b1=go(0+lv,1.0),b2=go(2+lv,1.2),b3=go(4+lv,1.35),b4=go(5+lv,2.2);
    const f=Math.floor(t*24),r=n=>{const x=Math.sin(f*12.9898+n*78.233)*43758.5453;return x-Math.floor(x)};
    G.to(target);out.use().set('res',W,H).set('gof',r(1),r(2)).set('weave',(r(3)-.5)*.5/W*S,(r(4)-.5)*.5/H*S).set('gs',Math.max(1,H/1100)).tex('s',0,src).tex('b1',1,b1).tex('b2',2,b2).tex('b3',3,b3).tex('b4',4,b4).tex('gr',5,gt);
    for(const n of['ev','con','sat','hal','mist','vig','ca','grain','fade','zoom']) out.set(n,P[n]);G.full()};
  return P}
