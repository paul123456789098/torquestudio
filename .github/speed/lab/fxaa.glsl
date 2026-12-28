#version 300 es
precision highp float;uniform sampler2D T;uniform float SUB,TH;out vec4 o;
float L(vec3 c){return dot(c,vec3(.299,.587,.114));}
#define F(x,y) L(texelFetch(T,clamp(P+ivec2(x,y),ivec2(0),S-1),0).rgb)
#define G(p) L(textureLod(T,p,0.).rgb)
void main(){ivec2 S=textureSize(T,0),P=ivec2(gl_FragCoord.xy);vec2 r=1./vec2(S),u=gl_FragCoord.xy*r;vec4 M=texelFetch(T,P,0);float m=L(M.rgb),n=F(0,1),s=F(0,-1),e=F(1,0),w=F(-1,0),X=max(m,max(max(n,s),max(e,w))),d=X-min(m,min(min(n,s),min(e,w)));
if(d<max(.0312,X*TH)){o=M;return;}
float a=F(-1,1),b=F(1,1),c=F(-1,-1),f=F(1,-1),gh=abs(a+c-2.*w)+2.*abs(n+s-2.*m)+abs(b+f-2.*e),gv=abs(a+b-2.*n)+2.*abs(w+e-2.*m)+abs(c+f-2.*s);bool h=gh>=gv;
float l1=h?s:w,l2=h?n:e,g1=abs(l1-m),g2=abs(l2-m),st=h?r.y:r.x,la,gs=.25*max(g1,g2);if(g1>=g2){st=-st;la=.5*(l1+m);}else la=.5*(l2+m);
vec2 q=u;if(h)q.y+=st*.5;else q.x+=st*.5;vec2 k=h?vec2(r.x,0.):vec2(0.,r.y),A=q-k,B=q+k;float x=G(A)-la,y=G(B)-la;bool dx=abs(x)>=gs,dy=abs(y)>=gs;
float Q[11]=float[11](1.,1.,1.,1.,1.5,2.,2.,2.,2.,4.,8.);
for(int i=0;i<11&&!(dx&&dy);i++){if(!dx){A-=k*Q[i];x=G(A)-la;dx=abs(x)>=gs;}if(!dy){B+=k*Q[i];y=G(B)-la;dy=abs(y)>=gs;}}
float D1=h?u.x-A.x:u.y-A.y,D2=h?B.x-u.x:B.y-u.y,D=min(D1,D2),p=.5-D/(D1+D2);bool z=(D1<D2?x:y)<0.!=(m-la<0.);p=z?p:0.;
float v=clamp(abs((2.*(n+s+e+w)+a+b+c+f)/12.-m)/d,0.,1.);v=v*v*(3.-2.*v);p=max(p,v*v*SUB);
if(h)u.y+=p*st;else u.x+=p*st;o=textureLod(T,u,0.);}
