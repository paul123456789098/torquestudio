import * as T from 'three';
import SKY from './sky.json'; // where the room's light comes from: 256 directions for the still picture, 4 for the moving one
// The page is a painted wall. z = 0 is the wall and maps 1:1 to CSS pixels; things hang in front of it.
export const MAXP = 14;
export const lin = h => { const c = new T.Color(h); return new T.Vector3(c.r, c.g, c.b); };
export const SUN = new T.Vector3(-0.56, 0.52, 0.645).normalize();

export const U = {
  uV: { value: 0 }, uRes: { value: new T.Vector2(1, 1) }, uDpr: { value: 1 }, uD: { value: 1900 }, uSun: { value: SUN }, uS: { value: 1 },
  uSunC: { value: new T.Vector3(.47, .435, .375) }, uAmb: { value: new T.Vector3(.555, .568, .592) }, uEnvG: { value: new T.Vector3(1, 1, 1) }, uSlope: { value: .56 }, uDim: { value: 0 }, uEye: { value: new T.Vector2() },
  uSky: { value: null }, uSkM: { value: [0, 1, 2, 3].map(() => new T.Matrix4()) }, uSkD: { value: [0, 1, 2, 3].map(() => new T.Vector4(0, 0, 1, 1)) }, uSkP: { value: new T.Vector4(0, 1, 2.4, 0) }, uShA: { value: null }, uShW: { value: 0 }, uAmT: { value: null }, uEnvT: { value: null },
  uTurn: { value: new T.Vector4(-1, 0, 63, 0) }, uPour: { value: new T.Vector4(-1, 0, 0, 0) }, uRoll: { value: new T.Vector4(-1, 0, 0, 0) },
  uPl: { value: null }, uSh: { value: null }, uAo: { value: null },
  uPc: { value: Array.from({ length: MAXP }, () => new T.Vector4(1, 1, 1, 1e9)) }, uPg: { value: Array.from({ length: MAXP }, () => new T.Vector4(1, .5, 0, 0)) },
  uSM: { value: new T.Matrix4() }, uSMap: { value: null }, uSTx: { value: 1 / 3072 }, uOpen: { value: 0 }, uFlr: { value: -1e9 }, uJit: { value: new T.Vector2() },
};
export const COMMON = /* glsl */`
uniform float uV,uDpr,uD,uOpen,uS,uSlope; uniform vec2 uRes,uEye; uniform vec4 uPour,uRoll,uTurn; uniform vec3 uSun,uSunC,uAmb; uniform vec4 uPc[${MAXP}],uPg[${MAXP}]; uniform sampler2D uPl;
// paint: colour blocks down the page (rgb, start y) with a taped edge
int band(float y){ int k=0; for(int i=1;i<${MAXP};i++){ if(y>=uPc[i].w) k=i; } if(k==int(uRoll.x)&&y>uRoll.y) k-=1; return k; }
// daylight through a tall side window: slanted bands, two uprights, olive leaves outside
// the last wall: a window with slats, uOpen turns them from shut to open
float slats(vec2 p,float soft,int k){
  float s=uS; vec2 q=vec2(p.x,p.y-uPc[k].w)/s; float t=q.y-q.x*.34+452.; t=t>873.?t-888.:t; float w=15.*soft; float win=smoothstep(-w,w,t-14.)*(1.-smoothstep(-w,w,t-846.)); float X=q.x+q.y*.10; float mu=min(abs(X-478.),abs(X-1004.)); win*=smoothstep(9.-w*.4,9.+w*.8,mu); win*=smoothstep(6.-w*.4,6.+w*.8,abs(t-430.));
  float P=37.; float f=fract(t/P); float d=mix(.0,1.10,uOpen); float e=4.2*soft/P; float c=.5; float h=d*.5; float lit=smoothstep(c-h-e,c-h+e,f)*(1.-smoothstep(c+h-e,c+h+e,f)); lit=mix(lit,1.,smoothstep(.86,1.,uOpen))*smoothstep(0.,.06,uOpen);
  return win*lit*mix(1.55,2.35,smoothstep(.80,1.,uOpen)); }
float turnAt(float x){ float i=(floor(x/(uTurn.z*uS))+.5)*uTurn.z*uS/(uRes.x/uDpr); return clamp((uTurn.y-.60*clamp(i,-.05,1.05))/.40,0.,1.); }
float gob(vec2 p,float soft,int k){
  vec4 g=uPg[k]; float tn=1.; if(g.x>1.5){ tn=k==int(uTurn.x)?turnAt(p.x):1.; tn=smoothstep(.35,.65,tn); if(tn>=1.) return slats(p,soft,k); g=uPg[k-1]; } float s=uS; vec2 q=vec2(p.x,p.y-uV*g.z)/s; float t=q.y-q.x*uSlope+g.w; float w=30.*soft;
  float P=840.; float a=mod(t,P); float b1=smoothstep(-w,w,a)*(1.-smoothstep(330.-w,330.+w,a)),b2=smoothstep(376.-w,376.+w,a)*(1.-smoothstep(706.-w,706.+w,a)),b3=smoothstep(P-w,P+w,a);
  float band=max(max(b1,b2),b3); float X=mod(q.x+q.y*.05+250.,430.); band*=1.-(1.-smoothstep(13.-w*.6,13.+w*.9,abs(X-215.)))*.82;
  float r=mix(1.,band,g.x); return tn<1.&&tn>0.?mix(r,slats(p,soft,k),tn):r;
}
vec3 toOut(vec3 c){ // Khronos PBR Neutral, so brand colours stay themselves
  float x=min(c.r,min(c.g,c.b)); float o=x<.08?x-6.25*x*x:.04; c-=o; float p=max(c.r,max(c.g,c.b)); const float s=.76,d=.24;
  if(p>=s){ float n=1.-d*d/(p+d-s); c*=n/p; float g=1.-1./(.15*(p-n)+1.); c=mix(c,vec3(n),g); }
  c=clamp(c,0.,1.); return mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c)); }
`;
const WOUT = /* glsl */`
vec3 wallOut(vec3 c){ c=mix(c,.90+.10*(1.-exp(-(c-.90)/.10)),step(.90,c)); c=clamp(c,0.,1.); c=mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c)); return c+(fract(52.9829189*fract(dot(floor(gl_FragCoord.xy),vec2(.06711056,.00583715))))-.5)/255.; }
`;
const FSV = `void main(){ gl_Position=vec4(position.xy,0.,1.); }`;
const wallMain = /* glsl */`
vec3 shadeWall(vec2 p,vec3 alb,float thick){
  vec2 u=p/512.; vec3 n1=texture(uPl,u).rgb,n2=texture(uPl,vec2(u.y,-u.x)*.193+.31).rgb; vec2 g=(n1.xy-.5)*.13+(n2.xy-.5)*.20; float hgt=(n1.z-.5)*.6+(n2.z-.5);
  vec2 fu=gl_FragCoord.xy/uRes; vec2 L=mix(texture(uSh,fu).rg,texture(uShA,fu).rg,uShW); vec3 n=normalize(vec3(g+vec2(0.,thick),1.)); float nl=max(dot(n,uSun),0.)/uSun.z;
  float sun=L.r*1.6*nl; float amb=L.g*(1.+.18*dot(g,vec2(-.4,.9))); float lu=dot(alb,vec3(.3,.6,.1)); alb*=1.+hgt*.022;
  vec3 c=alb*(uSunC*sun+uAmb*amb); c+=.012*sun*pow(max(nl-.62,0.),2.)*(1.-lu); return c; }
`;
// one slat seen from the front: which face is under this point, where on that face, and how it is lit
const TURN = /* glsl */`
struct Slat{ float face,x,shade,gap; vec3 n; };
Slat slat(vec2 p,float t){ float w=uTurn.z*uS, i=floor(p.x/w), c=(i+.5)*w, xi=p.x-c, R=w/1.7320508; float ph=smoothstep(0.,1.,t)*2.0943951; vec3 th=vec3(-1.0471976,1.0471976,3.1415927)-ph; vec3 X=R*sin(th), Z=R*cos(th); Slat s; s.gap=0.; float b;
  if(xi>=X.x&&xi<X.y&&cos(-ph)>0.){ float u=(xi-X.x)/max(X.y-X.x,1e-3); s.face=0.; s.x=i*w+u*w; b=-ph; s.shade=mix(Z.x,Z.y,u); } else if(xi>=X.y&&xi<=X.z){ float u=(xi-X.y)/max(X.z-X.y,1e-3); s.face=1.; s.x=i*w+u*w; b=2.0943951-ph; s.shade=mix(Z.y,Z.z,u); } else { s.face=ph>1.05?1.:0.; s.x=p.x; s.gap=1.; s.shade=-R; b=0.; }
  s.n=vec3(sin(b),0.,cos(b)); s.shade=smoothstep(-.95*R,.5*R,s.shade); return s; }
vec3 slatLit(Slat s,vec3 alb,vec2 L){ float nl=max(dot(s.n,uSun),0.)/uSun.z; float a=(.60+.40*s.n.z)*(.42+.58*s.shade)*(1.-.10*s.n.x); return s.gap>.5?vec3(.010,.017,.021)*(.4+L.g):alb*(uSunC*L.r*1.6*min(nl,1.45)*mix(.35,1.,s.shade)+uAmb*L.g*a); }
`;
const POUR = /* glsl */`
uniform sampler2D uEnvT; uniform vec3 uEnvG;
float hs(float n){ return fract(sin(n*91.345)*43758.5453); }
float smin(float a,float b,float k){ float h=max(k-abs(a-b),0.)/k; return min(a,b)-h*h*k*.25; }
// paint that runs down the wall: a wavy front with drips of different length; q in design units from the band's top, below zero is inside the paint
float pour(vec2 q){ float d=q.y-(uPour.y+uPour.z*(.30*sin(q.x*.0052+1.3)+.16*sin(q.x*.0141+.4))); const float W=47.; float c=floor(q.x/W);
  for(int i=-1;i<=1;i++){ float id=c+float(i),h=hs(id),h2=hs(id+57.),h3=hs(id+113.); if(h<.20) continue; float cx=(id+.5+(h2-.5)*.55)*W, r=5.4+h3*8.6; float b=uPour.y+uPour.z*(.30*sin(cx*.0052+1.3)+.16*sin(cx*.0141+.4)), e=b+uPour.z*(.10+1.35*h*h); float y=clamp(q.y,b-12.,e); float u=clamp((q.y-b)/max(e-b,1.),0.,1.); float w=r*(1.-.42*smoothstep(0.,.6,u)+.44*smoothstep(.62,1.,u)); d=smin(d,length(vec2(q.x-cx,q.y-y))-w,20.); }
  return d; }
float bead(float d,vec2 q){ if(d>0.) return 0.; float f=.13*sin(q.x*.013+1.4*sin(q.y*.0032+.7))+.08*sin(q.x*.031+2.+1.1*sin(q.y*.0045+q.x*.002))+.05*sin(q.x*.067+.8*sin(q.y*.0071)); return 6.2*(1.-exp(d/6.5))+f*11.*smoothstep(0.,-80.,d)*exp(min(d+120.,0.)/150.); }
vec3 roomAt(vec3 r,float l){ return textureLod(uEnvT,vec2(atan(r.z,r.x)/6.2831853+.5,asin(clamp(r.y,-1.,1.))/3.1415927+.5),l).rgb*uEnvG; }
vec3 wetWall(vec2 p,vec3 old,vec3 alb,vec2 L){ vec2 q=vec2(p.x-uRes.x/uDpr*.5,p.y-uPc[int(uPour.x)].w)/uS; float d=pour(q); float cov=clamp(.5-d*uS*uDpr*.8,0.,1.);
  vec2 so=vec2(uSun.x,-uSun.y)/uSun.z*5.; float sh=d>0.?smoothstep(2.2,-2.2,pour(q+so)):0.; vec3 c0=old*(uSunC*L.r*1.6*(1.-sh)+uAmb*L.g*(1.-.35*exp(-max(d,0.)/7.))); if(cov<=0.) return c0;
  float e=1.1,h0=bead(d,q),hx=bead(pour(q+vec2(e,0.)),q+vec2(e,0.)),hy=bead(pour(q+vec2(0.,e)),q+vec2(0.,e)); vec3 n=normalize(vec3(-(hx-h0)/e,(hy-h0)/e,1.)); vec3 vd=normalize(vec3(p.x-uRes.x/uDpr*.5-uEye.x,-(p.y-uV-uRes.y/uDpr*.5)-uEye.y,-uD));
  float nl=max(dot(n,uSun),0.)/uSun.z; vec3 c=alb*(uSunC*L.r*1.6*nl+uAmb*L.g*(.86+.14*n.y)*(1.-.18*smoothstep(-9.,0.,d))); vec3 r=reflect(vd,n); float wt=(1.-uPour.w)*exp(-max(-d-30.,0.)/520.); float F=.045+.955*pow(1.-max(dot(n,-vd),0.),5.); c+=roomAt(r,1.8)*F*wt*mix(.34,1.15,exp(min(d+16.,0.)/46.))+uSunC*L.r*1.6*pow(max(dot(r,uSun),0.),340.)*9.*wt; return mix(c0,c,cov); }
`;
const WALL = COMMON + WOUT + `uniform sampler2D uSh,uShA; uniform float uShW; layout(location=0) out highp vec4 o;` + wallMain + TURN + POUR + /* glsl */`
void main(){ vec2 f=gl_FragCoord.xy/uDpr; vec2 p=vec2(f.x,uRes.y/uDpr-f.y+uV);
  int k=band(p.y); float e=1e9; vec3 a=uPc[k].rgb; float d0=p.y-uPc[k].w; float wob=(texture(uPl,vec2(p.x/900.,.37)).z-.5)*2.4+(texture(uPl,vec2(p.x/170.,.71)).z-.5)*.7;
  float aa=.55; if(k>0){ float t=clamp((d0+wob*.5)/aa+.5,0.,1.); a=mix(uPc[k-1].rgb,a,t); e=d0+wob*.5; }
  if(k<${MAXP - 1}){ float d1=p.y-uPc[k+1].w; if(d1>-4.&&(k+1!=int(uRoll.x)||(d1<1.&&uRoll.y>uPc[k+1].w+3.))&&(k+1!=int(uPour.x)||uPour.y>6.)){ float t=clamp((d1+wob*.5)/aa+.5,0.,1.); a=mix(a,uPc[k+1].rgb,t); if(-d1<abs(e)) e=d1+wob*.5; } }
  if(k==int(uPour.x)&&uPour.y<4000.){ vec2 fu=gl_FragCoord.xy/uRes; vec2 L=mix(texture(uSh,fu).rg,texture(uShA,fu).rg,uShW); o=vec4(wallOut(wetWall(p,uPc[k-1].rgb,a,L)),1.); return; }
  if(k==int(uTurn.x)){ float t=turnAt(p.x); if(t<=0.){ a=uPc[k-1].rgb; e=1e9; } else if(t<1.){ vec2 fu=gl_FragCoord.xy/uRes; vec2 L=mix(texture(uSh,fu).rg,texture(uShA,fu).rg,uShW); Slat s=slat(p,t); vec3 al=s.face<.5?uPc[k-1].rgb:uPc[k].rgb; al*=1.+(texture(uPl,vec2(s.x,p.y)/512.).z-.5)*.05; o=vec4(wallOut(slatLit(s,al,L)),1.); return; } }
  if(k+1==int(uTurn.x)&&-(p.y-uPc[k+1].w)<abs(e)+1.) { if(turnAt(p.x)<=.5){ a=uPc[k].rgb; e=1e9; } }
  if(k+1==int(uRoll.x)&&p.y>uRoll.y) e=1e9;
  float lip=exp(-e*e/1.6)*.22; o=vec4(wallOut(shadeWall(p,a,lip)),1.); }`;
// painted lettering uses the very same wall shading, so light and shadow run across it
const TEXT_V = `out vec2 vP; out vec2 vT; uniform vec4 uBox; uniform float uV; uniform vec2 uRes; uniform float uDpr; void main(){ vT=uv; vP=vec2(uBox.x+uv.x*uBox.z,uBox.y+(1.-uv.y)*uBox.w); vec2 s=uRes/uDpr; gl_Position=vec4(vP.x/s.x*2.-1.,1.-(vP.y-uV)/s.y*2.,0.,1.); }`;
const TEXT_F = COMMON + WOUT + `uniform sampler2D uSh,uShA,uMask; uniform vec3 uInk,uInk2; uniform float uAl,uShW,uLit,uDim; in vec2 vP; in vec2 vT; uniform vec4 uBox; layout(location=0) out highp vec4 o;` + wallMain + TURN + /* glsl */`
void main(){ vec2 vt=vT; Slat s; float t=1.; if(uLit<-1.5){ t=turnAt(vP.x); if(t<=0.) discard; if(t<1.){ s=slat(vP,t); if(s.face<.5||s.gap>.5) discard; vt.x=(s.x-uBox.x)/uBox.z; } } vec2 m=texture(uMask,vt).rg; float a=m.r; if(a<.004) discard; if(uRoll.x>0.&&vP.y>uRoll.y&&uLit<-.5&&uLit>-1.5) discard; vec3 ink=mix(uInk,uInk2,m.g/max(m.r,.001)); vec3 c; if(t<1.){ vec2 fu=gl_FragCoord.xy/uRes; c=wallOut(slatLit(s,ink,mix(texture(uSh,fu).rg,texture(uShA,fu).rg,uShW))); } else c=wallOut(shadeWall(vP,ink,0.)); if(uLit>.5) c=mix(c,vec3(1.,.972,.925),uDim); o=vec4(c*a*uAl,a*uAl); }`;

// how much window light and how much room light reaches every point of the wall: pattern x soft shadows
const SKYG = /* glsl */`uniform highp sampler2DShadow uSky; uniform mat4 uSkM[4]; uniform vec4 uSkD[4]; uniform vec4 uSkP; const float AMK=.86;
`;
const LIGHT_F = COMMON + /* glsl */`uniform sampler2D tM,uAo,uAmT; const float AMK=.86; uniform vec2 uT; uniform float uZ; out vec4 o; const int N=26;
void main(){ vec2 uv=gl_FragCoord.xy*uT; vec2 p=vec2(uv.x*uRes.x,(1.-uv.y)*uRes.y)/uDpr; p.y+=uV; int k=band(p.y); vec2 lo=texture(uAo,uv).rg; float sh=0.;
  if(lo.r>.0015){ float s=0.,t=0.; const float R=9.; float zA=lo.g/max(lo.r,.002)*uZ, pA=clamp(zA*.019,1.9,R);
    for(int i=0;i<N;i++){ float fi=float(i)+.5; float r=R*sqrt(fi/float(N)); float a=fi*2.399963; vec2 q=texture(tM,uv+vec2(cos(a),sin(a))*r*uT).rg; float pr=q.r<.01?pA:clamp(q.g/q.r*uZ*.019,1.9,R); float w=smoothstep(pr+1.1,pr-1.1,r)/(pr*pr); s+=q.r*w; t+=w; }
    sh=s/max(t,1e-4); float fr=smoothstep(200.,330.,zA); sh=mix(sh,smoothstep(0.,1.,lo.r)*.74,fr); }
  float amb=mix(1.,texture(uAmT,uv).r,AMK); if(uPg[k].x>1.5) amb*=mix(1.,mix(.62,.92,uOpen),k==int(uTurn.x)?smoothstep(.35,.65,turnAt(p.x)):1.);
  o=vec4(gob(p,1.,k)*(1.-sh)/1.6,amb,0.,1.); }`;
// the same question asked of the windows and the room: how much of that light still gets past the things
const AMB_F = COMMON + SKYG + /* glsl */`uniform vec2 uT; out vec4 o; void main(){ vec2 uv=gl_FragCoord.xy*uT; vec2 s=uRes/uDpr; vec3 P=vec3((uv.x-.5)*s.x,-(uV+(1.-uv.y)*s.y),0.); float a=0.,t=1e-4; for(int j=0;j<4;j++){ float c=uSkD[j].z*uSkD[j].w; vec3 q=(uSkM[j]*vec4(P,1.)).xyz; float v=0.; for(int i=0;i<14;i++){ float r=sqrt((float(i)+.5)/14.),g=float(i)*2.399963+float(j); v+=texture(uSky,vec3(q.xy+vec2(cos(g),sin(g))*r*.0135,q.z)); } a+=c*v/14.; t+=c; } o=vec4(a/t,a/t,0.,1.); }`;
// and once more without haste, one sun and four sky directions at a time, for the picture at rest
const ACCW_F = COMMON + SKYG + /* glsl */`uniform mat4 uSM; uniform highp sampler2DShadow uSMap; uniform vec2 uT; out vec4 o; void main(){ vec2 uv=gl_FragCoord.xy*uT; vec2 s=uRes/uDpr; vec2 p=vec2(uv.x*s.x,uV+(1.-uv.y)*s.y); vec3 P=vec3(p.x-s.x*.5,-p.y,0.); int k=band(p.y); vec3 q=(uSM*vec4(P,1.)).xyz*.5+.5; float sun=texture(uSMap,q); float a=0.,t=1e-4; for(int j=0;j<4;j++){ float c=uSkD[j].z*uSkD[j].w; a+=c*texture(uSky,(uSkM[j]*vec4(P,1.)).xyz); t+=c; } float amb=mix(1.,a/t,AMK); if(uPg[k].x>1.5) amb*=mix(1.,mix(.62,.92,uOpen),k==int(uTurn.x)?smoothstep(.35,.65,turnAt(p.x)):1.); o=vec4(gob(p,1.,k)*sun/1.6,amb,0.,1.); }`;
const ENV_F = /* glsl */`precision highp float; uniform sampler2D tM; uniform vec2 uT; uniform vec3 uG; out vec4 o; void main(){ o=vec4((exp2(texture(tM,gl_FragCoord.xy*uT).rgb*14.5-9.)-.00195)*uG,1.); }`;
const GAUS_F = /* glsl */`precision highp float; uniform sampler2D tM; uniform vec2 uT,uDir; out vec4 o; void main(){ vec2 uv=gl_FragCoord.xy*uT; vec2 s=vec2(0.); float w=0.; for(int i=-7;i<=7;i++){ float k=exp(-float(i*i)/22.); s+=texture(tM,uv+uDir*uT*float(i)).rg*k; w+=k; } o=vec4(s/w,0.,1.); }`;
// first a true average of every 8 x 8 block, so a thread is never missed, wherever it hangs
const BOX_F = /* glsl */`precision highp float; uniform sampler2D tM; uniform vec2 uT; out vec4 o; void main(){ vec2 s=vec2(0.); for(int i=0;i<4;i++) for(int j=0;j<4;j++) s+=texture(tM,(gl_FragCoord.xy+(vec2(i,j)-1.5)*.25)*uT).rg; o=vec4(s/16.,0.,1.); }`;
const COMP_F = /* glsl */`precision highp float; uniform sampler2D tM,tN; uniform vec2 uT,uT2; uniform float uW; out vec4 o; void main(){ o=texture(tM,gl_FragCoord.xy*uT); if(uW>0.) o=mix(o,texture(tN,gl_FragCoord.xy*uT2),uW); }`, COPY_F = /* glsl */`precision highp float; uniform sampler2D tM; uniform vec2 uT; out vec4 o; void main(){ o=texture(tM,gl_FragCoord.xy*uT); }`;

const SV = new T.Vector3(), SX = new T.Vector3(), SY = new T.Vector3(), Y1 = new T.Vector3(0, 1, 0), M4 = new T.Matrix4(), TL = 1024, NS = 48;
const sunAxes = () => { SX.crossVectors(Y1, SUN).normalize(); SY.crossVectors(SUN, SX).normalize(); }, ss = (a, b, x) => { const t = Math.min(1, Math.max(0, (x - a) / (b - a))); return t * t * (3 - 2 * t); }; sunAxes();
export class Stage {
  constructor(canvas) {
    this.r = new T.WebGLRenderer({ canvas, antialias: false, alpha: false, depth: false, stencil: false, powerPreference: 'high-performance', preserveDrawingBuffer: false });
    this.r.autoClear = false; this.r.outputColorSpace = T.LinearSRGBColorSpace; this.r.toneMapping = T.NoToneMapping; this.r.shadowMap.enabled = false; this.r.info.autoReset = false;
    this.scene = new T.Scene(); this.scene.matrixWorldAutoUpdate = true; this.cam = new T.PerspectiveCamera(24, 1.8, 100, 6000); this.cam.updateProjectionMatrix = () => { }; this.sunCam = new T.OrthographicCamera(-1, 1, 1, -1, 1, 3600); this.ex = this.ey = 0;
    this.casters = new Set(); this.fs = new T.Mesh(new T.PlaneGeometry(2, 2), null); this.fs.frustumCulled = false; this.fsS = new T.Scene(); this.fsS.add(this.fs); this.fsC = new T.Camera();
    const raw = (f, u, o = {}) => new T.ShaderMaterial({ glslVersion: T.GLSL3, vertexShader: FSV, fragmentShader: f, uniforms: u, depthTest: false, depthWrite: false, toneMapped: false, ...o }), v2 = () => ({ value: new T.Vector2() }), tx = () => ({ value: null });
    this.mWall = raw(WALL, U); this.mAmb = raw(AMB_F, { ...U, uT: v2() }); this.mAccW = raw(ACCW_F, { ...U, uT: v2() }, { transparent: true, blending: T.CustomBlending, blendSrc: T.ConstantAlphaFactor, blendDst: T.OneMinusConstantAlphaFactor, blendEquation: T.AddEquation });
    this.mBlur = raw(LIGHT_F, { ...U, tM: tx(), uT: v2(), uZ: { value: 640 } }); this.mGaus = raw(GAUS_F, { tM: tx(), uT: v2(), uDir: v2() }); this.mBox = raw(BOX_F, { tM: tx(), uT: v2() }); this.mCopy = raw(COPY_F, { tM: tx(), uT: v2() });
    this.mAcc = raw(COPY_F, { tM: tx(), uT: v2() }, { transparent: true, blending: T.CustomBlending, blendSrc: T.ConstantAlphaFactor, blendDst: T.OneMinusConstantAlphaFactor, blendEquation: T.AddEquation });
    this.mComp = raw(COMP_F, { tM: tx(), tN: tx(), uT: v2(), uT2: v2(), uW: { value: 0 } }, { transparent: true, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor, blendEquation: T.AddEquation });
    const rt = o => new T.WebGLRenderTarget(4, 4, { depthBuffer: false, minFilter: T.LinearFilter, magFilter: T.LinearFilter, generateMipmaps: false, ...o }), hf = this.r.extensions.has('EXT_color_buffer_float') || this.r.extensions.has('EXT_color_buffer_half_float') ? { type: T.HalfFloatType } : {}; this.hf = hf; this.rt = rt;
    this.tMask = rt({ samples: 4, format: T.RGBAFormat, resolveDepthBuffer: false }); this.tSh = rt(hf); this.tA = rt(hf); this.tB = rt(hf); this.tQ = rt(hf); this.tP = rt(hf); this.tAcc = this.tHold = this.tShA = null; this.nAcc = 0; this.tObj = rt({ samples: 4, depthBuffer: true, resolveDepthBuffer: false });
    const deep = N => { const dt = new T.DepthTexture(N, N, T.UnsignedIntType); dt.compareFunction = T.LessEqualCompare; dt.minFilter = dt.magFilter = T.LinearFilter; return new T.WebGLRenderTarget(N, N, { depthTexture: dt, depthBuffer: true, minFilter: T.NearestFilter, magFilter: T.NearestFilter }); };
    const N = this.SN = 3072; this.tSun = deep(N); U.uSMap.value = this.tSun.depthTexture; U.uSTx.value = 1 / N; this.tSky = deep(2 * TL); this.tSky.scissorTest = true; U.uSky.value = this.tSky.depthTexture; this.skM = 0; this.skV = 0;
    U.uSh.value = U.uShA.value = this.tSh.texture; U.uAo.value = this.tA.texture; U.uAmT.value = this.tQ.texture;
    this.sunLight = new T.DirectionalLight(0xffffff, 1); this.scene.add(this.sunLight); this.scene.add(this.sunLight.target); this.sun(SUN.x, SUN.y, SUN.z);
    this.texts = []; this.textS = new T.Scene(); this.lv = 0;
  }
  sun(x, y, z) { SUN.set(x, y, z).normalize(); sunAxes(); this.sunLight.position.copy(SUN).multiplyScalar(1000); }
  // the real room behind the viewer, photographed once in Blender: a sharp copy for wet paint, a filtered one for everything else
  async env(url) {
    const im = await createImageBitmap(await (await fetch(url)).blob(), { imageOrientation: 'flipY', colorSpaceConversion: 'none', premultiplyAlpha: 'none' }), t = new T.Texture(im); t.minFilter = t.magFilter = T.LinearFilter; t.generateMipmaps = false; t.colorSpace = T.NoColorSpace; t.needsUpdate = true;
    const m = new T.WebGLRenderTarget(im.width, im.height, { depthBuffer: false, type: T.HalfFloatType, minFilter: T.LinearMipmapLinearFilter, magFilter: T.LinearFilter, generateMipmaps: true, wrapS: T.RepeatWrapping }); const e = new T.ShaderMaterial({ glslVersion: T.GLSL3, vertexShader: FSV, fragmentShader: ENV_F, uniforms: { tM: { value: t }, uT: { value: new T.Vector2(1 / im.width, 1 / im.height) }, uG: { value: new T.Vector3(...SKY.g) } }, depthTest: false, depthWrite: false }); this.pass(e, m); this.r.setRenderTarget(null); t.dispose(); e.dispose(); im.close();
    m.texture.mapping = T.EquirectangularReflectionMapping; U.uEnvT.value = m.texture; const p = new T.PMREMGenerator(this.r), x = p.fromEquirectangular(m.texture).texture; this.scene.environment = x; return x;
  }
  resize(w, h, dpr) {
    this.w = w; this.h = h; this.dpr = dpr; this.r.setPixelRatio(dpr); this.r.setSize(w, h, false); const W = Math.round(w * dpr), H = Math.round(h * dpr); U.uRes.value.set(W, H); U.uDpr.value = dpr; this.D = h * 2.3; U.uD.value = this.D;
    const sd = this.sd = Math.min(1, dpr), S = [Math.round(w * sd), Math.round(h * sd)], F = this.shF = [Math.round(w * Math.min(1.25, dpr)), Math.round(h * Math.min(1.25, dpr))], E = [Math.ceil(w / 8), Math.ceil(h / 8)], Q = [Math.ceil(w / 4), Math.ceil(h / 4)]; this.tMask.setSize(...S); this.tSh.setSize(...S); this.tA.setSize(...E); this.tB.setSize(...E); this.tQ.setSize(...Q); this.tP.setSize(...Q); this.cw = W; this.ch = H; this.fit(); if (this.tAcc) { this.tFull.setSize(W, H); this.tAcc.setSize(W, H); this.tHold.setSize(W, H); this.tShA.setSize(...F); } this.nAcc = 0; this.skM = 0; this.dirty = true;
  }
  // the moving picture is drawn a touch smaller than the screen, and smaller still while the graphics card is shared with something else
  fit() { const k = [.92, .78, .66][this.lv || 0]; this.tObj.setSize(Math.round(this.cw * k), Math.round(this.ch * k)); }
  cast(o) { o.traverse(m => { if (m.isMesh) this.casters.add(m); }); }
  uncast(o) { o.traverse(m => this.casters.delete(m)); }
  pass(mat, target) { this.fs.material = mat; this.r.setRenderTarget(target); this.r.render(this.fsS, this.fsC); }
  prof(n) { const P = this.P; if (!P) return; const gl = this.r.getContext(); if (P.cur) { gl.endQuery(P.x.TIME_ELAPSED_EXT); P.cur = null; } if (n) { const q = gl.createQuery(); gl.beginQuery(P.x.TIME_ELAPSED_EXT, q); P.cur = q; P.w.push([n, q]); } else { P.w = P.w.filter(([k, q]) => { if (!gl.getQueryParameter(q, gl.QUERY_RESULT_AVAILABLE)) return true; (P.r[k] = P.r[k] || []).push(gl.getQueryParameter(q, gl.QUERY_RESULT) / 1e6); gl.deleteQuery(q); return false; }); } }
  // get one scene ready off stage, a small piece at a time, so nothing has to be compiled or uploaded while the page moves
  async prep(root) {
    const ms = []; root.traverse(o => { if (o.isMesh) ms.push(o); }); const P = []; for (const k of [0, 1, 2]) { const M = ms.map(m => m.material); ms.forEach(m => { if (k) m.material = this.casters.has(m) ? m.userData[k > 1 ? 'maskMat' : 'depthMat'] || this[(m.isInstancedMesh ? 'i' : '') + (k > 1 ? 'maskMat' : 'depthMat')] : m.material; }); const v = root.visible; root.visible = true; P.push(this.r.compileAsync(root, this.cam, this.scene)); ms.forEach((m, i) => { m.material = M[i]; }); root.visible = v; }
    return Promise.all(P).catch(() => 0);
  }
  prepPage() { for (const t of [this.tSun, this.tSky, this.tObj, this.tMask, this.tSh, this.tA, this.tB, this.tQ, this.tP]) { this.r.setRenderTarget(t); this.r.clear(); } this.r.setRenderTarget(null); const P = [this.mWall, this.mBlur, this.mBox, this.mGaus, this.mAmb, this.mComp, this.mAccW, this.mAcc, this.mCopy].map(m => { this.fs.material = m; return this.r.compileAsync(this.fsS, this.fsC); }); if (this.textS.children.length) P.push(this.r.compileAsync(this.textS, this.fsC)); return Promise.all(P).catch(() => 0); }
  // a small stand-in for each target the scenes are drawn to: the driver builds a pipeline per target format, and that must not happen on the way
  async warm(root, rest, still) {
    const r = this.r, ms = [], tx = new Set(), sm = this.tW = this.tW || [{ samples: 4, depthBuffer: true, resolveDepthBuffer: false }, { samples: 4, format: T.RGBAFormat, resolveDepthBuffer: false }, { depthBuffer: true }].map(o => { const t = this.rt(o); t.setSize(8, 8); return t; }), [tw, tm, t1] = sm; root.traverse(o => { if (o.isMesh) { ms.push(o); for (const k in o.material) { const t = o.material[k]; if (t && t.isTexture) tx.add(t); } for (const t of o.material.userData.tx || []) tx.add(t); } });
    const LG = window.__lg, T0 = () => performance.now(), nt = (k, t) => LG && LG.push([k, Math.round(performance.now() - t)]);
    if (!still) for (const t of tx) { const q = T0(); r.initTexture(t); nt('tex ' + (t.image?.width || 0), q); await rest(); }
    const one = (m, mat, geo, cam, target) => { const M = m.material, G = m.geometry, fc = m.frustumCulled, up = []; for (let p = m.parent; p && p !== root; p = p.parent) { up.push([p, p.visible]); p.visible = true; } m.frustumCulled = false; const V = ms.map(o => o.visible), gv = root.visible, others = this.scene.children.filter(o => o !== root && o.visible && !o.isLight); for (const o of others) o.visible = false; root.visible = true; for (const o of ms) o.visible = o === m; m.material = mat || M; if (geo) m.geometry = geo; r.setRenderTarget(target); r.render(this.scene, cam); m.material = M; m.geometry = G; m.frustumCulled = fc; for (const [p, v] of up) p.visible = v; ms.forEach((o, i) => { o.visible = V[i]; }); root.visible = gv; for (const o of others) o.visible = true; r.setRenderTarget(null); };
    if (still) { for (const m of ms) { one(m, null, null, this.cam, t1); await rest(); } return; }
    const mats = m => { const u = m.userData, i = m.isInstancedMesh ? 'i' : ''; return this.casters.has(m) ? [u.depthMat || this[i + 'depthMat'], u.maskMat || this[i + 'maskMat']] : []; };
    { const q = T0(); await this.prep(root); nt('compile', q); await rest(); }
    for (const m of ms) { let q = T0(); one(m, null, null, this.cam, tw); nt('mesh ' + (m.parent.name || '') + ' ' + (m.material.userData.key || ''), q); await rest(); const [d, k] = mats(m); if (d) { q = T0(); one(m, d, m.userData.lod, this.sunCam, this.tSun); one(m, k, m.userData.lod, this.cam, tm); nt('shade ' + (m.parent.name || '') + ' ' + (m.material.userData.key || ''), q); await rest(); } }
  }
  async warmText(rest) { for (const m of this.textS.children.slice()) { const t = m.material.uniforms.uMask.value; if (m.parent) this.r.initTexture(t); await rest(); } }
  // a busy graphics card: moving things are drawn a little coarser until it is free again; the still picture is always drawn in full
  pace(ms, moving) {
    const P = this.pc = this.pc || { b: 1e9, e: 0, n: 0, q: [], wait: 0 }; if (ms > 60 || ms < 3) { P.n = 0; return; }
    if (!moving) { P.n = 0; P.q.push(ms); if (P.q.length > 21) { P.q.sort((a, b) => a - b); P.b = Math.min(P.b * 1.02, Math.max(4, P.q[8])); P.q = []; } return; }
    P.e = P.n++ ? P.e + (ms - P.e) * .07 : ms; P.wait--; if (P.n < 24 || P.wait > 0) return; const b = P.b < 1e8 ? P.b : 16.7;
    if (P.e > Math.max(b * 1.32, 10) && this.lv < 2) { this.lv++; this.fit(); P.wait = 30; } else if (P.e < b * 1.07 && this.lv > 0) { this.lv--; this.fit(); P.wait = P.drop && performance.now() - P.drop < 9000 ? 1800 : 420; P.drop = performance.now(); }
  }
  // the page is a window onto the wall: the wall and its lettering stay put for every eye, what hangs in front shifts with the viewer
  eye(v, jx = 0, jy = 0) { const c = this.cam, n = 60, k = n / this.D, w = this.w / 2, h = this.h / 2, px = jx * this.w / this.cw, py = jy * this.h / this.ch, l = (-w - this.ex + px) * k, t = (h - this.ey + py) * k; c.position.set(this.ex, -(v + h) + this.ey, this.D); c.projectionMatrix.makePerspective(l, l + this.w * k, t, t - this.h * k, n, this.D + 60); c.projectionMatrixInverse.copy(c.projectionMatrix).invert(); c.updateMatrixWorld(); U.uEye.value.set(this.ex, this.ey); }
  // when nothing moves, the picture is developed: forty-eight frames, each with its own shift, its own point of the sun and four other directions of the room's light
  still(v) {
    const r = this.r, n = this.nAcc; if (n >= NS) return false; const W = this.cw, H = this.ch;
    if (!this.tAcc) { this.tAcc = this.rt(this.hf); this.tAcc.setSize(W, H); this.tHold = this.rt({}); this.tHold.setSize(W, H); this.tFull = this.rt({ depthBuffer: true }); this.tFull.setSize(W, H); this.tShA = this.rt(this.hf); this.tShA.setSize(...this.shF); }
    if (!n) { const u = this.mCopy.uniforms; u.tM.value = this.tObj.texture; u.uT.value.set(1 / W, 1 / H); this.pass(this.mCopy, this.tHold); U.uShA.value = this.tShA.texture; }
    const hal = (i, b) => { let f = 1, o = 0; while (i > 0) { f /= b; o += f * (i % b); i = Math.floor(i / b); } return o; }, a = n * 2.39996, q = Math.sqrt((n * 19 % NS + .5) / NS) * .021; this.sunJ = [Math.cos(a) * q, Math.sin(a) * q]; this.things(v, false, hal(n + 1, 2) - .5, hal(n + 1, 3) - .5); this.sunJ = null;
    const avg = (m, tex, w, h, t) => { const p = m.uniforms; if (tex) p.tM.value = tex; p.uT.value.set(1 / w, 1 / h); m.blendAlpha = 1 / (n + 1); m.blending = n ? T.CustomBlending : T.NoBlending; this.pass(m, t); }; avg(this.mAccW, null, this.tShA.width, this.tShA.height, this.tShA); avg(this.mAcc, this.tFull.texture, W, H, this.tAcc); this.nAcc++;
    if (this.nAcc > 5) { const k = ss(5, 22, this.nAcc); U.uShW.value = k; this.paint(k); } return this.nAcc < NS;
  }
  // when a hand or a glance sets things moving again, the developed picture gives way over a few frames instead of snapping
  render(v) { const same = v === this.v0 && this.tAcc; this.fd = same ? this.nAcc > 20 ? 8 : Math.max(0, (this.fd || 0) - 1) : 0; this.v0 = v; this.nAcc = 0; U.uShW.value = this.fd / 9; this.things(v, true); this.paint(-1, this.fd / 9); }
  tile(j, d, v) { // one direction of the room's light, seen as its own small shadow map
    const c = this.sunCam, t = this.tSky, x = (j & 1) * TL, y = (j >> 1) * TL, cy = -(v + this.h / 2); c.position.set(d[0] * 1800, cy + d[1] * 1800, 120 + d[2] * 1800); c.lookAt(0, cy, 120); c.updateMatrixWorld(); t.viewport.set(x, y, TL, TL); t.scissor.set(x, y, TL, TL); this.r.setRenderTarget(t); this.r.clear(); this.r.render(this.scene, c);
    U.uSkM.value[j].set(.25, 0, 0, .25 + (j & 1) * .5, 0, .25, 0, .25 + (j >> 1) * .5, 0, 0, .5, .5 - .0004, 0, 0, 0, 1).multiply(M4.multiplyMatrices(c.projectionMatrix, c.matrixWorldInverse)); U.uSkD.value[j].set(...d);
  }
  things(v, full, jx, jy) {
    const r = this.r, c = this.cam; r.info.reset(); U.uV.value = v; this.eye(v, jx, jy); this.scene.updateMatrixWorld();
    // sun depth map over the visible slab of space; for the still picture the sun is a disc, not a point
    const sc = this.sunCam, R = Math.hypot(this.w, this.h) * .56, J = this.sunJ, S = SV.copy(SUN); if (J) S.addScaledVector(SX, J[0]).addScaledVector(SY, J[1]).normalize(); sc.left = -R; sc.right = R; sc.top = R; sc.bottom = -R; const cy = -(v + this.h / 2); sc.updateProjectionMatrix();
    const list = []; for (const m of this.casters) { let o = m, vis = true; while (o) { if (!o.visible) { vis = false; break; } o = o.parent; } if (vis) list.push(m); }
    const swap = key => { for (const m of list) { const u = m.userData; u._m = m.material; u._g = m.geometry; if (u.lod) m.geometry = u.lod; m.material = u[key] || (m.isInstancedMesh ? this['i' + key] : this[key]) || m.material; } }, back = () => { for (const m of list) { m.material = m.userData._m; m.geometry = m.userData._g; } };
    const hidden = [], gh = list.filter(m => m.userData.ghost), veil = v => { for (const m of gh) m.visible = v; }; this.scene.traverse(o => { if (o.isMesh && o.visible && !this.casters.has(o)) { hidden.push(o); o.visible = false; } });
    this.prof('sky'); r.setClearColor(0xffffff, 1); swap('depthMat'); veil(false);
    if (full) { const all = this.skM !== 1 || Math.abs(v - this.skV) > 140, t = this.odd = ((this.odd || 0) + 1) % 4; for (const j of all ? [0, 1, 2, 3] : this.lv ? [t] : t & 1 ? [0, 2] : [1, 3]) this.tile(j, SKY.k[j], v); this.skM = 1; this.skV = v; U.uSkP.value.set(.0052, 4, 2.6, 0); }
    else { for (let j = 0; j < 4; j++) this.tile(j, SKY.d[(this.nAcc * 4 + j) % 256], v); this.skM = 2; U.uSkP.value.set(0, 1, 2.2, 0); }
    veil(true); this.prof('sun'); sc.position.set(S.x * 1800, cy + S.y * 1800, 90 + S.z * 1800); sc.lookAt(0, cy, 90); sc.updateMatrixWorld(); U.uSM.value.multiplyMatrices(sc.projectionMatrix, sc.matrixWorldInverse); r.setRenderTarget(this.tSun); r.clear(); r.render(this.scene, sc); back();
    if (full) {
      this.prof('mask'); r.setClearColor(0x000000, 0); swap('maskMat'); r.setRenderTarget(this.tMask); r.clear(); r.render(this.scene, c); back(); veil(false);
      this.prof('gaus'); const T8 = [1 / this.tA.width, 1 / this.tA.height], bx = this.mBox.uniforms, g = this.mGaus.uniforms; bx.uT.value.set(...T8); bx.tM.value = this.tMask.texture; this.pass(this.mBox, this.tA); g.uT.value.set(...T8);
      const gs = (x, y, a, b) => { g.tM.value = a.texture; g.uDir.value.set(x, y); this.pass(this.mGaus, b); }; gs(1, 0, this.tA, this.tB); gs(0, 1, this.tB, this.tA); gs(.9, .5, this.tA, this.tB); gs(-.5, .9, this.tB, this.tA);
      this.mAmb.uniforms.uT.value.set(1 / this.tQ.width, 1 / this.tQ.height); this.pass(this.mAmb, this.tQ); g.uT.value.set(1 / this.tQ.width, 1 / this.tQ.height); gs(1, 0, this.tQ, this.tP); gs(0, 1, this.tP, this.tQ);
      this.prof('blur'); const b = this.mBlur.uniforms; b.tM.value = this.tMask.texture; b.uT.value.set(1 / this.tMask.width, 1 / this.tMask.height); this.pass(this.mBlur, this.tSh);
    }
    veil(false); for (const o of hidden) o.visible = true; this.prof('obj'); const t = full ? this.tObj : this.tFull; r.setClearColor(0x000000, 0); r.setRenderTarget(t); r.clear(); r.render(this.scene, c); veil(true); this.tri = r.info.render.triangles;
  }
  paint(k, old = 0) { // wall, painted letters, then the things: as they were just drawn, or the developed picture melting in
    const r = this.r; this.prof('wall'); this.pass(this.mWall, null); this.prof('text'); r.setRenderTarget(null); if (this.textS.children.length) r.render(this.textS, this.fsC);
    this.prof('comp'); const t = k < 0 ? this.tObj : this.tHold, W = this.cw, H = this.ch, p = this.mComp.uniforms; p.tM.value = t.texture; p.uW.value = k < 0 ? old : k; p.uT2.value.set(1 / W, 1 / H); p.uT.value.set(1 / W, 1 / H); if (this.tAcc) p.tN.value = this.tAcc.texture; this.pass(this.mComp, null); this.prof(null);
  }
  textMat(tex, ink, ink2, box, lit) { return new T.ShaderMaterial({ glslVersion: T.GLSL3, vertexShader: TEXT_V, fragmentShader: TEXT_F, uniforms: { ...U, uMask: { value: tex }, uInk: { value: lin(ink) }, uInk2: { value: lin(ink2 || ink) }, uAl: { value: 1 }, uLit: { value: lit || 0 }, uBox: { value: box } }, depthTest: false, depthWrite: false, transparent: true, blending: T.CustomBlending, blendSrc: T.OneFactor, blendDst: T.OneMinusSrcAlphaFactor, toneMapped: false }); }
}

// ---- materials of things ----
const VH = `out vec3 vWP; flat out int vK; flat out vec3 vPc;\nuniform vec4 uPc[${MAXP}]; uniform vec2 uRes; uniform float uDpr;\n`, VB = `{ vec4 wp4=vec4(transformed,1.);\n#ifdef USE_INSTANCING\n wp4=instanceMatrix*wp4;\n#endif\n vWP=(modelMatrix*wp4).xyz; vK=0; for(int i=1;i<${MAXP};i++) if(-vWP.y>=uPc[i].w) vK=i; vPc=uPc[vK].rgb; }`;
const FH = COMMON + /* glsl */`in vec3 vWP; flat in int vK; flat in vec3 vPc; uniform mat4 uSM; uniform highp sampler2DShadow uSMap; uniform float uSTx; uniform float uEnvK; uniform float uFlr; uniform vec3 uEnvG; uniform highp sampler2DShadow uSky; uniform mat4 uSkM[4]; uniform vec4 uSkD[4]; uniform vec4 uSkP;
const vec2 PK[4]=vec2[4](vec2(0.),vec2(.86,.30),vec2(-.69,.60),vec2(-.17,-.90));
const vec2 PT[6]=vec2[6](vec2(.0,.42),vec2(-.72,-.18),vec2(.70,-.30),vec2(-.42,.80),vec2(.62,.66),vec2(-.10,-.92));
float sunSee(vec3 w,vec3 n){ vec3 q=w+n*1.6; vec3 c=(uSM*vec4(q,1.)).xyz*.5+.5; float v=0.; for(int i=0;i<STAP;i++) v+=texture(uSMap,vec3(c.xy+PT[i]*2.2*uSTx,c.z-.00045)); v/=float(STAP); if(v<.004) return 0.; vec2 h=w.xy-uSun.xy/uSun.z*w.z; return v*min(gob(vec2(h.x+uRes.x/uDpr*.5,-h.y),1.,vK),1.3); }
// what part of the window and room light reaches this point past everything else that hangs here
float skySee(vec3 w,vec3 n){ float s=.14,t=.14; int N=min(int(uSkP.y),KTAP); for(int j=0;j<4;j++){ float c=dot(n,uSkD[j].xyz)*uSkD[j].w; if(c<.02) continue; vec3 q=(uSkM[j]*vec4(w+n*uSkP.z+uSkD[j].xyz*1.2,1.)).xyz; float v=0.; for(int i=0;i<N;i++) v+=texture(uSky,vec3(q.xy+PK[i]*uSkP.x,q.z)); s+=c*v/float(N); t+=c; } return s/t; }
vec3 wallGlow(){ return vPc*(uSunC*.60+uAmb*.86); }
`;
const LB = T.ShaderChunk.lights_fragment_begin.replace('getDirectionalLightInfo( directionalLight, directLight );', `getDirectionalLightInfo( directionalLight, directLight ); { vec3 nW=inverseTransformDirection(geometryNormal,viewMatrix); directLight.color=uSunC/uSun.z*3.14159*sunSee(vWP,nW)*.98; }`);
const LM = T.ShaderChunk.lights_fragment_maps + /* glsl */`
{ vec3 nW=inverseTransformDirection(geometryNormal,viewMatrix); float so=skySee(vWP,nW); float k=smoothstep(.45,-.9,nW.z); vec3 wg=wallGlow(); vec3 A=clamp(material.diffuseColor,0.,1.), mb=max(vec3(so),((so*(2.0404*A-.3324)+(-4.7951*A+.6417))*so+(2.7552*A+.6903))*so); irradiance=mix(irradiance*uEnvK*uEnvG*mb,wg*3.14159*.86*mix(1.,so,.45),k); float hF=vWP.y-uFlr, nF=hF>-2.?exp(-max(hF,0.)/(150.*uS)):0.; const vec3 oak=vec3(.40,.262,.150); irradiance=mix(irradiance,oak*2.6*so,nF*smoothstep(.15,-.85,nW.y)*.92);
  vec3 rW=inverseTransformDirection(reflect(-geometryViewDir,geometryNormal),viewMatrix); float f=smoothstep(.04,-.10,rW.z), fF=nF*smoothstep(.02,-.22,rW.y); vec3 wr=mix(wg,oak*.82,fF); float sp=clamp(pow(clamp(dot(geometryNormal,geometryViewDir),0.,1.)+so,exp2(-16.*material.roughness-1.))-1.+so,0.,1.); sp=mix(1.,sp,.8); vec3 eg=uEnvK*uEnvG*sp; { float lu=max(dot(radiance,vec3(.3,.6,.1)),1e-3); radiance*=pow(min(lu/.52,1.6),.55*(1.-material.roughness*.8)); }
#ifdef USE_CLEARCOAT
 { float lu=max(dot(clearcoatRadiance,vec3(.3,.6,.1)),1e-3); clearcoatRadiance*=pow(min(lu/.52,1.6),.5); }
#endif
 radiance=mix(mix(radiance*eg*mix(1.,1.45,metalnessFactor),oak*.82,fF),wr,f*(1.-.35*material.roughness));
#ifdef USE_CLEARCOAT
  clearcoatRadiance=mix(mix(clearcoatRadiance*eg,oak*.82,fF),wr,f);
#endif
}`;
export function dress(m, o = {}) { // hook a standard material into the wall's light
  m.toneMapped = false; m.userData.key = o.key; m.userData.tx = Object.values(o.uniforms || {}).map(u => u.value).filter(v => v && v.isTexture); m.userData.envK = m.userData.envK || { value: o.env ?? 1 };
  m.onBeforeCompile = s => {
    for (const k of ['uV', 'uRes', 'uDpr', 'uD', 'uSun', 'uSunC', 'uAmb', 'uPc', 'uPg', 'uPl', 'uSM', 'uSMap', 'uSTx', 'uOpen', 'uS', 'uFlr', 'uSlope', 'uEye', 'uPour', 'uRoll', 'uTurn', 'uEnvG', 'uSky', 'uSkM', 'uSkD', 'uSkP']) s.uniforms[k] = U[k]; s.uniforms.uEnvK = m.userData.envK; if (o.uniforms) Object.assign(s.uniforms, o.uniforms);
    s.vertexShader = VH + (o.vh || '') + '\n' + s.vertexShader.replace('#include <begin_vertex>', '#include <begin_vertex>\n' + (o.vb || '')).replace('#include <beginnormal_vertex>', '#include <beginnormal_vertex>\n' + (o.vn || '')).replace('#include <project_vertex>', '#include <project_vertex>\n' + VB);
    s.fragmentShader = (o.lite ? '#define STAP 2\n#define KTAP 2\n' : '#define STAP 6\n#define KTAP 4\n') + FH + (o.fh || '') + '\n' + s.fragmentShader.replace('#include <lights_fragment_begin>', LB).replace('#include <lights_fragment_maps>', LM).replace('#include <opaque_fragment>', (o.fo || '') + '\n#include <opaque_fragment>\n gl_FragColor.rgb=toOut(gl_FragColor.rgb);').replace('#include <map_fragment>', '#include <map_fragment>\n' + (o.fc || '')).replace('#include <roughnessmap_fragment>', '#include <roughnessmap_fragment>\n' + (o.fr || '')).replace('#include <metalnessmap_fragment>', '#include <metalnessmap_fragment>\n' + (o.fm || '')).replace('#include <normal_fragment_maps>', '#include <normal_fragment_maps>\n' + (o.fn || ''));
    s.fragmentShader = s.fragmentShader.replace('#include <tonemapping_fragment>', '').replace('#include <colorspace_fragment>', '');
  };
  m.customProgramCacheKey = () => (o.key || 'dm') + (o.vb ? 1 : 0) + (o.fc ? 1 : 0) + (o.fr ? 1 : 0) + (o.fo ? 1 : 0) + (o.fn ? 1 : 0) + (o.lite ? 'l' : ''); return m;
}
// shadow passes: depth from the sun, and a flattened silhouette on the wall that remembers its height
export function shadowMats(o = {}) {
  const body = `\n#include <begin_vertex>\n${o.vb || ''}\n vec4 w=vec4(transformed,1.);\n#ifdef USE_INSTANCING\n w=instanceMatrix*w;\n#endif\n w=modelMatrix*w;`;
  const side = T.DoubleSide, un = { uSun: U.uSun, ...(o.uniforms || {}) };
  const depthMat = new T.ShaderMaterial({ uniforms: un, side, vertexShader: (o.vh || '') + `\nvoid main(){ vec3 objectNormal=normal; ${o.vn || ''} ${body} gl_Position=projectionMatrix*viewMatrix*w; }`, fragmentShader: `void main(){ gl_FragColor=vec4(1.); }` });
  const maskMat = new T.ShaderMaterial({ uniforms: un, side, depthTest: false, depthWrite: false, transparent: true, blending: T.CustomBlending, blendEquation: T.MaxEquation, blendSrc: T.OneFactor, blendDst: T.OneFactor, vertexShader: (o.vh || '') + `\nuniform vec3 uSun; varying float vZ; void main(){ vec3 objectNormal=normal; ${o.vn || ''} ${body} vZ=w.z; w.xy-=uSun.xy/uSun.z*w.z; w.z=0.; gl_Position=projectionMatrix*viewMatrix*w; }`, fragmentShader: `varying float vZ; void main(){ gl_FragColor=vec4(1.,clamp(vZ/640.,0.,1.),0.,1.); }` });
  return { depthMat, maskMat };
}
