// Studio floor that is also the table top: lacquer, engraved waves with giant tonal letters, contact shadows, burnt cord
import * as THREE from 'three';
import {U,LIGHT} from './jewel.js';
export const NB=8;
export function makeTable(S){
  const u={...U,tR:{value:null},iVP:{value:new THREE.Matrix4()},uCam:{value:new THREE.Vector3()},uSeed:{value:0},uBall:{value:new THREE.Vector4(0,-9,0,1)},uTray:{value:new THREE.Vector4(0,0,0,0)},uLeds:{value:0},
    uRef:{value:1},uPat:{value:0},uEdge:{value:1e6},uWall:{value:1},uBox:{value:Array.from({length:NB},()=>new THREE.Vector4(0,0,0,0))},uBoxH:{value:new Array(NB).fill(0)},uNB:{value:0},
    uSpk:{value:1},uCordT:{value:null},uCordR:{value:new THREE.Vector4(0,0,1,1)},uBurn:{value:-1},uEmber:{value:0},uTxt:{value:null},uTxtR:{value:new THREE.Vector4(0,0,1,1)},uCore2:{value:new THREE.Vector4()},uTan:{value:new THREE.Vector2(1,1)},uHaze:{value:new THREE.Vector4(.52,.56,1,0)},uHazeC:{value:new THREE.Vector3(.0185,.0110,.062)},uWallC:{value:new THREE.Vector3(.0058,.0040,.0215)}};
  const m=S.quadMat(LIGHT+`
    uniform sampler2D tR,uCordT,uTxt;uniform mat4 iVP;uniform vec3 uCam,uHazeC,uWallC;uniform vec2 uTan;uniform vec4 uBall,uTray,uCordR,uTxtR,uHaze;uniform float uSpk,uSeed,uRef,uPat,uEdge,uWall,uBurn,uEmber,uLeds;uniform vec4 uBox[${NB}];uniform float uBoxH[${NB}];uniform int uNB;
    float sdBox(vec2 p,vec2 b){vec2 d=abs(p)-b;return length(max(d,0.))+min(max(d.x,d.y),0.);}
    void main(){vec4 q=iVP*vec4(v*2.-1.,1.,1.);vec3 d=normalize(q.xyz/q.w-uCam);
      float hz=exp(-pow(length((.5+(v+vec2(0.,uHaze.w)-.5)*uTan-uHaze.xy)*vec2(1.15,1.5)*uHaze.z),2.)*5.);
      vec3 wall=mix(uWallC,uHazeC,hz),c=wall;
      if(d.y<-.0005){float t=-uCam.y/d.y;vec3 p=uCam+d*t;
        if(p.z>uEdge)discard;
        vec4 mic=texture(uMicro,p.xz*.42),mic2=texture(uMicro,p.xz*.93+.37);float sm=mic.b*.6+mic2.b*.4;
        vec3 V=-d,Ng=vec3(0,1,0);vec3 Nc=normalize(vec3((mic.r-.5)*.012,1.,(mic.g-.5)*.012));float nv=clamp(dot(V,Nc),.02,1.);
        // occlusion by what stands on the floor
        vec3 b=uBall.xyz-p;float bl=length(b);float occ=1.-sat(b.y/bl)*sat(uBall.w*uBall.w/(bl*bl));occ*=occ;
        float shS=1.;vec3 Lp=uSparkP-p;float d2=dot(Lp,Lp);vec3 Ls=Lp/sqrt(d2);
        for(int i=0;i<${NB};i++){if(i>=uNB)break;vec4 bx=uBox[i];float h=uBoxH[i];float sd=sdBox(p.xz-bx.xy,bx.zw-.05)-.05;if(sd<1.1)occ*=1.-.72*exp(-max(sd,0.)*7.)*exp(-h*5.);
          if(h<.1&&d2<16.){vec2 ro=p.xz-bx.xy,rd=uSparkP.xz-p.xz;vec2 iv=1./(rd+vec2(1e-5));vec2 t0=(-bx.zw-ro)*iv,t1=(bx.zw-ro)*iv;vec2 tn=min(t0,t1),tx=max(t0,t1);float a=max(max(tn.x,tn.y),0.),e=min(min(tx.x,tx.y),1.);float hh=.10/max(uSparkP.y,.02);if(e>a)shS*=1.-smoothstep(0.,.22,(e-a)*4.)*smoothstep(0.,.25,hh-a);}}
        if(uTray.w>0.){float sd=sdBox(p.xz-uTray.xy,vec2(uTray.z-.4))-.4;occ*=1.-.85*exp(-max(sd,0.)*3.2)*uTray.w;}
        float kv=keyVis(p,Ng);
        // reflection of the standing things
        float rough=.11+(sm-.46)*.07;float F=.04+.96*pow(1.-nv,5.);vec3 rf=vec3(0.);
        if(uRef>0.){float rh=.010+.105*sat(min(textureLod(tR,v,1.5).a,textureLod(tR,v+vec2(0.,.03),3.).a)*.8);vec2 j=vec2(hash12(gl_FragCoord.xy+uSeed),hash12(gl_FragCoord.yx+uSeed+7.))-.5;
          int nr=uLo>.5?5:9;for(int i=0;i<nr;i++){float a=float(i)*2.4+j.x*6.28,r=sqrt((float(i)+.5+j.y)/float(nr));vec2 of=vec2(cos(a),sin(a)*2.2)*r*rough*rh+Nc.xz*.03;rf+=textureLod(tR,v+of,.6+rh*22.*rough).rgb;}rf/=float(nr);}
        vec3 Rc=reflect(d,Nc);
        vec3 irr=softDiff(p,Ng,kv)*.3183*occ+room(Ng,1.)*occ;
        vec3 plain=vec3(0.);if(uPat<1.)plain=vec3(.022,.015,.066)*(.95+.1*sm)*irr+rf*F*uRef+rectSpec(p,Rc,max(rough,.12),kv)*F*.35*uSpk+room(Rc,.3)*F*(1.-uRef);
        vec3 fl=plain;
        if(uPat>0.){ // engraved metal under violet lacquer
          vec2 tuv=(p.xz-uTxtR.xy)/uTxtR.zw;float in_=0.;if(tuv.x>0.&&tuv.x<1.&&tuv.y>0.&&tuv.y<1.){float sdv=texture(uTxt,vec2(tuv.x,1.-tuv.y)).r;in_=smoothstep(.5-fwidth(sdv)*.8-.002,.5+fwidth(sdv)*.8+.002,sdv);}
          float K=150.,A=9.;
          float ph1=p.z*K+A*sin(p.x*1.9+.6*sin(p.z*1.3)),ph2=(p.x*.94+p.z*.34)*K+A*sin(p.z*2.6);
          vec2 g1=normalize(vec2(A*1.9*cos(p.x*1.9+.6*sin(p.z*1.3)),K)),g2=normalize(vec2(.94*K,.34*K+A*2.6*cos(p.z*2.6)));
          float w=length(vec2(dFdx(p.x)+dFdy(p.x),dFdx(p.z)+dFdy(p.z)))*K*.75;float k=1.-smoothstep(.9,2.3,w);
          float ph=mix(ph1,ph2,step(.5,in_));vec2 g=in_>.5?g2:g1;float amp=.30;vec2 sl=g*cos(ph)*amp*k;float lost=(1.-k)*amp*amp*.5;
          vec3 N=normalize(vec3(-sl.x,1.,-sl.y)),R=reflect(d,N);float r=sqrt(sqrt(.020+lost*.8));
          vec3 tint=mix(vec3(.036,.019,.165),vec3(.056,.024,.215),in_);vec3 tr=tint*(1.05-.25*sin(ph)*k);
          vec3 rad=room(R,r)*occ+rectSpec(p,R,r,kv)*(.25+.75*kv)*occ;
          vec3 base=rad*tr*.55+irr*tint*.10;
          vec3 Es=uSparkE/(d2+.05)*shS;base+=Es*(ggxPoint(N,V,Ls,max(r,.34))*tr*2.1+tint*sat(Ls.y+.12)*.30)*mix(occ,1.,.5);
          float cr=.33+(sm-.46)*.12;vec2 ac=dfg(cr,nv);float Fc=.04*ac.x+ac.y;
          vec3 coat=(room(Rc,cr)+rectSpecW(p,Rc,cr,uLo<.5)*.42)*Fc*occ+Es*ggxPoint(Nc,V,Ls,.13)*.045*exp(-max(uSparkP.y-.24,0.)*9.);
          fl=mix(plain,base*(1.-Fc)+coat,uPat);
          // cord: contact shadow, burnt trace, embers that are cooling down
          vec2 cu=(p.xz-uCordR.xy)/uCordR.zw;if(uBurn>-.5&&cu.x>0.&&cu.x<1.&&cu.y>0.&&cu.y<1.){vec2 ct=texture(uCordT,cu).rg;float ds=ct.x,sl2=ct.y;float dd=clamp(sl2-uBurn,-30.,30.);
            float un=smoothstep(-.02,.02,dd);fl*=1.-un*.78*exp(-max(ds-.03,0.)*13.);
            float gone=1.-un;float n1=mic2.b-.46;float tr2=exp(-pow(ds/(.050+.035*n1),2.));fl=mix(fl,fl*.16+vec3(.0022,.0018,.0018),gone*tr2*.92);
            float hot=exp(min(dd,0.)*2.4)*gone;float sp=smoothstep(.50,.72,texture(uMicro,p.xz*2.7).b+hot*.25);fl+=vec3(1.,.17,.022)*uEmber*gone*exp(-pow(ds/.034,2.))*(hot*hot*3.2*sp+exp(min(dd,0.)*9.)*2.);}
          if(uLeds>0.){float sd=sdBox(p.xz-uTray.xy,vec2(uTray.z-.4))-.4;fl+=vec3(1.,.22,.12)*tint*uLeds*exp(-max(sd,0.)*2.6)*.35;}
        }
        fl+=plain*0.+(uSparkE/(d2+.04))*(1.-uPat)*(sat(Ls.y)*.3183*vec3(.05,.03,.09)+ggxPoint(Nc,V,Ls,.2)*.05*uSpk)*occ;
        vec3 Lq=uCore.xyz-p;float dq=dot(Lq,Lq);fl+=uCoreC/(dq+uCore.w)*sat(Lq.y/sqrt(dq))*(vec3(.05,.035,.10)*.3183+F*.03)*occ;
        float k=smoothstep(3.0,11.,length(p.xz-vec2(uCam.x,1.)))*uWall;c=mix(fl,wall,k);}
      o=vec4(c,1.);}`,u);
  return m;
}
// distance to the cord and arc length along it, for the burnt trace
export function cordMap(curve,L,rect,half=false,w=2048,h=384,R=.34){
  const D=new Float32Array(w*h*2);for(let i=0;i<w*h;i++){D[i*2]=9;D[i*2+1]=1e3;}
  const N=Math.ceil(L/.006),px=rect[2]/w,pz=rect[3]/h,p=new THREE.Vector3(),rx=Math.ceil(R/px),rz=Math.ceil(R/pz);
  for(let n=0;n<=N;n++){const s=n/N;curve.getPointAt(s,p);const cx=(p.x-rect[0])/px,cz=(p.z-rect[1])/pz,up=Math.max(0,p.y-.07)*1.2;/* off the table it leaves no trace */const step=n%14===0?1:0; // full disc now and then, a thin one otherwise
    const ax=step?rx:Math.ceil(.09/px),az=step?rz:Math.ceil(.09/pz);
    for(let j=Math.max(0,Math.floor(cz-az));j<=Math.min(h-1,cz+az);j++)for(let i=Math.max(0,Math.floor(cx-ax));i<=Math.min(w-1,cx+ax);i++){const dx=(i+.5-cx)*px,dz=(j+.5-cz)*pz,d=Math.hypot(dx,dz,up),o=(j*w+i)*2;if(d<D[o]){D[o]=d;D[o+1]=s*L;}}}
  const t=half?new THREE.DataTexture(Uint16Array.from(D,THREE.DataUtils.toHalfFloat),w,h,THREE.RGFormat,THREE.HalfFloatType):new THREE.DataTexture(D,w,h,THREE.RGFormat,THREE.FloatType);t.minFilter=t.magFilter=THREE.LinearFilter;t.needsUpdate=true;return t;}
