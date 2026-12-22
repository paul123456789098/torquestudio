// Лента кадров Sonde на расчётных часах, без браузера: движок берётся прямо из sonde.js.  node film-sim.js [папка сайта]
// Считает: сколько смен кадра показано точно вовремя, худшее отставание (в кадрах), сколько раскодированного в памяти, порядок и время загрузки на 4G.
const fs=require('fs'),vm=require('vm'),path=require('path');const src=fs.readFileSync(path.join(process.argv[2]||path.join(__dirname,'../../../..'),'sonde/sonde.js'),'utf8');
const code='var '+src.slice(src.indexOf('St=180,Te=H?'),src.indexOf('function te(){var t=innerWidth'));
const D=[...Array(181)].map((_,i)=>44000),SZ=(p,i)=>p?16700:i>=200?51000:43000;
function world(o){let now=0,seq=0;const q=[];const at=(t,f)=>q.push({t,s:seq++,f});const until=T=>{for(;;){let k=-1;for(let i=0;i<q.length;i++)if(q[i].t<=T&&(k<0||q[i].t<q[k].t||(q[i].t===q[k].t&&q[i].s<q[k].s)))k=i;if(k<0)break;const e=q.splice(k,1)[0];now=Math.max(now,e.t);e.f()}now=T};
 const S={decodes:0,live:0,peak:0,reqs:0,order:[],when:{},wakes:0};const fl=[];let tk=false;
 const net=()=>{if(!fl.length){tk=false;return}const a=fl.filter(x=>x.start<=now),sh=a.length?o.bw/a.length:0;a.forEach(x=>x.left-=sh);for(const x of a)if(x.left<=0){fl.splice(fl.indexOf(x),1);x.done()}at(now+1,net)};
 const req=(i,size,done)=>{S.reqs++;S.order.push(i);fl.push({start:now+o.rtt,left:size,done:()=>{S.when[i]=now;done()}});if(!tk){tk=true;at(now+1,net)}};
 let busy=0;const dq=[];const pump=()=>{while(busy<o.cores&&dq.length){busy++;const j=dq.shift();at(now+o.dec,()=>{busy--;S.decodes++;j();pump()})}};
 const P2=()=>{let v,has=false;const cb=[];const r={res(x){if(x&&x.hook){x.hook(y=>r.res(y));return}v=x;has=true;cb.splice(0).forEach(f=>at(now,()=>f(v)))},hook(f){has?at(now,()=>f(v)):cb.push(f)},then(f){const n=P2();r.hook(y=>n.res(f(y)));return n},catch(){return r}};return r};
 const g={performance:{now:()=>now},navigator:{hardwareConcurrency:o.cores<3?4:o.cores<8?8:10},Math,Array,Boolean,console,Image:function(){},URL:{createObjectURL:()=>'blob:x'},Blob:function(p){this.i=p[0].i},location:{protocol:'https:'},iw:o.phone?390:1440,H:!!o.phone,L:false,ft:!o.phone,nt:o.phone?null:{},l:{time:()=>g.__s},O:(t,e,r)=>t<e?e:t>r?r:t,st:t=>('00'+t).slice(-3),Lt:t=>('0'+t).slice(-2),wk(){S.wakes++},
  matchMedia:()=>({matches:!!o.phone}),document:{readyState:'complete'},addEventListener(){},ot:{width:1000,height:1000},zt:{clearRect(){},drawImage(p){if(p.dead)throw new Error('closed bitmap drawn')}},setTimeout:(f,ms)=>at(now+ms,f),__s:0,
  fetch:u=>{const m=u.match(/([fh])(\d+)\.webp/),i=m[1]==='f'?+m[2]:200+ +m[2],r=P2();req(i,SZ(o.phone,i),()=>r.res({ok:true,arrayBuffer:()=>{const z=P2();z.res({i});return z}}));return r}};
 const bmp=i=>{S.live++;S.peak=Math.max(S.peak,S.live);const p={i,width:o.phone?600:1000,close(){if(!p.dead){p.dead=1;S.live--}}};return p};
 g.createImageBitmap=b=>{const r=P2();dq.push(()=>r.res(bmp(b.i)));pump();return r};g.window=g;g.Worker=function(){const w=this;w.terminate=()=>{};w.postMessage=m=>{dq.push(()=>w.onmessage({data:{i:m.i,p:bmp(m.i)}}));pump()}};
 vm.createContext(g);vm.runInContext('"use strict";'+code+'\nthis.film=film;this.at0=at0;',g);return {S,g,until,now:()=>now}}
const M5={name:'M5, 120 Гц',hz:120,dec:6,cores:8,bw:1e9,rtt:0,H:827},LAP={name:'старый ноутбук, 60 Гц',hz:60,dec:18,cores:2,bw:1e9,rtt:0,H:810},PH={name:'средний телефон, 60 Гц',phone:true,hz:60,dec:14,cores:3,bw:1e9,rtt:0,H:844},SL={name:'слабый телефон, 60 Гц',phone:true,hz:60,dec:30,cores:2,bw:1e9,rtt:0,H:844};
// target(t): куда просят прокрутку (кадры). На компьютере её догоняет Lenis (0,11 за 1/60 с), сцену догоняет scrub 0,7 с
function play(o,target,ms,wait=5000){const w=world(o),F=w.g.film,G=w.g;w.until(wait);const dt=1000/o.hz,kl=1-Math.exp(-.0066*dt);let sc=target(0),from=sc,q=sc,sT=0,sF=sc,n=0,ex=0,worst=0,prev=-1;const lags=[],t0=w.now();
 const st0=w.S.decodes;while(w.now()-t0<ms){w.until(w.now()+dt);const T=target(w.now()-t0);const was=sc;sc=o.phone?T:Math.abs(T-sc)<.02?T:sc+(T-sc)*kl;if(sc!==was){sF=q;sT=w.now()}
  const e=Math.min(1,(w.now()-sT)/700);q=e>=1?sc:sF+(sc-sF)*(1-Math.pow(2,-10*e));if(sc!==was)q=sF+(sc-sF)*(1-Math.pow(2,-10*dt/700));G.__s=q/18;
  const top=q/18<.03,id=F.step(q,sc,T,-1,top),want=G.at0(q);if(want!==prev){n++;const g=id>180||id<0?0:Math.abs(id-want);lags.push(g);if(!g)ex++;prev=want}}
 w.until(w.now()+400);F.step(q,sc,target(1e9),-1,q/18<.03);lags.sort((a,b)=>a-b);return {'смен кадра':n,'точно':Math.round(ex/n*100)+'%','95% не хуже':lags[Math.floor(lags.length*.95)],'худшее':lags[lags.length-1],'раскодировано':w.S.decodes-st0,'в памяти до':w.S.peak}}
for(const o of [M5,LAP,PH,SL]){const px=o.H*(o.phone?5.2:6.6),f=v=>v/px*180;console.log('\n'+o.name+' (раскодирование '+o.dec+' мс, сцена '+Math.round(px)+' px)');
 for(const v of [1000,2500,5000,9000])console.log('  '+String(v).padStart(5)+' px/с  ',JSON.stringify(play(o,t=>Math.min(180,f(v*t/1000)),px/v*1000+1500)));
 console.log('  туда и обратно',JSON.stringify(play(o,t=>{const s=t/1000;return s<1?f(3000*s):Math.max(0,f(3000*(2-s)))},3200)));
 console.log('  щелчок по шкале',JSON.stringify(play(o,t=>t<30?0:115,3200)));console.log('  колесо, 120 px каждые 60 мс',JSON.stringify(play(o,t=>Math.min(180,f(Math.floor(t/60)*120)),px/2000*1000+1500)))}
for(const [n,o] of [['компьютер, 4G',{...LAP,bw:1125,rtt:85}],['телефон, 4G',{...PH,bw:1125,rtt:85}]]){const w=world(o);let T=0;while(w.now()<40000){w.until(w.now()+16.7);w.g.film.step(0,0,0,-1,true)}const S=w.S,t=k=>Math.round(Math.max(...k.map(i=>S.when[i]||1e9)));const step=o.phone?2:1,r=(a,b,s)=>{const x=[];for(let i=a;i<=b;i+=s)x.push(i);return x};
 console.log('\n'+n+': первый кадр',t([0]),'мс, каждый 30-й',t(r(0,180,30)),o.phone?'':', кадры поворота '+t(r(200,216,1)),', каждый 10-й',t(r(0,180,10)),', все',t(r(0,180,step)),'мс; запросов',S.reqs,'; порядок',S.order.slice(0,44).join(' '))}
