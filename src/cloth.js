// book cloth, woven in a shader: RG normal, B dust, A height. Tiles every 4 cm
import {FSQ} from './engine/gl.js';import {HEAD} from './paper.glsl.js';
export function cloth(G,N=1024,threads=84){const g=G.gl,F=HEAD+/*glsl*/`in vec2 vUv;out vec4 o;uniform float uT;
float h(vec2 p,float P){p=mod(p,P);vec3 q=fract(vec3(p.xyx)*vec3(.1031,.1030,.0973));q+=dot(q,q.yxz+33.33);return fract((q.x+q.y)*q.z);}
float vn(vec2 p,float P){vec2 i=floor(p),f=fract(p);f=f*f*(3.-2.*f);return mix(mix(h(i,P),h(i+vec2(1,0),P),f.x),mix(h(i+vec2(0,1),P),h(i+vec2(1,1),P),f.x),f.y);}
float hgt(vec2 u,out float yarn){vec2 p=u*uT;float w=vn(u*14.,14.)*.6+vn(u*37.,37.)*.4;p+=vec2(w,-w)*1.1;vec2 c=floor(p);float par=mod(c.x+c.y,2.);
 float sx=abs(sin(p.x*PI)),sy=abs(sin(p.y*PI));float a=pow(sx,.7)*(.42+.58*sy),b=pow(sy,.7)*(.42+.58*sx);
 float ya=vn(vec2(p.x*1.,p.y*.18),uT),yb=vn(vec2(p.x*.18,p.y*1.),uT);yarn=mix(yb,ya,par);float fz=vn(p*vec2(7.,1.5),uT*7.)*.5+vn(p*vec2(1.5,7.),uT*7.)*.5;
 return mix(b*(.62+.62*yb),a*(.62+.62*ya),par)*(.86+.28*fz);}
void main(){float y,q;float e=1./float(textureSize(uZ,0).x);float a=hgt(vUv,y),b=hgt(vUv+vec2(e,0),q),c=hgt(vUv+vec2(0,e),q);vec2 n=vec2(a-b,a-c)*1.7;o=vec4(clamp(n*.5+.5,0.,1.),y,clamp(a*.82,0.,1.));}`.replace('uniform float uT;','uniform float uT;uniform sampler2D uZ;').replace('float(textureSize(uZ,0).x)',N+'.');
  const P=G.prog(FSQ,F),t=G.tex({w:N,h:N,wrap:'repeat'}),fb=g.createFramebuffer();g.bindFramebuffer(g.FRAMEBUFFER,fb);g.framebufferTexture2D(g.FRAMEBUFFER,g.COLOR_ATTACHMENT0,g.TEXTURE_2D,t.t,0);g.viewport(0,0,N,N);g.disable(g.DEPTH_TEST);g.disable(g.BLEND);g.disable(g.CULL_FACE);G.use(P,{uT:threads});G.full();g.bindFramebuffer(g.FRAMEBUFFER,null);g.deleteFramebuffer(fb);
  g.bindTexture(g.TEXTURE_2D,t.t);g.generateMipmap(g.TEXTURE_2D);g.texParameteri(g.TEXTURE_2D,g.TEXTURE_MIN_FILTER,g.LINEAR_MIPMAP_LINEAR);if(G.an)g.texParameterf(g.TEXTURE_2D,G.an.TEXTURE_MAX_ANISOTROPY_EXT,8);return t}
