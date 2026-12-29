// the page: one step of a runner, moved by the wheel
import Lenis from 'lenis'; import {Film} from './film.js'; import {Reel,probe} from './reel.js';
const $=(s,r=document)=>r.querySelector(s), sat=x=>x<0?0:x>1?1:x, ss=(a,b,x)=>{const t=sat((x-a)/(b-a));return t*t*(3-2*t)}, mix=(a,b,k)=>a+(b-a)*k, damp=(a,b,l,dt)=>a+(b-a)*(1-Math.exp(-l*dt));
const line=(K,V)=>x=>{ let i=1; while(i<K.length-1&&x>K[i]) i++; return mix(V[i-1],V[i],sat((x-K[i-1])/(K[i]-K[i-1]))); };
const FORCE=line([0,10,25,48,75,95,110,150,183],[0,520,1010,1480,1690,1703,1660,900,0]), BT=line([0,.3,.62,1],[2,16,40,104]);
const PARTS=[['Laces',4,'Flat and waxed, so the bow stays shut.'],['Cage',6,'1.0 mm of TPU. It ties the laces straight to the sole.'],['Upper',38,'Open knit, welded film and a padded heel.'],['Insole',6,'3.0 mm, printed with the pressure map.'],['Upper foam',29,'Thickest under the ball of the foot, 14.5 mm.'],['Edge',5,'Carbon skin where the plate meets daylight.'],['Plate',20,'One sheet, 0.9 mm, heel to toe.'],['Lower foam',42,'The heaviest part, and most of it is gas.'],['Rubber',18,'2.0 mm, only where it lands and leaves.']];
const SIZES=[[38,5,5.5,24,128],[39,5.5,6.5,24.5,135],[40,6,7,25,143],[41,7,8,26,151],[42,7.5,8.5,26.5,160],[43,8.5,9.5,27.5,168],[44,9,10,28,177],[45,10,11,29,186],[46,11,12,30,195],[47,11.5,12.5,30.5,204]];
const STEPS=22785, RUN=[.111,.111,.111,.111,.112,.113,.116,.121,.141,.169,.208,.254,.307,.364,.423,.485,.546,.606,.662,.715,.763,.807,.845,.875,.898,.915]; // where the shoe is on the film at every flash
export async function start(A){ // A.reel(name) -> Uint8Array or null; A.dbg
  const dbg=A.dbg||{}, D=dbg.d||Math.min(2,Math.max(1,devicePixelRatio||1)); const film=new Film($('#gl'),{keep:!!dbg.keep}), g=film.g, app=globalThis.UMBRA={film,R:{},dbg,frames:0}; const R=app.R;
  const need=['A','B','C','D','E','H','F','G','Z']; const load=async n=>{ const b=await A.reel(n); if(!b) return; const r=new Reel(g,n,b); R[n]=r; r.onload=()=>wake(); if(n==='A') await probe(r.h.codec,r.h.w,r.h.h); await r.open(); };
  // ---- places on the page
  const T={}; let W=0,H=0,end=1; const measure=()=>{ for(const e of document.querySelectorAll('main>section,main>footer')) T[e.id.slice(2)]=e.getBoundingClientRect().top+scrollY; end=document.documentElement.scrollHeight-innerHeight; };
  const lenis=app.lenis=new Lenis({lerp:.11,wheelMultiplier:1,smoothWheel:!matchMedia('(prefers-reduced-motion: reduce)').matches,autoRaf:false,anchors:true});
  const st=app.st={f:{},intro:0,x:0,v:0,hold:false,ang:0,av:0,hand:0,hv:0,lamp:0,flash:-1,flick:-1,last:-1,born:-9,mx:0,my:0,px:.5,py:.5,sz:5,lampG:Array(10).fill(0),seed:0,t:0,began:0,took:0,best:0,quiet:0};
  let raf=0,last=0,sy=0,vel=0; const wake=app.wake=()=>{ st.quiet=0; if(!raf&&!document.hidden&&!dbg.keep) raf=requestAnimationFrame(tick); };
  // ---- words that live in the air above the film
  const E={under:$('.under'),newt:$('.newt'),give:$('.give'),mm:$('.mm'),lit:$('.lit'),parts:$('.parts'),sum:$('.sum'),ph:$('.part h3'),pp:$('.part p'),many:$('.many'),cnt:$('.cnt'),wrd:$('.wrd'),m1:$('.m1'),m2:$('.m2'),clock:$('#clock'),ms:$('#clock .ms'),shop:$('.shop'),took:$('.took'),hc:$('#s-c .t')}; const words=[]; for(const e of E.lit.querySelectorAll('h2,p')){ const w=e.textContent.split(/(\s+)/); e.textContent=''; for(const x of w){ if(!x.trim()){ e.append(' '); continue; } const s=document.createElement('span'); s.textContent=x; e.append(s); words.push({e:s,x:0,l:-1}); } }
  const set=(e,k,v)=>{ if(e['_'+k]!==v){ e['_'+k]=v; e.style[k]=v; } }, txt=(e,v)=>{ if(e._t!==v){ e._t=v; e.textContent=v; } }, show=(e,on)=>set(e,'visibility',on?'visible':'hidden');
  const nf=n=>Math.round(n).toLocaleString('en-US');
  // ---- the shop
  const bx=$('.boxes'), form=$('form'), BOX=app.BOX=A.boxes||[]; SIZES.forEach((z,i)=>{ const b=document.createElement('button'); b.type='button'; b.setAttribute('aria-label','EU '+z[0]); b.onclick=()=>pick(i); b.onpointerenter=()=>{ st.over=i; wake(); }; b.onpointerleave=()=>{ if(st.over===i) st.over=-1; wake(); }; bx.append(b); }); st.over=-1;
  const pick=i=>{ st.sz=i; const z=SIZES[i]; $('.eu').textContent='EU '+z[0]; $('.cv').textContent=`UK ${z[1]}, US ${z[2]}, ${z[3].toFixed(1)} cm`; $('.wt').textContent=z[4]+' g'; [...bx.children].forEach((b,k)=>b.setAttribute('aria-pressed',k===i)); wake(); }; pick(5);
  form.onsubmit=e=>{ e.preventDefault(); const m=$('#em'), ok=$('.ok'); if(!/^\S+@\S+\.\S{2,}$/.test(m.value.trim())){ ok.textContent='That email looks incomplete.'; m.focus(); return; } ok.textContent=`EU ${SIZES[st.sz][0]} is yours until 12 March. This is a concept, so no email will come.`; };
  const layBoxes=()=>{ if(!R.G) return; const c=film.cover(R.G.h.w,R.G.h.h); [...bx.children].forEach((b,i)=>{ const q=BOX[i]; if(!q) return; const x=v=>((v-.5)/c[0]+.5)*W,y=v=>((v-.5)/c[1]+.5)*H; b.style.cssText=`left:${x(q[0])}px;top:${y(q[1])}px;width:${x(q[2])-x(q[0])}px;height:${y(q[3])-y(q[1])}px`; }); };
  const resize=()=>{ const w=document.documentElement.clientWidth,h=innerHeight; W=w;H=h; film.size(w,h,D); measure(); layBoxes(); for(const o of words){ const r=o.e.getBoundingClientRect(); o.x=(r.left+r.width/2)/w; } wake(); };
  // ---- layers
  const lay=(n,f,o={})=>({n,r:R[n],f,z:1,c:[.5,.5],e:1,par:1,...o});
  const pickFrame=(l,dt,dir)=>{ const r=l.r; if(!r) return null; const n=l.cyc||0; let f=l.f; const k=l.n; let p=st.f[k]; if(p===undefined||Math.abs(p-f)>(n?n/2:r.n*.7)) p=f; r.need(n?((f%n)+n)%n:f,dir,l.ahead??1); st.f[k]=f; const full=.5; let a=p,b=f; if(n){ const m=Math.floor(Math.min(a,b)/n)*n; a-=m; b-=m; if(b>n||a>n){ a=((f%n)+n)%n; b=a; } } l.ok=film.expose(r,mix(b,a,full),b,k); return film.T[k]; };
  // the whole film as a function of where the page stands
  function cue(y,dt){ const q=k=>(y-T[k])/H; const a=q('a'),b=q('b'),c=q('c'),d=q('d'),e=q('e'),h=q('h'),f=q('f'),G=q('g'),z=q('z'); const o={L:[],W:null,ms:0,M:[0,0]};
    // clock: one step, start to finish
    o.ms=line([0,T.b,T.c,T.d,T.e,T.h],[24,46,100,122,183,333])(y);
    if(a<2.02&&b<.02){ const n=R.A?R.A.n:48, P=A.peak??28; const F=P+(n-1-P)*sat(a/1.3)+(st.intro<1?-P*Math.pow(1-st.intro,2.4):0)+st.hand; const L=lay('A',Math.max(0,Math.min(n-1,F)),{z:1+.05*ss(0,1.6,a)}); o.L.push(L); const w=sat((a-1.06)/.92); if(w>0){ o.W=1.07-1.15*w; } }
    if(a>.9&&b<1.62){ const n=R.B?R.B.n:32, u=sat((a-1.10)/2.05); const k=sat((b-1.16)/.44); const L=lay('B',(n-1)*u+st.hand*.6,{z:Math.exp(3.0*k*k*(3-2*k)*.92),c:[A.bc?A.bc[0]:.44,A.bc?A.bc[1]:.52],e:1-ss(1.46,1.60,b)}); L.f=Math.max(0,Math.min(n-1,L.f)); if(o.W!==null) o.L.push(L); else if(b>=-.02) o.L=[L]; o.bt=BT(u); }
    if(b>=1.58&&c<1.80){ const n=R.C?R.C.n:18; o.L=[lay('C',(n-1)*Math.pow(sat(st.x),1/1.12),{e:ss(.02,.16,c)*(1-ss(1.64,1.76,c))})]; }
    if(c>=1.78&&d<2.12){ const n=R.D?R.D.n:32; o.L=[lay('D',Math.max(0,Math.min(n-1,(n-1)*(.02+.98*Math.pow(sat((d-.12)/1.62),1.0))+st.lamp)),{e:st.flick*(1-ss(1.98,2.08,d)),par:0})]; }
    if(d>=2.10&&e<3.02){ const n=R.E?R.E.n-1:45; const k=sat((e-2.66)/.34); o.L=[lay('E',n*(.02+(e-.1)/2.62)+st.ang,{cyc:n,z:Math.exp(3.1*k*k),c:A.ec||[.47,.33],e:st.flash*(1-ss(2.86,2.98,e))})]; }
    if(e>=3.0&&h<1.62){ const n=R.H?R.H.n:24; o.L=[lay('H',(n-1)*sat((h+.02)/1.40),{e:ss(-.02,.10,h)*(1-ss(1.42,1.58,h))})]; }
    if(h>=1.60&&f<2.52){ o.F=f; o.dim=1-ss(2.38,2.50,f); }
    if(f>=2.44){ const up=sat(-(T.z-y-H)/H), l=ss(2.52,2.78,f); o.shop=l; o.L=[lay('G',0,{par:.6,shop:true,e:l})]; if(z>-1.02){ o.L.push(lay('Z',0,{e:1})); o.crane=-z; } }
    return o; }
  function draw(y,dt){ const o=cue(y,dt), dir=vel<0?-1:1; app.o=o; const mk=(l,to)=>{ if(!l.r) return null; if(l.shop) return shopLight(l); const t=pickFrame(l,dt,dir); return film.develop(t,l.e,'dev'+to); };
    for(const k in R) if(!o.L.some(l=>l.n===k)) delete st.f[k];
    // open the next shot before it is asked for
    const ahead=[['B',y>T.a+.2*H&&y<T.c,0],['C',y>T.b+.3*H&&y<T.d,0],['D',y>T.c+.4*H&&y<T.e,0],['E',y>T.d+.6*H&&y<T.h,0],['H',y>T.e+1.8*H&&y<T.f,0],['F',y>T.h+.3*H&&y<T.g,0],['G',y>T.f+.8*H,0],['Z',y>T.f+1.6*H,0]]; for(const [n,on] of ahead){ const r=R[n]; if(!r) continue; const live=o.L.some(l=>l.n===n)||(n==='F'&&o.F!==undefined); if(on&&!live) r.need(n==='F'?0:dir<0?r.n-1:0,1,0); else if(!on&&!live&&r.S.f.gop.size&&r.idle++>90){ r.drop(); r.idle=0; } if(on||live) r.idle=0; }
    if(R.A&&y>T.c&&R.A.S.f.gop.size) R.A.drop();
    if(o.F!==undefined&&R.F){ long(o); return o; }
    const l0=o.L[0], t0=l0&&mk(l0,0), l1=o.L[1], t1=l1&&mk(l1,1); if(!t0){ film.show({L0:film.black,V0:[1,1,.5,.5],dark:0,grain:.0,seed:st.seed}); return o; }
    const V=l=>{ const c=film.cover(l.r.h.w,l.r.h.h), z=l.z; return [c[0]/z,c[1]/z,l.c[0],l.c[1]]; }; const vz=(l)=>{ const v=V(l); if(l.z===1) return [v[0],v[1],.5,.5]; const k=sat((l.z-1)*.5); return [v[0],v[1],mix(.5,l.c[0],1),mix(.5,l.c[1],1)]; };
    const M=[st.mx*(l0.par||0)/l0.z,st.my*(l0.par||0)/l0.z]; const u={L0:t0,V0:vz(l0),Z0:l0.r.dist,C0:l0.r.cell(l0.cyc?((l0.f%l0.cyc)+l0.cyc)%l0.cyc:l0.f),M,seed:st.seed,grain:.030,veil:o.veil||0};
    if(t1){ u.L1=t1; u.V1=vz(l1); u.Z1=l1.r.dist; u.C1=l1.r.cell(l1.f); if(o.crane!==undefined) u.W=[o.crane,0,0,-1]; else u.W=[o.W,.010+Math.min(.030,Math.abs(vel)/H*.022),st.t,.040]; }
    film.show(u); return o; }
  // the pair has its own light; every size has a lamp
  function shopLight(l){ const r=l.r; r.need(0,1,1); const have=i=>r.frame(i); if(!have(0)) { film.expose(r,0,0,'G0'); return film.develop(film.T.G0,l.e,'dev0'); } film.expose(r,0,0,'G0'); const on=st.lampG.map((v,i)=>[v,i+1]).filter(v=>v[0]>.004&&have(v[1])).sort((a,b)=>b[0]-a[0]).slice(0,2); on.forEach((v,k)=>film.expose(r,v[1],v[1],'G'+(k+1))); return film.develop(film.T.G0,l.e*(A.pair??.8),'dev0',on[0]&&film.T.G1,on[0]?on[0][0]*l.e:0,on[1]&&film.T.G2,on[1]?on[1][0]*l.e:0); }
  // flashes that stay on the film
  const NF=26; function long(o){ const r=R.F, k=o.F, fl=Math.floor(sat((k-.06)/1.22)*NF), n=Math.max(0,Math.min(NF-1,fl)); const z=sat((k-1.40)/.86); r.need(z>0?NF-1:n,1,1); if(n!==st.shot){ if(n>(st.shot??-1)) st.born=st.t; st.shot=n; } const have=r.frame(n)?n:r.near(n); const t=r.frame(have), full=r.frame(NF-1)||t; if(!t){ film.show({L0:film.black,V0:[1,1,.5,.5],dark:0,grain:0}); return; }
    const as=film.w/film.h, z2=z*z*(3-2*z), vh0=.82, wd=vh0*as*1050/3360; const run=line(RUN.map((_,i)=>i),RUN)(sat((k-.06)/1.22)*25), P=37/46, pow=Math.pow(2,z2*13.4), vw=wd*pow, vh=vh0*pow, x1=Math.min(1-wd/2,Math.max(wd/2,run+wd*.04)); const strides=z<=0?0:Math.floor(vw/P+.2), left=mix(x1-wd/2,-.045*pow,ss(0,.16,z)); const ground=.93, gy=mix((ground-(1-vh0))/vh0,.64,ss(0,.55,z)), cy=ground-(gy-.5)*vh;
    st.count=z<=0?1+Math.floor(n/13):z>=.97?STEPS:Math.min(STEPS,2*strides+2);
    const w=Math.min(1920,Math.round(film.w*Math.min(1.5,film.d))), to=film.buf('devF',w,Math.round(w/as)); const pop=1+.6*Math.exp(-(st.t-st.born)/.07), ln=ss(.42,.86,z); film.g.draw(film.P.long,{t:z>0?full:t,t2:full,S:[to.w,to.h],V:[left+vw/2,cy,vw,vh],P,k:z<=0?0:strides,e:z<=0?pop:1,gain:1+z2*3,B:[-left/vw,gy-.012*(1-z),0,ln*(o.dim??1)]},to); film.show({L0:to,V0:[1,1,.5,.5],seed:st.seed,grain:.030}); }
  // ---- everything that is not a picture
  function text(o,y,dt){ const q=k=>(y-T[k])/H; const a=q('a'),b=q('b'),c=q('c'),d=q('d'),e=q('e'),f=q('f'),z=q('z');
    const ub=(a-1.62)/1.62; show(E.under,ub>-.02&&ub<1.02&&b<1.42); if(ub>-.02&&ub<1.02){ set(E.under,'transform',`translate3d(0,${(mix(-.78,1.06,ub)*H).toFixed(1)}px,0)`); txt(E.newt,nf(FORCE(o.bt||0))+' N'); }
    const lc=ss(.10,.22,c)*(1-ss(1.62,1.74,c)); show(E.give,c>.05&&c<1.76); set(E.give,'color',`rgba(236,230,218,${lc.toFixed(3)})`); txt(E.mm,(st.x*11.5).toFixed(1)); set(E.hc,'color',`rgba(236,230,218,${lc.toFixed(3)})`); const dy=st.x*.035*H; set(E.hc,'transform',`translate3d(0,${dy.toFixed(1)}px,0) scale(1,${(1-.10*st.x).toFixed(4)})`);
    const od=d>.05&&d<2.12; show(E.lit,od); if(od){ const n=R.D?R.D.n:32, lf=o.L[0]&&o.L[0].n==='D'?o.L[0].f/(n-1):0, lx=mix(-.02,1.12,Math.pow(lf,.9)), ph=st.flick*(1-ss(1.98,2.08,d)); for(const w of words){ const u=(lx-w.x)/.17, near=Math.exp(-u*u), past=ss(-.4,.5,u); const l=Math.round(ph*Math.min(1,.05+.62*past+.95*near)*50)/50; if(l!==w.l){ w.l=l; w.e.style.color=`rgba(${Math.round(mix(214,255,near))},${Math.round(mix(206,247,near))},${Math.round(mix(192,232,near))},${l})`; } } }
    const pe=(e-.62)/2.04, on=e>.52&&e<2.86; show(E.parts,on); if(on){ const i=Math.max(0,Math.min(8,Math.floor(pe*9.0))); let s=0; for(let k=0;k<=i;k++) s+=PARTS[k][1]; st.sum=damp(st.sum||0,s,14,dt); if(Math.abs(st.sum-s)<.4) st.sum=s; txt(E.sum,Math.round(st.sum)+' g'); txt(E.ph,PARTS[i][0]); txt(E.pp,PARTS[i][1]+' grams. '+PARTS[i][2]); set(E.parts,'color',`rgba(236,230,218,${(ss(.52,.64,e)*(1-ss(2.72,2.86,e))).toFixed(3)})`); }
    const of=o.F!==undefined; show(E.many,of&&f>.06); if(of){ const n=st.count||1; txt(E.cnt,nf(n)); txt(E.wrd,n===1?'step':'steps'); show(E.m1,of&&f>.06&&f<1.42); show(E.m2,of&&f>=1.42); set(E.many,'color',`rgba(236,230,218,${(1-ss(2.38,2.50,f)).toFixed(3)})`); }
    if(o.shop!==undefined) set(E.shop,'opacity',o.shop.toFixed(3)); else set(E.shop,'opacity','0'); set(E.shop,'pointerEvents',o.shop>.6?'auto':'none');
    txt(E.ms,Math.round(o.ms)+' ms'); show(E.clock,z<-.55); if(!st.took&&z>-.62&&st.began){ st.took=(performance.now()-st.began)/1000; const m=Math.floor(st.took/60), s=Math.floor(st.took%60); txt(E.took,`${m}:${String(s).padStart(2,'0')}`); } }
  // ---- time
  const near=(a,b,e)=>Math.abs(a-b)<e;
  function step(y,dt){ st.t+=dt; let live=false; const q=k=>(y-T[k])/H, c=q('c'), d=q('d'), e=q('e'), g0=q('g');
    if(st.intro<1){ if(st.intro>0||!R.A||R.A.has(0)) st.intro=Math.min(1,st.intro+dt/2.1); live=true; }
    // the wheel leans on the foam: the page's weight, the speed of the push, or the hand
    if(c>-.4&&c<1.9){ const base=.30*ss(.10,.5,c)+.22*ss(.5,1.3,c), push=Math.min(1,Math.abs(vel)/H*.42); const to=st.hold?1:Math.min(1,base+push), w=2*Math.PI*(st.hold||push>.05?4.2:3.1), zt=st.hold?.8:.24; for(let i=0;i<4;i++){ const h=dt/4; st.v+=(w*w*(to-st.x)-2*zt*w*st.v)*h; st.x+=st.v*h; } if(st.x<0){st.x=0;st.v*=-.3} if(st.x>1){st.x=1;st.v*=-.2} if(!near(st.x,to,.0012)||Math.abs(st.v)>.01) live=true; else st.x=to; }
    // the tube needs a moment to catch
    if(d>.06&&d<2.2){ if(st.fk===undefined) st.fk=st.t; const t=st.t-st.fk; st.flick=t<.05?.9:t<.13?.02:t<.17?.6:t<.30?.03:t<.36?.8:t<.42?.25:Math.min(1,.7+(t-.42)*1.2); if(t<.8) live=true; } else { st.fk=undefined; st.flick=0; }
    const lt=st.inside&&d>0&&d<2.1?(st.px-.5)*7:0; st.lamp=damp(st.lamp,lt,6,dt); if(!near(st.lamp,lt,.02)) live=true;
    if(e>.03&&e<3.1){ if(st.fe===undefined) st.fe=st.t; const t=st.t-st.fe; st.flash=1+11*Math.exp(-t/.10); if(t<.9) live=true; } else { st.fe=undefined; st.flash=0; }
    if(!st.turn){ st.ang+=st.av*dt; st.av*=Math.exp(-dt*2.4); if(Math.abs(st.av)>.02) live=true; else st.av=0; } if(e<-.3||e>3.2) st.ang*=.9;
    if(!st.scrub){ st.hand=damp(st.hand,0,5,dt); if(Math.abs(st.hand)>.02) live=true; else st.hand=0; }
    const mx=(st.inside?(.5-st.px)*.020:0), my=(st.inside?(.5-st.py)*.013:0); st.mx=damp(st.mx,mx,4.5,dt); st.my=damp(st.my,my,4.5,dt); if(!near(st.mx,mx,2e-5)||!near(st.my,my,2e-5)) live=true;
    if(g0>-.7){ for(let i=0;i<10;i++){ const t=i===st.sz?1:i===st.over?.42:0; const v=damp(st.lampG[i],t,t>st.lampG[i]?16:7,dt); if(!near(v,t,.003)) live=true; st.lampG[i]=near(v,t,.003)?t:v; } }
    if(st.t-st.born<.4) live=true; return live; }
  let gr=0; function frame(dt){ const y=dbg.y??scrollY; const dy=y-sy; sy=y; vel=damp(vel,dy/Math.max(dt,.004),22,dt); if(Math.abs(vel)<2) vel=0; app.vel=vel; const live=step(y,dt); gr+=dt; if(gr>1/24){ gr=0; st.seed=(st.seed+1)%997; } const o=draw(y,dt); text(o,y,dt); app.frames++; const wave=o.W!==null&&o.W!==undefined; let wait=false; for(const l of o.L) if(l.ok===false) wait=true; return Math.abs(dy)>.02||vel!==0||live||(wave&&st.quiet<2.2)||wait; }
  function tick(now){ raf=0; const dt=Math.min(.05,(now-(last||now-16))/1000)||.016; last=now; lenis.raf(now); if(st.play) drive(dt); const go=frame(dt); st.quiet=go?0:st.quiet+dt; if(go&&Math.abs(vel)<1) st.still=(st.still||0)+dt; else st.still=0; if(go||lenis.isScrolling||st.play||st.quiet<.9) raf=requestAnimationFrame(tick); else last=0; }
  // ---- let it run by itself
  const drive=dt=>{ const y=scrollY+H*.235*dt+(st.rem||0); st.rem=y-Math.floor(y); lenis.scrollTo(Math.floor(y),{immediate:true}); if(scrollY>=end-1) play(false); }; const play=on=>{ st.play=on; E.clock.classList.toggle('on',on); $('#play').setAttribute('aria-label',on?'Stop the film':'Play the film'); if(on){ if(scrollY>=end-2) lenis.scrollTo(0,{immediate:true}); begin(); } wake(); }; $('#play').onclick=e=>{ e.currentTarget.blur(); play(!st.play); };
  const begin=()=>{ if(!st.began) st.began=performance.now(); };
  addEventListener('keydown',e=>{ if(e.code==='Space'&&!/INPUT|BUTTON|A/.test(document.activeElement.tagName)){ e.preventDefault(); play(!st.play); } else if(st.play&&/Arrow|Page|Home|End/.test(e.code)) play(false); }); addEventListener('wheel',()=>{ begin(); if(st.play) play(false); wake(); },{passive:true}); addEventListener('touchstart',()=>{ begin(); if(st.play) play(false); },{passive:true}); addEventListener('scroll',()=>{ begin(); wake(); },{passive:true}); addEventListener('resize',resize); document.addEventListener('visibilitychange',()=>{ last=0; wake(); });
  // ---- the hand
  const ctl='a,button,input,label,form'; let x0=0; addEventListener('pointermove',e=>{ st.inside=e.pointerType!=='touch'; st.px=e.clientX/W; st.py=e.clientY/H; const dx=e.clientX-x0; if(st.turn){ x0=e.clientX; const k=-dx/W*34; st.ang+=k; st.av=mix(st.av,k/.016,.35); } if(st.scrub){ st.hand=(e.clientX-st.scrub)/W*46; } wake(); },{passive:true});
  addEventListener('pointerdown',e=>{ if(e.button||e.target.closest(ctl)) return; const n=app.o&&app.o.L[0]&&app.o.L[0].n; x0=e.clientX; if(n==='E'){ st.turn=true; st.av=0; } else if(n==='C') st.hold=true; else if(e.pointerType!=='touch'&&(n==='A'||n==='B')) st.scrub=e.clientX; else return; document.documentElement.classList.add('grab'); wake(); });
  const up=()=>{ st.turn=st.hold=false; st.scrub=0; document.documentElement.classList.remove('grab'); wake(); }; addEventListener('pointerup',up); addEventListener('pointercancel',up); document.documentElement.addEventListener('pointerleave',()=>{ st.inside=false; wake(); });
  // ---- go
  if(scrollY>innerHeight*.15) st.intro=1; await load('A'); resize(); app.first=performance.now(); wake(); await (document.fonts?document.fonts.ready:0); resize(); for(const n of need.slice(1)){ await load(n); await new Promise(r=>setTimeout(r,dbg.keep?0:30)); } layBoxes(); wake(); app.ready=true; film.g.ready(film.P.long);
  // for looking at a place on the page without a person: python drives this
  app.at=async(y,o={})=>{ dbg.y=y; Object.assign(st,{intro:1},o); vel=0; sy=y; st.f={}; for(let i=0;i<(o.n||50);i++){ Object.assign(st,o.pin||{}); frame(1/60); await new Promise(r=>setTimeout(r,i<4?60:4)); } const t=performance.now(); while(performance.now()-t<8000){ const w=(app.o.L||[]).some(l=>l.ok===false&&l.r); if(!w) break; await new Promise(r=>setTimeout(r,60)); frame(1/60); } frame(1/60); delete dbg.y; return app.o.L.map(l=>[l.n,+l.f.toFixed(2),l.ok]); }; app.step=frame; return app; }
