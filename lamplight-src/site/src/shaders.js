export const CH=.82;                    // height of one picture cell with the name under it, width is 1
// what the lamp throws: three columns that roll, a picture and its name, or a headline
export const THROW=`
uniform highp sampler2DArray tArt; uniform highp sampler2DArray tHead; uniform sampler2D tName; uniform sampler2D tCage;
uniform vec3 uL; uniform float uA,uTurn; uniform vec3 uC; uniform vec2 uN; uniform float uW; uniform vec3 uS,uVel; uniform ivec4 uI0,uI1,uI2; uniform float uLeak,uPic,uGate; uniform vec3 uAvg;
const float CH=${CH.toFixed(4)};
vec3 lin(vec3 c){ return pow(max(c,0.),vec3(2.2)); }
int idAt(int c,int j){ j=clamp(j,0,3); return c==0?uI0[j]:c==1?uI1[j]:uI2[j]; }
vec3 cell(int id,float x,float y,float lod){           // x across the whole picture, y from the top of the cell
  if(id>=8) return id==10?vec3(0.):lin(textureLod(tHead,vec3(x,y,float(id-8)),lod+1.).rgb);
  float yp=y*CH/.66667; if(yp<1.){ vec3 a=lin(textureLod(tArt,vec3(x,yp,float(id)),lod).rgb); float l=dot(a,vec3(.2126,.7152,.0722)); a=max(mix(vec3(l),a,1.32),0.); return a*(.42+.78*smoothstep(0.,.75,l)); }
  float yn=(y*CH-.700)/.092; if(yn<0.||yn>1.) return vec3(0.);
  return lin(textureLod(tName,vec2(x,(float(id)+yn)/12.),max(0.,lod+.1)).rgb); }
vec3 column(int c,float x,float y,float lod){          // y 0..1 over the gate
  float S=uS[c],v=uVel[c],b=floor(S); vec3 s=vec3(0.); int n=abs(v)>.004?7:1; for(int i=0;i<n;i++){ float w=y-S+(n>1?(float(i)+.5)/float(n)-.5:0.)*v; float k=-floor(w); s+=cell(idAt(c,int(k-b)+1),x,fract(w),lod+(n>1?1.:0.)); } return s/float(n); }
// light through the gate for a direction q seen from the lamp; a: how much of the gate covers the point
vec3 gate(vec3 q0,out float a){ float c=cos(uA),s=sin(uA); vec3 q=vec3(c*q0.x+s*q0.y,-s*q0.x+c*q0.y,q0.z); float dn=dot(q.xy,uN); vec2 r=vec2(uN.y,-uN.x); float k=dot(uC.xy-uL.xy,uN)/max(dn,1e-4);
  vec3 h=uL+q*k; vec2 uv=vec2(dot(h.xy-uC.xy,r)/uW+.5,(uC.z-h.z)/(uW*CH)+.5); vec2 fw=max(fwidth(uv),1e-5); float lod=clamp(log2(max(fw.x*960.,1e-3)),0.,6.);
  vec2 e=min(uv,vec2(1.,uGate)-uv); a=0.; if(dn<=0.02||e.x<-.02||e.y<-.02) return vec3(0.); a=smoothstep(-.0028,.0028,e.x)*smoothstep(-.0034,.0034,e.y);
  float x3=clamp(uv.x,0.,.99999)*3.; int col=int(x3); float g=abs(fract(x3)-.5); int near=idAt(col,1); float bar=(near>=8||fract(uv.y-uS[col])*CH>.672||(col==0&&fract(x3)<.5)||(col==2&&fract(x3)>.5))?1.:smoothstep(.5,.490,g);
  return a<=0.?vec3(0.):column(col,uv.x,clamp(uv.y,.0004,.9996),lod)*a*bar; }
float cage(vec3 q0){ float c=cos(uTurn),s=sin(uTurn); vec3 q=normalize(vec3(c*q0.x+s*q0.y,-s*q0.x+c*q0.y,q0.z)); return textureLod(tCage,vec2(atan(q.x,q.y)*.15915494+.5,.5-asin(clamp(q.z,-1.,1.))*.31830989),0.).r; }
`;
export const PLATE_V=`
layout(location=0) in vec4 aP; uniform vec4 uKey[3]; uniform vec3 uH; uniform mat4 uVP; uniform float uPush; out vec2 vUV; out vec4 vW;
void main(){ vUV=aP.xy; vec3 c=vec3((aP.x*2.-1.)*uH.x,(1.-aP.y*2.)*uH.y,-1.); float iz=aP.z*uH.z; vec3 d=vec3(dot(uKey[0].xyz,c),dot(uKey[1].xyz,c),dot(uKey[2].xyz,c)),p=vec3(uKey[0].w,uKey[1].w,uKey[2].w); vW=vec4(d+p*iz,iz); gl_Position=uVP*vW; gl_Position.z+=.12*iz*uPush; }`;
export const PLATE_F=`
in vec2 vUV; in vec4 vW; out vec4 o; uniform sampler2D tPrac,tAmb,tWd,tWi,tWin; uniform vec2 dPrac,dAmb,dWd,dWi,dWin; uniform vec4 uKey[3]; uniform vec4 uK; uniform vec4 uWave; uniform float uWin[8]; uniform float uHasWin; uniform float uMotion; uniform vec4 uDim; uniform vec4 uZone; uniform vec3 uAmbT,uCam; uniform float uWetK,uCap; uniform vec4 uRoll;
${THROW}
// wet stones pick up the thrown picture: the ray bounced off the ground meets the wall, the picture is taken soft
vec3 below(vec3 P){ vec3 d=P-uCam; float k=dot(uC.xy-P.xy,uN)/max(dot(d.xy,uN),1e-3); if(k<=0.) return vec3(0.); vec3 h=vec3(P.xy+d.xy*k,-d.z*k+P.z)-uL; float c=cos(uA),s=sin(uA); h.xy=vec2(c*h.x+s*h.y,-s*h.x+c*h.y); vec2 r=vec2(uN.y,-uN.x); float dn=dot(h.xy,uN); if(dn<.1) return vec3(0.); h=uL+h*dot(uC.xy-uL.xy,uN)/dn; vec2 uv=vec2(dot(h.xy-uC.xy,r)/uW+.5,(uC.z-h.z)/(uW*CH)+.5); vec3 o=vec3(0.); for(int i=0;i<4;i++){ float y=uv.y-.05-float(i)*.16; vec2 q=vec2(clamp(uv.x,.02,.98),clamp(y,.02,uGate-.02)); float a=smoothstep(-.10,.06,min(uv.x,1.-uv.x))*smoothstep(-.16,.04,min(y,uGate-y)); if(a>0.){ float x3=q.x*3.,c0=floor(min(x3,2.99)),f=x3-c0,c1=clamp(f<.5?c0-1.:c0+1.,0.,2.),w=c1==c0?0.:.5*smoothstep(.30,0.,min(f,1.-f)); vec3 p=column(int(c0),q.x,q.y,5.); if(w>.01) p=mix(p,column(int(c1),q.x,q.y,5.),w); o+=p*a*.25; } } return o; }
// four blinds carry one word each, it rolls through the window like a strip in a slot
const float KW=262.;
vec3 dec(vec3 c,vec2 d){ return (exp2(c*d.y)-1.)/d.x; }
void main(){ vec3 P=vW.xyz/max(vW.w,1e-5); vec3 q=P-uL; float r=length(q.xy);
  vec3 c=dec(texture(tAmb,vUV).rgb,dAmb)*uK.x*uAmbT; vec3 pr=dec(texture(tPrac,vUV).rgb,dPrac)*uK.y;
  float on=max(1.-smoothstep(uWave.x-3.,uWave.x,r),smoothstep(uWave.y-3.,uWave.y,r)); float rq=(r-uWave.z)/3.2,ring=uWave.w*exp(-rq*rq); float zm=uZone.w*(1.-smoothstep(uZone.z-2.5,uZone.z,length(P.xy-uZone.xy))); on*=1.-zm; c*=1.-.34*zm; c+=pr*(on+ring);
  float fw=length(vec2(dFdx(P.z),dFdy(P.z))); if(uHasWin>.5){ vec3 w=dec(texture(tWin,vUV).rgb,dWin); float a=0.,b=1e-5; for(int i=0;i<8;i++){ vec3 m=vec3(-11.5,2.2+(float(i&3)-1.5)*2.14,i<4?5.47:2.15); vec3 e=(P-m)*vec3(.6,1.,.8); float g=exp(-dot(e,e)*2.6)+1e-6; a+=g*uWin[i]; b+=g; } if(uRoll.x<1.&&abs(P.x+11.68)<.30){ vec3 g=uCam+(P-uCam)*((-11.64-uCam.x)/(P.x-uCam.x)); float ky=(g.y+1.01)/2.14,kc=floor(ky+.5),dy=(ky-kc)*2.14; bool up=g.z>3.85; float v=(up?5.26:1.94)-g.z; if(kc>-.5&&kc<1.5&&abs(dy)<.70&&abs(v)<.775){ int n=(up?0:2)+int(kc+.5); float y=(v-uRoll[n]*1.35)*KW; if(abs(y)<70.) w*=1.-.95*textureLod(tName,vec2((230.+dy*KW)/1536.,(float(8+n)*142.+71.+y)/1704.),clamp(log2(max(KW*fw,1e-3)),0.,5.)).r; } } c+=w*a/b*uK.w; }
  vec3 wd=dec(texture(tWd,vUV).rgb,dWd),wi=dec(texture(tWi,vUV).rgb,dWi); float a=0.; vec3 g=vec3(0.); if(uPic>0.) g=gate(q,a)*uPic; float lk=cage(q)*uLeak*(1.-.42*zm); c+=uK.z*(wd*(g+uAvg*lk)+wi*uAvg*(uPic*.06+uLeak*.7*(1.-.42*zm))); if(uWetK>0.&&P.z<.2&&uPic>0.) c+=uK.z*wi*below(P)*uPic*uWetK*(P.z<.05?1.:.30);
  float w=1.; if(uMotion>.5){ vec3 kp=vec3(uKey[0].w,uKey[1].w,uKey[2].w); vec3 n=cross(dFdx(P),dFdy(P)); float gr=abs(dot(n,P-kp))/max(length(n)*length(P-kp),1e-9); w=max(smoothstep(.004,.016,gr),.002); vec2 e=min(vUV,1.-vUV); w*=smoothstep(0.,.02,min(e.x,e.y))+.001;
#ifdef CUT
 if(w<.25) discard;
#else
 float lb=max(c.r,max(c.g,c.b)); c*=mix(1.,uCap/max(lb,1e-4),(1.-smoothstep(0.,.25,w))*smoothstep(.09,.15,lb)); // a lamp stretched over a gap must not shine
#endif
 }
  vec2 kq=P.xy-vec2(-4.0416,-2.6314); float kx=dot(kq,vec2(-.80902,.58779)),ky=dot(kq,vec2(-.58779,-.80902)); if(abs(kx)<2.05&&ky>-.55&&ky<2.5&&P.z>.03&&P.z<4.6) w+=2.; o=vec4(c*uDim.x,w); }`;
export const MIX_F=`in vec2 v; out vec4 o; uniform sampler2D t0,t1; uniform float uT; void main(){ vec4 a=texture(t0,v),b=texture(t1,v); float ma=step(1.5,a.a),mb=step(1.5,b.a); a.a=(a.a-2.*ma)*(1.-uT); b.a=(b.a-2.*mb)*uT; float w=a.a+b.a; o=vec4((a.rgb*a.a+b.rgb*b.a)/max(w,1e-6),1.+2.*step(.5,(ma*a.a+mb*b.a)/max(w,1e-6))); }`;
export const COPY_F=`in vec2 v; out vec4 o; uniform sampler2D t0; uniform vec4 uR; void main(){ o=textureLod(t0,v,0.); }`;
export const DOWN_F=`in vec2 v; out vec4 o; uniform sampler2D t0; uniform float uTh; uniform vec2 uPx; void main(){ vec3 s=vec3(0.); float w=0.; for(int y=-1;y<=1;y++) for(int x=-1;x<=1;x++){ vec3 c=min(textureLod(t0,v+vec2(x,y)*uPx,0.).rgb,vec3(12.)); float k=(x==0?2.:1.)*(y==0?2.:1.); if(uTh>0.){ float l=max(c.r,max(c.g,c.b)); c*=smoothstep(uTh,uTh*3.,l); k*=1./(1.+l*.25); } s+=c*k; w+=k; } o=vec4(s/w,1.); }`;
export const UP_F=`in vec2 v; out vec4 o; uniform sampler2D t0,t1; uniform vec2 uPx; uniform float uG; void main(){ vec3 s=vec3(0.); for(int y=-1;y<=1;y++) for(int x=-1;x<=1;x++) s+=textureLod(t0,v+vec2(x,y)*uPx,0.).rgb*(x==0?2.:1.)*(y==0?2.:1.); o=vec4(textureLod(t1,v,0.).rgb+s/16.*uG,1.); }`;
export const AGX=`
const mat3 Ai=mat3(.856627153315983,.137318972929847,.11189821299995,.0951212405381588,.761241990602591,.0767994186031903,.0482516061458583,.101439036467562,.811302368396859);
const mat3 Ao=mat3(1.1271005818144368,-.1413297634984383,-.14132976349843826,-.11060664309660323,1.157823702216272,-.11060664309660294,-.016493938717834573,-.016493938717834257,1.2519364065950405);
const mat3 R1=mat3(.6274,.0691,.0164,.3293,.9195,.0880,.0433,.0113,.8956), R2=mat3(1.6605,-.1246,-.0182,-.5876,1.1329,-.1006,-.0728,-.0083,1.1187);
vec3 agx(vec3 c){ c=Ai*(R1*max(c,0.)); c=clamp((log2(max(c,1e-10))+12.47393)/16.500009,0.,1.); vec3 x2=c*c,x4=x2*x2; c=15.5*x4*x2-40.14*x4*c+31.96*x4-6.868*x2*c+.4298*x2+.1191*c-.00232; c=Ao*c; c=pow(max(c,0.),vec3(2.2)); c=clamp(R2*c,0.,1.); return mix(c*12.92,1.055*pow(max(c,1e-9),vec3(1./2.4))-.055,step(.0031308,c)); }`;
export const POST_F=`in vec2 v; out vec4 o; uniform sampler2D t0,tB; uniform vec4 uP; uniform float uTop,uTall,uCurve,uHdr; uniform vec2 uFv; uniform float uCut; uniform sampler2D tL; uniform vec4 uLr; ${AGX}
float h(vec2 p){ return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715)))); }
void main(){ vec3 c=textureLod(t0,v,0.).rgb+textureLod(tB,v,0.).rgb*uP.y; float l=dot(c,vec3(.2126,.7152,.0722)); c=max(mix(vec3(l),c,uP.z),0.); vec2 q=(v-.5)*uFv/vec2(.702,.3839); c*=1.-uP.w*dot(q,q)*1.6; c*=1.-.56*smoothstep(uTop,0.,(1.-v.y)*uFv.y/.3839); { float hb=smoothstep(uHdr*1.22,uHdr*.80,1.-v.y); c/=1.+hb*max(max(c.r,max(c.g,c.b))-.032,0.)*27.; } /* bright things step back behind the menu */ vec3 g=agx(c*uP.x); g=mix(g,g*g*(3.-2.*g),uCurve); g*=1.-uTall*.74*smoothstep(.64,.40,1.-v.y); g+=(h(gl_FragCoord.xy)-.5)/255.; float a=1.; if(uCut>.5){ a=step(1.5,textureLod(t0,v,0.).a); vec2 q2=(v-uLr.xy)/uLr.zw; if(all(greaterThan(q2,vec2(0.)))&&all(lessThan(q2,vec2(1.)))) a=max(a,textureLod(tL,q2,0.).a); } o=vec4(g*a,a); }`;
