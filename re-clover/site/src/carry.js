// the start of the casting shot. The slab lies under its own powder: the page takes it off on the way down, the hand wipes where it likes.
// Then a glass leaf comes between the sun and the stone. The leaf is never in the picture, only its light is, and that light is worked out
// anew for every frame: for each small piece of the leaf it is known where it sends its ray
const HEAD='precision highp float;precision highp int;precision highp sampler2D;precision highp usampler2D;';
const VS=HEAD+`uniform sampler2D uD,uW;uniform usampler2D uC;uniform vec3 uO,uH;uniform float uSt;out vec2 vG,vT;flat out int vC;
void main(){int q=gl_VertexID/6,k=gl_VertexID-q*6;ivec2 g=ivec2(texelFetch(uC,ivec2(q&1023,q>>10),0).xy)+int(uSt)*(k==0?ivec2(0):(k==1||k==3)?ivec2(1,0):k==4?ivec2(1):ivec2(0,1));
 vec2 D=texelFetch(uD,g,0).xy,I=uO.xy+vec2(g)*uO.z;vC=gl_InstanceID;vec2 P=I+uH.x*(D*(1.+float(vC-1)*.024)+uH.yz);vG=vec2(g);vT=texelFetch(uW,g,0).rg;gl_Position=vec4((P-vec2(0.,-1.6))/6.5,0.,1.);}`;
const FS=HEAD+`in vec2 vG,vT;flat in int vC;uniform float uA;out vec4 o;void main(){vec2 a=dFdx(vG),b=dFdy(vG);float q=abs(a.x*b.y-a.y*b.x);if(!(q<1e7))discard;float I=min(q*uA,10.)*vT.x*exp(-vT.y*.8*(vC==0?1.5:vC==1?.62:.05));o=vec4(vC==0?I:0.,vC==1?I:0.,vC==2?I:0.,1.);}`;
const PS=HEAD+`uniform vec4 uAb;uniform float uR;out vec4 o;void main(){vec2 p=(gl_FragCoord.xy/1024.-.5)*22.;p+=.040*vec2(sin(p.y*3.1+sin(p.x*2.3)),sin(p.x*2.7+1.+sin(p.y*3.7)))+.010*vec2(sin(p.y*13.+p.x*5.),sin(p.x*15.-p.y*6.));vec2 d=uAb.zw-uAb.xy;float t=clamp(dot(p-uAb.xy,d)/max(dot(d,d),1e-5),0.,1.),r=length(p-uAb.xy-d*t);o=vec4(smoothstep(uR,uR*.22,r),exp(-pow((r-uR*1.10)/(uR*.30),2.)),0.,1.);}`;
const open=async b=>new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate'))).arrayBuffer());
export async function makeCarry(K,read,M,G,lite){const gl=K.gl,{w,h}=M,N=w*h,c=2*N,raw=await open(await read('leaf.bin')),D=new Float32Array(c),W=new Uint8Array(c);
  for(let y=0,i=0;y<h;y++){let a=0,b=0;for(let x=0;x<w;x++,i+=2){a=(a+(raw[i]|raw[c+i]<<8))<<16>>16;b=(b+(raw[i+1]|raw[c+i+1]<<8))<<16>>16;D[i]=a/20000;D[i+1]=b/20000}}
  for(let k=0;k<2;k++)for(let y=0;y<h;y++){let a=0;for(let x=0;x<w;x++){const j=y*w+x;a=(a+raw[2*c+k*N+j])&255;W[j*2+k]=a}}
  // only the pieces that let the light through
  const L=[],st=lite?2:1;for(let y=0;y<h-st;y+=st)for(let x=0;x<w-st;x+=st){const j=(y*w+x)*2,r=2*st;if(W[j]&&W[j+r]&&W[j+r*w]&&W[j+r*w+r])L.push(x,y)}const n=L.length/2,rows=Math.ceil(n/1024),C=new Uint16Array(1024*rows*2);C.set(L);
  const near={near:1},uD=K.tex(w,h,'RG32F','RG','FLOAT',D,near),uW=K.tex(w,h,'RG8','RG','UNSIGNED_BYTE',W,near),uC=K.tex(1024,rows,'RG16UI','RG_INTEGER','UNSIGNED_SHORT',C,near);
  const p=await open(await read('powder.bin'));for(let y=0;y<512;y++)for(let x=1;x<512;x++)p[y*512+x]+=p[y*512+x-1];const pow=K.tex(512,512,'R8','RED','UNSIGNED_BYTE',p,{levels:8});K.mip(pow);
  const S=lite?1024:1536,sun=K.rt(S,S,'RGBA16F','RGBA','HALF_FLOAT',{levels:9}),brush=K.rt(1024,1024,'RG8','RG','UNSIGNED_BYTE'),pv=K.prog(FS,VS),pp=K.prog(PS);K.to(brush);gl.clearColor(0,0,0,0);gl.clear(gl.COLOR_BUFFER_BIT);
  const edge=K.tex(G.ms,G.ms,'R8','RED','UNSIGNED_BYTE',Uint8Array.from(atob(G.p),q=>q.charCodeAt(0)));
  return{pow,brush,edge,box:G.b,sun:sun.t,
    /** the leaf held z above the stone and tipped by tx, ty */
    shine(z,tx,ty){K.to(sun);gl.clearColor(0,0,0,1);gl.clear(gl.COLOR_BUFFER_BIT);gl.enable(gl.BLEND);gl.blendFunc(gl.ONE,gl.ONE);K.use(pv,{uD,uW,uC,uO:[M.x,M.y,M.s],uH:[z,tx,ty],uA:Math.pow(S/13*M.s,2),uSt:st});gl.drawArraysInstanced(gl.TRIANGLES,0,n*6,3);gl.disable(gl.BLEND);K.mip(sun)},
    /** the hand goes over the powder from a to b */
    wipe(a,b,r){K.to(brush);gl.enable(gl.BLEND);gl.blendEquation(gl.MAX);gl.blendFunc(gl.ONE,gl.ONE);K.use(pp,{uAb:[...a,...b],uR:r});K.tri();gl.blendEquation(gl.FUNC_ADD);gl.disable(gl.BLEND)}}}
