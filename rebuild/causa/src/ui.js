// the document side: numbers, labels and controls that answer to the stones
import {M} from './view.js';
import {A,sec,coin,body,auto,DOM,pOf,COL,CASH,ARC,measureSections} from './story.js';
import {S,setMax} from './scroll.js';
import {wall,spin,dom} from './world.js';
import {over} from './touch.js';
import SYS from './systems.json';
import {clamp,lerp,seg,smooth,smoother,RAD,$,$$} from './lib.js';
const nf=n=>Math.round(n).toString().replace(/\B(?=(\d{3})+(?!\d))/g,'.');
const mem=new WeakMap(); const txt=(e,t)=>{if(mem.get(e)!==t){mem.set(e,t);e.textContent=t}};
const sm=new WeakMap(); const css=(e,k,v)=>{let m=sm.get(e);if(!m)sm.set(e,m={});if(m[k]!==v){m[k]=v;e.style[k]=v}};
const attr=(e,k,v)=>{if(e.getAttribute(k)!==v)e.setAttribute(k,v)};
const E={}; let wake=()=>{};
const date=n=>{const d=13+n;return d<=31?d+' Oct':(d-31)+' Nov'};
const say=(e,on,x,y)=>{css(e,'transform',`translate(${(x/10).toFixed(2)}rem,${(y/10).toFixed(2)}rem) translate(-50%,0)`); const m=mem.get(e); if(m!==on){mem.set(e,on);e.classList.toggle('on',on)}}; // what an agent says, where it happens
const WORD=['SAP.','Oracle.','Sage.','DATEV.','your inbox.','Stripe.','Odoo.','Xero.','QuickBooks.','Lexware.','MYOB.','Revolut.','bunq.'];
export function initUi(w){
  wake=w; for(const id of ['ui','platStage','approve','undo','explain','why','lines','cap30','bars','handled','exc','mis','dealT','dealP','dealE','dealS','dealD','fIn','fOut','fR','day','talkA','talkB','sayIn','sayOut','sayYou','sayAg','floor','sSave','works','cats','syslist','h1','h1b','fleet'])E[id]=$('#'+id);
  // dashboard
  const B=[.18,.3,.22,.41,.35,.28,.52,.44,.38,.61,.33,.47,.7,.55,.42,.66,.5,.74,.6,.81,.58,.9]; E.bars.innerHTML=B.map(h=>`<i style="height:${h*100}%"></i>`).join('')+'<i style="height:14%" id="lastbar"></i>'; const lb=$('#lastbar'); lb.style.transition='height .5s cubic-bezier(.3,.9,.3,1)';
  const set=p=>{E.ui.dataset.state=p?'paid':'ask'; lb.style.height=p?'100%':'14%'; count(E.cap30,p?21400:22370,p?22370:21400); body.hop.v=p?-640:-420; body.hop.on=true; wake()};
  E.approve.onclick=()=>{set(true);E.undo.focus({preventScroll:true})}; E.undo.onclick=()=>{set(false);E.approve.focus({preventScroll:true})};
  E.explain.onclick=()=>{const o=E.why.hidden; E.why.hidden=!o;E.lines.hidden=o;E.explain.textContent=o?'Hide':'Explain';attr(E.explain,'aria-expanded',String(o))};
  // you steer
  $$('[data-side]').forEach(b=>b.onclick=()=>{const v=+b.dataset.side; body.lev.side=body.lev.side===v?0:v; wake()});
  // categories in the wall
  wall.cats.forEach(([n,c],i)=>{const b=document.createElement('button');b.innerHTML=`${n}<sup>${c}</sup>`;attr(b,'aria-pressed','false');b.onclick=()=>{wall.cat=wall.cat===i?-1:i;[...E.cats.children].forEach((x,j)=>attr(x,'aria-pressed',String(j===wall.cat)));wake()};E.cats.append(b)}); E.syslist.innerHTML=SYS.map(([n,l])=>`<li>${n}: ${l.join(', ')}</li>`).join('');
  E.horn=$$('.horn'); E.faqs=$('#faqs'); E.film=$('.film'); E.fl=[...E.fleet.children]; E.fl.forEach((a,i)=>{const h=v=>()=>{const s=spin['fl'+i]; if(s){s.dv+=v;wake()}}; a.addEventListener('pointerenter',h(.5))});
  E.q=$$('.q'); E.q.forEach((q,i)=>{const b=$('button',q); b.onclick=()=>{const on=!q.classList.contains('on'); E.q.forEach(o=>{o.classList.remove('on');attr($('button',o),'aria-expanded','false')}); if(on){q.classList.add('on');attr(b,'aria-expanded','true')} faqT=performance.now()+700; wake()}});
}
let faqT=0; const anim=new Map();
function count(e,a,b){anim.set(e,{a,b,t:0});wake()}
export function updateUi(s,dt){
  let busy=false; const H=M.Hd,T=n=>sec[n].top, on=(n,a=0,b=0)=>s>T(n)-H-a&&s<T(n)+sec[n].h+b;
  for(const [e,q] of anim){q.t=Math.min(1,q.t+dt/.7);txt(e,nf(lerp(q.a,q.b,1-Math.pow(1-q.t,3)))+' €');if(q.t>=1)anim.delete(e);else busy=true}
  css(E.h1,'transform',`rotate(${(-(A.fin?0:A.beam.th)).toFixed(4)}deg)`); if(A.fin)css(E.h1b,'transform',`rotate(${(-A.beam.th).toFixed(4)}deg)`);
  if(on('plat')){ css(E.platStage,'perspectiveOrigin',`75.6rem ${((M.hz-sec.plat.off)/10).toFixed(3)}rem`); css(E.ui,'transform',A.plat.tilt<-.02?`rotateX(${(-A.plat.tilt).toFixed(3)}deg)`:'none'); const sub=(A.plat.top-M.hz-240)/Math.cos(A.plat.tilt*RAD)-21; css(E.ui,'clipPath',sub>0?`inset(0 0 ${(sub/10).toFixed(2)}rem 0)`:'none'); }
  if(on('auto')){ let n=0; for(let i=0;i<DOM.n;i++)if(auto.a[i]>.6)n++; txt(E.handled,nf(1284+n)); txt(E.exc,auto.u>.53?'37':'36'); const st=auto.u>.33&&auto.u<.70&&A.cause.top<H?auto.u<.53?'1':'2':'0'; if(E.mis.dataset.state!==st)E.mis.dataset.state=st; const x=DOM.x0+DOM.stuck*DOM.pitch+13,y=A.cause.top-DOM.h-62; css(E.mis,'transform',`translate(${((x-756)*1+756)/10}rem,${(y-sec.auto.off)/10}rem) translate(-50%,0)`); }
  if(on('neg')){ const dy=`translateY(${((A.arc.cy-sec.neg.off-350)/10).toFixed(2)}rem)`; for(const h of E.horn){css(h,'transform',dy);css(h,'visibility',s>T('neg')-190?'visible':'hidden')} const b=body.arc,rest=!b.held&&(coin.own!=='arc'||.5*b.v*b.v+15.5*(1-Math.cos(b.ph))<.11), p=rest?2:pOf(b.ph); /* the last small sways no longer change the terms */ txt(E.dealT,rest?'Deal at':'Early-payment discount'); txt(E.dealP,p.toFixed(1).replace('.',',')+'%'); txt(E.dealE,nf(48500*(1-p/100))+' €'); txt(E.dealS,nf(485*p)+' €'); txt(E.dealD,date(Math.round(p<=2?30-11.5*p:7-6*(p-2)))); const live=coin.own==='arc'; say(E.talkA,live&&!rest&&Math.abs(body.arc.ph)<1.05,ARC.x,A.arc.cy+88-sec.neg.off); say(E.talkB,live&&rest,ARC.x,A.arc.cy+88-sec.neg.off); }
  if(on('fore')){ const u=A.rise; txt(E.fIn,nf(lerp(139600,182400,smooth(seg(.12,.6,u))))+' €'); txt(E.fOut,nf(lerp(91460,95660,smooth(seg(.3,.75,u))))+' €'); txt(E.fR,'±'+nf(u<.5?lerp(38000,21000,smooth(u*2)):lerp(21000,9000,smooth(u*2-1)))+' €'); }
  if(on('fore')){ const a=sec.fore,late=coin.c>a.top+a.pin,top=(i,n)=>{let y=1e9;for(let j=Math.max(0,i-n);j<=Math.min(COL.n-1,i+n);j++)y=Math.min(y,A.col[j].top);return y-64-a.off}; const x1=COL.x0+3*COL.pitch+8,x2=COL.x0+20*COL.pitch; say(E.sayIn,coin.c>a.top&&(late||coin.x>x1+190+146),x1,top(3,4)); say(E.sayOut,coin.c>a.top&&(late||coin.x>x2+168+146),x2,top(20,3)); }
  if(on('fore')){ const i=over.col; if(i>=0){ const d=13+i,day=d<=31?d+' Oct':(d-31)+' Nov'; txt(E.day,(i?day:'Today')+' · '+nf(Math.round((58000+CASH[i]*136000)/100)*100)+' €'); E.day.hidden=false; const x=COL.x0+i*COL.pitch; css(E.day,'transform',`translate(${x/10}rem,${(M.hz+176-sec.fore.off)/10}rem) translate(-50%,0)`); } else E.day.hidden=true; }
  if(on('steer')){ const x=clamp(body.lev.x/262,-1,1); txt(E.floor,nf(Math.round((105000+x*25000)/100)*100)+' €'); txt(E.sSave,nf(clamp(-x)*1312.5)+' €'); $$('[data-side]').forEach(b=>attr(b,'aria-pressed',String((body.lev.side||0)===+b.dataset.side))); }
  if(on('steer')){ const h=body.lev.side===1&&body.lev.x>150&&coin.own==='lev',y=A.lev.y-sec.steer.off; say(E.sayYou,h,902,y-226); say(E.sayAg,h,902,y-172); }
  if(on('integ')&&wall.word>=0)txt(E.works,WORD[wall.word]);
  // what is still under water does not show through it
  if(on('film')){const sub=sec.film.off+820-M.hz-240; css(E.film,'clipPath',sub>0?`inset(0 0 ${(sub/10).toFixed(2)}rem 0)`:'none')}
  A.ink=clamp((s-(T('mani')-330))/640)*1.08;
  // stones that sail past carry their headlines with them
  const vis=s>T('press')-1000&&s<T('faq')+200; E.fl.forEach((a,i)=>{const p=A.fleet[i],v=vis&&p.x>-300&&p.x<M.Wd+300&&p.top<H; css(a,'visibility',v?'visible':'hidden'); if(v)css(a,'transform',`translate(${((M.Wd-1512)/2+p.x-210)*M.k}px,${(p.top+(spin['fl'+i]?spin['fl'+i].dip*100:0))*M.k}px)`)});
  if(s>T('faq')-H-200){ dom.faq=E.q.map(q=>q.getBoundingClientRect().top/M.k); const sub=E.faqs.getBoundingClientRect().bottom/M.k-M.hz-240; css(E.faqs,'clipPath',sub>0?`inset(-2rem -2rem ${(sub/10).toFixed(2)}rem -2rem)`:'none'); if(performance.now()<faqT){busy=true;measureSections();setMax()} } else dom.faq=null;
  return busy;
}
