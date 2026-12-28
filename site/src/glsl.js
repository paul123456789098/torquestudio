// the picture is a frame that was really exposed; it is only looked at from where the visitor stands now
export const CAM=`
uniform vec4 vw;uniform vec3 Co;uniform mat3 Ro;uniform vec2 px;
vec3 ray(vec2 q){return Ro*vec3(vw.xy+(q*2.-1.)*vw.zw,-1.);}
vec2 seen(vec3 P,vec3 C,mat3 R,float tx,float as){vec3 l=(P-C)*R;l.z=min(l.z,-1e-3);vec2 t=l.xy/-l.z/tx;return vec2(.5+.5*t.x,.5-.5*t.y*as);}
vec3 rayAt(vec2 uv,mat3 R,float tx,float as){return normalize(R*vec3((uv.x*2.-1.)*tx,(1.-uv.y*2.)*tx/as,-1.));}
`;
export const TONE=`
uniform float ev,seed,gr;uniform sampler2D noise;
float curve1(float x){float t=clamp((log2(max(x,1e-6)/.18)+8.6)/14.2,0.,1.);return clamp(pow(t,2.35)*(3.02-2.02*pow(t,1.35)),0.,1.);}
vec3 print(vec3 x){x=vec3(dot(x,vec3(.86,.10,.04)),dot(x,vec3(.07,.86,.07)),dot(x,vec3(.03,.10,.87)));vec3 y=vec3(curve1(x.r),curve1(x.g),curve1(x.b));float L=dot(y,vec3(.27,.67,.06));y=L+(y-L)*1.06;return clamp(y+vec3(-.010,-.002,.016)*pow(1.-L,3.)+vec3(.012,.003,-.012)*L*L,0.,1.);}
uniform float gs;vec3 grain(vec3 y,vec2 f){vec4 n=texture(noise,(f*gs+vec2(seed*137.31,seed*71.77))/512.)*2.-1.;float L=dot(y,vec3(.27,.67,.06));float a=gr*sqrt(clamp(L,0.,1.)*(1.12-L)+.012);return y+(n.a*.85+n.rgb*.34)*a;}
`;
