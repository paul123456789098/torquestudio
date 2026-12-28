export const COMMON=/*glsl*/`
precision highp float; precision highp sampler2D;
uniform vec3 uSun,uSunC,uUp,uHor,uGnd,uFog; uniform vec4 uFogP; uniform vec3 uEye; uniform mat4 uShM; uniform sampler2D uShT; uniform vec4 uShI; uniform vec2 uNoise; uniform float uPass; uniform vec4 uRes; uniform sampler2D uAoT;
float hash1(vec2 p){return fract(52.9829189*fract(dot(p,vec2(.06711056,.00583715))));}
float ign(vec2 p){return hash1(p+uNoise*vec2(5.588238,2.71828));}
vec3 sat(vec3 c){return clamp(c,0.,1.);}
// sky as a light: up, horizon and sea below
vec3 irr(vec3 n){float u=n.y*.5+.5;vec3 s=mix(uHor,uUp,smoothstep(.35,1.,u)*.85);return mix(uGnd,s,smoothstep(.12,.72,u));}
vec3 envSky(vec3 d,float r){float e=d.y;vec3 s=mix(uHor*1.04,uUp,pow(clamp(e,0.,1.),.55));float g=max(dot(normalize(vec3(d.x,max(d.y,0.)+1e-3,d.z)),uSun),0.);s+=uSunC*(pow(g,mix(420.,10.,r))*mix(2.4,.035,sqrt(r))+pow(g,4.)*.03);vec3 w=mix(uGnd*1.05,uHor*.9,exp(-abs(e)*4.));return mix(w,s,smoothstep(-.02-r*.55,.02+r*.55,e));}
vec2 vogel(int i,float n,float a){float r=sqrt((float(i)+.5)/n),t=float(i)*2.399963+a;return r*vec2(cos(t),sin(t));}
float sunVis(vec3 p,vec3 n){
  if(uShI.x<=0.)return 1.;
  float nl=dot(n,uSun); vec3 q=p+n*(.012+.03*(1.-clamp(nl,0.,1.)))+uSun*.006;
  vec4 c=uShM*vec4(q,1.); vec3 s=c.xyz*.5+.5; if(s.x<.002||s.y<.002||s.x>.998||s.y>.998||s.z>1.)return 1.;
  float a=ign(gl_FragCoord.xy)*6.2831853, zr=uShI.y, bz=0.,bn=0.; float srch=.17;
  int NB=uPass>.5?4:uShI.w>.5?6:9, NF=uPass>.5?6:uShI.w>.5?10:16;
  for(int i=0;i<NB;i++){vec2 o=vogel(i,float(NB),a)*srch*uShI.x;float d=texture(uShT,s.xy+o).r;if(d<s.z-.0004){bz+=d;bn+=1.;}}
  if(bn<.5)return 1.; float pen=clamp((s.z-bz/bn)*zr*uShI.z,.010,.34); float v=0.; a+=1.7;
  for(int i=0;i<NF;i++){vec2 o=vogel(i,float(NF),a)*pen*uShI.x;v+=step(s.z-.00045-pen*.0011,texture(uShT,s.xy+o).r);}
  return v/float(NF);}
vec3 fogged(vec3 c,vec3 p){float d=distance(p,uEye);float f=1.-exp(-max(d-uFogP.x,0.)*uFogP.y);return mix(c,uFog,f*uFogP.z);}
float D_GGX(float h,float a){float a2=a*a,d=h*h*(a2-1.)+1.;return a2/(3.14159265*d*d);}
float V_S(float l,float v,float a){float k=a*.5+.0625;return .25/((l*(1.-k)+k)*(v*(1.-k)+k));}
vec3 F_S(vec3 f,float u){return f+(1.-f)*pow(1.-u,5.);}
vec3 light(vec3 alb,vec3 f0,float rough,float metal,vec3 n,vec3 gn,vec3 p,float ao,float sh){
  vec3 v=normalize(uEye-p),h=normalize(v+uSun);float nl=dot(n,uSun),nv=max(dot(n,v),.03),nh=max(dot(n,h),0.),vh=max(dot(v,h),0.);
  float l=max(nl,0.)*smoothstep(-.04,.10,dot(gn,uSun)); vec3 F=F_S(f0,vh); float a=max(rough*rough,.02);
  vec3 dif=alb*(1.-metal);
  float retro=mix(1.,1.+.25*rough*pow(1.-nv,2.)*(1.-l),rough);           // coarse stone does not fall off like plastic
  vec3 o=uSunC*l*sh*(dif*retro*.3183+F*D_GGX(nh,a)*V_S(max(nl,.0),nv,a));
  vec3 r=reflect(-v,n); float so=clamp(pow(nv+ao,exp2(-16.*rough-1.))-1.+ao,0.,1.);
  vec4 ka=rough*vec4(-1.,-.0275,-.572,.022)+vec4(1.,.0425,1.04,-.04);float kb=min(ka.x*ka.x,exp2(-9.28*nv))*ka.x+ka.y;vec2 kc=vec2(-1.04,1.04)*kb+ka.zw;vec3 Fr=f0*kc.x+kc.y; // environment through a rough surface, checked against Cycles
  vec3 mb=max(vec3(ao),((dif*2.0404-.3324)*ao+(dif*-4.7951+.6417))*ao*ao+(dif*2.7552+.6903)*ao); // light bouncing inside the cavities keeps their colour
  o+=irr(n)*dif*mb+envSky(r,rough)*Fr*so; return clamp(o,0.,24.);}
`;
export const VERT=/*glsl*/`
precision highp float;
uniform vec3 uMin,uSize; uniform float uPass;
in vec4 aPos; in vec4 aNor;
#ifdef INST
in vec4 aIns;
out vec4 vIns;
#ifdef EINST
in vec4 aEa;
out vec4 vEa;
out vec2 vQ;
#endif
#endif
out vec3 vO,vN,vW,vNo; out vec3 vA;
vec3 oct(vec2 e){vec3 v=vec3(e,1.-abs(e.x)-abs(e.y));if(v.z<0.)v.xy=(1.-abs(v.yx))*vec2(v.x>=0.?1.:-1.,v.y>=0.?1.:-1.);return normalize(v);}
void main(){
  vec3 p=aPos.xyz*uSize+uMin; vO=p; vec3 n=oct(aNor.xy*2.-1.); vA=vec3(aNor.z,aNor.w,aPos.w); vNo=n;
  vec4 w=vec4(p*.01,1.);
  #ifdef USE_INSTANCING
  w=instanceMatrix*w; n=mat3(instanceMatrix)*n;
  #endif
  #ifdef INST
  vIns=vec4(aIns.xyz,0.); if(aIns.w>0.)vO.x*=aIns.w;
  #ifdef EINST
  vEa=aEa; vQ=aPos.xy;
  #endif
  #endif
  w=modelMatrix*w; vN=normalize(mat3(modelMatrix)*n); vW=w.xyz;
  if(uPass>.5&&uPass<1.5){vW.y=-vW.y;vN.y=-vN.y;} // the solids are mirrored for the water pass, light them where they really are
  gl_Position=projectionMatrix*viewMatrix*w;
}`;
export const DEPTH_FRAG=/*glsl*/`precision highp float; in vec3 vN; out vec4 o; void main(){o=vec4(normalize(mat3(viewMatrix)*vN)*.5+.5,1.);}`;
// one shader for every solid; KIND picks the surface
export const SOLID=COMMON+/*glsl*/`
in vec3 vO,vN,vW,vNo; in vec3 vA; out vec4 outC;
#ifdef INST
in vec4 vIns;
#endif
uniform sampler2D tA,tAn,tB,tBn,tV,uCau; uniform vec4 uCw; uniform vec4 uSeed,uTint,uWet,uV0; uniform float uTile,uGlow; uniform vec3 uSizeO;
#ifdef ENGRAVE
uniform sampler2D tE; uniform vec4 uER; uniform vec4 uEI; uniform vec3 uEC; uniform vec4 uEA; uniform float uInk;
#ifdef EINST
in vec4 vEa;
in vec2 vQ;
#endif
#endif
#ifdef PHOTO
uniform sampler2D tP; uniform vec4 uPR; uniform vec4 uPK;
#endif
void axes(vec3 g,out vec3 U,out vec3 V,out int ax){
  vec3 w=pow(abs(g),vec3(10.));w/=w.x+w.y+w.z;float r=ign(gl_FragCoord.yx+7.3);
  if(r<w.x){ax=0;U=vec3(0,0,g.x>0.?-1.:1.);V=vec3(0,1,0);}else if(r<w.x+w.y){ax=1;U=vec3(1,0,0);V=vec3(0,0,g.y>0.?-1.:1.);}else{ax=2;U=vec3(g.z>0.?1.:-1.,0,0);V=vec3(0,1,0);}}
void main(){
  if(uPass>.5&&uPass<1.5&&vW.y<-.02)discard;
  vec3 gn=normalize(vN),go=normalize(vNo); vec4 seed=vec4(uSeed.xyz,1.); 
  #ifdef INST
  seed+=vIns;
  #endif
  vec3 U,V;int ax;axes(go,U,V,ax); vec3 pp=vO+seed.xyz*400.; vec2 uv=vec2(dot(pp,U),dot(pp,V))/uTile;
  float ao=vA.x,edge=vA.y,raw=vA.z; vec3 c,t; float rough,metal=0.;
  #if KIND==0 // limestone, sawn and broken
    float m=smoothstep(.35,.65,raw+(ign(gl_FragCoord.xy+3.1)-.5)*.3);
    if(m>.5){c=texture(tB,uv).rgb;t=texture(tBn,uv).xyz*2.-1.;t.xy*=1.15;rough=.92;}
    else{c=texture(tA,uv).rgb;t=texture(tAn,uv).xyz*2.-1.;rough=.80;
      #ifdef VERM
      if(ax==2&&go.z>.9){vec2 q=vO.xy;vec2 e=min(q-uV0.xy,uV0.zw-q);float wob=(texture(tA,uv*.6).r-.8)*9.;float k=min(e.x,e.y)+wob;float vm=smoothstep(0.,2.2,k);
        if(k>-1.){vec2 vu=q/200.+seed.xy;vec4 vv=texture(tV,vu);vec3 vt=vv.xyz*2.-1.;vt.z=sqrt(max(1.-dot(vt.xy,vt.xy),.05));float hh=vv.z;
          vec3 Lp=vec3(uSun.x,uSun.y,max(uSun.z,.15));float sh=1.;for(int i=1;i<=7;i++){float s=float(i)*.0115;float hs=texture(tV,vu+normalize(Lp.xy)*s).z;sh=min(sh,1.-smoothstep(.02,.16,hs-(hh+s*Lp.z/length(Lp.xy)*22.)));}
          t=normalize(mix(t,vec3(t.xy*.6+vt.xy*1.15,vt.z),vm));ao*=mix(1.,mix(.62,1.,smoothstep(.12,.72,hh)),vm);c*=mix(vec3(1.),mix(vec3(.90,.85,.78),vec3(1.03),smoothstep(.1,.8,hh)),vm);seed.w=mix(1.,sh,vm);}else seed.w=1.;}
      else seed.w=1.;
      #endif
    }
    #ifndef VERM
    seed.w=1.;
    #endif
    if(m>.5)seed.w=1.;
    c*=c; // stored near sqrt
    float mac=texture(tA,uv*.173+.31).g; c*=mix(vec3(1.05,1.02,.97),vec3(.95,.97,1.),smoothstep(.72,.9,mac));
    c=mix(c,c*1.10+.012,smoothstep(.12,.45,edge+(texture(tB,uv*1.3).g-.6)*.3)*(1.-m)*.75);
    c*=mix(vec3(.66,.56,.44),vec3(1.),smoothstep(.12,.72,ao));
    #ifdef INST
    c*=mix(vec3(.86,.83,.79),vec3(1.05,1.04,1.02),fract(vIns.x*7.31+vIns.y*3.17));
    #endif
  #elif KIND==1 // the coin: honed blue quartzite, bruised pale along the arrises
    {vec2 au=vec2(dot(vO,U),dot(vO,V))/280.+.5+(ax==2?vec2(0.):vec2(.37,.21))+uSeed.xy*uSeed.w;
    #ifdef INST
    au+=vIns.xy;
    #endif
    c=texture(tA,au).rgb;t=texture(tAn,au).xyz*2.-1.;c=pow(c,vec3(2.75));
    float g2=texture(tB,uv*1.7+.4).r; float br=smoothstep(.27,.50,edge+(g2-.60)*.85); vec3 ca=texture(tV,uv).rgb*0.+vec3(.70,.79,.90);
    c=mix(c,ca*(.50+.55*g2),br*.72); rough=mix(.40+.10*g2,.78,br); t.xy=mix(t.xy,t.xy+(texture(tBn,uv*1.7).xy*2.-1.)*.8,br); c*=mix(vec3(.55,.60,.70),vec3(1.),smoothstep(.1,.7,ao)); seed.w=1.;}
  #elif KIND==2 // painted timber
    vec2 tu=ax==0?vec2(vO.y,vO.z)/90.+.3:vec2(vO.x+seed.x*400.,ax==1?vO.z:vO.y)/uTile;
    if(ax==0){float r=length(vO.yz+vec2(26.,9.));c=vec3(.30,.20,.12)*(1.+.18*sin(r*1.9+2.*texture(tB,tu*.4).r*6.))*(.7+.5*texture(tB,tu).r);t=vec3((texture(tB,tu*2.).rg-.6)*.6,1.);rough=.88;c=mix(c,vec3(.56,.155,.035),.55);}
    else{vec4 k=texture(tA,tu);c=k.rgb*k.rgb;t=texture(tAn,tu).xyz*2.-1.;rough=mix(.40,.85,smoothstep(.45,.2,k.r-k.b));}
    float we=smoothstep(.20,.55,edge+(texture(tB,vO.xy/160.).r-.6)*.6); c=mix(c,vec3(.30,.19,.115)*(.7+.6*texture(tB,vO.xy/60.).r),we*.85);rough=mix(rough,.86,we);c*=mix(.6,1.,smoothstep(.1,.7,ao));seed.w=1.;
  #elif KIND==3 // gilding on stone
    {vec2 gu=uv*uTile/200.;vec4 k=texture(tA,gu);c=k.rgb*k.rgb;t=texture(tAn,gu).xyz*2.-1.;float mt=smoothstep(.10,.22,k.r-k.b);float e2=smoothstep(.34,.56,edge+(texture(tB,uv).r-.6)*1.1);
     vec3 st=texture(tV,uv).rgb;st*=st;metal=mt*(1.-e2);c=mix(st*.92,c*1.12,metal);rough=mix(.86,.34+.16*texture(tB,uv*2.).r,metal);t.xy*=mix(1.,.50,metal);c*=mix(.55,1.,smoothstep(.1,.7,ao));seed.w=1.;}
  #elif KIND==4 // polished pale marble for screens
    c=vec3(.86,.85,.83)*(.96+.05*texture(tA,uv*.5).g);t=vec3(0,0,1);rough=.45;seed.w=1.;
  #endif
  #ifdef ENGRAVE
  {
    #ifdef EINST
    vec2 q=vQ;
    #else
    vec2 q=(vO.xy-uER.xy)/(uER.zw-uER.xy);
    #endif
    if(go.z>.8&&all(greaterThan(q,vec2(0.)))&&all(lessThan(q,vec2(1.)))){
    #ifdef EINST
    q=vEa.xy+vQ*vEa.zw;
    #else
    q=uEA.xy+q*uEA.zw;
    #endif
    vec2 px=uEI.xy;float h0=texture(tE,q).r,hx=texture(tE,q+vec2(px.x,0.)).r-texture(tE,q-vec2(px.x,0.)).r,hy=texture(tE,q+vec2(0.,px.y)).r-texture(tE,q-vec2(0.,px.y)).r;
    t.xy=t.xy*(1.-h0*.35)+vec2(hx,hy)*uEI.z;t=normalize(t);
    vec2 sd=normalize(uSun.xy)*px;float sh=1.;for(int i=1;i<=6;i++){float hs=texture(tE,q+sd*float(i)*1.6).r;sh=min(sh,1.-smoothstep(.12,.6,(h0-hs)-float(i)*.10));}seed.w*=sh;
    float ink=uEI.w;
    #ifdef ORDER
    ink*=smoothstep(0.,.05,uInk-texture(tE,q).g);
    #endif
    float ins=smoothstep(.35,.8,h0);c=mix(c,mix(c*.80,uEC,ink),ins);ao*=mix(1.,.82,ins);}}
  #endif
  c*=uTint.rgb;
  t.z=max(t.z,.2); vec3 no=normalize(go*t.z+U*t.x+V*t.y);
  // rotate the object normal into the world with the interpolated frame
  vec3 n; {vec3 a=go,b=gn; vec3 v=cross(a,b);float k=1./(1.+max(dot(a,b),-.999)); n=no*dot(a,b)+cross(v,no)+v*dot(v,no)*k;} n=normalize(n);
  // water line: dark and shiny below, drying upward
  float wl=uWet.x+(texture(tB,vec2(vO.x+vO.z,vO.y)/330.).g-.6)*uWet.y; float wet=smoothstep(uWet.y*.28,-.02,vW.y-wl)*uWet.z; c=mix(c,c*c*vec3(.92,.98,1.)*.95+c*.16,wet*.85); rough=mix(rough,.22,wet*.8);
  #ifdef PHOTO
  {vec2 q=(vO.xy-uPR.xy)/(uPR.zw-uPR.xy); if(go.z>.8&&all(greaterThan(q,vec2(0.)))&&all(lessThan(q,vec2(1.)))){vec3 ph=texture(tP,q*uPK.xy+uPK.zw).rgb;c=pow(ph,vec3(2.2))*vec3(.78,.85,.97);rough=.6;n=gn;metal=0.;}}
  #endif
  float sao=uPass>.5?1.:texture(uAoT,gl_FragCoord.xy*uRes.zw).r; ao*=sao; float sh=sunVis(vW,gn)*seed.w; vec3 f0=mix(vec3(.04),c,metal);
  vec3 o=light(c,f0,rough,metal,n,gn,vW,ao,sh)+c*uGlow;
  // light thrown up by the sea
  {float hgt=max(vW.y,0.);vec3 rs=vec3(uSun.x,-uSun.y,uSun.z);float ln=max(dot(n,rs),0.)*exp(-hgt*.62)*smoothstep(-.02,.10,vW.y);if(ln>.004){vec2 cp=(vW.xz-rs.xz/max(-rs.y,.12)*hgt*.35);vec2 cq=vec2(cp.x+vW.y*.25,cp.y*.6+vW.y*.9);float k1=texture(uCau,cq*.42+uCw.xy*3.).r,k2=texture(uCau,cq.yx*.33-uCw.yx*2.3+.4).r;o+=c*uSunC*ln*(.10+min(k1,k2)*1.9+k1*k2*1.6)*.30*mix(.55,1.,ao);}} o=fogged(o,vW); outC=vec4(o,1.);
}`;
export const SKY=COMMON+/*glsl*/`
in vec2 vUv; out vec4 outC; uniform sampler2D tC,tCl; uniform vec4 uSky; uniform vec3 uCl,uClS,uZen; uniform float uFlip; uniform vec4 uGeo,uSkA,uSkB; uniform float uSkM;
vec4 cq(vec2 c,vec2 dx,vec2 dy){return vec4(textureGrad(tC,c,dx,dy).r,textureGrad(tCl,c,dx,dy).rg,0.);}
vec2 clouds(vec4 k,float up){vec2 c=vec2((vUv.x-.5)*uGeo.z/1512.*k.z+.5+k.x+uSky.x,max(up,0.)/k.y),dx=dFdx(c),dy=dFdy(c); float n=floor(c.y/.8),w=c.y-.8*n; vec4 q=cq(vec2(c.x+.37*n,w),dx,dy); // a tall window gets another flight of clouds above the first
  if(n>0.&&w<.2){vec4 t=cq(vec2(c.x+.37*(n-1.),w+.8),dx,dy);float a=t.x*smoothstep(.17,.02,w);q.yz=mix(q.yz,t.yz,a/max(a+q.x,.001));q.x=a+q.x*(1.-a);} return vec2(q.x,k.z>0.?q.y:q.z);}
void main(){
  float y=vUv.y; float h=uGeo.x; // horizon in uv, uGeo.y = design height, uGeo.z = design width
  if(uFlip>.5)y=2.*h-y; float up=(y-h)*uGeo.y; // design px above the horizon
  float e=clamp(up/560.,0.,1.3); vec3 s=mix(uHor,uUp,smoothstep(0.,.62,e)); s=mix(s,uZen,smoothstep(.45,1.15,e));
  vec2 k=uSkM<.004?clouds(uSkA,up):uSkM>.996?clouds(uSkB,up):mix(clouds(uSkA,up),clouds(uSkB,up),uSkM); float m=k.r*uSky.y; s=mix(s,mix(uClS,uCl,k.g),m);
  float g=max(1.-distance(vec2((vUv.x-.5)*uGeo.z,up),vec2(-900.,120.))/1500.,0.); s+=uSunC*g*g*uSky.z;
  if(up<0.)s=uHor; s=mix(s,uFog,uFogP.z*uFogP.w*exp(-max(up,0.)/260.)); outC=vec4(s,1.);
}`;
export const WATER=COMMON+/*glsl*/`
in vec3 vW; out vec4 outC; uniform sampler2D tR,tN,tS; uniform vec4 uWav; uniform vec4 uSimR; uniform vec3 uDeep,uShal; uniform vec2 uHz; uniform vec4 uRb[8]; uniform vec4 uRw[8]; uniform float uRs;
void main(){
  vec3 p=vW; float dist=distance(p,uEye); vec3 v=(uEye-p)/dist; vec2 q=p.xz;
  float f1=exp(-dist*.012),f2=exp(-dist*.045);
  vec2 n=(texture(tN,q*.021+uWav.xy).xy-.5)*.9*mix(.25,1.,f1)+(texture(tN,q.yx*.067+uWav.yx*1.7+.3).xy-.5)*.75*f1+(texture(tN,q*.23-uWav.xy*2.3).xy-.5)*.5*f2+(texture(tN,q.yx*vec2(.83,.71)+uWav.xy*4.1).xy-.5)*.62*exp(-dist*.055);
  n*=uWav.z;
  vec2 su=(q-uSimR.xy)/uSimR.zw; if(all(greaterThan(su,vec2(0.)))&&all(lessThan(su,vec2(1.)))){float e=1./512.;float a=texture(tS,su+vec2(e,0.)).r-texture(tS,su-vec2(e,0.)).r,b=texture(tS,su+vec2(0.,e)).r-texture(tS,su-vec2(0.,e)).r;vec2 ed=smoothstep(vec2(0.),vec2(.06),su)*smoothstep(vec2(0.),vec2(.06),1.-su);n+=vec2(-a,-b)*2.6*ed.x*ed.y;}
  for(int i=0;i<8;i++){float am=uRw[i].x; if(am<.002)continue; vec2 e=q-uRb[i].xy,k=max(abs(e)-uRb[i].zw,0.); float d=length(k); vec2 g=d>1e-3?k*sign(e)/d:vec2(0.); float fr=uRw[i].y; float w=sin(d*uRw[i].z-fr)*exp(-d*uRw[i].w)*smoothstep(fr/uRw[i].z+.3,fr/uRw[i].z-.5,d)*smoothstep(0.,.12,d); n+=g*w*am*mix(.35,1.,f1);}
  vec3 N=normalize(vec3(n.x,1.,n.y)); float nv=max(dot(N,v),.012); float F=.02+.98*pow(1.-nv,5.); 
  vec2 uv=gl_FragCoord.xy*uRes.zw; uv/=uRs; float d0=max(uHz.x-uv.y,.0); 
  vec2 of=vec2(n.x*.10,n.y*.34)*smoothstep(0.,.09,d0)*mix(.5,1.,smoothstep(0.,.35,d0)); 
  vec3 r=vec3(0.); float j=ign(gl_FragCoord.xy+1.7);
  for(int i=0;i<4;i++){float t=(float(i)+j)/4.-.5; r+=texture(tR,clamp(vec2(uv.x+of.x+t*.0025*d0*12.*uWav.z,min(uv.y+of.y+t*uWav.w*d0,uHz.x-.0015)),.001,.998)*uRs).rgb;} r*=.25;
  float sh=sunVis(p,vec3(0,1,0));
  vec3 body=mix(uDeep,uShal,clamp(.35+n.y*2.2+.25*f1,0.,1.))*(.62+.38*sh);
  F=mix(F,1.,smoothstep(20.,160.,dist)*.75); vec3 c=mix(body,r,clamp(F*1.06+.05,0.,1.));
  vec3 h=normalize(v+uSun); float s=pow(max(dot(N,h),0.),240.)*sh; c+=uSunC*s*.55*f1;
  outC=vec4(fogged(c,p),1.);
}`;
export const FINAL=/*glsl*/`precision highp float; in vec2 vUv; out vec4 o; uniform sampler2D tM,tBl; uniform vec4 uG; uniform vec3 uRs; 
vec3 agx(vec3 c){const mat3 A=mat3(.856627153315983,.137318972929847,.11189821299995,.0951212405381588,.761241990602591,.0767994186031903,.0482516061458583,.101439036467562,.811302368396859);c=A*max(c,1e-7);c=clamp((log2(c)+12.47393)/16.5,0.,1.);vec3 x2=c*c,x4=x2*x2;c=15.5*x4*x2-40.14*x4*c+31.96*x4-6.868*x2*c+.4298*x2+.1191*c-.00232;return c;}
vec3 agxi(vec3 c){const mat3 B=mat3(1.1271005818144368,-.1413297634984383,-.14132976349843826,-.11060664309660323,1.157823702216272,-.11060664309660294,-.016493938717834573,-.016493938717834257,1.2519364065950405);c=B*c;return pow(max(c,0.),vec3(2.2));}
vec3 neutral(vec3 c){const float S=.8-.04,d=.15;float x=min(c.r,min(c.g,c.b)),of=x<.08?x-6.25*x*x:.04;c-=of;float p=max(c.r,max(c.g,c.b));if(p<S)return c;float D=1.-S;float n=1.-D*D/(p+D-S);c*=n/p;float g=1.-1./(d*(p-n)+1.);return mix(c,vec3(n),g);}
void main(){vec3 c=texture(tM,min(vUv*uRs.x,vec2(uRs.x)-uRs.yz)).rgb+texture(tBl,vUv).rgb*uG.y;c*=uG.x;vec3 a=agxi(agx(c)),b=neutral(c);c=mix(b,a,uG.z);float l=dot(c,vec3(.2126,.7152,.0722));c=mix(vec3(l),c,uG.w);c=max(c,0.);c=mix(c*12.92,1.055*pow(c,vec3(1./2.4))-.055,step(.0031308,c));c+=(fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))-.5)/255.;o=vec4(c,1.);}`;

export const AO=/*glsl*/`precision highp float; precision highp sampler2D; in vec2 vUv; out vec4 o; uniform float uRs; uniform sampler2D tD,tNr; uniform mat4 uPi,uP; uniform vec4 uR; uniform vec2 uNoise;
vec3 vp(vec2 u){float d=texture(tD,clamp(u,0.,.999)*uRs).r; vec4 q=uPi*vec4(u*2.-1.,d*2.-1.,1.); return q.xyz/q.w;}
float ign(vec2 p){return fract(52.9829189*fract(dot(p+uNoise*5.588,vec2(.06711056,.00583715))));}
void main(){ float d0=texture(tD,vUv*uRs).r; if(d0>.99999){o=vec4(1.);return;} vec3 p=vp(vUv); 
  vec3 n=normalize(texture(tNr,vUv*uRs).xyz*2.-1.); if(dot(n,p)>0.)n=normalize(n-p*dot(n,p)/dot(p,p)*1.02);
  float R=.95; float pr=R*uP[1][1]/(-p.z)*.5; vec2 as=vec2(uR.y*uR.z,1.); float j=ign(gl_FragCoord.xy),j2=ign(gl_FragCoord.yx+17.); float occ=0.; const int S=3,N=6; vec3 v=normalize(-p);
  for(int s=0;s<S;s++){ float a=(float(s)+j)*3.14159265/float(S); vec2 dir=vec2(cos(a),sin(a)); vec3 dv=vec3(dir,0.),od=dv-dot(dv,v)*v,ax=cross(dv,v),pn=n-ax*dot(n,ax)/dot(ax,ax); float ln=length(pn)+1e-5; float sg=sign(dot(od,pn)); float gm=sg*acos(clamp(dot(pn,v)/ln,0.,1.)); vec2 h=vec2(cos(gm-1.5707963),cos(gm+1.5707963)); vec2 h0=h;
    for(int i=0;i<N;i++){ float q=(float(i)+j2)/float(N); q*=q; vec2 of=dir*as*(q*pr+uR.w*1.2); for(int k=0;k<2;k++){vec3 w=vp(vUv+(k==0?of:-of))-p; float ds=length(w); float c=dot(w/ds,v); float f=clamp(1.-(ds-R*.45)/(R*.55),0.,1.); if(k==0)h.y=max(h.y,mix(h0.y,c,f)); else h.x=max(h.x,mix(h0.x,c,f));} }
    float h1=-acos(clamp(h.x,-1.,1.)),h2=acos(clamp(h.y,-1.,1.)); h1=gm+max(h1-gm,-1.5707963);h2=gm+min(h2-gm,1.5707963); float sn=sin(gm); occ+=ln*.25*((cos(gm)+2.*h1*sn-cos(2.*h1-gm))+(cos(gm)+2.*h2*sn-cos(2.*h2-gm))); }
  o=vec4(clamp(occ/float(S),0.,1.),-p.z*.01,0.,1.);}`;
export const AOB=/*glsl*/`precision highp float; in vec2 vUv; out vec4 o; uniform sampler2D tA; uniform vec4 uR; uniform float uRs; void main(){vec2 c=texture(tA,vUv*uRs).rg; float s=0.,w=0.; for(int y=-2;y<2;y++)for(int x=-2;x<2;x++){vec2 a=texture(tA,min(vUv*uRs+(vec2(x,y)+.5)*uR.zw,vec2(uRs)-uR.zw)).rg; float k=exp(-abs(a.g-c.g)*160.); s+=a.r*k;w+=k;} o=vec4(w>.01?s/w:c.r,0.,0.,1.);}`;
export const BLO=/*glsl*/`precision highp float; in vec2 vUv; out vec4 o; uniform sampler2D tM; uniform vec4 uB; uniform float uRs; void main(){vec3 s=vec3(0.); if(uB.z>.5){for(int y=0;y<4;y++)for(int x=0;x<4;x++){vec3 c=texture(tM,min(vUv*uRs+(vec2(x,y)-1.5)*uB.xy,vec2(uRs)-uB.xy)).rgb; if(!(c.r>=0.&&c.r<1e3))c=vec3(0.); s+=max(c-vec3(1.15),0.)/(1.+max(c.r,max(c.g,c.b))*.25);} o=vec4(s/16.,1.);} else {float w=0.; for(int i=-7;i<=7;i++){float k=exp(-float(i*i)/22.); s+=texture(tM,vUv+uB.xy*float(i)*1.5).rgb*k; w+=k;} o=vec4(s/w,1.);}}`;

export const PLATE=/*glsl*/`precision highp float; in vec2 vUv; out vec4 o; uniform sampler2D tP; uniform vec4 uQ,uK,uSh; uniform vec3 uFg,uTn; uniform float uFl; void main(){ // uQ: window of the plate on screen in uv
  vec2 u=vUv; if(uFl>.5)u.y=2.*uK.x-u.y-uSh.x-uSh.y*(u.x-.5); /* mirrored about its own waterline */ vec2 p=(u-uQ.xy)/uQ.zw; if(p.x<0.||p.y<0.||p.x>1.||p.y>1.)discard; vec4 c=texture(tP,p); if(c.a<.004)discard; vec3 l=c.rgb*c.rgb*uK.y*uTn; o=vec4(mix(l,uFg,uK.z),c.a*uK.w);}`;
