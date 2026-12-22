// Движок ленты берётся прямо из страницы и гоняется на расчётных часах: сколько кадров показано точно вовремя при разной скорости прокрутки
// и разном времени раскодирования, сколько раскодированного лежит в памяти.  node film-sim-decode.js <страница.html>
const fs=require('fs'),vm=require('vm');const html=fs.readFileSync(process.argv[2]||'obra-gris.html','utf8');
const a=html.indexOf('var FILM_MOB = matchMedia'),b=html.indexOf('/* если кадров рядом нет');const code=html.slice(a,b);const frames=[...html.match(/var FRAMES=\[(.*?)\]/s)[1].matchAll(/'([^']+)'/g)].map(m=>m[1]);
function world(o){ // o: phone, hz, dec (ms a frame), cores, bw (bytes/ms), rtt, W,H
 let now=0,seq=0;const q=[];const at=(t,f)=>{q.push({t,s:seq++,f})};const until=T=>{for(;;){let k=-1;for(let i=0;i<q.length;i++)if(q[i].t<=T&&(k<0||q[i].t<q[k].t||(q[i].t===q[k].t&&q[i].s<q[k].s)))k=i;if(k<0)break;const e=q.splice(k,1)[0];now=Math.max(now,e.t);e.f()}now=T};
 const S={decodes:0,live:0,peak:0,reqs:0,log:[],order:[],dead:0};let rafs=[];
 // network: shared bandwidth, one rtt before the first byte; simple fluid model stepped every ms
 const fl=[];let ticking=false;const net=()=>{if(!fl.length){ticking=false;return}ticking=true;const act=fl.filter(x=>x.start<=now);const share=act.length?o.bw/act.length:0;act.forEach(x=>{x.left-=share});for(const x of act)if(x.left<=0){fl.splice(fl.indexOf(x),1);x.done()}at(now+1,net)};
 const req=(i,size,done)=>{S.reqs++;S.order.push(i);fl.push({start:now+o.rtt,left:size,done});if(!ticking){ticking=true;at(now+1,net)}};
 // decoder: cores in parallel
 let busy=0;const dq=[];const pump=()=>{while(busy<o.cores&&dq.length){busy++;const j=dq.shift();at(now+j.ms,()=>{busy--;S.decodes++;j.done();pump()})}};
 const canvas={className:'',width:0,height:0,getBoundingClientRect:()=>({width:o.W,height:o.H}),getContext:()=>({drawImage(p){S.log.push([now,p.i])}})};
 const P=v=>({then(f){const r=P2();at(now,()=>r.res(f(v)));return r},catch(){return this}});const P2=()=>{let v,has=false;const cb=[];const r={res(x){if(x&&x.then&&x.hook){x.hook(y=>r.res(y));return}v=x;has=true;cb.splice(0).forEach(f=>at(now,()=>f(v)))},hook(f){has?at(now,()=>f(v)):cb.push(f)},then(f){const n=P2();r.hook(y=>n.res(f(y)));return n},catch(){return r}};return r};
 const g={performance:{now:()=>now},navigator:{hardwareConcurrency:o.cores<3?4:o.cores<8?8:10},frames,FRAMES:frames,Math,Array,Image:function(){},URL:{createObjectURL:()=>'blob:x',revokeObjectURL(){}},Blob:function(){},location:{protocol:'https:'},devicePixelRatio:o.dpr||2,innerWidth:o.W,innerHeight:o.H,reduce:false,
  matchMedia:s=>({matches:/760/.test(s)?o.W<=760:/coarse/.test(s)?!!o.phone:false}),document:{createElement:()=>canvas},filmEl:{insertBefore(){},firstChild:null,classList:{add(){S.ok=now}}},
  setTimeout:(f,ms)=>at(now+ms,f),requestAnimationFrame:f=>{rafs.push(f);return 1},addEventListener(){},removeEventListener(){},coversLeft:0,showCovers(){if(S.covers==null)S.covers=now},videoFallback(){S.fallback=now},kick(){},createImageBitmap:()=>{},console,
  fetch:u=>{const i=frames.indexOf(u);const r=P2();req(i,33500,()=>r.res({ok:true,blob:()=>{const z=P2();z.res({i});return z}}));return r}};
 g.window=g;g.Worker=function(){const w=this;w.terminate=()=>{};w.postMessage=m=>{dq.push({ms:o.dec,done:()=>{S.live++;S.peak=Math.max(S.peak,S.live);const p={i:m.i,width:m.w||1280,close(){S.live--}};w.onmessage({data:{i:m.i,p,x:m.w?m.x:0,w:m.w||1280}})}});pump()}};
 vm.createContext(g);vm.runInContext('"use strict";'+code+'\nthis.FILM=FILM;',g);
 return {S,g,until,at,now:()=>now,frame(f){const T=now+1000/o.hz;until(T);const r=rafs;rafs=[];r.forEach(x=>x(now));f&&f()},scroll(){}}}
const M5={name:'M5, 120 Hz',phone:false,hz:120,dec:5,cores:8,bw:1e9,rtt:0,W:1512,H:827},LAP={name:'old laptop, 60 Hz',phone:false,hz:60,dec:14,cores:2,bw:1e9,rtt:0,W:1440,H:810},PH={name:'mid phone, 60 Hz',phone:true,hz:60,dec:24,cores:3,bw:1e9,rtt:0,W:390,H:844},PHS={name:'slow phone, 60 Hz',phone:true,hz:60,dec:45,cores:2,bw:1e9,rtt:0,W:390,H:844};
const smoothstep=x=>x<=0?0:x>=1?1:x*x*(3-2*x);
function play(o,path,ms){const w=world(o);const F=w.g.FILM;w.until(4000);const step=o.W<=760?2:1;let sp=path(0),n=0,ex=0,gaps=[],mb=0;const st=w.S.decodes;const t0=w.now();
 const at=p=>{const i=Math.round(p*240);return i-i%step};let prev=-1;
 while(w.now()-t0<ms){w.frame(()=>{const gp=path(w.now()-t0),d=gp-sp;if(Math.abs(d)>.0003)sp+=d*.16;else sp=gp;F.draw(sp,gp);const want=at(sp);if(want!==prev){n++;const g=Math.abs(F.last-want);gaps.push(g);if(!g)ex++;prev=want}})}
 w.until(w.now()+300);gaps.sort((x,y)=>x-y);return {moments:n,exact:Math.round(ex/n*100)+'%',p95:gaps[Math.floor(gaps.length*.95)],max:gaps[gaps.length-1],decodes:w.S.decodes-st,peak:w.S.peak,atRestExact:F.last===at(path(1e9))}}
const world_px=o=>Math.max(1250,o.H*1.5)*6-o.H;
for(const o of [M5,LAP,PH,PHS]){const L=world_px(o);console.log('\n'+o.name,'(decode '+o.dec+' ms, film '+Math.round(L)+' px)');
 for(const v of [1000,2500,5000,9000])console.log('  scroll '+String(v).padStart(5)+' px/s ',JSON.stringify(play(o,t=>Math.min(1,t/1000*v/L),L/v*1000+600)));
 console.log('  there and back   ',JSON.stringify(play(o,t=>{const s=t/1000;return s<1.2?Math.min(1,s*3000/L):Math.max(0,1.2*3000/L-(s-1.2)*3000/L)},2800)));
 console.log('  rail, 1 to 6     ',JSON.stringify(play(o,t=>.083+(.917-.083)*smoothstep(t/900),2200)));
 console.log('  wheel, 120 px a tick, 50 ms',JSON.stringify(play(o,t=>Math.min(1,Math.floor(t/50)*120/L),L/120*50+600)));
 console.log('  fling, 9000 px/s easing off',JSON.stringify(play(o,t=>Math.min(1,9000*.6*(1-Math.exp(-t/600))/L),3000)));
 console.log('  End key, at once ',JSON.stringify(play(o,t=>t<50?0:1,1200)))}
// downloads: 4G from an empty cache
for(const [n,o] of [['desktop, 4G',{...LAP,bw:1125,rtt:85}],['phone, 4G',{...PH,bw:1125,rtt:85}]]){const w=world(o);w.until(60000);const S=w.S;console.log('\n'+n,'film shown at',Math.round(S.ok),'ms, every eighth in, covers asked for at',Math.round(S.covers),'ms, requests',S.reqs,'order',S.order.slice(0,34).join(' '),'... all in',S.order.length)}
