#!/usr/bin/env python3
"""Speed patches for the CloverStone concept, lp/site/clover/index.html (run once from anywhere on a clean main).
Every patch is an exact replacement with one match; the script stops if an anchor is not found exactly once.
The page looks and behaves as before; what changes is how much work a frame costs.

T1  theme    the page turned dark and light by animating nine inherited custom properties on <body> for 0.8 s, so every frame
             of a turn restyled all ~1280 elements of the document. The same transition now runs on the header, on each section
             and on the footer, and only where it can be seen: within half a screen of the window, and further in the direction
             of the scroll by the distance it covers before the turn is over. The others keep the theme they had and take the
             current one before they come into view.
T2  rows     the texts of the ten closed service rows (zero height, nothing of them on screen) were restyled on every frame of a
             turn too; a closed row keeps plain values and goes back to the section's when it opens.
G1  shader   the glass stone: the same surface, the same ray steps, the same light. Turned out of the per-step work: the ray is
             rotated once instead of every sample; leaves whose distance cannot win or blend are not evaluated (the skip
             distance was found by sampling the field, margin 1.5 blend widths); the two ellipsoids of a leaf share their terms;
             rays that pass outside the slab or the rim of the stone are not marched; everything that is the same for the whole
             picture (matrices, tints, blob centres) is computed once in script and sent as one uniform block; the background
             is not computed under the stone, nor behind a refracted ray that does not see it.
G2  compile  the shader is compiled in the background (KHR_parallel_shader_compile) instead of blocking the main thread; the
             canvas stays hidden until its first frame. Browsers without the extension wait for it as before. Both this and the
             creation of the context (a wait for the GPU process) now come after the first paint instead of before it.
G3  same     a frame whose numbers are the ones already on screen is not drawn (reduced motion, after everything came to rest).
G4  resize   when the page lowers its own resolution on a slow device it did so after drawing, which showed one empty frame;
             it now does it before drawing.
C1  cards    the charts of case cards that lie completely under a later card were still redrawn every frame; they are skipped.
C2  dots     the fraud-detection chart redrew its 140 dots every frame though only the sweep line and the dots it passes
             change; the dots are kept on a canvas of their own, where only the ones that changed (with those that touch
             them, in the same order) are redrawn, and only those places and the line are copied over.
C3  still    with reduced motion the charts do not move, so they are drawn once.
C4  dim      a case card is darkened by up to 8% while the next one slides over it; each step repainted the whole card with its
             texts. The dark sheet is now a layer of its own (one flat colour), so only its opacity changes.
L1  lines    the lines of the industries section were rewritten into the DOM every frame with the same values.
P1  pulse    the pulsing dots of the labels ran (style and paint every frame) while off screen; they pause there. On screen a
             dot repaints itself and not the section around it, and nothing at all while the ring is fully transparent (the
             last 30% of each beat, where the invisible ring used to shrink back frame by frame).
B1  blur     team bios and industry cards that are fully transparent still made the browser blur what is behind them on
             every frame; the blur is now switched on with the first frame of their appearance and off after the last.
F1  flash    when the browser painted before the script at the end of the page had run (3 loads of 8 on a desktop at 9 Mbit/s),
             the headline stood there whole for 0.1-0.2 s, vanished and was then built up word by word. It now stays hidden until
             the script has split it, as it always was on the loads without that early paint.
W1  words    revealed headline words ended with filter: blur(0), which still sends every word through a filter pass each time
             it is painted; they now end with none.
"""
import json, os, re

PATH = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'lp', 'site', 'clover', 'index.html')
src = open(PATH, encoding='utf-8').read()


def rep(old, new, tag):
    global src
    n = src.count(old)
    assert n == 1, f'{tag}: anchor found {n} times'
    src = src.replace(old, new)


# ---------------------------------------------------------------- T1 theme
TURN = ','.join(f'{v} .8s var(--ease)' for v in '--ink --ink2 --ink3 --line --card --cardb --solid --acc --logo'.split())
rep('body.dark{--ink:', '.tqd{--ink:', 'T1 dark values')
rep('overflow-x:clip;transition:' + TURN + ',background-color .8s var(--ease)}',
    'overflow-x:clip;transition:background-color .8s var(--ease)}'
    '.tqh,main>section,footer{color:var(--ink);transition:' + TURN + '}'
    '.tqn,.tqn *,.tqn ::before,.tqn ::after{transition:none!important}'
    '.tqj,.tqj *,.tqj ::before,.tqj ::after{transition-delay:var(--je)!important}', 'T1 who turns')
rep('<header class="hdr" id="hdr">', '<div class="tqh"><header class="hdr" id="hdr">', 'T1 header open')
rep('</nav> <main>', '</nav></div> <main>', 'T1 header close')
rep('function Fs(){',
    'const TZ=[s(".tqh"),...i("main>section"),s("footer")],TS=TZ.map(()=>!1);let TT=-1e9,VD=0,VU=0;'
    # who is on screen now, or will be before a turn that starts now has run out (0.8 s, and 0.5 s for elements that follow with a transition of their own)
    'function TU(s,i,A,t){const l=t-TT,o=s+1.5*i,E=s-.5*i,e=Ms.tz.map((s,i)=>i).filter(s=>!s||Ms.tz[s].top<o+1.3*VD&&Ms.tz[s].top+Ms.tz[s].h>E-1.3*VU),h=(s,i,A)=>TZ[s].classList.toggle(i,A);'
    # a turn starts: whoever slept through the theme that ends now takes it first, then all turn together
    'if(!l){const s=e.filter(s=>TS[s]===A);s.forEach(s=>{h(s,"tqn",!0),h(s,"tqd",!A)}),s.length&&getComputedStyle(TZ[s[0]]).color,s.forEach(s=>h(s,"tqn",!1)),e.forEach(s=>{h(s,"tqd",A),TS[s]=A});return}'
    # somebody comes close with the other theme on: takes the current one, or joins the running turn where it is; far ones one a frame
    'let y=1;VU>VD&&e.reverse();for(const s of e)if(TS[s]!==A){const i=Ms.tz[s];if(s&&(i.top>o||i.top+i.h<E)&&!y--)break;'
    'const t=l<1300?"tqj":"tqn";TZ[s].style.setProperty("--je",-l+"ms"),h(s,t,!0),h(s,"tqd",A),TS[s]=A,getComputedStyle(TZ[s]).color,h(s,t,!1),TZ[s].style.removeProperty("--je")}}'
    'function Fs(){', 'T1 functions')
rep('I=n!==Bs||Os>0;', 'I=n!==Bs||Os>0,VV=Math.abs(a)>2*h?0:a/Math.max(o,.008);VD=Math.max(VV,.9*VD),VU=Math.max(-VV,.9*VU);', 'T1 speed')
rep('Ms.steps=rs(s("#steps")),', 'Ms.tz=TZ.map(rs),Ms.steps=rs(s("#steps")),', 'T1 measure')
rep('A!==_s&&(_s=A,C.classList.toggle("dark",A),Y.content=A?"#060a14":"#f2f3f0"),c>=0&&F(c)}',
    'A!==_s&&(_s=A,TT=us,C.classList.toggle("dark",A),Y.content=A?"#060a14":"#f2f3f0"),TU(n,h,A,us),c>=0&&F(c)}', 'T1 call')

# ---------------------------------------------------------------- T2 closed service rows
rep('.tqn,.tqn *,.tqn ::before', '.tql{' + re.search(r':root\{(--ink:.*?);--bg:', src).group(1) + '}.tql,.tqd{color:var(--ink)}.tqn,.tqn *,.tqn ::before', 'T2 light values')
rep('let M=0,r=0;function F(s){s!==M&&(M>=0&&(Z[M].classList.remove("on"),j[M].setAttribute("aria-expanded","false")),M=s,s>=0&&(Z[s].classList.add("on"),',
    'const BD=Z.map(i=>s(".bd>div",i)),BF=s=>s!==M&&BD[s].classList.add(TS[TZ.indexOf(ws)]?"tqd":"tql");let M=0,r=0;BD.forEach((s,i)=>i&&s.classList.add("tql"));'
    'function F(s){s!==M&&(M>=0&&(Z[M].classList.remove("on"),j[M].setAttribute("aria-expanded","false"),setTimeout(BF,1e3,M)),M=s,s>=0&&(BD[s].classList.remove("tql","tqd"),Z[s].classList.add("on"),', 'T2 rows')

# ---------------------------------------------------------------- G1 shader
FRAG = r'''
#ifdef GL_FRAGMENT_PRECISION_HIGH
precision highp float;
#else
precision mediump float;
#endif
// numbers that are the same for every pixel, filled by UF() below
uniform vec4 U[20];
#define uRes U[0].xy
#define uK U[0].z
#define uT U[0].w
#define uS U[1].xyz
#define iS U[1].w
#define uM0 U[2].xyz
#define uCa U[2].w
#define uM1 U[3].xyz
#define uCk U[3].w
#define uM2 U[4].xyz
#define uCr U[4].w
#define uD U[5]
#define uZ U[6]
#define uBase U[7].xyz
#define uR U[7].w
#define uC1 U[8].xyz
#define uPw U[8].w
#define uC2 U[9].xyz
#define uH U[9].w
#define uC3 U[10].xyz
#define uRr U[10].w
#define uC4 U[11].xyz
#define uAB U[12]
#define uCG U[13]
#define uTop U[14].xyz
#define uBot U[15].xyz
#define uFl U[16].xyz
#define uAbs U[17].xyz
#define uRim U[18].xyz
#define uO U[19].xyz
float smin(float a,float b,float k){float h=clamp(.5+.5*(b-a)/k,0.,1.);return mix(b,a,h)-k*h*(1.-h);}
float smax(float a,float b,float k){return -smin(-a,-b,k);}
// heart-shaped leaf along +x, notch at the outer tip: two ellipsoids, cut flat
float leaf(float x,float y,float z){
  vec4 g=vec4(.955*x+.3*y-.41,-.3*x+.955*y-.07,.955*x-.3*y-.41,.3*x+.955*y+.07)/vec4(.41,.27,.41,.27);
  float z0=z/.34,z1=z0/.34;
  vec4 k=g/vec4(.41,.27,.41,.27);
  z0*=z0;z1*=z1;
  vec2 k0=sqrt(vec2(dot(g.xy,g.xy),dot(g.zw,g.zw))+z0),k1=sqrt(vec2(dot(k.xy,k.xy),dot(k.zw,k.zw))+z1);
  k0=k0*(k0-1.)/k1;
  float e=smin(k0.x,k0.y,.07);
  e=smax(e,abs(z)-.15,.025);
  return smax(e,-x-.06,.06);
}
// p is in the stone's own axes; a leaf further back than the skip distance changes nothing
float map(vec3 p){
  float u=(p.x+p.y)*.70710678,w=(p.y-p.x)*.70710678,z=abs(p.z),d=1e3;
  vec4 x=vec4(u,w,-u,-w)-uD;
  float m=max(max(x.x,x.y),max(x.z,x.w))-uT-z;
  if(x.x>m)d=leaf(x.x,w,p.z-uZ.x);
  if(x.y>m)d=smin(d,leaf(x.y,-u,p.z-uZ.y),uK);
  if(x.z>m)d=smin(d,leaf(x.z,-w,p.z-uZ.z),uK);
  if(x.w>m)d=smin(d,leaf(x.w,u,p.z-uZ.w),uK);
  m=uCr+.07*z;
  if(u*u+w*w<m*m){vec3 q=p/vec3(.14,.14,.12);float a=length(q),b=length(q/vec3(.14,.14,.12));d=smin(d,a*(a-1.)/b+uCa,uCk);}
  return d;
}
vec3 nrm(vec3 p){
  vec3 a=uM0*.0015,b=uM1*.0015,c=uM2*.0015;
  float f=map(p+a-b-c),g=map(p-a-b+c),h=map(p-a+b-c),i=map(p+a+b+c);
  return normalize(vec3(f-g-h+i,-f-g+h+i,-f+g-h+i));
}
vec3 bgc(vec2 p){
  vec2 a=p-uAB.xy,b=p-uAB.zw,c=p-uCG.xy,g=p*iS-uCG.zw;
  vec3 col=uBase;
  col=mix(col,uC1,.7*exp(-dot(a,a)*1.9));
  col=mix(col,uC2,.75*exp(-dot(b,b)*2.6));
  col=mix(col,uC3,.6*exp(-dot(c,c)*3.2));
  return mix(col,uC4,.32*exp(-dot(g,g)*1.4));
}
// studio light, and the page behind for rays that leave forward
vec3 env(vec3 d){
  vec3 c=mix(uBot,uTop,smoothstep(-.55,.55,d.y));
  float f1=smoothstep(.16,.1,abs(d.x-.78))*smoothstep(.9,.5,abs(d.y));
  float f2=smoothstep(.1,.05,abs(d.x+.86))*smoothstep(.9,.4,abs(d.y-.1));
  c=mix(c,uFl,max(f1,f2)*.92);
  float sb1=smoothstep(.3,.24,abs(d.x+.32))*smoothstep(.15,.11,abs(d.y-.58));
  float sb2=smoothstep(.05,.02,abs(d.x-.52))*smoothstep(.5,.35,abs(d.y-.05));
  float sb3=smoothstep(.6,.4,abs(d.x-.1))*smoothstep(.03,.012,abs(d.y+.42));
  c+=sb1*vec3(2.2)+sb2*vec3(1.4,1.6,2.)+sb3*vec3(.9,1.1,1.6);
  c=mix(c,vec3(.04,.2,.78),smoothstep(.09,0.,abs(d.y+.2))*.85);
  if(d.z>.35)c=mix(c,bgc(uS.xy+d.xy*.55*uS.z/d.z),smoothstep(.35,.85,d.z)*.85);
  return c;
}
void main(){
  vec2 fc=gl_FragCoord.xy;
  vec2 p=(fc-.5*uRes)/uRes.y;
  vec2 q=(p-uS.xy)/uS.z;
  vec3 rd=normalize(vec3(q,1.6)),sc=vec3(0.);
  float alpha=0.,b=-3.2*rd.z,h=b*b-uR;
  if(h>0.&&uS.z>.02){
    float sq=sqrt(h),t=max(-b-sq,0.),tmax=-b+sq;
    vec3 od=rd.x*uM0+rd.y*uM1+rd.z*uM2;
    // the stone is flat: a ray that misses its slab, or passes the slab beyond the rim, cannot touch it
    float s0=(uH-uO.z)/od.z,s1=(-uH-uO.z)/od.z,e0=max(min(s0,s1),t),e1=min(max(s0,s1),tmax);
    vec2 r0=uO.xy+od.xy*e0,rs=od.xy*(e1-e0);
    r0+=rs*clamp(-dot(r0,rs)/max(dot(rs,rs),1e-9),0.,1.);
    if(e1>e0&&dot(r0,r0)<uRr){
      float md=1e3,mt=t;bool hit=false;
      for(int i=0;i<OUTER;i++){
        float d=map(uO+od*t);
        if(d<md){md=d;mt=t;}
        if(d<.0006){hit=true;break;}
        t+=d*.92;if(t>e1)break;
      }
      alpha=hit?1.:1.-smoothstep(0.,uPw*1.6,md);
      if(alpha>0.){
        vec3 pos=uO+od*(hit?t:mt);
        vec3 n=nrm(pos);
        float ci=clamp(dot(-rd,n),0.,1.);
        float F=.035+.965*pow(1.-ci,5.);
        vec3 hv=reflect(rd,n);
        vec3 rf=env(hv);
        vec3 ri=refract(rd,n,1./1.51),oi=ri.x*uM0+ri.y*uM1+ri.z*uM2;
        vec3 pi=pos-(n.x*uM0+n.y*uM1+n.z*uM2)*.006;float ti=.02;
        for(int i=0;i<INNER;i++){float d=-map(pi+oi*ti);if(d<.0008)break;ti+=max(d,.006);}
        vec3 ne=-nrm(pi+oi*ti);
        vec3 o,dd;
        dd=refract(ri,ne,1.46);if(dot(dd,dd)<.01)dd=reflect(ri,ne);o.r=env(dd).r;
        dd=refract(ri,ne,1.51);if(dot(dd,dd)<.01)dd=reflect(ri,ne);o.g=env(dd).g;
        dd=refract(ri,ne,1.57);if(dot(dd,dd)<.01)dd=reflect(ri,ne);o.b=env(dd).b;
        sc=mix(o*exp(-uAbs*ti*1.6),rf,F);
        sc+=pow(max(dot(hv,normalize(vec3(-.45,.75,-.5))),0.),90.)*1.4+pow(max(dot(hv,normalize(vec3(.7,.05,-.7))),0.),40.)*vec3(.35,.5,1.)*.8;
        sc+=pow(1.-ci,3.)*uRim*.35;
      }
    }
  }
  vec3 col=alpha<1.?mix(bgc(p),sc,alpha):sc;
  col+=(fract(sin(dot(fc,vec2(12.9898,78.233)))*43758.5453)-.5)/255.;
  gl_FragColor=vec4(col,1.);
}
'''


def glsl(text):
    out = ''
    for line in text.strip().split('\n'):
        line = line.split('//')[0].strip()
        if not line:
            continue
        if line.startswith('#'):
            out += ('' if out.endswith('\n') or not out else '\n') + line + '\n'
        else:
            out += line
    return out


# the same numbers the old shader derived from its nine uniforms for every pixel, once a frame
UF = '''const UB=new Float32Array(80),UL=new Float32Array(80);
function UF(W,H,e,x,y,z,tx,ty,spin,split,dark,act,hi){
const U=UB,k3=(o,r,g,b,r1,g1,b1)=>{U[o]=r+(r1-r)*dark;U[o+1]=g+(g1-g)*dark;U[o+2]=b+(b1-b)*dark},
cy=Math.cos(tx),sy=Math.sin(tx),cx=Math.cos(ty),sx=Math.sin(ty),cz=Math.cos(spin),sz=Math.sin(spin),
t=.045*e,R=1.05+.5*split+.2*hi,pw=2.2/(H*z),m=1.6*pw,q=1/Math.max(z,.05),rr=.865+.44*split+.14*hi+m;
U[0]=W;U[1]=H;U[2]=.07-.06*split;U[3]=Math.max(.27-.3*split,.07)+.26*hi;
U[4]=x;U[5]=y;U[6]=z;U[7]=q;
U[8]=cz*cy+sz*sx*sy;U[9]=cz*sx*sy-sz*cy;U[10]=cx*sy;U[11]=.6*split;
U[12]=sz*cx;U[13]=cz*cx;U[14]=-sx;U[15]=.08*(1-split)+.001;
U[16]=sz*sx*cy-cz*sy;U[17]=sz*sy+cz*sx*cy;U[18]=cx*cy;U[19]=.16+.06*hi;
for(let i=0;i<4;i++){const a=Math.abs(act-i)<.5?hi:0;U[20+i]=.02+.46*split+.14*a;U[24+i]=.08*a}
k3(28,.949,.953,.941,.022,.034,.07);U[31]=10.24-R*R;
k3(32,.8,.86,.985,.05,.11,.3);U[35]=pw;
k3(36,.93,.95,1,.07,.19,.55);U[39]=.185+.065*hi+1.2*m;
k3(40,.985,.97,.94,.02,.05,.14);U[43]=rr*rr;
k3(44,.74,.82,.99,.1,.25,.75);
U[48]=.55*Math.sin(1.3*t)+.35;U[49]=.32*Math.cos(1.1*t)+.12;U[50]=.3*Math.cos(.9*t)-.75;U[51]=.24*Math.sin(1.7*t)-.32;
U[52]=.25*Math.sin(.7*t)-.15;U[53]=.18*Math.cos(t)+.48;U[54]=x*q+.12;U[55]=y*q-.95;
k3(56,.97,.98,1,.14,.2,.4);k3(60,.3,.36,.52,0,.01,.03);k3(64,.05,.07,.13,0,0,0);k3(68,.55,.26,.02,.8,.42,.06);k3(72,.12,.25,.7,.25,.45,1);
U[76]=-3.2*U[16];U[77]=-3.2*U[17];U[78]=-3.2*U[18];
if(ls)return!0;for(let i=0;i<80;i++)if(U[i]!==UL[i])return!0;return!1}
'''.replace('\n', '')

m = re.search(r'"#ifdef GL_FRAGMENT_PRECISION_HIGH(?:[^"\\]|\\.)*"', src)
rep(m.group(0), json.dumps(glsl(FRAG)), 'G1 shader')
rep('let ss=null,is=!1,As={},ts=1,ls=!0;function os(){',
    'let ss=null,is=!1,As={},ts=1,ls=!0,GP=null,RZ=!1;' + UF + 'function os(){GP=null,is=!1;', 'G1 uniforms')
rep('ss.uniform2f(As.uRes,$.width,$.height),ss.uniform1f(As.uTime,e),ss.uniform3f(As.uS,_.x*L*.5,.5*_.y,_.s),ss.uniform2f(As.uTilt,_.tx,_.ty),'
    'ss.uniform1f(As.uSpin,_.spin),ss.uniform1f(As.uSplit,_.split),ss.uniform1f(As.uDark,_.dark),ss.uniform1f(As.uAct,_.act),ss.uniform1f(As.uHi,_.hi),'
    'ss.drawArrays(ss.TRIANGLES,0,3)),',
    'ss.uniform4fv(As.U,UB),UL.set(UB),ss.drawArrays(ss.TRIANGLES,0,3),$.style.visibility&&($.style.visibility="")),', 'G1 draw')
rep('(vs%E===0||ls)&&(ls=!1,', 'RZ&&(RZ=!1,Es()),(vs%E===0||ls)&&UF($.width,$.height,e,_.x*L*.5,.5*_.y,_.s,_.tx,_.ty,_.spin,_.split,_.dark,_.act,_.hi)&&(ls=!1,', 'G3 same')

# ---------------------------------------------------------------- G2 compile, G4 resize
rep('return ss.shaderSource(A,i),ss.compileShader(A),ss.getShaderParameter(A,ss.COMPILE_STATUS)?A:(console.error(ss.getShaderInfoLog(A)),null)}',
    'return ss.shaderSource(A,i),ss.compileShader(A),A}', 'G2 no wait 1')
rep('if(!A||!t)return!1;const l=ss.createProgram();if(ss.attachShader(l,A),ss.attachShader(l,t),ss.linkProgram(l),!ss.getProgramParameter(l,ss.LINK_STATUS))return console.error(ss.getProgramInfoLog(l)),!1;ss.useProgram(l);',
    'const l=ss.createProgram();ss.attachShader(l,A),ss.attachShader(l,t),ss.linkProgram(l);const n=()=>{'
    'if(!ss.getProgramParameter(l,ss.LINK_STATUS))return ss.isContextLost()||console.error(ss.getShaderInfoLog(A),ss.getShaderInfoLog(t),ss.getProgramInfoLog(l)),!1;ss.useProgram(l);', 'G2 no wait 2')
rep('As={},["uRes","uTime","uS","uTilt","uSpin","uSplit","uDark","uAct","uHi"].forEach(s=>As[s]=ss.getUniformLocation(l,s)),ss.viewport(0,0,$.width,$.height),!0}',
    'As={U:ss.getUniformLocation(l,"U")},ss.viewport(0,0,$.width,$.height),is=ls=!0},a=ss.getExtension("KHR_parallel_shader_compile");'
    'return a?($.style.visibility="hidden",GP=()=>{ss.isContextLost()?GP=null:ss.getProgramParameter(l,a.COMPLETION_STATUS_KHR)&&(GP=null,n()||document.documentElement.classList.add("nogl"))},!0):n()}', 'G2 poll')
rep('s=>{s.preventDefault(),is=!1}', 's=>{s.preventDefault(),is=!1,GP=null}', 'G2 lost')
rep('ss=null,is=os(),is||document.documentElement.classList.add("nogl")},!1)', 'ss=null,os()||document.documentElement.classList.add("nogl")},!1)', 'G2 restored')
rep('Es(),is=os(),is||document.documentElement.classList.add("nogl"),Fs(),',
    'Es(),Fs(),requestAnimationFrame(()=>setTimeout(()=>{os()||document.documentElement.classList.add("nogl")})),', 'G2 start after the first paint')
rep('if(is){const s=y/2+_.x*L*.5*h,', 'if(GP&&GP(),is){const s=y/2+_.x*L*.5*h,', 'G2 ask')
rep('ts>.5&&(ts-=.1,Es())', 'ts>.5&&(ts-=.1,RZ=!0)', 'G4 resize')

# ---------------------------------------------------------------- C1 cards, C2 dots, C3 still
rep('let c=-1;if(I&&i-r>1400&&E.matches){',
    '(I||HV)&&(HV=I,D.forEach((s,i)=>{let A=!1;if(f.has(s)){const t=s.getBoundingClientRect(),l=Math.max(t.top,0),o=Math.min(t.bottom,h);'
    'for(let s=i+1;s<D.length&&!A;s++){const i=Ys[s].getBoundingClientRect(),E=Math.min(t.left-i.left,i.right-t.right),e=Math.min(l-i.top,i.bottom-o);'
    'A=E>8&&e>8&&(E>44||e>44||(44-E)*(44-E)+(44-e)*(44-e)<1600)}}HC[i]=A}));'
    'let c=-1;if(I&&i-r>1400&&E.matches){', 'C1 covered')
rep('P=new IntersectionObserver(s=>{for(const i of s)i.isIntersecting?f.add', 'P=new IntersectionObserver(s=>{HV=!0;for(const i of s)i.isIntersecting?f.add', 'C1 look again')
rep('f.has(i)&&z(i,s,e)}', 'f.has(i)&&!HC[s]&&SD(i)&&z(i,s,e)}', 'C1 skip')
rep('s===M&&f.has(i)&&V(i,s,e)}', 's===M&&f.has(i)&&SD(i)&&V(i,s,e)}', 'C3 skip')
Z0 = ('const HC=[],SK=new Map;let HV=!1,Z0=null;'
      '[...D,...g].forEach(s=>s.addEventListener("contextrestored",()=>{SK.delete(s),Z0=null}));'
      # with reduced motion a chart depends only on its size and the theme colour
      'function SD(s){if(!Ls)return SK.delete(s),!0;const i=X+B+d.get(s);return SK.get(s)!==i&&(SK.set(s,i),!0)}'
      # the dots live on a canvas of their own; dots that touch each other are redrawn together, the rest are left alone
      'function ZF(s,i,A,t,l){const o=.18*t%1.2*i,E=i+"|"+A+"|"+B,h=[];'
      'if(!Z0||Z0.k!==E){const s=Z0?Z0.s:document.createElement("canvas");s.width=i,s.height=A,'
      'Z0={k:E,s,c:s.getContext("2d"),p:o,d:v.map((s,t)=>{const l=t%23==0,o=6.283*s[0],E=l?.42+.1*s[2]:.26*Math.pow(s[1],.7);return{t:l,x:.5*i+Math.cos(o)*E*i*.9,y:.5*A+Math.sin(o)*E*A*1.3}})};'
      'const t=Z0.g=Z0.d.map((s,i)=>{const A=(s.t?11.7:2.4)*B+1;return[Math.floor(s.x-A),Math.floor(s.y-A),Math.ceil(s.x+A),Math.ceil(s.y+A),[i]]});'
      'for(let s=1;s;){s=0;for(let i=0;i<t.length;i++)for(let A=t.length-1;A>i;A--){const l=t[i],o=t[A];'
      'l[0]<o[2]&&o[0]<l[2]&&l[1]<o[3]&&o[1]<l[3]&&(t[i]=[Math.min(l[0],o[0]),Math.min(l[1],o[1]),Math.max(l[2],o[2]),Math.max(l[3],o[3]),l[4].concat(o[4])],t.splice(A,1),s=1)}}'
      't.forEach(s=>s[4].sort((s,i)=>s-i))}'
      'const e=Z0.c,y=Z0.h!==l;Z0.h=l;'
      'for(const s of Z0.g){let i=y;for(const A of s[4]){const s=Z0.d[A],t=!s.t&&Math.abs(s.x-o)<40*B,l=s.t&&s.x<o;(t!==s.c||l!==s.r)&&(i=!0,s.c=t,s.r=l)}'
      'if(i){h.push(s),e.clearRect(s[0],s[1],s[2]-s[0],s[3]-s[1]);for(const i of s[4]){const s=Z0.d[i];'
      'e.fillStyle=s.t?"#1d4ed8":l,e.globalAlpha=s.t?1:s.c?.7:.22,e.beginPath(),e.arc(s.x,s.y,(s.t?4:2.4)*B,0,7),e.fill(),'
      's.r&&(e.strokeStyle="#1d4ed8",e.lineCap="round",e.lineWidth=1.4*B,e.globalAlpha=.9,e.beginPath(),e.arc(s.x,s.y,11*B,0,7),e.stroke())}}}'
      'const L=(t,l,o,E)=>{t=Math.max(0,t),l=Math.max(0,l),o=Math.min(i,o),E=Math.min(A,E),o>t&&E>l&&(s.clearRect(t,l,o-t,E-l),s.drawImage(Z0.s,t,l,o-t,E-l,t,l,o-t,E-l))};'
      'y||h.length>12?L(0,0,i,A):(L(Math.floor(Z0.p-B),0,Math.ceil(Z0.p+B),A),h.forEach(s=>L(s[0],s[1],s[2],s[3]))),'
      'Z0.p=o,s.fillStyle="#1d4ed8",s.globalAlpha=.25,s.fillRect(o-B,0,2*B,A),s.globalAlpha=1}')
rep('function z(s,i,t){const[o,E]=N(s),e=s.getContext("2d");e.clearRect(0,0,o,E);',
    Z0 + 'function z(s,i,t){const[o,E]=N(s),e=s.getContext("2d");if(0===i)return ZF(e,o,E,t,X);e.clearRect(0,0,o,E);', 'C2 dots')
m = re.search(r'if\(0===i\)\{const s=\.18\*t%1\.2\*o;v\.forEach\(.*?\}else if\(1===i\)\{', src)
rep(m.group(0), 'if(1===i){', 'C2 old branch')

# ---------------------------------------------------------------- C4 dimming
rep('.cc .dim{position:absolute;inset:0;border-radius:inherit;background:#0b1020;opacity:0;pointer-events:none}',
    '.cc .dim{position:absolute;inset:0;border-radius:inherit;background:#0b1020;opacity:0;will-change:opacity;pointer-events:none}', 'C4 dim')

# ---------------------------------------------------------------- L1 lines
rep('b[A].setAttribute("d",`M${0|a},${0|I} C${0|c},${0|I} ${0|c},${0|e} ${0|E},${0|e}`);const R=A<oi?1:0,x=t===G;b[A].style.opacity=',
    'const R=A<oi?1:0,x=t===G,J=`M${0|a},${0|I} C${0|c},${0|I} ${0|c},${0|e} ${0|E},${0|e}`,w=J+R+x;if(LV[A]===w)return;LV[A]=w,b[A].setAttribute("d",J),b[A].style.opacity=', 'L1 lines')
rep('const b=i("path",G),', 'const LV=[],b=i("path",G),', 'L1 cache')

# ---------------------------------------------------------------- P1 pulse
rep('[...D,...g,p].forEach(s=>P.observe(s));',
    '[...D,...g,p].forEach(s=>P.observe(s));{const s=new IntersectionObserver(s=>{for(const i of s)i.target.style.animationPlayState=i.isIntersecting?"":"paused"},{rootMargin:"14px"});i(".lbl .dot").forEach(i=>s.observe(i))}', 'P1 pulse')

rep('.lbl .dot{width:7px;', '.lbl .dot{position:relative;z-index:0;width:7px;', 'P1 own layer of paint')
rep('100%{box-shadow:0 0 0 0 rgba(29,78,216,0)}}', '100%{box-shadow:0 0 0 10px rgba(29,78,216,0)}}', 'P1 nothing to shrink')

# ---------------------------------------------------------------- B1 blur
BIO = 'blur(18px) saturate(1.4)'
rep(f'color:#eef2fa;-webkit-backdrop-filter:{BIO};backdrop-filter:{BIO};font-size:14.5px;', 'color:#eef2fa;font-size:14.5px;', 'B1 bio off')
rep('transform:translateY(16px);transition:opacity .5s var(--ease),transform .7s var(--ease)}',
    'transform:translateY(16px);transition:opacity .5s var(--ease),transform .7s var(--ease),-webkit-backdrop-filter 0s .5s,backdrop-filter 0s .5s}', 'B1 bio leave')
BON = f'opacity:1;transform:none;-webkit-backdrop-filter:{BIO};backdrop-filter:{BIO};transition:opacity .5s var(--ease),transform .7s var(--ease)'
rep('.pc.open .bio,.pc:focus-visible .bio{opacity:1;transform:none}', '.pc.open .bio,.pc:focus-visible .bio{' + BON + '}', 'B1 bio on')
rep('.pc:hover .bio{opacity:1;transform:none}', '.pc:hover .bio{' + BON + '}', 'B1 bio hover')
IC = 'blur(24px) saturate(1.6)'
ICT = 'transition:opacity .9s var(--ease),transform 1.1s var(--ease),filter 1s var(--ease),box-shadow .5s,border-color .5s'
rep(f'border:1px solid var(--cardb);-webkit-backdrop-filter:{IC};backdrop-filter:{IC};opacity:0;', 'border:1px solid var(--cardb);opacity:0;', 'B1 card off')
rep(ICT + ';cursor:default}', ICT + ',-webkit-backdrop-filter 0s .9s,backdrop-filter 0s .9s;cursor:default}', 'B1 card leave')
rep('.ic.in{opacity:1;transform:none;filter:none}', '.ic.in{opacity:1;transform:none;filter:none;' + f'-webkit-backdrop-filter:{IC};backdrop-filter:{IC};' + ICT + '}', 'B1 card on')

# ---------------------------------------------------------------- F1 headline flash
rep('.w{display:inline-block}', '.w{display:inline-block}[data-r=words]:not(.tqw){visibility:hidden}', 'F1 hidden until split')
rep('s.replaceWith(A)}else 1===s.nodeType&&A(s)})};A(s)});', 's.replaceWith(A)}else 1===s.nodeType&&A(s)})};A(s),s.classList.add("tqw")});', 'F1 split')

# ---------------------------------------------------------------- W1 words
rep('.in .w{opacity:1;filter:blur(0);transform:none}', '.in .w{opacity:1;filter:none;transform:none}', 'W1 words')

open(PATH, 'w', encoding='utf-8').write(src)
print('patched', os.path.normpath(PATH), len(src.encode()), 'bytes')
