import Lenis from 'lenis';
import {prog,tex,put,fbo,drop,SCREEN} from './gl.js';
import {Reel,Projector} from './film.js';
import {Lights,camAt} from './live.js';
import {Sets} from './sets.js';
import {ui} from './ui.js';
import {NAV,V,B,T,moment,layout,words,CAM,project,lerp,ss,clamp,$,$$,D,gl,canvas,calm,GO} from './page.js';
/* the last pass: exposure, a hand held in front of a lamp where words stand, grain that moves twenty-four times a second */
const LAST=`uniform sampler2D C,N; uniform float ex,amp,time,sc; uniform vec4 shade; uniform vec3 vg,hot; uniform vec2 px,no; in vec2 v; out vec4 o;
void main(){ vec3 c=texture(C,min(v*sc,vec2(sc)-.75/px)).rgb; vec2 rr=(v-.5)*2.*vg.xy*vec2(1.,.5625); float vk=1.-vg.z*pow(clamp(dot(rr,rr)/1.316,0.,1.),1.35); c*=pow(vk,.62); float l=(1.-smoothstep(.0,.56,v.x))*shade.x, r=smoothstep(.46,1.,v.x)*shade.y, b=smoothstep(.52,1.,v.y)*shade.z, t=(1.-smoothstep(.05,.24,v.y))*shade.w; float k=(1.-l)*(1.-r)*(1.-b)*(1.-t)*ex; { /* light that has burnt out comes back with its colour when less of it gets through */ float h=smoothstep(.66,.97,c.g)*clamp((1.-k*pow(vk,.62))*1.9,0.,1.); c*=mix(vec3(1.),hot,h); } c=pow(max(c,0.),vec3(1.+.22*(1.-k)))*k;
 vec4 g=texture(N,gl_FragCoord.xy/512.+no)*2.-1.; vec4 g2=texture(N,gl_FragCoord.xy/512.*.43+no.yx*1.7)*2.-1.; vec3 n=(g.rgb*.42+g.a*.58)*.72+(g2.rgb*.4+g2.a*.6)*.42; float y=dot(c,vec3(.2126,.7152,.0722)); c+=n*amp*(.30+1.5*sqrt(clamp(y,0.,1.))*pow(max(1.-y,0.),.8)); o=vec4(clamp(c,0.,1.),1.); }`;
const MIX=`uniform sampler2D A,B_,N; uniform float u,mode,time,asp,sc; in vec2 v; out vec4 o; vec3 tA(vec2 q){ return texture(A,clamp(q,.0006,.9994)*sc).rgb; } vec3 tB(vec2 q){ return texture(B_,clamp(q,.0006,.9994)*sc).rgb; }
float h2(vec2 p){ p=fract(p*vec2(123.34,456.21)); p+=dot(p,p+45.32); return fract(p.x*p.y); } float vn(vec2 p){ vec2 i=floor(p),f=fract(p); f=f*f*f*(f*(f*6.-15.)+10.); return mix(mix(h2(i),h2(i+vec2(1.,0.)),f.x),mix(h2(i+vec2(0.,1.)),h2(i+1.),f.x),f.y); } float fb(vec2 p){ float s=0.,a=.5; for(int i=0;i<5;i++){ s+=a*vn(p); p=mat2(1.62,1.18,-1.18,1.62)*p+7.3; a*=.52; } return s; }
/* 1: one light fades as the other comes up. 2: the lens goes under, the waterline climbs the glass. 3: the brew runs out into the water like ink */
void main(){ if(mode<1.5){ vec3 a=tA(v),b=tB(v); a*=a; b*=b; o=vec4(sqrt(mix(a,b,u)),1.); return; }
 if(mode>2.5){ vec2 p=vec2((v.x-.56)*asp,v.y-.80); vec2 q=p*2.1+vec2(0.,time*.035-u*.9); vec2 w=vec2(fb(q+vec2(1.7,9.2)+time*.02),fb(q+vec2(8.3,2.8)-time*.017)); float n=fb(q*1.15+w*2.2+vec2(0.,u*.8)); float d=length(p*vec2(.62,1.))*.86; float e=u*2.05-d*1.05-(n-.5)*1.25-.12; float k=smoothstep(0.,.46,e), rim=smoothstep(0.,.10,e)*(1.-smoothstep(.10,.42,e)); vec2 r=(w-.5)*.030*rim; vec3 a=tA(v+r),b=tB(v-r*1.4); a*=a; b*=b; vec3 dye=mix(vec3(1.),vec3(1.05,.60,.22),smoothstep(-.10,.22,e)*(1.-k)*.9); o=vec4(sqrt(mix(a*dye,b,k)),1.); return; }
 float x=v.x*asp; float w=.012*sin(x*5.1+time*2.1)+.007*sin(x*11.7-time*3.3)+.004*sin(x*23.+time*4.7); float y=1.06-u*1.12+w*smoothstep(0.,.1,u)*(1.-smoothstep(.9,1.,u)); float d=v.y-y; float h=.030; 
 if(d<0.){ float k=exp(d/h*1.3); vec2 q=v+vec2(0.,k*.030); vec3 c=tA(q); c*=1.-.28*exp(d/.012); o=vec4(c,1.); }
 else { float k=exp(-d/h); vec2 q=v+vec2(.010*sin(x*9.+time*1.7)*exp(-d*3.),-k*.055+.006*sin(x*7.+v.y*13.+time*1.3)*exp(-d*2.)); vec3 c=tB(q); float e=exp(-pow((d-.007)/.0045,2.)); c=c*(1.-.35*exp(-d/.010))+vec3(.55,.62,.56)*e*.55; o=vec4(c,1.); } }`;
const P={last:prog(gl,LAST,SCREEN),mix:prog(gl,MIX),proj:new Projector(gl),lights:new Lights(gl)};
/* grain: clumps, made once */
const N=(()=>{ const n=512,a=new Float32Array(n*n*4); let s=1234567; const r=()=>{ s^=s<<13; s^=s>>>17; s^=s<<5; return (s>>>0)/4294967296; }, G=()=>{ let u=0; for(let i=0;i<6;i++) u+=r(); return u-3; }; for(let i=0;i<a.length;i++) a[i]=G(); const b=new Float32Array(a.length),k=[.10,.24,.32,.24,.10]; for(let y=0;y<n;y++)for(let x=0;x<n;x++)for(let c=0;c<4;c++){ let t=0; for(let j=-2;j<=2;j++) t+=a[(y*n+((x+j+n)%n))*4+c]*k[j+2]; b[(y*n+x)*4+c]=t; } const o=new Uint8Array(a.length); for(let y=0;y<n;y++)for(let x=0;x<n;x++)for(let c=0;c<4;c++){ let t=0; for(let j=-2;j<=2;j++) t+=b[(((y+j+n)%n)*n+x)*4+c]*k[j+2]; o[(y*n+x)*4+c]=clamp(128+t*118,0,255); } const x=tex(gl,n,n,{rep:1}); gl.texSubImage2D(gl.TEXTURE_2D,0,0,0,n,n,gl.RGBA,gl.UNSIGNED_BYTE,o); return x; })();
let dirty=2; const wake=(n=2)=>{ dirty=Math.max(dirty,n); };
const get=D.get, R={}; for(const k in D.shots){ R[k]=new Reel(gl,D.shots[k],get,{onframe:()=>wake(2)}); R[k].cam=k==='turn'?D.cam.t1.slice(0,1):D.cam[k]; }
const SETS=new Sets(gl,R,wake); SETS.proj=P.proj; if(R.turn) R.turn.cyc=1; let U=null, X=null;
function targets(){ const w=canvas.width,h=canvas.height; if(U&&U.w===w&&U.h===h) return; drop(gl,U); drop(gl,X); drop(gl,targets.y); U=fbo(gl,w,h); X=fbo(gl,w,h); targets.y=fbo(gl,w,h); }
const lenis=calm?null:new Lenis({lerp:.105,wheelMultiplier:1,smoothWheel:true,anchors:false,autoRaf:false});
const nav=$('#nav'), M={x:.5,y:.5,sx:0,sy:0,in:0,vx:0,vy:0,cx:-1,cy:-1};
addEventListener('pointermove',e=>{ if(e.pointerType==='touch') return; const x=e.clientX/V.w,y=e.clientY/V.h; M.vx+=(x-M.x); M.vy+=(y-M.y); M.x=x; M.y=y; M.cx=e.clientX; M.cy=e.clientY; M.in=1; M.t=performance.now(); wake(2); },{passive:true}); document.documentElement.addEventListener('pointerleave',()=>{ M.in=0; wake(2); });
let born=null, t00=null, warm=false, wl=0, rs=1, navS=0; /* while things move the picture is built a little smaller; standing still it takes every pixel */ let last=0,y0=-1,vel=0,settle=0,rest=0,tick=-1,seed=[0,0],prev={}; const lv={}; for(const k in D.live) lv[k]=P.lights.make(D.live[k]);
/* masks of what can move, and the spring in it */
const SOFT=[]; for(const k in D.soft||{}) for(const q of D.soft[k]) createImageBitmap(new Blob([get(q.b)],{type:'image/avif'}),{colorSpaceConversion:'none'}).then(b=>{ SOFT.push({shot:k,t:q.t,tex:put(gl,tex(gl,b.width,b.height),b)}); b.close(); wake(2); });
const G={x:0,y:0,vx:0,vy:0,hx:.5,hy:.5}; const spring=dt=>{ const k=70,c=5.2; G.vx+=(-k*G.x-c*G.vx+M.vx*3.4/Math.max(dt,.004)*.06)*dt; G.vy+=(-k*G.y-c*G.vy+M.vy*2.2/Math.max(dt,.004)*.06)*dt; G.x=clamp(G.x+G.vx*dt,-.035,.035); G.y=clamp(G.y+G.vy*dt,-.02,.02); const a=Math.min(1,dt*10); G.hx+=((M.x-.5)*V.view.s[0]+.5-G.hx)*a; G.hy+=((M.y-.5)*V.view.s[1]+.5-G.hy)*a; return Math.abs(G.x)+Math.abs(G.y)+Math.abs(G.vx)*.1>.0004; };
function reel(m,shot,t,target,blur,now,dt){ const r=R[shot]; if(!r) return false; const tw=Math.round(target.w*rs),th=Math.round(target.h*rs); gl.bindFramebuffer(gl.FRAMEBUFFER,target.f); gl.viewport(0,0,tw,th); const c=camAt(CAM[shot],t); /* lens on a shoulder: it never quite stands still */ const b=calm?0:1, px=(M.sx*.0011+Math.sin(now*.00041)*.00022*b), py=(M.sy*.0007+Math.sin(now*.00053+1.3)*.00016*b), k0=1000/c.s; const sf=SOFT.find(q=>q.shot===shot&&Math.abs(q.t-t)<1.6); const x=r.at(t), ok=P.proj.draw(r,x,V.view,blur/r.gap(t),[px*6/Math.max(k0,.8),py*6/Math.max(k0,.8)],k0,sf?{tex:sf.tex,k:(1-ss(.15,1.6,Math.abs(sf.t-t)))*(calm?.0:1),time:now*.001,hand:[G.hx,G.hy],push:[G.x,G.y]}:null); const i=Math.min(Math.floor(x+1e-4),Math.max(0,r.n-2)), F=r.F.get(i); const o={view:V.view,px:[tw,th],t:now*.001,F,dummy:N,row:x-i>.5?1:0}; SETS.live(P.lights,lv,shot,t,c,o,m); return ok; }
function draw(now){ requestAnimationFrame(draw); frame(now); }
function frame(now){ const dt=Math.min(.05,(now-last)/1000||.016); last=now; if(lenis) lenis.raf(now); const s=Math.min(scrollY,1e7), dv=y0<0?0:(s-y0)/Math.max(dt,.004); y0=s; vel+=(dv-vel)*Math.min(1,dt*14); const moving=Math.abs(vel)>1.5; if(moving) wake(3);
  for(const k in R) if(R[k].pump(k==='turn'&&!born?12:moving?2:3)) wake(2);
  M.sx+=((M.in?(M.x-.5)*2:0)-M.sx)*Math.min(1,dt*2.6); M.sy+=((M.in?(M.y-.5)*2:0)-M.sy)*Math.min(1,dt*2.6); if(Math.abs((M.in?(M.x-.5)*2:0)-M.sx)>.004) wake(1); if(spring(dt)) wake(1); M.vx*=Math.exp(-dt*9); M.vy*=Math.exp(-dt*9);
  const m=moment(s); /* when the menu is out, the picture steps back a little under it */ { const w=nav.classList.contains('up')?0:s<V.h*.4?.30:.62; navS+=(w-navS)*Math.min(1,dt*7); if(Math.abs(w-navS)>.004) wake(1); const o=nav.classList.contains('up')?0:1; NAV.v+=(o-NAV.v)*Math.min(1,dt*10); if(Math.abs(o-NAV.v)>.004) wake(1); else NAV.v=o; m.shade[3]=Math.max(m.shade[3],navS); } if(window.__F){ Object.assign(m,window.__F); settle=0; rest=0; } if(s>end_()){ if(s>end_()+V.h*3.2&&!dirty) return; }
  /* at rest time slides to the nearest traced frame, so what you look at is always the real thing */
  rest=moving?0:rest+dt; const Rm=R[m.shot], near=Rm?Rm.time(Rm.at(m.t))-m.t:0, want=rest>.10&&!m.b?near:0; const ds=want-settle; settle+=ds*Math.min(1,dt*(rest>.10?4.2:16)); if(Math.abs(ds)>.0012) wake(2); else settle=want; if(prev.shot!==m.shot) settle=0;
  const t=m.t+settle, rate=(t-(prev.shot===m.shot?prev.t:t))/Math.max(dt,.004); prev={shot:m.shot,t}; lv.rate=(lv.rate||0)+(rate-(lv.rate||0))*Math.min(1,dt*18); const blur=clamp(Math.abs(lv.rate)/48*.95,0,.95);
  /* film runs at twenty-four even when nothing else does */
  const tk=Math.floor(now/1000*24); if(tk!==tick){ tick=tk; seed=[(tk*.6180339)%1,(tk*.7548776)%1]; if(!calm) wake(1); if(born&&now-born<1700) wake(2); }
  if(Rm) Rm.tend(Rm.at(t),lv.rate,rest>.22&&Math.abs(settle-want)<.02); if(m.b&&R[m.b]) R[m.b].tend(R[m.b].at(m.tb||0),1); ahead(m,t);
  cutting(m,now);
  /* the lights come up when the first picture and the can are both in hand */
  if(!born){ wake(2); t00??=now; if(m.shot!=='t1'||m.t>.5||SETS.ready()||now-t00>1600){ born=now; if(!calm&&m.shot==='t1'&&m.t<.05&&R.turn&&R.turn.T.size>=R.turn.n) SETS.spin(-104,now); } }
  SETS.step(m,t,M,dt,now,V);
  if(born&&!warm&&now-born>2500&&now-wl>140&&!moving){ wl=now; warm=!SETS.warm(); }
  const wr=rest>.16&&Math.abs(settle-want)<.02?1:V.dpr>1.3?.74:1; if(wr!==rs){ rs=wr; dirty=Math.max(dirty,2); }
  if(dirty<=0&&!SETS.busy) return; dirty--; targets();
  reel(m,m.shot,t,U,blur,now,dt); let out=U;
  if(m.b){ reel(m,m.b,m.tb||0,X,0,now,dt); gl.bindFramebuffer(gl.FRAMEBUFFER,targets.y.f); gl.viewport(0,0,Math.round(U.w*rs),Math.round(U.h*rs)); P.mix.use({sc:rs,u:m.mix,mode:m.mode,time:now*.001,asp:V.w/V.h},{A:U,B_:X,N}); gl.tri(); out=targets.y; }
  gl.bindFramebuffer(gl.FRAMEBUFFER,null); gl.viewport(0,0,canvas.width,canvas.height); P.last.use({sc:rs,ex:m.ex*cutE*(calm?1:born?ss(0,1500,now-born):0),amp:.030*(V.dpr>1.4?1:.8),time:now*.001,shade:m.shade,px:[canvas.width,canvas.height],no:seed,hot:m.shot==='t1'||m.shot==='row'?[1,.84,.665]:[1,.95,.88],vg:[...V.view.s,lerp(D.vig[m.shot],D.vig[m.b||m.shot],m.mix||0)]},{C:out,N}); gl.tri();
  words(m.shot,t,cutE*(m.b?1-ss(0,.35,m.mix):1)); if(m.b&&m.mix>.65) words(m.b,m.tb||0,cutE*ss(.65,1,m.mix)); PAGE.step(m,t,s,vel,now); }
const end_=()=>B.end;
/* what comes next is opened before you get there, what is far behind is let go */
const ORDER=['t1','cave','under','cellar','row','tray','dusk'];
function ahead(m,t){ const i=ORDER.indexOf(m.shot), n=ORDER[i+1], p=ORDER[i-1]; const r=R[m.shot]; if(r&&n&&R[n]&&t>r.len*.55) R[n].tend(0,1); if(r&&p&&R[p]&&t<r.len*.18) R[p].tend(R[p].n-1,-1); ORDER.forEach((k,j)=>{ if(Math.abs(j-i)>1&&R[k]&&!R[k].gone) R[k].drop(); }); }
const PAGE=ui({SETS,lenis:()=>lenis,wake,V,B,GO,CAM,project,M,D}); /* a short way is a camera move; a long one is a cut: down to black, over, and up again */
let cut=null, cutE=1; const go=(y,d)=>{ if(calm||!lenis){ scrollTo(0,y); return; } if(Math.abs(y-scrollY)>2.4*V.h){ cut={y,ph:0,t:performance.now()}; lenis.stop(); wake(3); return; } lenis.scrollTo(y,{duration:d||1.9,easing:x=>x<.5?4*x*x*x:1-Math.pow(-2*x+2,3)/2}); };
function cutting(m,now){ if(!cut) return; wake(3); if(cut.ph===0){ const u=(now-cut.t)/260; cutE=1-ss(0,1,u); if(u>=1){ lenis.start(); lenis.scrollTo(cut.y,{immediate:true,force:true}); scrollTo(0,cut.y); cut.ph=1; cut.t=now; } } else if(cut.ph===1){ cutE=0; const r=R[m.shot], i=r?r.ix(m.t):0, s=SETS.S[m.shot]; if(now-cut.t>60&&(now-cut.t>1100||(r&&r.tex(i)&&(!s||Math.abs(m.t-s.i)>1||(SETS.on[m.shot]&&SETS.on[m.shot].ok))))){ cut.ph=2; cut.t=now; } } else { const u=(now-cut.t)/620; cutE=ss(0,1,u); if(u>=1){ cut=null; cutE=1; } } }
let ly=0; addEventListener('scroll',()=>{ const y=scrollY; if(Math.abs(y-ly)>6){ nav.classList.toggle('up',y>ly&&y>V.h*.5); ly=y; } wake(3); },{passive:true});
document.addEventListener('click',e=>{ const a=e.target.closest('a[href^="#"]'); if(!a) return; const id=a.getAttribute('href').slice(1); e.preventDefault(); const y=id==='top'?0:GO[id]?GO[id]():null; if(y===null) return; go(y,clamp(Math.abs(y-scrollY)/V.h*.32,1.1,3.6)); try{ history.replaceState(null,'',id==='top'?location.pathname+location.search:'#'+id); }catch(_){} });
let rz; addEventListener('resize',()=>{ clearTimeout(rz); const k=B.end?scrollY/B.end:0; rz=setTimeout(()=>{ layout(); scrollTo(0,k*B.end); lenis&&lenis.resize(); wake(3); },80); });
(async()=>{ await Promise.all([document.fonts.load('40px Sport'),document.fonts.load('16px Hanken'),document.fonts.load('600 16px Hanken')]); layout(); lenis&&lenis.resize(); const h=location.hash.slice(1); let was=0; try{ was=+sessionStorage.getItem('ug')||0; sessionStorage.removeItem('ug'); }catch(_){} if(was) scrollTo(0,was); else if(GO[h]) scrollTo(0,GO[h]()); else scrollTo(0,0); requestAnimationFrame(draw); document.documentElement.classList.add('on'); })();
if(DEV) window.FILMDBG={frame,lenis,rs:()=>rs,born:()=>born,R,V,B,T,moment,SETS,M,wake,CAM,project,camAt,proj:P.proj,gl};

/* the card can be taken away while the page sleeps; then it starts afresh where it was */
canvas.addEventListener('webglcontextlost',e=>{ e.preventDefault(); const again=()=>{ try{ sessionStorage.setItem('ug',String(Math.round(scrollY))); }catch(_){} location.reload(); }; document.hidden?document.addEventListener('visibilitychange',again,{once:true}):setTimeout(again,400); });
