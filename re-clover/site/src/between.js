// between two frames of the casting shot. The camera and the glass both move from one frame to the next, so a plain dissolve shows everything twice.
// Here the ground of both frames is brought to one place, the leaf is laid over it by its own movement, and only then the two pictures are mixed
import {mix} from './math.js';
const HEAD='precision highp float;precision highp int;precision highp sampler2D;';
const BG=HEAD+`uniform sampler2D uA,uB,uMa,uMb;uniform mat3 uGa,uGb,uIg;uniform float uK;uniform vec2 uS;uniform sampler2D uAr;uniform vec4 uAb,uFr;out vec4 o;
vec2 g(mat3 m,vec2 p){vec3 q=m*vec3(p,1.);return q.xy/q.z;}
void main(){vec2 p=gl_FragCoord.xy/uS,a=g(uGa,p),b=g(uGb,p);vec3 A=texture(uA,a).rgb,B=texture(uB,b).rgb;A*=A;B*=B;float k=uK;
 // the melt keeps running between the frames: every place of the mould turns from one picture to the next when the front reaches it
 if(uFr.w>0.){vec2 t=(g(uIg,p)-uAb.xy)/(uAb.zw-uAb.xy);if(t.x>0.&&t.y>0.&&t.x<1.&&t.y<1.){float r=texture(uAr,t).r*8.;k=mix(k,smoothstep(-.10,.10,uFr.z-r),smoothstep(uFr.x-.30,uFr.x,r)*(1.-smoothstep(uFr.y,uFr.y+.30,r))*smoothstep(0.,.10,t.y)*smoothstep(0.,.04,min(min(t.x,1.-t.x),1.-t.y)));}}
 float wa=(1.-k)*(1.-texture(uMa,a).r),wb=k*(1.-texture(uMb,b).r),w=wa+wb;o=vec4(sqrt(mix(mix(A,B,k),(A*wa+B*wb)/max(w,1e-4),smoothstep(0.,.02,w))),1.);}`;
const VS=HEAD+`uniform sampler2D uV;uniform vec4 uA0,uA1,uA2,uB0,uB1,uB2,uZa,uZb,uBx;uniform float uK,uH;out vec3 va,vb;out vec2 vm;out float vz;
void main(){vec2 v=texelFetch(uV,ivec2(gl_VertexID%512,gl_VertexID/512),0).xy*9.;vec4 P=vec4(v,uH,1.);va=vec3(dot(uA0,P),dot(uA1,P),dot(uA2,P));vb=vec3(dot(uB0,P),dot(uB1,P),dot(uB2,P));vm=(v-uBx.xy)/(uBx.zw-uBx.xy);vz=mix(dot(uZa,P),dot(uZb,P),uK);vec3 c=mix(va,vb,uK);gl_Position=vec4(c.x*2.-c.z,c.y*2.-c.z,0.,c.z);}`;
const LEAF=HEAD+`in vec3 va,vb;in vec2 vm;in float vz;uniform sampler2D uA,uB,uP;uniform float uK,uM;out vec4 o;
void main(){float s=(texture(uP,vm).r-.5)*1.24,z=smoothstep(-.55,-.14,vz);if(uM>.5){o=vec4(smoothstep(-.44,-.07,s)*z);return;}vec3 A=texture(uA,va.xy/va.z).rgb,B=texture(uB,vb.xy/vb.z).rgb;o=vec4(sqrt(mix(A*A,B*B,uK)),smoothstep(-.60,-.05,s)*z);}`;
const inv=m=>{const[a,b,c,d,e,f,g,h,i]=m,A=e*i-f*h,B=f*g-d*i,C=d*h-e*g,D=a*A+b*B+c*C;return[A/D,(c*h-b*i)/D,(b*f-c*e)/D,B/D,(a*i-c*g)/D,(c*d-a*f)/D,C/D,(b*g-a*h)/D,(a*e-b*d)/D]};
const mul=(a,b)=>{const o=[];for(let r=0;r<3;r++)for(let c=0;c<3;c++)o.push(a[r*3]*b[c]+a[r*3+1]*b[3+c]+a[r*3+2]*b[6+c]);return o},T=m=>[m[0],m[3],m[6],m[1],m[4],m[7],m[2],m[5],m[8]];
export function makeBetween(K,G,W=1920,H=1050){const gl=K.gl,U=s=>Uint8Array.from(atob(s),c=>c.charCodeAt(0)),pb=K.prog(BG),pl=K.prog(LEAF,VS);
  const raw=new Int16Array(U(G.v).buffer),rows=Math.ceil(G.n/512),f=new Float32Array(512*rows*2);for(let i=0;i<raw.length;i++)f[i]=raw[i]/32767;
  const uV=K.tex(512,rows,'RG32F','RG','FLOAT',f,{near:1}),uP=K.tex(G.ms,G.ms,'R8','RED','UNSIGNED_BYTE',U(G.p)),out=K.rt(W,H,'RGB10_A2','RGBA','UNSIGNED_INT_2_10_10_10_REV'),ma=K.rt(480,262,'RGBA8','RGBA','UNSIGNED_BYTE'),mb=K.rt(480,262,'RGBA8','RGBA','UNSIGNED_BYTE');
  const net=(i,j,k,m,A,B)=>{const a=G.m[Math.max(0,i-G.i0)],b=G.m[Math.max(0,j-G.i0)];K.use(pl,{uV,uP,uA:A||uP,uB:B||uP,uA0:a.slice(0,4),uA1:a.slice(4,8),uA2:a.slice(8),uB0:b.slice(0,4),uB1:b.slice(4,8),uB2:b.slice(8),uZa:G.q[Math.max(0,i-G.i0)],uZb:G.q[Math.max(0,j-G.i0)],uBx:G.b,uK:k,uH:G.z,uM:m});gl.drawArrays(gl.TRIANGLES,0,G.n)};
  const clear=r=>{K.to(r);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT)};let was='';
  const ar=G.ar?K.tex(G.as_[0],G.as_[1],'R8','RED','UNSIGNED_BYTE',U(G.ar)):null,run=p=>G.gm*1.12*Math.pow(Math.min(1,Math.max(0,(p-.49)/.25)),.82);
  const at=x=>{const i=Math.min(G.g.length-2,Math.floor(x));return G.g[i].map((v,n)=>mix(v,G.g[i+1][n],x-i))};
  /** the picture at the share k of the way from frame i to frame j; with x, the flat stone of frame i as it is seen from the place x */
  const go=(A,B,i,j,k,x)=>{const Q=x===undefined?G.g[i].map((v,n)=>mix(v,G.g[j][n],k)):at(x),I=inv(Q),up=j>G.i0;clear(ma);if(up)net(i,i,0,1);clear(mb);if(up)net(j,j,0,1);
    const pour=ar&&j>i&&i>15&&i<31;K.to(out);K.use(pb,{uA:A,uB:B,uMa:ma.t,uMb:mb.t,uGa:T(mul(G.g[i],I)),uGb:T(mul(G.g[j],I)),uK:k,uS:[W,H],uAr:ar||uP,uIg:T(mul(G.g[G.rf],I)),uAb:G.ab||[0,0,1,1],uFr:pour?[run(G.pt[i]),run(G.pt[j]),run(mix(G.pt[i],G.pt[j],k)),1]:[0,0,0,0]});K.tri();
    if(up){gl.enable(gl.BLEND);gl.blendFuncSeparate(gl.SRC_ALPHA,gl.ONE_MINUS_SRC_ALPHA,gl.ONE,gl.ONE);net(i,j,k,0,A,B);gl.disable(gl.BLEND)}return out.t};
  /** the way from the picture to the stone and back at the place x */
  go.see=(x,plate=3)=>{const Q=at(x),I=inv(Q);return{I,gi:T(I),dm:T(mul(G.g[plate],I)),w:Q[7]*-1.4+Q[8]}};return go}

// the camera move through the meadow: the lens stands between two of its places, every point of the picture is found in both frames by its distance
const FLY=HEAD+`precision highp sampler2DArray;uniform sampler2D uA,uB;uniform sampler2DArray uD;uniform mat3 uMa,uMb;uniform vec3 uTa,uTb;uniform vec2 uL,uS;uniform float uK;out vec4 o;
vec2 go(mat3 M,vec3 t,float l,vec2 p){vec3 m=M*vec3(p,1.),h;float q=.025;for(int i=0;i<4;i++){h=m+q*t;q=texture(uD,vec3(clamp(h.xy/h.z,0.,1.),l)).r*.125*h.z;}h=m+q*t;return h.xy/h.z;}
float in_(vec2 p){vec2 d=min(p,1.-p);return smoothstep(0.,.014,min(d.x,d.y));}
void main(){vec2 p=gl_FragCoord.xy/uS,a=go(uMa,uTa,uL.x,p),b=go(uMb,uTb,uL.y,p);float ia=in_(a),ib=in_(b);a=1.-abs(1.-abs(a));b=1.-abs(1.-abs(b));vec3 A=texture(uA,a).rgb,B=texture(uB,b).rgb;float wa=(1.-uK)*max(ia,.02),wb=uK*max(ib,.0005);o=vec4(sqrt((A*A*wa+B*B*wb)/(wa+wb)),1.);}`;
export async function makeFly(K,read,M,W=2560,H=1400){const gl=K.gl,[w,h,n]=M.z,pr=K.prog(FLY),F=55/36,Q=64/35;
  const raw=new Uint8Array(await new Response(new Blob([await read('dollyz.bin')]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer());for(let r=0;r<raw.length;r+=w)for(let x=1;x<w;x++)raw[r+x]+=raw[r+x-1];
  const t=gl.createTexture();gl.bindTexture(gl.TEXTURE_2D_ARRAY,t);gl.texStorage3D(gl.TEXTURE_2D_ARRAY,1,gl.R8,w,h,n);gl.texSubImage3D(gl.TEXTURE_2D_ARRAY,0,0,0,0,w,h,n,gl.RED,gl.UNSIGNED_BYTE,raw);for(const [a,b] of [[gl.TEXTURE_MIN_FILTER,gl.LINEAR],[gl.TEXTURE_MAG_FILTER,gl.LINEAR],[gl.TEXTURE_WRAP_S,gl.CLAMP_TO_EDGE],[gl.TEXTURE_WRAP_T,gl.CLAMP_TO_EDGE]])gl.texParameteri(gl.TEXTURE_2D_ARRAY,a,b);
  const out=K.rt(W,H,'RGB10_A2','RGBA','UNSIGNED_INT_2_10_10_10_REV');
  const nr=v=>{const l=Math.hypot(...v);return v.map(c=>c/l)},dot=(a,b)=>a[0]*b[0]+a[1]*b[1]+a[2]*b[2],axes=(C,L)=>{const z=nr([C[0]-L[0],C[1]-L[1],C[2]-L[2]]),X=nr([-z[1],z[0],0]);return{C,z,X,Y:[z[1]*X[2]-z[2]*X[1],z[2]*X[0]-z[0]*X[2],z[0]*X[1]-z[1]*X[0]]}},cam=(x,ox=0,oy=0)=>{const i=Math.floor(x),c=M.cam[i].map((v,k)=>mix(v,M.cam[Math.min(M.cam.length-1,i+1)][k],x-i)),L=c.slice(3),a=axes(c.slice(0,3),L);/* the hand carries the camera a few millimetres, it keeps looking at the same leaf */return ox||oy?axes(a.C.map((v,k)=>v+a.X[k]*ox+a.Y[k]*oy),L):a};
  /** frames taken at a and b of the path, wanted at x */
  const go=(A,B,ia,ib,x,ox=0,oy=0)=>{const k=cam(x,ox,oy),one=i=>{const c=cam(M.ids[i]),R=[0,1,2].map(d=>F*c.X[d]-.5*c.z[d]),S=[0,1,2].map(d=>-F*Q*c.Y[d]-.5*c.z[d]),Z=c.z.map(v=>-v),d=[0,1,2].map(q=>k.C[q]-c.C[q]);
      // directions of the wanted camera: u, v and the constant part
      const u=k.X.map(v=>v/F),v=k.Y.map(q=>-q/(F*Q)),w0=[0,1,2].map(q=>-k.z[q]-.5*u[q]-.5*v[q]);return{m:[dot(R,u),dot(S,u),dot(Z,u),dot(R,v),dot(S,v),dot(Z,v),dot(R,w0),dot(S,w0),dot(Z,w0)],t:[dot(R,d),dot(S,d),dot(Z,d)]}},a=one(ia),b=one(ib);
    K.to(out);K.use(pr,{uA:A,uB:B,uD:t,uMa:a.m,uMb:b.m,uTa:a.t,uTb:b.t,uL:[ia,ib],uK:ib>ia?(x-M.ids[ia])/(M.ids[ib]-M.ids[ia]):0,uS:[W,H]});K.tri();return out.t};return{go,z:t,F,Q}}
