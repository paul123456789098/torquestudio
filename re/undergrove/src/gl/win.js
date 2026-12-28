/* a window high over the table. only what faces up can see it, so its bars bend over every bead of a lid */
export const WINFS=`uniform float win; float winP(vec3 W,vec3 R){ if(R.y<.04) return 0.; vec2 q=W.xz+R.xz*((640.-W.y)/R.y)-vec2(372.,196.); q=vec2(q.x*.94+q.y*.34,q.y*.94-q.x*.34); vec2 e=smoothstep(vec2(9.),vec2(-9.),abs(q)-vec2(196.,150.)); float bar=smoothstep(7.,15.,abs(q.x-14.))*smoothstep(5.,12.,abs(q.y+38.)); return e.x*e.y*bar; }`;
export const WIN={value:0};
