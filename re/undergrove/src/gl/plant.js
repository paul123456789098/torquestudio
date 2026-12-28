import {THREE} from './core.js';
import {SUNFS} from './sun.js'; import {ENVFS} from './canmat.js'; import {WINFS,WIN} from './win.js';
/* leaves, stems and blue flowers: light passes through the blades, every vertex knows how far it may swing */
const SWAY=`attribute vec4 ao; uniform vec4 sway; uniform vec4 poke; uniform float t,grow,near; vec3 bendP(vec3 p,float f){ if(grow<1.&&(p.y>151.||dot(p.xz,p.xz)>210.)){ vec3 m=vec3(10.4,151.,0.); p=m+(p-m)*grow; f*=grow; } float a=f*1.7; vec3 o=p; float q=a*(1.+.35*sin(p.x*.13+p.z*.21)); o.xz+=sway.xy*q; o.y-=dot(sway.xy,sway.xy)*q*.02; vec2 d=p.xy-poke.xy; float w=exp(-dot(d,d)/(2.*22.*22.))*a; o.xy+=normalize(d+vec2(1e-3))*poke.z*w; o.z-=poke.w*w; o+=vec3(sin(t*2.1+p.y*.09+p.x*.05),.35*sin(t*2.9+p.x*.12),cos(t*1.7+p.z*.1+p.x*.07))*sway.z*q; return o; }`;
export function plantMaterial(o){
  const u={tA:{value:o.a},tN:{value:o.n},tF:{value:o.f||null},near:{value:0},envMap:{value:o.env},sSeed:{value:0},sway:{value:new THREE.Vector4()},poke:{value:new THREE.Vector4(0,-999,0,0)},t:{value:0},grow:{value:1},amb:{value:1},...o.sun.u};
  const m=new THREE.ShaderMaterial({uniforms:u,side:THREE.DoubleSide,vertexShader:`attribute vec4 color; ${SWAY} varying vec3 W,N; varying vec2 vU; varying vec4 C; varying vec3 A,P0; varying float E0; void main(){ P0=position; E0=ao.w; vec3 q=position; float hair=step(3.5,color.a*255.)*step(color.a*255.,4.5); q-=normal*hair*(1.-near)*.0; vec3 p=bendP(q,ao.z); vec4 w=modelMatrix*vec4(p,1.); W=w.xyz; N=mat3(modelMatrix)*normal; vU=uv; C=vec4(color.rgb*color.rgb,color.a*255.); A=ao.xyz; gl_Position=projectionMatrix*viewMatrix*w; }`,
   fragmentShader:`#include <common>
   uniform sampler2D tA,tN,tF; uniform float amb,near; const vec3 LOW=vec3(-.4066,.7738,.4853); varying float E0; varying vec3 W,N; varying vec2 vU; varying vec4 C; varying vec3 A,P0; ${ENVFS} ${SUNFS}
   void main(){ vec3 V=normalize(W-cameraPosition); float fs=gl_FrontFacing?1.:-1.; vec3 n=normalize(N)*fs; vec3 col=C.rgb; float tr=0., ro=.5, th=1.; float ao=gl_FrontFacing?A.x:A.y; float ab=gl_FrontFacing?A.y:A.x;
     if(C.a>3.5&&C.a<4.5){ if(fract(52.9829189*fract(dot(gl_FragCoord.xy,vec2(.06711056,.00583715))))>smoothstep(.02,.42,near)) discard; tr=.55; ro=.6; col=mix(col,vec3(.42,.46,.30),vU.y*.6); }
     else if(C.a>.5&&C.a<1.5){ vec3 a=texture2D(tA,vU).rgb; a=pow(a,vec3(2.2))*2.; vec3 q=texture2D(tN,vU).rgb; vec3 dx=dFdx(W),dy=dFdy(W); vec2 ux=dFdx(vU*vec2(27.,108.)),uy=dFdy(vU*vec2(27.,108.)); float det=ux.x*uy.y-uy.x*ux.y; vec3 T=(dx*uy.y-dy*ux.y)*sign(det), B=(dy*ux.x-dx*uy.x)*sign(det); T=normalize(T-n*dot(n,T)); B=normalize(B-n*dot(n,B)); vec2 s=(q.xy*2.-1.)*.85; n=normalize(n+T*s.x*fs+B*s.y*fs); col*=a; tr=.62*q.b; ro=.46; float rim=smoothstep(.90,.995,E0); col=mix(col,col*vec3(1.5,1.35,1.15)+vec3(.02,.025,.004),rim*.55); vec3 fd=texture2D(tF,vU*vec2(9.,34.)).rgb*2.-1.; col*=1.+fd.b*.10*near; n=normalize(n+(T*fd.b-B*fd.b)*.05*near); }
     else if(C.a<.5){ float y=P0.y; vec3 f1=texture2D(tF,vec2(vU.x*2.,y*.055)).rgb*2.-1., f2=texture2D(tF,vec2(vU.x*5.,y*.13+.3)).rgb*2.-1.; float f=mix(sin(vU.x*50.+sin(y*.7)*.6)*.6,f1.g*1.3+f2.g*.8,near); col*=1.+.16*f; col=mix(col,col*vec3(1.12,1.06,.88),near*max(0.,f1.b)*.5); float dirt=smoothstep(149.,123.,y)*smoothstep(-.35,.55,sin(P0.x*1.9+y*1.1)*sin(P0.z*2.3-y*.8)+.5*sin(P0.x*5.1+P0.z*3.7+y*3.3)+smoothstep(133.,122.,y)*.8-.50); col=mix(col,vec3(.060,.033,.017),dirt*.62); vec3 T=normalize(cross(n,vec3(.1,1.,.05))); n=normalize(n+T*mix(f*.10,(f1.r*.55+f2.r*.35),near)); ro=mix(mix(.42,.50+.12*f2.b,near),.85,dirt); }
     else if(C.a>1.5&&C.a<2.5){ float s=vU.y,x=vU.x-.5; float st=.5+.5*cos(x*44.); col*=mix(1.,mix(.80,1.10,st),smoothstep(.05,.35,s)); col*=1.-.20*exp(-x*x*900.); tr=.50; ro=.55; vec3 T=normalize(cross(n,vec3(.2,1.,.1))); n=normalize(n+T*sin(x*44.)*.06); }
     float vis=sunVis(W,n,.35,14); float nl=dot(n,sDir); vec3 sun=sCol*vis; vec3 ir=ENV(n,1.)*amb, ib=ENV(-n,1.)*amb; float a1=ao*ao*.4+ao*.8, a2=ab*ab*.4+ab*.8;
     vec3 E=sun*max(0.,(nl+.12)/1.12)/3.14159+ir*a1; float bl=smoothstep(150.,146.5,P0.y); if(bl>0.&&C.a<4.5){ /* under the lid the light comes in through the opened side, warm and low, the lid holds back the first centimetre */
       float kd=max(0.,(dot(n,LOW)+.30)/1.30); E=mix(E,E*vec3(1.12,1.,.84)+vec3(1.50,1.26,.93)*kd*mix(.22,1.,smoothstep(148.,130.,P0.y))*(.25+.75*ao),bl); }
     vec3 through=(C.a>1.5?col*vec3(1.05,1.05,1.):col*vec3(1.35,1.55,.42)); vec3 c=col*E+through*tr*(sun*max(0.,-nl+.10)*.95/3.14159*2.0+ib*a2*.8);
     vec3 h=normalize(sDir-V); float F=.035+.965*pow(1.-max(0.,dot(-V,n)),5.)*.55; c+=ENV(reflect(V,n),ro)*F*amb*min(1.,a1*1.2)*.9; float al=ro*ro; float nh=max(0.,dot(n,h)); float d=al*al/(3.14159*pow(nh*nh*(al*al-1.)+1.,2.)); c+=sun*max(0.,nl)*min(d,9.)*.035*.35;
     gl_FragColor=vec4(c,1.); }`});
  m.envMap=o.env; m.depthMat=new THREE.ShaderMaterial({uniforms:u,side:THREE.DoubleSide,vertexShader:`${SWAY} void main(){ gl_Position=projectionMatrix*viewMatrix*modelMatrix*vec4(bendP(position,ao.z),1.); }`,fragmentShader:'void main(){gl_FragColor=vec4(1.);}'}); return m;
}
/* stamped aluminium: the end and its tab */
export function lidMaterial(o){
  const u={envMap:{value:o.env},tN:{value:o.nrm||null},tF:{value:o.f||null},near:o.near||{value:0},win:WIN,sSeed:{value:0},tint:{value:new THREE.Vector3(...(o.tint||[.93,.925,.915]))},paint:{value:o.paint||0},depth:{value:o.depth===undefined?1:o.depth},inside:{value:o.inside||0},...o.sun.u};
  const m=new THREE.ShaderMaterial({uniforms:u,side:THREE.DoubleSide,defines:{MAPPED:o.nrm?1:0,...(o.nrm?{MAP:1}:{}),...(o.inst?{INST:1}:{})},vertexShader:`varying vec3 W,N,O; varying vec3 K; void main(){ O=position; mat4 M=modelMatrix; K=tintV; 
    #ifdef USE_INSTANCING
    M=modelMatrix*instanceMatrix;
    #endif
    #ifdef USE_INSTANCING_COLOR
    K=instanceColor.rgb;
    #endif
    vec4 w=M*vec4(position,1.); W=w.xyz; 
    #ifdef MAP
    N=vec3(0.,1.,0.);
    #else
    N=normalize(mat3(M)*normal);
    #endif
    gl_Position=projectionMatrix*viewMatrix*w; }`.replace('varying vec3 K;','varying vec3 K; uniform vec3 tint;').replace('tintV','tint'),
   fragmentShader:`#include <common>
   uniform sampler2D tN,tF; uniform float paint,depth,inside,near; varying vec3 W,N,O,K; ${ENVFS} ${SUNFS} ${WINFS} uniform mat4 modelMatrix;
   void main(){ vec3 V=normalize(W-cameraPosition); vec3 n; float ao=1.;
     #ifdef MAP
     vec2 q=O.xz/46.308+.5; vec3 m=texture2D(tN,q).rgb*2.-1.; n=normalize(mat3(modelMatrix)*normalize(vec3(m.x*1.35,m.y,m.z*1.35))); ao=mix(1.,.62,smoothstep(17.,22.7,length(O.xz))*depth);
     #else
     n=normalize(N); ao=mix(1.,.8,depth);
     #endif
     if(dot(n,V)>0.) n=-n; vec3 K0=K;
     #ifndef INST
     if(near>.01){ /* close up: rolling marks that run round the end, fine scratches, and the clear gold lacquer on the inside */
       float a=atan(O.x,O.z), R=length(O.xz); vec2 q1=vec2((O.y+R*.6)*.11,a*1.6), q2=vec2((O.y-R*.4)*.27+.3,a*3.1+.2); vec3 f1=texture2D(tF,q1).rgb*2.-1., f2=texture2D(tF,q2).rgb*2.-1.; vec3 rd=normalize(vec3(O.x,0.,O.z)+1e-4), ax=normalize(vec3(0.,1.,0.)-n*n.y+rd*1e-3); n=normalize(n+near*(ax*(f1.r*.11+f2.r*.07)+cross(ax,n)*f2.b*.016)); ao*=1.-.10*near*max(0.,-f1.g); K0=mix(K,vec3(.86,.79,.63),near*step(0.,V.y)*step(O.y,1.4)*float(MAPPED)); }
     #endif
     float vis=sunVis(W,n,.25,14); float nl=max(0.,dot(n,sDir)); vec3 r=reflect(V,n); vec3 tx=normalize(cross(n,vec3(0.,0.,1.))+1e-4); vec3 e=(ENV(r,.16)*.5+ENV(reflect(V,normalize(n+tx*.07)),.22)*.25+ENV(reflect(V,normalize(n-tx*.07)),.22)*.25); if(win>0.){ float w1=winP(W,r), w2=winP(W,reflect(V,normalize(n+tx*.035))), w3=winP(W,reflect(V,normalize(n-tx*.035))); e*=mix(1.,.50+2.05*(w1*.5+w2*.25+w3*.25),win*smoothstep(.02,.35,r.y)); } vec3 h=normalize(sDir-V); float nh=max(0.,dot(n,h)); float sp=pow(nh,190.)*7.+pow(nh,28.)*.55;
     vec3 al=(e*ao*mix(.55,1.,vis)+sCol*vis*nl*sp*.5)*K0; vec3 ir=ENV(n,1.); vec3 pc=K*(ir*ao+sCol*vis*nl/3.14159)*.55+K*e*ao*.75*mix(.5,1.,vis)+(ENV(r,.12)*(.05+.95*pow(1.-max(0.,dot(-V,n)),5.)))*ao+sCol*vis*nl*pow(nh,220.)*1.2; gl_FragColor=vec4(mix(al,pc,paint)*mix(1.,.5,inside),1.); }`});
  m.envMap=o.env; return m;
}
