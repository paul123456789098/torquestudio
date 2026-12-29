import {gl,Prog,into,quad,free,tex} from '../gl.js'; import {json,bitmap} from '../assets.js'; import {pic} from '../layer.js'; import {cl,lerp,sm,s2,seg,TAU} from '../m.js'; import {typ} from '../type.js';
/* Shot five, from above: red lacquer, scratch cards on it and one coin. The lens looks straight down, the lamps of the ceiling stand in the lacquer as in still water and move slower than the floor. The coin takes the foil off, by itself or in the hand. */
const ART=[['12530df7db70','santahyper'],['4aa18b866496','1be875dcc3a6'],['9711532504dd','67ec8f3588c8'],['spinergy'],['icecoins'],['6c39961ac069'],['832caede11df'],['2414dd0de299']],FOIL=[.270,.324,.0235],CS=[.300,.415],NC=8;
// middle of each card, metres from the top of the section, and its turn
const LAY=[[.115,-.07,.085],[.47,.24,-.075],[.405,-.265,-.055],[.115,-.62,-.09],[.455,-.76,.075],[-.43,-1.05,.07],[-.095,-1.165,-.055],[.345,-1.225,.045]],WAY=[0,3,5],LAYM=[[.125,-.875,-.07],[-.125,-1.03,.06],[.115,-1.33,.05],[-.12,-1.50,-.07],[.13,-1.80,-.04],[.10,.20,.08]],WAYM=[0,3];
const HEAD=`in vec2 vU;out vec4 o;uniform vec2 win;uniform vec4 q,pool,rf,co;uniform float wy;uniform vec3 org;uniform vec4 cd[${NC}];uniform float nc;uniform sampler2D nz;
vec2 px(){return vec2(gl_FragCoord.x,q.w-gl_FragCoord.y)*q.z;}
vec2 gnd(vec2 p){return vec2((p.x-org.x)/org.z,(org.y-p.y)/org.z);}
float rb(vec2 p,vec2 b,float r){vec2 a=abs(p)-b+r;return length(max(a,0.))+min(max(a.x,a.y),0.)-r;}
float cov(float d,float s){return 1.-smoothstep(-s*1.65,s*1.65,d);}
vec2 loc(vec2 g,vec4 c){vec2 d=g-c.xy;float a=cos(c.z),b=sin(c.z);return vec2(d.x*a+d.y*b,-d.x*b+d.y*a);}
// a card keeps light from what lies under it: a dark line where it touches, a soft shape away from the lamp, a breath of shade all round
float under(vec2 g,vec4 c){vec2 l=loc(g,c);float h=c.w;if(abs(l.x)>.42||abs(l.y)>.48)return 1.;vec2 b=vec2(${(CS[0]/2).toFixed(4)},${(CS[1]/2).toFixed(4)});float d=rb(l,b,.012),e=rb(loc(g-vec2(.0095,-.0135)*(1.+h*5.),c),b,.012);
  return (1.-.55*cov(d,.0022))*(1.-.66*cov(e,.0085*(1.+h*5.)))*(1.-.42*cov(d-.006,.045));}
float coin(vec2 g){if(co.z<=0.)return 1.;vec2 d=g-co.xy;float r=length(d),e=length(d-vec2(.0070,-.0105));return (1.-.55*cov(r-co.w,.0022))*(1.-.60*cov(e-co.w,.0060));}
// the lamp: a pool of light that stays with the camera
float key(vec2 p){vec2 d=(p+vec2(0.,wy)-pool.xy)/pool.w;return 1.12/pow(1.+dot(d*vec2(.72,1.),d*vec2(.72,1.))*pool.z,1.5);}
// what hangs over the floor: soft boxes with one bare tube beside each. b: how rough the thing is that mirrors them
float slab(vec2 m,vec2 c,vec2 h,float a,float b){m-=c;float C=cos(a),S=sin(a);m=abs(vec2(m.x*C+m.y*S,-m.x*S+m.y*C));vec2 k=1./(1.+exp((m-h)/(b*.42)));return k.x*k.y;}
float box(vec2 m,vec2 c,vec2 h,float a,float b){vec2 d=m-c;float C=cos(a),S=sin(a);d=vec2(d.x*C+d.y*S,-d.x*S+d.y*C);return slab(m,c,h,a,b)*mix(.35,1.25,smoothstep(-h.x,h.x,d.x));}
float env(vec2 m,float b){float e=.04;e+=box(m,vec2(.50,.60),vec2(.44,.155),-.34,.022+b)*1.4+box(m,vec2(.30,-.24),vec2(.50,.150),-.34,.022+b)*1.4;return e+slab(m,vec2(.40,.20),vec2(.9,.8),-.34,.30+b)*.12;}`;
const FLOOR=HEAD+`uniform vec4 ty;
void main(){vec2 p=px(),g=gnd(p);
  // lacquer is never quite flat
  vec2 w=(texture(nz,g*.62).rg-.5)*.030+(texture(nz,g*2.1+.37).ba-.5)*.0060+(texture(nz,g*7.3+.11).rg-.5)*.0010;
  float s=1.;for(int i=0;i<${NC};i++){if(float(i)>=nc)break;s*=under(g,cd[i]);}s*=coin(g);
  float L=key(p),occ=1.;if(ty.z>0.){float d=(p.y-ty.x)/ty.y;occ=smoothstep(-.10,.42,d);}
  vec2 m=vec2(p.x-win.x*.5,-p.y-wy)/org.z+rf.xy+w;float e=env(m,.004)*mix(1.,s,.35)*occ;
  vec3 c=vec3(.42,.0036,.0042)*L*s*mix(.25,1.,occ)+vec3(1.,.985,.96)*e*.042;
  o=vec4(c,1.);}`;
const CARDS=HEAD+`uniform sampler2D face,art,fest,sc;uniform vec4 at;uniform float id,done,t,hf;uniform vec2 se,tilt;
// where the coin has been: long streaks from its rim, and the foil tears in crumbs along them
float SC(vec2 a){float s=texture(sc,a).r;return s<.012?0.:s+(texture(nz,a*vec2(6.1,7.3)).r-.5)*.42+(texture(nz,a*vec2(19.,22.8)).g-.5)*.30;}
void main(){vec2 p=px(),g=gnd(p),l=loc(g,at);float u=1./org.z,d=rb(l,vec2(${(CS[0]/2).toFixed(4)},${(CS[1]/2).toFixed(4)}),.012),M=clamp(.5-d/u,0.,1.);if(M<=0.)discard;
  float s=1.;for(int i=0;i<${NC};i++){if(float(i)>=nc)break;if(float(i)>id)s*=under(g,cd[i]);}s*=coin(g);
  float L=key(p)*(1.+dot(l,vec2(-.30,.42)));vec2 m=vec2(p.x-win.x*.5,-p.y-wy)/org.z+rf.xy*vec2(.9,1.)+tilt+l*1.35;float gl=env(m,.050);
  vec3 K=vec3(1.,.985,.955);vec2 f=vec2(l.x/${CS[0].toFixed(4)}+.5,.5-l.y/${CS[1].toFixed(4)});vec4 fc=texture(face,f);vec2 a=vec2(l.x/${FOIL[0].toFixed(4)}+.5,.5-(l.y-${FOIL[2].toFixed(4)})/${FOIL[1].toFixed(4)});vec2 ed=min(a,1.-a)/max(fwidth(a),vec2(1e-5));float in_=clamp(min(ed.x,ed.y)+.5,0.,1.);
  vec3 col=fc.rgb*K*L*s*.98+K*gl*.018;
  if(in_>0.){float S=SC(a),gx=SC(a+vec2(se.x,0.))-SC(a-vec2(se.x,0.)),gy=SC(a+vec2(0.,se.y))-SC(a-vec2(0.,se.y));
    float w=hf<.5?0.:smoothstep(-.02,.02,done*1.3-.15-(a.x*.72+a.y*.28));vec3 A=mix(texture(art,a).rgb,texture(fest,a).rgb,w);A+=hf*smoothstep(.05,.0,abs(done*1.3-.15-(a.x*.72+a.y*.28)))*step(.001,done)*step(done,.999)*.8;
    // silver latex: it answers the lamps softly, with a long sheen that walks as the page moves
    float fl=texture(nz,a*vec2(23.,27.6)).r-.5,sh=env(m+vec2(l.y*.5,l.y*1.6)+fl*.010,.10);vec3 fo=vec3(.80,.81,.83)*(L*s*.30+sh*.42*mix(.6,1.,s))*(1.+fl*.08);
    float k=smoothstep(.46,.56,S);vec3 ar=A*K*L*s*1.12+K*gl*.040,fi=fo*mix(vec3(1.),vec3(.60,.60,.61),fc.a*.9);
    // the foil has a thickness: its torn edge is lit from one side and dark from the other
    float re=clamp(gx*-.86+gy*-.5,-1.,1.);fi*=1.+re*1.1*smoothstep(.05,.40,abs(gx)+abs(gy));ar*=1.-.5*smoothstep(.0,.6,re)*(1.-smoothstep(.60,.95,S));col=mix(col,mix(fi,ar,k),in_);}
  // board has an edge: the side to the lamp shines, the other one does not
  vec2 n=vec2(rb(l+vec2(u,0.),vec2(${(CS[0]/2).toFixed(4)},${(CS[1]/2).toFixed(4)}),.012)-d,rb(l+vec2(0.,u),vec2(${(CS[0]/2).toFixed(4)},${(CS[1]/2).toFixed(4)}),.012)-d)/u;float r=smoothstep(-2.2*u,-.3*u,d);col=mix(col,col*(1.+.42*dot(n,normalize(vec2(-.6,.8)))),r);
  o=vec4(col*M,M);}`;
const QV=`uniform vec4 bx;uniform vec2 win;out vec2 vU;void main(){vec2 c=vec2(gl_VertexID&1,gl_VertexID>>1);vU=c;vec2 w=mix(bx.xy,bx.zw,c);gl_Position=vec4(w.x/win.x*2.-1.,1.-w.y/win.y*2.,0.,1.);}`;
const COIN=`in vec2 vU;out vec4 o;uniform sampler2D at,al;uniform vec4 gr;uniform vec3 s,cg;uniform float a,lx,lv;vec3 F(float j,vec2 u){return pow(texture(at,(vec2(mod(j,gr.x),floor(j/gr.x))+u)/gr.xy).rgb,vec3(2.2))*s;}
void main(){vec2 u=vU;float A=texture(al,u).r;if(A<.004)discard;float k=a*gr.z,f=floor(k),r=k-f;vec3 g=vec3(0.);for(int i=0;i<2;i++){float w=i==0?1.-r:r,an=(r-float(i))*6.2831853/gr.z;vec2 d=(u-vec2(.5,.47))*vec2(1.,1./.94);d=vec2(d.x*cos(an)-d.y*sin(an),d.x*sin(an)+d.y*cos(an))*vec2(1.,.94)+vec2(.5,.47);g+=F(mod(f+float(i),gr.z),clamp(d,.004,.996))*w;}
  vec2 e=(u-vec2(.5,.47))*vec2(1.,1.06);float rr=length(e)/.40,an=atan(e.y,e.x),lu=mix(1.,.34+1.45*pow(abs(cos(an-lx)),7.)+.30*pow(abs(cos(an-lx+1.25)),16.),smoothstep(.04,.42,rr)*(1.-smoothstep(.93,1.,rr))),b=g.r;b=b*(.35+.95*b/(b+.45))*1.55;
  vec3 c=b*lu*lv*cg*.62+g.g*lu*lv*vec3(.50,.012,.008)+g.b*.16*cg;o=vec4(c*A,A);}`;
/* shreds of foil: they lie where they fell */
const CV=`layout(location=0) in vec4 a;layout(location=1) in vec4 b;uniform vec3 org;uniform float sd;uniform vec2 win;out vec2 q;out vec3 k;void main(){vec2 e=vec2(gl_VertexID&1,gl_VertexID>>1)*2.-1.;q=e*1.15;vec2 d=q*b.xy;float c=cos(a.z),s=sin(a.z);d=vec2(d.x*c-d.y*s,d.x*s+d.y*c);vec2 g=a.xy+d+sd*vec2(.0011+a.w*.30,-.0016-a.w*.42);vec2 w=vec2(org.x+g.x*org.z,org.y-(g.y+a.w*.36*(1.-sd))*org.z);k=vec3(b.z,b.w,a.z);gl_Position=vec4(w.x/win.x*2.-1.,1.-w.y/win.y*2.,0.,1.);}`;
const CF=`in vec2 q;in vec3 k;out vec4 o;uniform float sd,lv;void main(){float an=atan(q.y,q.x),r=length(q),R=.80+.17*sin(an*3.+k.x*40.)+.11*sin(an*7.+k.x*97.)+.06*sin(an*13.+k.x*31.),m=1.-smoothstep(R-.16,R+.02,r);if(m<=.01)discard;if(sd>.5){o=vec4(0.,0.,0.,m*.5);return;}
  float y=q.y+.25*sin(q.x*2.6+k.x*9.),cu=clamp(.5+.62*y*sin(k.z+.8)+.45*(1.-y*y)*k.x,0.,1.);o=vec4(vec3(.86,.87,.90)*lv*mix(.12,.95,cu*cu)*(.45+.55*k.y)*m,m);}`;
let va=null;const card=()=>{va||=gl.createVertexArray();gl.bindVertexArray(va);gl.drawArrays(gl.TRIANGLE_STRIP,0,4)};
export class Promo{
  constructor(view,el,drum,o={}){this.view=view;this.el=el;this.drum=drum;this.ph=o.ph||0;this.page=!!o.ph;this.lay=(this.ph?LAYM:LAY).map(c=>c.slice());this.n=this.lay.length;this.way=this.ph?WAYM:WAY;this.par=[0,0];this.pw=[0,0];this.m={x:0,y:0,a:0,on:0};this.pt=null;this.lift=this.lay.map(()=>0);this.scr=this.lay.map(()=>0);this.done=this.lay.map(()=>0);this.C=[];this.bind()}
  async load(sk){this.sk=sk;const RJ=this.RJ=await json('coin.json');this.R={};await Promise.all([pic('ln_coin.avif').then(t=>this.R.coin=t),pic('ln_coina.avif',{f:'r8'}).then(t=>this.R.coina=t),this.cards()]);this.p={fl:new Prog(FLOOR),cd:new Prog(CARDS,QV),co:new Prog(COIN,QV),cr:new Prog(CF,CV)};
    const n=this.nc=240;this.cA=new Float32Array(n*4);this.cB=new Float32Array(n*4);this.cn=0;this.va=gl.createVertexArray();gl.bindVertexArray(this.va);this.vb=[this.cA,this.cB].map((d,k)=>{const b=gl.createBuffer();gl.bindBuffer(gl.ARRAY_BUFFER,b);gl.bufferData(gl.ARRAY_BUFFER,d,gl.DYNAMIC_DRAW);gl.enableVertexAttribArray(k);gl.vertexAttribPointer(k,4,gl.FLOAT,false,0,0);gl.vertexAttribDivisor(k,1);return b});gl.bindVertexArray(null);this.fly=[];this.ready=true}
  layout(W,H){this.W=W;this.H=H;const r=this.el.getBoundingClientRect();this.bd=r.top+scrollY;this.hb=r.height;this.s=this.ph?690*W/390:1040*Math.max(W/1512,.52);const d=this.drum;this.top=d?.at!=null?d.at+d.S2+.05*H:this.bd-H;const wp=this.ph?[1.15,.42]:[1.42,.68];this.yw=this.bd+this.hb-wp[0]*H;this.h=this.yw+(wp[0]-wp[1])*H-this.top}
  async cards(){this.mw=this.ph?540:760;this.mh=this.mw*1.2;const W=900,H=1245,f=document.createElement('canvas');f.width=W;f.height=H;const g=f.getContext('2d');g.fillStyle='#f3efe7';g.fillRect(0,0,W,H);g.fillStyle='#0b0b0c';g.fillRect(36,1062,828,136);g.fillStyle='#fff';typ(g,700,76,'expanded',-1.5);const T='SCRATCH WIN';g.fillText(T,66,1157);const w=g.measureText(T).width;typ(g,700,30,'expanded',-1);g.fillText('TM',66+w+6,1126);
    // what is overprinted on the foil goes to the alpha
    const k=document.createElement('canvas');k.width=W;k.height=H;const q=k.getContext('2d');q.fillStyle='#fff';q.save();q.translate(W/2,548);q.rotate(-.42);typ(q,720,31,'expanded',.6);q.textAlign='center';for(let r=-22;r<=22;r++)for(let c=-5;c<=5;c++)q.fillText('SCRATCH WIN',c*306+(r&1)*153,r*58);q.restore();const a=g.getImageData(0,0,W,H),b=q.getImageData(0,0,W,H);for(let i=0;i<a.data.length;i+=4){const v=[0,1,2].map(j=>Math.pow(a.data[i+j]/255,2.2)*255);a.data[i]=v[0];a.data[i+1]=v[1];a.data[i+2]=v[2];a.data[i+3]=b.data[i+3]}
    this.face=tex(new Uint8Array(a.data.buffer),{w:W,h:H,mip:true,ani:8});this.C=await Promise.all(this.lay.map(async(_,i)=>{const[a,b]=await Promise.all(ART[i].map(async n=>{const x=await bitmap('c_'+n+'.webp'),t=tex(x,{f:'srgb8',mip:true,ani:8});x.close?.();return t}));const m=document.createElement('canvas');m.width=this.mw;m.height=this.mh;const g=m.getContext('2d',{willReadFrequently:true});g.fillStyle='#000';g.fillRect(0,0,m.width,m.height);return{a,b,g,c:m,t:tex(m,{f:'r8'}),n:0,d:0}}))}
  bind(){const mv=e=>{if(e.pointerType==='mouse')this.pw=[e.clientX/this.W*2-1,e.clientY/this.H*2-1];if(!this.vis||!this.s||(e.pointerType==='touch'&&!this.ph))return;const p=this.w2g(e.clientX,e.clientY),over=e.clientY>(this.fl??0)&&!e.target.closest?.('a,button,header,h2,h3,p')&&e.target.closest?.('#promo,#games');this.pt=over?p:null;const c=over&&this.near(p)<.06?'none':'';if(c!==this.cu){this.cu=c;this.el.style.cursor=c}this.view.wake()};addEventListener('pointermove',mv);addEventListener('pointerdown',mv);document.addEventListener('pointerleave',()=>{this.pt=null});for(const k of['pointerup','pointercancel'])addEventListener(k,e=>{if(e.pointerType!=='mouse')this.pt=null})}
  drop(){}
  marks(){const w=this.way;return w.map(i=>this.bd-this.lay[i][1]*this.s-this.H*.5)}
  rest(){this.m.on=0;this.fin=null;this.cn=0;this.fly=[];this.C.forEach((c,i)=>{this.scr[i]=this.done[i]=0;c.g.globalCompositeOperation='source-over';c.g.fillStyle='#000';c.g.fillRect(0,0,this.mw,this.mh);c.n=0;c.dirty=true})}
  w2g(x,y){return[(x-this.W/2)/this.s,(this.oy-y)/this.s]}
  near(p){let b=9;for(const c of this.lay){const e=[p[0]-c[0],p[1]-c[1]],cs=Math.cos(c[2]),sn=Math.sin(c[2]);b=Math.min(b,Math.hypot(Math.max(Math.abs(e[0]*cs+e[1]*sn)-.15,0),Math.max(Math.abs(e[1]*cs-e[0]*sn)-.2075,0)))}return b}
  // the card that lies on top at this place, or the nearest one
  under(x,y){let b=-1,m=.05;for(let i=0;i<this.n;i++){const c=this.lay[i],e=[x-c[0],y-c[1]],cs=Math.cos(c[2]),sn=Math.sin(c[2]),d=Math.hypot(Math.max(Math.abs(e[0]*cs+e[1]*sn)-.15,0),Math.max(Math.abs(e[1]*cs-e[0]*sn)-.2075,0));if(d<=m){m=d;b=i}}return b}
  // the rim of the coin is a brush of fine bristles, each presses harder or softer along the way
  scratch(x0,y0,x1,y1){const mw=this.mw,mh=this.mh,w=.064/FOIL[0]*mw,N=this.ph?20:28,hs=n=>{const v=Math.sin(n)*43758.5453;return v-Math.floor(v)},no=(k,x)=>{const i=Math.floor(x),f=x-i,u=f*f*(3-2*f);return hs(i*12.9898+k*78.233)*(1-u)+hs((i+1)*12.9898+k*78.233)*u};
    const top=this.only??this.under(x1,y1);this.C.forEach((c,i)=>{if(i!==top||this.done[i]>=1)return;const C=this.lay[i],cs=Math.cos(C[2]),sn=Math.sin(C[2]),L=(x,y)=>{const a=x-C[0],b=y-C[1];return[((a*cs+b*sn)/FOIL[0]+.5)*mw,(.5-((b*cs-a*sn)-FOIL[2])/FOIL[1])*mh]},p=L(x0,y0),q=L(x1,y1);if(Math.max(p[0],q[0])<-w/2||Math.min(p[0],q[0])>mw+w/2||Math.max(p[1],q[1])<-w/2||Math.min(p[1],q[1])>mh+w/2)return;const g=c.g,dx=q[0]-p[0],dy=q[1]-p[1],l=Math.hypot(dx,dy);if(l<.3)return;const ux=dx/l,uy=dy/l,nx=-uy,ny=ux,M=Math.max(1,Math.ceil(l/9)),st=l/M;g.globalCompositeOperation='lighten';g.lineCap='butt';g.lineWidth=w/N*1.7;
      for(let s=0;s<M;s++){const D=c.d+=st,a=s*st-.8,b=(s+1)*st+.8,sh=(no(1,D/w*.9)-.5)*.34;for(let k=0;k<N;k++){const t=(k+.5)/N*2-1,o=t*w*.5,e=Math.abs(t+sh),v=(1-cl((e-.50)/.46))*1.12+(no(k+7,D/(w*1.1))-.5)*.80+(no(k+61,D/(w*.33))-.5)*.34-.10;if(v<.05)continue;const z=Math.min(255,v*255)|0;g.strokeStyle=`rgb(${z},${z},${z})`;g.beginPath();g.moveTo(p[0]+ux*a+nx*o,p[1]+uy*a+ny*o);g.lineTo(p[0]+ux*b+nx*o,p[1]+uy*b+ny*o);g.stroke()}}
      c.dirty=true;const inx=q[0]>-6&&q[0]<mw+6&&q[1]>-6&&q[1]<mh+6;if(inx&&this.scr[i]<.75&&Math.random()<l*400/mw*.030)this.crumb(x1,y1,ux,uy);c.n+=l;if(c.n>mw*.6){c.n=0;const d=g.getImageData(0,0,mw,mh).data;let a=0,b=0;for(let k=0;k<d.length;k+=596){b++;if(d[k]>128)a++}this.scr[i]=a/b;if(a/b>.50)this.fin=i}})}
  crumb(x,y,dx,dy){const i=this.cn%this.nc;this.cn++;const a=Math.random()*TAU;this.fly.push({i,x:x+(Math.random()-.5)*.03,y:y+(Math.random()-.5)*.03,vx:Math.cos(a)*.16*Math.random()+dx*.10,vy:Math.sin(a)*.16*Math.random()-dy*.10,z:.004,vz:.10+Math.random()*.32,a:Math.random()*TAU,va:(Math.random()-.5)*26,w:.0011+Math.random()**2*.0042,h:.0008+Math.random()*.0014,s:Math.random(),b:.5+Math.random()*.5})}
  // the way of the coin: over every second card, line by line, then on to the next
  path(q){const Z=[[-.30,.205],[.17,.145],[-.16,.075],[.17,.050],[-.165,-.015],[.17,-.040],[-.15,-.095],[.15,-.115],[.03,-.300]],n=this.way.length,f=cl(q,0,n-1e-4),i=Math.floor(f),u=f-i,C=this.lay[this.way[i]],N=this.lay[this.way[Math.min(n-1,i+1)]],cs=Math.cos(C[2]),sn=Math.sin(C[2]),at=(c,s,D,z)=>[D[0]+z[0]*c-z[1]*s,D[1]+z[0]*s+z[1]*c],e=.80;
    if(u<e||i===n-1){const F=Math.min(1,u/e)*(Z.length-1),j=Math.min(Z.length-2,F|0),v=F-j,w=lerp(v,s2(v),.6);return at(cs,sn,C,[lerp(Z[j][0],Z[j+1][0],w),lerp(Z[j][1],Z[j+1][1],w)])}
    const a=at(cs,sn,C,Z[Z.length-1]),b=at(Math.cos(N[2]),Math.sin(N[2]),N,Z[0]),w=s2((u-e)/(1-e));return[lerp(a[0],b[0],w),lerp(a[1],b[1],w)]}
  tick(dt,y,t){const H=this.H,s=this.s,D=this.drum;this.y=y;const past=Math.max(0,y-this.yw),e=.26*H;this.hold=past-e*(1-Math.exp(-past/e));this.oy=this.bd-y+this.hold;const vy=g=>this.oy-g*s;this.fl=D?Math.max(0,Math.min(H,D.axis(y))):0;
    for(let a=0;a<2;a++)this.par[a]+=(this.pw[a]-this.par[a])*(1-Math.exp(-dt*4));
    const m=this.m,way=this.way,ds=way.map(i=>this.bd-this.lay[i][1]*s),qAt=()=>{const Y=y+H*.80;let q=0;for(let i=0;i<way.length;i++){const a=ds[i],b=i+1<way.length?ds[i+1]:a+H*.55;if(Y>=a)q=i+Math.min(.999,(Y-a)/Math.max(H*.40,b-a))}return q},q=qAt(),inP=vy(this.lay[way[0]][1])<H*1.05;
    const move=(nx,ny)=>{const ox=m.x,oy=m.y,l=Math.hypot(nx-ox,ny-oy);if(l<1e-6)return;m.a+=((nx-ox)*.9-(ny-oy)*1.6)*1.15;const c=Math.min(24,Math.ceil(l/.012));for(let k=0;k<c;k++)this.scratch(lerp(ox,nx,k/c),lerp(oy,ny,k/c),lerp(ox,nx,(k+1)/c),lerp(oy,ny,(k+1)/c));m.x=nx;m.y=ny};
    if(inP&&this.C.length){if(!m.on){m.on=1;this.qd=0;[m.x,m.y]=this.path(0)}this.only=this.pt?null:way[Math.min(way.length-1,Math.floor(this.qd))];const t0=this.pt||this.path(this.qd),far=Math.hypot(t0[0]-m.x,t0[1]-m.y);if(this.pt||far>.003){const e=1-Math.exp(-dt*(this.pt?22:12));move(m.x+(t0[0]-m.x)*e,m.y+(t0[1]-m.y)*e);if(!this.pt&&Math.abs(q-this.qd)>.6)this.qd+=(q-this.qd)*(1-Math.exp(-dt*3))}else{const d=cl((q-this.qd)*(1-Math.exp(-dt*11)),-dt*1.5,dt*1.5);if(Math.abs(q-this.qd)>2e-4){const n=Math.max(1,Math.ceil(Math.abs(d)/.006)),q0=this.qd;for(let i=1;i<=n;i++)move(...this.path(q0+d*i/n));this.qd=q0+d}}}else m.on=0;
    if(this.fin!=null){const i=this.fin;this.done[i]=Math.min(1,this.done[i]+dt*1.1);if(this.done[i]>=1)this.fin=null}
    this.fly=this.fly.filter(c=>{c.vz-=5.*dt;c.z+=c.vz*dt;c.x+=c.vx*dt;c.y+=c.vy*dt;c.a+=c.va*dt;const o=c.i*4,rest=c.z<=0;if(rest)c.z=0;this.cA.set([c.x,c.y,c.a,c.z],o);this.cB.set([c.w,c.h,c.s,c.b],o);this.cd=true;return!rest});return true}
  draw(cx){const{hdr,sc,W=this.W,H=this.H}=cx,P=this.p,s=this.s,oy=this.bd-cx.y+(this.hold||0),off=cx.y-cx.sy,org=[W/2,oy,s],D=this.drum,yc=D?D.axis(this.y)-off:-1e6,y0=Math.max(0,yc);if(y0>=H)return;into(hdr);gl.enable(gl.SCISSOR_TEST);cx.clip(y0,H);gl.disable(gl.BLEND);const px=this.par[0],py=this.par[1],Hw=this.H;
    const cd=new Float32Array(NC*4);this.lay.forEach((c,i)=>cd.set([...c,this.lift[i]],i*4));const u={win:[W,H],q:[0,0,1/sc,cx.qh],org,nz:this.sk.tAir,cd,nc:this.n,co:[this.m.x,this.m.y,this.m.on?1:0,.0465],wy:off,pool:[W*(.58-px*.05),Hw*(.42-py*.04),2.5,Hw],rf:[.10-px*.070,(this.oy/s)*.62+.60+py*.05,0,0]};
    P.fl.use({...u,ty:[yc+(D?D.R:0),H,yc>-H?1:0,0]});quad();gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE_MINUS_SRC_ALPHA);
    this.C.forEach((c,i)=>{const L=this.lay[i],X=W/2+L[0]*s,Y=oy-L[1]*s,r=.262*s;if(c.dirty&&Y+r>0&&Y-r<H){c.dirty=false;gl.activeTexture(gl.TEXTURE15);gl.bindTexture(gl.TEXTURE_2D,c.t.t);gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,gl.RED,gl.UNSIGNED_BYTE,c.c)}if(Y+r<y0||Y-r>H)return;
      P.cd.use({...u,bx:[X-r,Y-r,X+r,Y+r],face:this.face,art:c.a,fest:c.b||c.a,hf:c.b?1:0,sc:c.t,se:[1.5/this.mw,1.5/this.mh],at:[...L,0],id:i,done:this.done[i],tilt:[Math.sin(i*2.4)*.16,Math.cos(i*1.7)*.20]});card()});
    const lv=.92;if(this.cn){if(this.cd){this.cd=false;for(const[k,d]of[[0,this.cA],[1,this.cB]]){gl.bindBuffer(gl.ARRAY_BUFFER,this.vb[k]);gl.bufferSubData(gl.ARRAY_BUFFER,0,d)}}for(const sd of[1,0]){P.cr.use({...u,sd,lv});gl.bindVertexArray(this.va);gl.drawArraysInstanced(gl.TRIANGLE_STRIP,0,4,Math.min(this.cn,this.nc))}}
    if(this.m.on){const c=this.RJ,z=c.size/2,m=this.m,X=W/2+m.x*s,Y=oy-m.y*s;P.co.use({...u,at:this.R.coin,al:this.R.coina,gr:[c.nx,c.ny,c.n,0],s:c.s,cg:[1.,.70,.27],lv,lx:-.92+px*.5,a:((m.a%1)+1)%1,bx:[X-z*s,Y-z*s,X+z*s,Y+z*s]});card()}
    gl.disable(gl.BLEND);gl.disable(gl.SCISSOR_TEST)}
}
