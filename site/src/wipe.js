// a ball rolls by so close to the lens that for a moment it is all there is. behind it is already another place
import {TONE} from './glsl.js';import {prog,use,G,tex,put} from './gl.js';
const F=TONE+`in vec2 q;out vec4 o;uniform vec3 bl,ax,ld[4],sh[9];uniform vec4 le;uniform vec2 px;uniform float asp,kind,ph,spin,go,xw;uniform mat3 Vw,B0;uniform sampler2D env,cmap,nmap,num;
#define PI 3.14159265
vec3 dec(vec3 y){return (exp2(y*11.873064)-1.)*.004;}
vec3 turn(vec3 v,float a){return v*cos(a)+cross(ax,v)*sin(a)+ax*dot(ax,v)*(1.-cos(a));}
vec2 pan(vec3 d){return vec2(fract(.5+atan(d.x,d.y)/6.2831853),.5-asin(clamp(d.z,-1.,1.))/PI);}
vec3 irr(vec3 n){vec3 c=sh[0]*.886227+2.*.511664*(sh[1]*n.y+sh[2]*n.z+sh[3]*n.x)+2.*.429043*(sh[4]*n.x*n.y+sh[5]*n.y*n.z+sh[7]*n.x*n.z)+sh[6]*(.743125*n.z*n.z-.247708)+.429043*sh[8]*(n.x*n.x-n.y*n.y);return max(c,0.);}
// the head of a mast in a mirror: nine lamps by five
float head(vec3 r,vec3 l,float b){float c=dot(r,l);if(c<.05)return 0.;vec3 a=normalize(cross(vec3(0,0,1),l)),u=cross(l,a);vec2 t=vec2(dot(r,a),dot(r,u))/c/vec2(.050,.034);vec2 e=smoothstep(vec2(1.+b),vec2(1.-b),abs(t));vec2 g=fract((t*.5+.5)*vec2(9.,5.))-.5;float d=mix(smoothstep(.46,.20,length(g))*2.1,1.,clamp(b*3.,0.,1.));float r2=dot(t,t);return e.x*e.y*d+(.045*exp(-r2*.16)+.0075*exp(-r2*.020)+.0009*exp(-r2*.0030))*smoothstep(.05,.8,c);}
// the ball of a race: a white field with the number on six sides
vec3 runner(vec3 p,float w,out float inn){vec3 a=abs(p);vec3 c=a.x>a.y&&a.x>a.z?vec3(sign(p.x),0,0):a.y>a.z?vec3(0,sign(p.y),0):vec3(0,0,sign(p.z));float k=dot(p,c),an=acos(clamp(k,-1.,1.));vec3 u=abs(c.y)>.5?vec3(1,0,0):vec3(0,1,0),v=cross(c,u);vec2 t=vec2(dot(p,v),dot(p,u))/k/.44;float f=smoothstep(.440+w,.440-w,an);float n=textureLod(num,vec2(.5)+t*vec2(-.5,-.5)*.92,w*180.).r;inn=f;return mix(vec3(.93,.235,.016),mix(vec3(.80,.79,.76),vec3(.012),n),f);}
void main(){vec2 P=vec2(q.x*asp-bl.x,q.y-bl.y)/bl.z;float r=length(P);
 // its shade falls on what lies next to it
 if(kind<-.5){float s=.62*exp(-max(0.,r-1.)*4.2)*smoothstep(.75,-.65,P.y)+.20*exp(-max(0.,r-1.)*9.);o=vec4(vec3(1.-s),1.);return;}
 float e=.0075+abs(P.x)*go*.5,al=1.-smoothstep(1.-e,1.+e,r);if(al<=0.)discard;
 // a round thing seen from close by: less than a half of it
 const float D=2.35;float ta=1./sqrt(D*D-1.),rr=min(r,.9995);vec3 d=normalize(vec3(P*(rr/max(r,1e-4))*ta,-1.));float b=-d.z*D,t=b-sqrt(max(b*b-(D*D-1.),0.));vec3 n=normalize(d*t+vec3(0,0,D)),v=-d;
 if(kind>1.5){vec3 w=Vw*reflect(d,n);vec2 u=pan(vec3(w.xy*vec2(1,-1),w.z));vec3 c=textureLod(env,u,xw).rgb*mix(.90,1.,pow(1.-max(dot(n,v),0.),3.));o=vec4(grain(look(c,q),gl_FragCoord.xy),al);return;}
 vec3 alb=vec3(0),nn=vec3(0);float inn=0.,rough=.0;const int N=7;for(int i=0;i<N;i++){float a=ph+spin*((float(i)+.5+(texture(noise,gl_FragCoord.xy/512.).r-.5)*.9)/float(N)-.5);vec3 p=turn(n,-a)*B0;float w=.0035+spin*.02;
  if(kind<.5){alb+=runner(p,w,inn);nn+=n;}
  else{vec2 u=vec2(fract(.5+atan(p.x,p.z)/6.2831853),.5-asin(clamp(p.y,-1.,1.))/PI);vec3 c=textureLod(cmap,u,xw).rgb;alb+=c*c*(c*.35+.65);vec3 m=textureLod(nmap,u,max(0.,xw-1.)).rgb*2.-1.;vec3 T=normalize(vec3(p.z,0.,-p.x)+vec3(1e-5,0,0)),B=cross(p,T);nn+=turn(B0*normalize(p*m.z+(T*m.x+B*m.y)*1.5),a);}}
 alb/=float(N);n=normalize(nn);float nv=max(dot(n,v),0.);
 vec3 w=Vw*n,R=Vw*reflect(d,n);vec3 E=irr(w);for(int i=0;i<4;i++)E+=vec3(1.,.93,.82)*le[i]*max(dot(w,ld[i]),0.);
 // handled, rolled through a thousand races: the varnish is not the same everywhere
 vec3 p0=turn(n,-ph)*B0;float g=texture(noise,p0.xy*.011+p0.z*.007).r*.5+texture(noise,p0.yz*.019+p0.x*.013).g*.3+texture(noise,p0.zx*.047+p0.y*.031).b*.2;alb*=mix(.84,1.05,smoothstep(.36,.60,g));
 float F=(kind<.5?.075:.05)+.92*pow(1.-nv,4.6);F*=kind<.5?1.:.62;vec3 S=dec(textureLod(env,pan(R),kind<.5?.6:2.2).rgb);for(int i=0;i<4;i++)S+=vec3(1.,.95,.86)*le[i]*150.*head(R,ld[i],kind<.5?.10:.75)*(kind<.5?1.:.32);
 vec3 x=alb*E/PI*(1.-F)+S*F;x*=mix(.26,1.,smoothstep(-1.1,.05,P.y+.25*n.x*n.x));o=vec4(grain(look(print(x*exp2(ev)),q),gl_FragCoord.xy),al);}
`;
let W,gl5;export const build=()=>{W=prog(F);};export const programs=()=>({wipe:W});
export const heat=()=>[()=>{const gl=G();gl.enable(gl.BLEND);gl.blendFunc(gl.DST_COLOR,gl.ZERO);use(W,{kind:-1});gl.drawArrays(gl.TRIANGLES,0,3);gl.disable(gl.BLEND);},()=>{const gl=G();five('5');gl.enable(gl.BLEND);gl.blendFuncSeparate(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE);use(W,{kind:0});gl.drawArrays(gl.TRIANGLES,0,3);gl.disable(gl.BLEND);}];
function five(ch){if(gl5)return gl5;const c=document.createElement('canvas');c.width=c.height=1024;const k=c.getContext('2d');k.fillStyle='#000';k.fillRect(0,0,1024,1024);k.fillStyle='#fff';k.font='700 860px "Barlow Condensed"';k.textAlign='center';const m=k.measureText(ch);k.fillText(ch,512,512+(m.actualBoundingBoxAscent-m.actualBoundingBoxDescent)/2);gl5=tex(1,1,{src:1,mip:1,fmt:[G().R8,G().RED,G().UNSIGNED_BYTE]});put(gl5,c);return gl5;}
// u: where it is and how it turns, see seq() in main.js
export function ball(u){const gl=G(),o={num:u.kind===0?five('5'):null,...u};gl.enable(gl.BLEND);gl.blendFunc(gl.DST_COLOR,gl.ZERO);use(W,{...o,kind:-1});gl.drawArrays(gl.TRIANGLES,0,3);gl.blendFuncSeparate(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE);use(W,o);gl.drawArrays(gl.TRIANGLES,0,3);gl.disable(gl.BLEND);}
