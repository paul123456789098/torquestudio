import {gl,Prog,rt,into,quad,free,tex} from './gl.js';
/* What happens to light after the scene: it wanders in the glass, spreads in the film, is printed. */
const DN=`in vec2 vU;out vec4 o;uniform sampler2D a;uniform vec2 px;uniform float fst;void main(){vec3 c=vec3(0.);float w=0.;for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++){vec3 s=texture(a,vU+vec2(i,j)*px).rgb;float k=(i==0?2.:1.)*(j==0?2.:1.);if(fst>.5){s=min(s,vec3(14.));k/=1.+max(s.r,max(s.g,s.b))*.35;}c+=s*k;w+=k;}o=vec4(c/w,1.);}`;
const UP=`in vec2 vU;out vec4 o;uniform sampler2D a,b;uniform vec2 px;uniform vec3 wa,wb;void main(){vec3 c=vec3(0.);for(int j=-1;j<=1;j++)for(int i=-1;i<=1;i++)c+=texture(b,vU+vec2(i,j)*px).rgb*((i==0?2.:1.)*(j==0?2.:1.)/16.);o=vec4(texture(a,vU).rgb*wa+c*wb,1.);}`;
const SK=`in vec2 vU;out vec4 o;uniform sampler2D a;uniform float px;void main(){vec3 c=vec3(0.);float w=0.;for(int i=-20;i<=20;i++){float x=float(i)*2.4,k=exp(-abs(x)*.052);c+=max(texture(a,vU+vec2(x*px,0.)).rgb-1.3,0.)*k;w+=k;}o=vec4(c/w,1.);}`;
export const CURVE=`
vec3 print(vec3 x){x=max(x,0.);x=vec3(dot(x,vec3(.945,.045,.010)),dot(x,vec3(.026,.944,.030)),dot(x,vec3(.012,.050,.938)));
  vec3 l=log2(x/.18+.00048828),g=vec3(.80,.785,.77),t=1./(1.+exp(-(l-.10)*g)),t0=1./(1.+exp(11.1*g));t=clamp((t-t0)/(1.-t0),0.,1.);vec3 d=pow(t,vec3(1.62))*1.03;float y=dot(d,vec3(.30,.55,.15));d=y+(d-y)*1.06;
  vec3 s=clamp(1.-d*6.,0.,1.);return clamp(d+s*s*vec3(.0004,.0007,.0014),0.,1.);}
vec3 oetf(vec3 d){return mix(12.92*d,1.055*pow(max(d,vec3(1e-6)),vec3(1./2.4))-.055,step(.0031308,d));}`;
const FIN=`in vec2 vU;out vec4 o;uniform sampler2D a,b,s,n;uniform vec2 res;uniform vec4 gr;uniform float ex,ca,cs;
${CURVE}
void main(){vec2 q=vU-.5;float asp=res.x/res.y;
  // the edge of the glass is a little less sharp and splits red from blue
  vec2 e=q*dot(q*vec2(1.,1./asp),q*vec2(1.,1./asp))*ca;vec3 c=vec3(texture(a,vU+e).r,texture(a,vU).g,texture(a,vU-e).b);
  c=c*.93+texture(b,vU).rgb+texture(s,vU).rgb*vec3(1.,.55,.45)*.016;
  c*=1.-.75*(q.x*q.x*1.1+q.y*q.y*.55);vec3 d=print(c*ex);
  // grain: strongest in the middle greys, three layers of the film a little apart
  // the picture is clean: a breath of grain in the middle greys only, and half a step of the screen everywhere, so that dark slopes do not fall into bands
  vec4 g=texture(n,gl_FragCoord.xy*gr.z+gr.xy)-.5;float y=dot(d,vec3(.3,.55,.15)),k=.030*y*(1.15-y)*gr.w;d=clamp(d+(g.aaa*.8+g.rgb*.42)*k*4.6,0.,1.);vec4 h=texture(n,gl_FragCoord.xy/512.+gr.yx);o=vec4(oetf(d)+(h.rgb-h.gba)*2.2/255.,1.);}`;
export class Post{
  constructor(){this.dn=new Prog(DN);this.up=new Prog(UP);this.sk=new Prog(SK);this.fin=new Prog(FIN);this.lv=[];this.g=[0,0];this.gt=0;
    // the grain itself: 512 x 512, three layers and a common one, soft at the size of a crystal
    const N=512,m=new Float32Array(N*N),out=new Uint8Array(N*N*4),k=[.06,.24,.40,.24,.06];let sd=7;const r=()=>{sd=(sd*1664525+1013904223)>>>0;return sd/4294967296};
    for(let c=0;c<4;c++){for(let i=0;i<N*N;i+=2){const u=Math.sqrt(-2*Math.log(r()+1e-9)),v=6.28318*r();m[i]=u*Math.cos(v);m[i+1]=u*Math.sin(v)}const t=new Float32Array(N*N);for(let y=0;y<N;y++)for(let x=0;x<N;x++){let q=0;for(let j=-2;j<=2;j++)q+=m[y*N+((x+j)&511)]*k[j+2];t[y*N+x]=q}
      for(let y=0;y<N;y++)for(let x=0;x<N;x++){let q=0;for(let j=-2;j<=2;j++)q+=t[((y+j)&511)*N+x]*k[j+2];out[(y*N+x)*4+c]=Math.max(0,Math.min(255,127.5+q/.31*30))}}
    this.n=tex(out,{f:'rgba8',w:N,h:N,wrap:true});}
  size(w,h){this.lv.forEach(free);this.lv=[];this.tm?.forEach(free);this.tm=[];let a=Math.round(Math.min(960,w/2)),b=Math.round(a*h/w);for(let i=0;i<7&&Math.min(a,b)>6;i++){this.lv.push(rt(a,b));this.tm.push(rt(a,b));a>>=1;b>>=1}free(this.st);this.st=rt(this.lv[1].w,Math.max(2,this.lv[1].h>>1))}
  glow(hdr){let s=hdr;this.lv.forEach((t,i)=>{into(t);this.dn.use({a:s,px:[.75/t.w,.75/t.h],fst:i?0:1});quad();s=t});into(this.st);this.sk.use({a:this.lv[2],px:1/this.lv[2].w});quad();
    // weights from sharp to wide; red travels further, as in film without its black backing
    const W=[[.040,.034,.030],[.070,.030,.026],[.046,.018,.016],[.020,.011,.010],[.010,.008,.008],[.007,.006,.006],[.004,.004,.004]],n=this.lv.length;let b=this.lv[n-1],wb=W[n-1];
    for(let i=n-2;i>=0;i--){into(this.tm[i]);this.up.use({a:this.lv[i],b,px:[1/b.w,1/b.h],wa:W[i],wb});quad();b=this.tm[i];wb=[1,1,1]}this.b=b}
  show(hdr,cw,ch,t,{ex=1,k=1,css=1512,ca=.007}={}){this.cw0=css;if(t-this.gt>41){this.gt=t;this.g=[Math.random()*7,Math.random()*7]}into(null);this.fin.use({a:hdr,b:this.b,s:this.st,n:this.n,res:[cw,ch],gr:[this.g[0],this.g[1],1/512/(cw/this.cw0>1.4?1:.62),k],ex,ca});quad()}
}
