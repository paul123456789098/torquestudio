// scenes lit live: every lamp was photographed on a layer of its own, here they are mixed again, moved around and written on
import {CAM,TONE} from './glsl.js';import {prog,use,tri,G,tex,fbo,onto,kill} from './gl.js';
const HEAD=CAM+TONE+`
in vec2 q;out vec4 o;uniform vec3 Cp;uniform mat3 Rp;uniform float tp,as,vig;uniform vec4 dk;uniform sampler2D depth,bloom;uniform float blk,bsp,vsc;
#define A0 .004
#define K0 11.873064
vec3 dec(vec3 y){return (exp2(y*K0)-1.)*A0;}
vec3 L(sampler2D s,vec2 uv){return dec(texture(s,uv).rgb);}vec3 Ll(sampler2D s,vec2 uv,float l){return dec(textureLod(s,uv,l).rgb);}
float dist(vec2 uv){float v=texture(depth,clamp(uv,vec2(.001),vec2(.999))).r;return v<.012?dk.y:dk.x/(v*v);}
// where a line of sight meets the photographed place. it walks from near to far and takes the first surface it really crosses; what the camera had not seen is lent by the far side of the edge.
// everything behind dk.w moves as one: lattice masts and rails with the sky between their bars have no distance of their own there
uniform float near;
float off_;float miss(vec3 d,float u,out float e){e=min(dist(seen(Co+d/u,Cp,Rp,tp,as)),dk.w*1.0001);return 1./u+off_-e;}
vec2 inplate(vec3 d,out float D){off_=dot(d,Co-Cp);float a=1./near,b=1./dk.w,e0,e,u0=a,f0=miss(d,a,e0),uF=a,eF=e0;D=-1.;
 if(dot(Co-Cp,Co-Cp)<1e-9){vec2 uv=seen(Co+d*40.,Cp,Rp,tp,as);D=dist(uv);return uv;}
 const int N=16;for(int i=1;i<=N;i++){float u=mix(a,b,float(i)/float(N)),f=miss(d,u,e);if(i==N)f=max(f,0.);if(e>=eF*.999){eF=max(e,eF);uF=u;}
  if(f0<0.&&f>=0.){float l=u0,h=u,fl=f0,fh=f,em;for(int j=0;j<6;j++){float m=.5*(l+h),fm=miss(d,m,em);if(fm<0.){l=m;fl=fm;}else{h=m;fh=fm;}}
   // a true surface has no gap in it wider than one step of the map. else the line went by behind an edge and goes on
   if(fh-fl<max(.035,.0110/sqrt(dk.x*h))/h||(i==N&&e>dk.w*.98)){D=1./mix(l,h,clamp(fl/(fl-fh-1e-6),0.,1.));break;}}f0=f;e0=e;u0=u;}
 if(D<0.)D=1./uF;vec2 uv=seen(Co+d*D,Cp,Rp,tp,as);float ee=dist(uv);if(ee>dk.w)D=ee;return uv;}
float vign(vec2 u){vec2 c=(u-.5)*vsc;return 1.-vig*pow(clamp(c.x*c.x*3.3+c.y*c.y,0.,1.),1.1)*1.5;}
vec4 out4(vec3 x,vec2 uv){x=x*exp2(ev)*vign(uv)+(bsp>.5?dec(texture(bloom,uv).rgb):texture(bloom,q).rgb)*blk;return vec4(grain(shade(look(print(x),q),q,0.),gl_FragCoord.xy),1.);}
vec4 raw4(vec3 y){return vec4(grain(shade(look(y,q),q,0.),gl_FragCoord.xy),1.);}
`;
// ------------------------------------------------------------ the stand that writes
export const RIM=`// the rim of the bowl is known to the centimetre: a line of sight either clears it and ends in the sky or lands on the stand
float rimAt(vec3 d){float t=(103.2-Co.y)/d.y,x=Co.x+d.x*t;if(abs(x)<=42.2)return t;vec2 o=vec2(Co.x-sign(x)*42.2,Co.y);float a=dot(d.xy,d.xy),b=dot(o,d.xy);return (-b+sqrt(max(b*b-a*(dot(o,o)-103.2*103.2),0.)))/a;}
`;
const STAND=HEAD+`
uniform sampler2D sC,sO,sM,mA,dA,kA,cell,st;uniform vec3 wS,wM,wD,wK;uniform float sky0,lodg,cl,time;
// three positions of a seat stacked in one picture
vec3 row3(sampler2D s,vec2 uv,float r){float h=1./3.;return L(s,vec2(uv.x,(r+clamp(uv.y,.0006,.9994))*h));}
vec3 tri3(sampler2D s,vec2 uv,float a){return a<.67?mix(row3(s,uv,0.),row3(s,uv,1.),a/.67):mix(row3(s,uv,1.),row3(s,uv,2.),(a-.67)/.33);}
// the size of a pixel is measured once for the whole picture: neighbours with an open and a folded seat would measure it wrong
vec2 gx,gy;vec3 Lg(sampler2D s,vec2 uv){return dec(textureGrad(s,uv,gx,gy).rgb);}
vec3 seat(vec2 uv,float a){vec3 r;if(a<=.002)return Lg(sC,uv);if(a>=.998)return Lg(sO,uv);if(a<.46)r=mix(Lg(sC,uv),row3(sM,uv,0.),a/.46);else if(a<.67)r=mix(row3(sM,uv,0.),row3(sM,uv,1.),(a-.46)/.21);else if(a<.84)r=mix(row3(sM,uv,1.),row3(sM,uv,2.),(a-.67)/.17);else r=mix(row3(sM,uv,2.),Lg(sO,uv),(a-.84)/.16);return r;}
${RIM}void main(){vec3 d=normalize(ray(q));float D=rimAt(d);vec3 E=Co+d*D;vec2 r=seen(vec3(E.xy,28.12),Cp,Rp,tp,as),uv;bool sky=E.z>28.12;
 /* the sky goes with the rim: nobody saw what is behind it */if(sky){uv=seen(E,Cp,Rp,tp,as);uv.y=min(uv.y,r.y-.0011);D=dk.y;}
 else{float e,lo=r.y+.0042;D=min(D,dk.z*1.6);uv=seen(Co+d*D,Cp,Rp,tp,as);for(int k=0;k<6;k++){e=dist(vec2(uv.x,max(uv.y,lo)));vec3 P=Cp+rayAt(uv,Rp,tp,as)*e;D=mix(D,length(P-Co),.85);uv=seen(Co+d*D,Cp,Rp,tp,as);}uv.y=max(uv.y,r.y+.0002);}
 uv=clamp(uv,vec2(.0004),vec2(.9996));gx=dFdx(uv);gy=dFdy(uv);{float m=2.6*vw.z/tp/px.x;if(length(gx)>m)gx=vec2(m*.4,0.);if(length(gy)>m)gy=vec2(0.,m*.4);}vec2 c=floor(texture(cell,uv).rg*255.+.5);float a=c.x>.5?clamp(texelFetch(st,ivec2(int(c.x)-1,int(c.y)-1),0).r,0.,1.):0.;
 vec3 x=vec3(0);if(wS.r+wS.b>.001){x+=seat(uv,a)*wS;
  // clouds go over the low sun: wide soft shades walk along the stand
  if(cl>.002&&D<dk.y*.9){vec3 P=Cp+rayAt(uv,Rp,tp,as)*D;float u=P.x*.040+P.y*.022-time*.13,v=P.y*.055-P.x*.013+time*.035,n=.5+.5*sin(u+1.6*sin(v*1.2+.6)+.8*sin(u*.53+v*.7+2.));n=smoothstep(.30,1.04,n);x*=mix(vec3(1),mix(vec3(1.17,1.06,.92),vec3(.50,.58,.75),n),cl);}}
 if(wM.g+wD.r+wK.b>.001){vec3 g=mix(Lg(sC,uv)/(Ll(sC,uv,lodg)+.004),Lg(sO,uv)/(Ll(sO,uv,lodg)+.004),step(.5,a));g=clamp(g,.35,2.4);float isky=step(D,dk.y*.9);g=mix(vec3(1),g,isky);
  if(wM.g>.001)x+=tri3(mA,uv,a)*g*wM;if(wD.r>.001)x+=tri3(dA,uv,a)*g*wD;if(wK.b>.0005)x+=tri3(kA,uv,a)*g*wK;}
 if(sky&&upr.x>0.){vec2 us=seen(E,Cp,Rp,tp,as);vec3 s;if(us.y<.05&&above(d,s)){vec3 y=print(x*exp2(ev)*vign(uv)+(bsp>.5?dec(texture(bloom,uv).rgb):vec3(0))*blk);o=raw4(mix(s,y,smoothstep(.004,.045,us.y)));return;}}
 o=out4(x,uv);}
`;
// ------------------------------------------------------------ the ground at night, masts and a spot in the hand
const GROUND=HEAD+`
uniform sampler2D fl,m0,m1,m2,m3,am,txt;uniform vec4 wm;uniform float wa,tk,spk,lodg,time;uniform vec3 sp;uniform vec4 tr;
vec3 up(sampler2D s,vec2 uv,vec3 g){return L(s,uv)*g;}
void main(){vec3 d=normalize(ray(q));float D;vec2 uv=inplate(d,D);
 // the field is flat to the millimetre, the map of distances is not: lines on it stay straight
 if(d.z<-.02){float Dg=-Co.z/d.z;if(abs(D-Dg)<.045*Dg){D=Dg;uv=seen(Co+d*D,Cp,Rp,tp,as);}}
 uv=clamp(uv,vec2(.0004),vec2(.9996));vec3 F=L(fl,uv);vec3 g=clamp(F/(Ll(fl,uv,lodg)+.003),.25,3.);float far=step(D,dk.y*.9);g=mix(vec3(1),g,far);
 vec3 x=L(am,uv)*wa+up(m0,uv,g)*wm.x+up(m1,uv,g)*wm.y+up(m2,uv,g)*wm.z+up(m3,uv,g)*wm.w;vec3 P=Cp+rayAt(uv,Rp,tp,as)*D;
 // the spot: a round beam from the roof
 vec3 S=vec3(0,-90,54);float c=dot(normalize(P-S),normalize(sp-S)),an=acos(clamp(c,-1.,1.));float sd=spk*(1.-smoothstep(.052,.074,an))*(1.+.35*exp(-an*an*900.))+spk*.035*exp(-an*14.);vec3 sx=F*sd*far*vec3(1.,.97,.90);x+=sx;
 // paint on the grass takes whatever light falls there
 vec2 t=(Co.xy+d.xy*(-Co.z/min(d.z,-.002))-tr.xy)/tr.zw;if(tk>0.&&P.z<.7&&far>.5){if(t.x>0.&&t.x<1.&&t.y>0.&&t.y<1.){float gF=dot(F,vec3(.3,.6,.1));float lo=dot(Ll(fl,uv,3.),vec3(.3,.6,.1));// the size of a pixel on the grass is worked out, not measured: some cards measure it wrong along the edge of the words
  vec3 r_=ray(q);vec2 gx_=-Co.z*(Ro[0].xy*r_.z-r_.xy*Ro[0].z)/(r_.z*r_.z)*2.*vw.z/px.x/tr.zw,gy_=-Co.z*(Ro[1].xy*r_.z-r_.xy*Ro[1].z)/(r_.z*r_.z)*2.*vw.w/px.y/tr.zw;float k=textureGrad(txt,vec2(t.x,1.-t.y),vec2(gx_.x,-gx_.y),vec2(gy_.x,-gy_.y)).r*step(.006,t.x);float n=gF/(lo+.01);k*=clamp(1.25-abs(n-1.)*.55,.45,1.)*tk;vec3 E=x/max(F,vec3(.05,.10,.018));float e=dot(E,vec3(.34,.56,.10));vec3 pc=mix(vec3(e),E,.22)*vec3(4.7,4.65,4.35)*mix(.86,1.05,clamp(n-.5,0.,1.));x=mix(x,pc,k*.93);}}
 // damp air of the evening. over the town it swallows the far lights, so the ground runs into the sky without a line
 if(far<.5){vec3 hz=vec3(.0235,.0205,.0225)*wa;float e=d.z;if(e<-.0005){float s=(Co.z+30.)/-e;x=mix(hz,x*vec3(1.25,1.15,1.05),exp(-s/2600.));}else x=mix(x,hz,exp(-e*7.)*.96);}
 // every lit mast fills the air around it: what a line of sight gathers from a lamp on its way to the grass
 {vec3 air=vec3(0);for(int i=0;i<4;i++){float w=i==0?wm.x:i==1?wm.y:i==2?wm.z:wm.w;if(w<.004)continue;vec3 S_=vec3(i==0||i==1?90.:-90.,i==0||i==2?90.:-90.,48.6)-Co;float b=dot(S_,d),h=sqrt(max(dot(S_,S_)-b*b,1.)),D_=min(D,520.);air+=w*(i==0||i==2?1.:.16)*pow((atan((D_-b)/h)+atan(b/h))/h*9.,1.35)/9.;}
  x+=air*vec3(1.,.955,.87)*(.34+.08*sin(P.x*.03+time*.05)*sin(P.y*.021-time*.04));}
 // the two far masts look into the lens: a core, a star of the iris and a shaft of lit air towards the grass
 for(int i=0;i<2;i++){float w=i==0?wm.x:wm.z;if(w<.01)continue;vec3 l=(vec3(i==0?90.:-90.,90.,48.6)-Co)*Ro;vec2 m=l.xy/-l.z,p=(vw.xy+(q*2.-1.)*vw.zw)-m;float r=length(p)/vw.z;vec2 t=normalize(vec2(i==0?-.62:.62,-1.));float al=dot(p,t)/vw.z,ac=abs(dot(p,vec2(-t.y,t.x)))/vw.z;float sh=smoothstep(0.,.05,al)*exp(-al*1.7)*exp(-pow(ac/(.030+al*.40),2.)),a=atan(p.y,p.x),st=pow(abs(cos(a*4.+.35)),90.)*exp(-r*27.)*.60+pow(abs(cos(a*4.+1.25)),160.)*exp(-r*17.)*.16;x+=w*vec3(1.,.955,.87)*(.42*exp(-r*30.)+st+.050*sh);}
 // a night game is a hard picture: deep shade, bright grass
 x=max(x,0.);{float l=dot(x,vec3(.3,.59,.11));x=max(mix(vec3(l),x,1.16),0.)*pow(max(l,1e-4)/.13,.24);}
 o=out4(x,uv);}
`;
// ------------------------------------------------------------ boards and the big screen: a blank lamp, the picture on it is ours
const LED=HEAD+`
uniform sampler2D am,ld,pic,avg;uniform vec3 wa;uniform float wl,full,pit,gap,run,cw,n,mode,lodk;uniform vec4 pl;uniform vec3 O,U,V;uniform vec2 dim;uniform vec4 qa,qb;uniform float glw,soft_,dead;
// how far a point of the picture is from the lit field
float away(vec2 p){vec2 v[4];v[0]=qa.xy;v[1]=qa.zw;v[2]=qb.xy;v[3]=qb.zw;float d=dot(p-v[0],p-v[0]),s=1.;for(int i=0,j=3;i<4;j=i,i++){vec2 e=v[j]-v[i],w=p-v[i];vec2 b=w-e*clamp(dot(w,e)/dot(e,e),0.,1.);d=min(d,dot(b,b));bvec3 c=bvec3(p.y>=v[i].y,p.y<v[j].y,e.x*w.y>e.y*w.x);if(all(c)||all(not(c)))s*=-1.;}return s*sqrt(d);}
vec4 content(vec2 m,float lod){ // metres along the board and up
 if(mode<.5){float s=(m.x+run)/cw,i=floor(s);vec2 u=vec2(s-i,1.-m.y/dim.y);i=mod(i,n);vec2 c=vec2(mod(i,4.),floor(i/4.));vec2 e=vec2(clamp(u.x,.004,.996),clamp(u.y,.01,.99));return textureLod(pic,(c+e)/4.,lod);}
 return textureLod(pic,vec2(m.x/dim.x,1.-m.y/dim.y),lod);}
void main(){vec3 d=normalize(ray(q));float D;vec2 uv=clamp(inplate(d,D),vec2(.0004),vec2(.9996));vec3 x=L(am,uv)*wa;vec3 l=L(ld,uv);float on=smoothstep(.62,.93,l.g/full);
 vec3 N=cross(U,V);float t=dot(O-Co,N)/dot(d,N);vec3 P=Co+d*t-O;vec2 m=vec2(dot(P,U),dot(P,V));
 vec2 mx=vec2(length(vec2(dFdx(m.x),dFdy(m.x))),length(vec2(dFdx(m.y),dFdy(m.y))));float foot=max(mx.x,mx.y);
 vec3 c;{float led=pit;float k=mode>.5?smoothstep(.62,.28,foot/led):smoothstep(.44,.17,foot/led);vec2 g=m/led,ci=(floor(g)+.5)*led;float lod=max(0.,log2(foot*lodk));vec3 a=content(clamp(m,vec2(-1e4,.0),vec2(1e4,dim.y)),lod).rgb;vec3 b=content(clamp(ci,vec2(-1e4,.0),vec2(1e4,dim.y)),max(0.,log2(led*lodk))).rgb;vec2 f=fract(g)-.5;float r=length(f);/* a lit board fills the gaps between its lamps with its own glow */float dot_=mix(1.,smoothstep(.47,.27,r)*2.02+.10,.46);c=mix(a,b*dot_,k*soft_);float se=0.;if(gap>0.){vec2 w=abs(fract(m/gap+.5)-.5)*gap;float e=min(w.x,w.y);se=(1.-smoothstep(.006,.006+foot*1.2,e))*min(1.,.012/foot);}c*=1.-.30*se;}
 vec3 sp=texture(avg,vec2(mode<.5?fract((dot(Cp+rayAt(uv,Rp,tp,as)*D-O,U)+run)/(cw*n)):.5,.5)).rgb;
 {/* the boards go out one after another */float n_=floor(m.x/cw);if(mode<.5)c*=smoothstep(dead+.5,dead-.5,n_*cw);}x+=mix(l*sp,c*c*full*1.0,on)*wl;vec2 sc=vec2(vw.z,vw.z);float aw=max(0.,away((vw.xy+(q*2.-1.)*vw.zw)/vw.z));x+=glw*(mode<.5?vec3(.96,.98,1.):sp)*(.26*exp(-aw*70.)+.05*exp(-aw*14.)+.010*exp(-aw*3.5))*(1.-on*.9);o=out4(x,uv);}
`;
// ------------------------------------------------------------ one head of lamps against the first light
const LAMPS=HEAD+`
uniform sampler2D am,on;uniform vec3 lp[45];uniform vec3 wa;uniform float wl;
void main(){vec3 d=normalize(ray(q));float D;vec2 uv=clamp(inplate(d,D),vec2(.0004),vec2(.9996));float b=1e9,s=0.,b2=1e9,s2=0.;for(int i=0;i<45;i++){vec2 e=(uv-lp[i].xy)*vec2(as,1.);float r=dot(e,e);if(r<b){b2=b;s2=s;b=r;s=lp[i].z;}else if(r<b2){b2=r;s2=lp[i].z;}}
 float w=clamp(.5+(sqrt(b2)-sqrt(b))*22.,0.,1.);vec3 x=L(am,uv)*wa+L(on,uv)*mix(s2,s,w)*wl;o=out4(x,uv);}
`;
// light spilling over the lens: bright parts only, small, blurred twice
const GLOWL='in vec2 q;out vec4 o;uniform vec3 lp[45];uniform vec4 vm;uniform float as;void main(){vec2 u=vm.xy+q*vm.zw;vec3 c=vec3(0);for(int i=0;i<45;i++){if(lp[i].z<.004)continue;vec2 e=(u-vec2(lp[i].x,1.-lp[i].y))*vec2(as,1.);float r=dot(e,e);c+=lp[i].z*(vec3(1.,.90,.74)*(.75*exp(-r*2200.)+.150*exp(-r*260.)+.014*exp(-r*34.)+.0016*exp(-r*5.)));}o=vec4(c,1);}';
// a small still that stands in until the scene itself has arrived
const BLIT=TONE+'in vec2 q;out vec4 o;uniform sampler2D pic;uniform vec4 uvr;void main(){vec2 u=uvr.xy+vec2(q.x,1.-q.y)*uvr.zw;o=vec4(grain(texture(pic,u).rgb,gl_FragCoord.xy),1.);}';
let P={};export const build=()=>{P={blit:prog(BLIT),stand:prog(STAND),ground:prog(GROUND),led:prog(LED),lamps:prog(LAMPS),glow:prog(GLOWL)};return P;};export const progs=()=>P;
// each way of drawing, tried once on a speck
export const heat=()=>['ground','led','lamps','stand','blit'].map(k=>()=>paint(k,{}));
export function paint(name,u){use(P[name],u);tri();}
