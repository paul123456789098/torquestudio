import {THREE,tex,clamp,ss,lerp} from './core.js';
import {H,RAD} from './can.js';
/* the ground: a deep relief sheet that wraps from the top surface over the front face to the ragged underside. lit from maps that hold the real light of three directions */
const P=57.4;
const chunk=THREE.ShaderChunk;
export const SOILFS=`
uniform sampler2D tA,tL,tN; uniform vec3 key,sky,lamp; uniform vec3 w3; uniform vec4 lampP; uniform float fall; uniform vec4 drum[11]; uniform float nd; uniform vec4 tint; uniform vec4 damp[4];
vec3 soilAlb(vec2 u){vec3 a=texture2D(tA,u).rgb;return a*a*(a*.305306011+.682171111)+a*.012522878;}`;
let maps=null; export const soilMaps=()=>maps;
/* flat: an endless strip of ground instead of the inside of a can */
export async function makeSoil(flat=false){
  const [a,l,n,h]=maps||(maps=await Promise.all([tex('soil_a.webp',{an:4}),tex('soil_l.webp',{an:4}),tex('soil_n.webp',{an:4}),tex('soil_h.webp',{an:1})]));
  const u=THREE.UniformsUtils.merge([THREE.UniformsLib.lights,{tA:{value:null},tL:{value:null},tN:{value:null},tH:{value:null},key:{value:new THREE.Vector3(3,2.8,2.4)},sky:{value:new THREE.Vector3(.3,.32,.36)},lamp:{value:new THREE.Vector3()},lampP:{value:new THREE.Vector4()},w3:{value:new THREE.Vector3(.5,.8,.1)},fall:{value:0},drum:{value:Array.from({length:11},()=>new THREE.Vector4(0,-999,1,1))},nd:{value:0},tint:{value:new THREE.Vector4(1,1,1,1)},mac:{value:0},dTop:{value:10},dEnd:{value:112},cave:{value:new THREE.Vector4(28,44,0,0)},damp:{value:Array.from({length:4},()=>new THREE.Vector4(0,0,-999,-998))}}]);
  u.tA.value=a;u.tL.value=l;u.tN.value=n;u.tH.value=h;
  const m=new THREE.ShaderMaterial({lights:true,uniforms:u,defines:flat?{FLAT:1}:{},vertexShader:`
   #include <common>
   #include <shadowmap_pars_vertex>
   uniform sampler2D tH; uniform float mac,dTop,dEnd; uniform vec4 cave; attribute vec2 q;
   #ifdef FLAT
   attribute float ox;
   #endif
   varying vec2 vU; varying vec3 vW; varying vec3 vN; varying float vD,vTopF;
   float n1(vec2 p){return sin(p.x*.31+1.7*sin(p.y*.23))*.5+sin(p.x*.77-p.y*.41+2.)*.3+sin(p.x*1.9+p.y*1.3)*.12;}
   /* q.x across in mm, q.y along the sheet: 26 mm of top surface, then the face, then 26 mm of underside. uv follows the real length of the sheet, so nothing is drawn out where it turns */
   vec3 surf(vec2 q,out vec3 N,out vec2 uv,out float am){
     float L=dEnd-dTop, top=26., t=q.y*(L+2.*top), x=q.x;
     #ifdef FLAT
     float half_=34., ell=1., cv=0., ex=0.;
     #else
     float half_=sqrt(max(0.,28.45*28.45-x*x)), ell=sqrt(max(0.,1.-x*x/812.)), dp=dTop+t-top, cv=cave.w*smoothstep(cave.x,cave.y,dp+1.6*n1(vec2(x,t))), ex=1.-smoothstep(dEnd-32.,dEnd-9.,dp);
     #endif
     float zf=-1.4-cv*mix(17.5*ell,max(0.,half_-4.7),ex), dz=cv*x/max(half_,4.5)*mix(.614,1.,ex); 
     #ifndef FLAT
     zf-=2.7*smoothstep(9.6,6.2,abs(x-9.4))*(1.-smoothstep(27.,34.,dTop+t-top)); /* room for the stalks */
     #endif
     vec3 p, F=normalize(vec3(-dz,0.,1.)); uv=vec2((x+cv*mix(sign(x)*8.2*pow(1.-ell,1.6),28.45*asin(clamp(x/28.45,-.9995,.9995))-x,ex))/${P.toFixed(1)}+.5,t/${P.toFixed(1)});
     float edge=1.1*n1(vec2(x*1.3,3.)), low=2.6*n1(vec2(x*1.1,11.))+1.5*n1(vec2(x*2.7,5.)); float tb=t-top-L;
     if(t<top){ float k=1.-t/top; uv.y=(top-k*(half_+zf))/57.4; float r=smoothstep(0.,.16,k); p=vec3(x,dTop+edge*.5+(1.-r)*1.2,mix(zf,-half_,k)); }
     else if(tb<0.){ p=vec3(x,dTop+edge*.5+(t-top)+(low*.9)*smoothstep(-9.,0.,tb),zf); }
     else { float k=tb/top; uv.y=(top+L+k*(half_+zf))/57.4; p=vec3(x,dEnd+low*(1.-k)*.9+edge*.5,mix(zf,-half_,k)); }
     N=normalize(mix(mix(vec3(0.,1.,0.),F,smoothstep(-2.,1.6,t-top)),vec3(0.,-1.,0.),smoothstep(-1.6,2.,tb))); am=mix(1.,.40,exp(-pow((t-top)/2.6,2.)))*mix(1.,.45,exp(-pow(tb/2.6,2.)))*(t<top?.55:1.);
     #ifndef FLAT
     am*=smoothstep(28.45,24.2,abs(x));
     #endif
     return p; }
   vec2 q0(){
     #ifdef FLAT
     return q+vec2(ox,0.);
     #else
     return q;
     #endif
   }
   void main(){ vec3 N; vec2 uv; float am; vec2 q=q0(); vec3 p=surf(q,N,uv,am); float d=p.y; float h=textureLod(tH,uv,1.).r*7.2-5.7; vec3 w=vec3(p.x,${H.toFixed(2)}-p.y,p.z)+N*h*.62*am;
     #ifndef FLAT
     float rN=28.42-2.35*smoothstep(142.3,149.6,w.y); w.x=clamp(w.x,-rN,rN); float zb=w.z; w.z=max(zb,.14-sqrt(max(0.,rN*rN-w.x*w.x))); uv.x+=sign(w.x)*(w.z-zb)/${P.toFixed(1)};
     #endif
     vU=uv; vD=d; vN=N; vTopF=N.y; vW=w; vec3 transformedNormal=normalMatrix*N; vec4 worldPosition=vec4(w,1.);
     #include <shadowmap_vertex>
     gl_Position=projectionMatrix*viewMatrix*worldPosition; }`,
   fragmentShader:`
   #include <common>
   #include <packing>
   #include <lights_pars_begin>
   #include <shadowmap_pars_fragment>
   varying vec2 vU; varying vec3 vW; varying vec3 vN; varying float vD,vTopF; uniform float mac;
   ${SOILFS}
   void main(){
     vec3 al=soilAlb(vU)/2.2*tint.rgb; vec3 l=texture2D(tL,vU).rgb; l=l*l*1.15; vec3 nn=texture2D(tN,vU).rgb; float sk=nn.b*nn.b*1.1; vec3 n=vec3(nn.xy*2.-1.,0.); n.z=sqrt(max(.02,1.-dot(n.xy,n.xy)));
     float sh=1.; float wet=0.; { float w1=sin(vW.x*.9+1.7*sin(vD*.7))*.9+sin(vD*1.3+vW.x*.4)*.8+(l.g-.3)*1.1; for(int i=0;i<4;i++){ vec4 B=damp[i]; vec2 a=vec2(B.x-vW.x,vW.x-B.y), b=vec2(B.z-vD,vD-B.w); vec2 q=vec2(max(a.x,a.y),max(b.x,b.y)); float d=length(max(q,0.))+min(max(q.x,q.y),0.)+w1; wet=max(wet,1.-smoothstep(-1.5,4.5,d)); } wet*=mac; } al*=mix(1.,.36,wet); 
     #ifdef FLAT
     float edgeD=0.;
     #else
     float edgeD=smoothstep(15.,28.,abs(vW.x))*mac;
     #endif
     al*=mix(1.,.62,edgeD);
     #if defined(USE_SHADOWMAP) && NUM_DIR_LIGHT_SHADOWS > 0
     DirectionalLightShadow s=directionalLightShadows[0]; sh=getShadow(directionalShadowMap[0],s.shadowMapSize,s.shadowIntensity,s.shadowBias,s.shadowRadius,vDirectionalShadowCoord[0]);
     #endif
     vec3 N=normalize(vN); float up=clamp(N.y,0.,1.), dn=clamp(-N.y,0.,1.);
     float ao=1.; for(int i=0;i<11;i++){ if(float(i)>=nd)break; vec4 D=drum[i]; vec2 q=abs(vec2(vW.x-D.x,vW.y-D.y))-D.zw; float dd=length(max(q,0.))+min(max(q.x,q.y),0.); ao*=1.-.62*(1.-smoothstep(-5.,11.,dd)); }
     float recess=smoothstep(-2.,-15.,vW.z)*mac; ao*=mix(1.,.62,recess);
     float kd=mix(dot(l,w3),(l.g*.9+.35*sk+.12)*1.5,up*.85)*(1.-dn*.92);
     float dep=exp(-max(0.,vD-9.)*fall);
     vec3 E=key*kd*sh*dep*mix(1.,.55,recess)+sky*sk*ao*mix(1.,.8,dn);
     vec3 lv=lampP.xyz-vW; float ld=length(lv); lv/=ld; vec3 nw=normalize(n+vec3(0.,0.,.25)); E+=lamp*max(0.,dot(nw,lv))*mix(.35,1.,sk*1.4)*ao/(1.+ld*ld*lampP.w);
     vec3 c=al*E; /* damp glints */
     vec3 v=normalize(cameraPosition-vW), hv=normalize(normalize(vec3(-.45,.8,.45))+v); float g=pow(max(0.,dot(n,hv)),46.)*smoothstep(.05,.16,l.g)*sh*dep; c+=key*g*.030*tint.w;
     gl_FragColor=vec4(c,1.); }`});
  const nx=flat?90:150, ny=flat?260:560, g=flat?new THREE.InstancedBufferGeometry():new THREE.BufferGeometry(), q=new Float32Array((nx+1)*(ny+1)*2), ix=new Uint32Array(nx*ny*6); let k=0;
  for(let j=0;j<=ny;j++)for(let i=0;i<=nx;i++){ const s=i/nx*2-1; q[k++]=flat?28.7*s:28.42*Math.sin(s*Math.PI/2*.985)/Math.sin(Math.PI/2*.985); q[k++]=j/ny; } k=0;
  for(let j=0;j<ny;j++)for(let i=0;i<nx;i++){ const a=j*(nx+1)+i,b=a+1,c=a+nx+1,d=c+1; ix[k++]=a;ix[k++]=c;ix[k++]=b;ix[k++]=b;ix[k++]=c;ix[k++]=d; }
  g.setAttribute('q',new THREE.BufferAttribute(q,2)); g.setAttribute('position',new THREE.BufferAttribute(new Float32Array((nx+1)*(ny+1)*3),3)); g.setIndex(new THREE.BufferAttribute(ix,1)); if(flat){ g.setAttribute('ox',new THREE.InstancedBufferAttribute(new Float32Array([-114.8,-57.4,0,57.4,114.8,172.2,-172.2]),1)); g.instanceCount=7; }
  const mesh=new THREE.Mesh(g,m); mesh.frustumCulled=false; mesh.receiveShadow=true; mesh.castShadow=false; mesh.u=u; return mesh;
}
