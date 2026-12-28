export default async({yOf,scr,frame,rest,flick,tap,pull,p})=>{
 await p.evaluate(()=>{const S=__tx.by.scores;S.first=1;S.ball.x=-70;S.ball.y=S.h-26-S.ball.r;S.ball.vx=S.ball.vy=0;});
 await rest(.9);
 // the basketball is picked up and thrown over the headline
 {const o=await p.evaluate(()=>{const b=__tx.by.hero.w.big[0];return [b.x,b.y,b.r];});const q=await scr('hero',o[0],o[1],o[2]);await pull([q,[q[0]-30,q[1]-50],[q[0]-84,q[1]-44],[q[0]-30,q[1]-58]],.8,.55);}
 {const q=await scr('hero',0,750,10);await tap(q[0],q[1],.6);}
 await flick(await yOf('speed',-60),.12);await flick(await yOf('speed',420),.1);await flick(await yOf('speed',850),.12);
 await flick(await yOf('stack',-24),.35);await flick(await yOf('stack',430),.25);
 await flick(await yOf('scores',200),.15);
 {const o=await p.evaluate(()=>{const b=__tx.by.scores.ball;return [b.x,b.y,b.r];});const q=await scr('scores',...o);await tap(q[0],q[1],1.45);}
 await flick(await yOf('soccer',-40),.1);{const o=await p.evaluate(()=>{const b=__tx.by.soccer.ball;return [b.x,b.y,b.z];});const q=await scr('soccer',...o);await pull([[q[0]-80,q[1]+10],[q[0]+90,q[1]-6]],.3,.6);}
 await flick(await yOf('history',-10),.8);
 await flick(await yOf('racing',0,.03),.15);await flick(await yOf('racing',0,.40),0);await flick(await yOf('racing',0,.76),0);await flick(await yOf('racing',0,.995),.2);
 await flick(await yOf('line',-30),.35);{const o=await p.evaluate(()=>{const S=__tx.by.line,s=S.st[0],i=s.i0+(s.n>>1);return [S.w.x[i],S.w.y[i],S.w.z[i]];});const q=await scr('line',...o);await pull([q,[q[0]+95,q[1]-60],[q[0]+120,q[1]-90]],.5,.75);}
 await flick(await yOf('years',0,.004),.3);await flick(await yOf('years',0,.28),.4);await flick(await yOf('years',0,.64),.35);await flick(await yOf('years',0,.985),.4);
 await flick(await yOf('trusted',-10),.2);{const o=await p.evaluate(()=>{const t=__tx.by.trusted.tg[2];return [t.nx+Math.sin(t.a)*t.L,t.ny+Math.cos(t.a)*t.L];});const q=await scr('trusted',...o,17);await pull([q,[q[0]+80,q[1]+4]],.25,.5);}
 await flick(await yOf('build',-20),.55);await flick(await yOf('build',560),.15);
 await flick(await yOf('faq',240),.05);{const r=await p.evaluate(()=>{const a=document.querySelectorAll('.q button')[1].getBoundingClientRect();return [a.left+120,a.top+a.height/2];});await tap(r[0],r[1],.95);await tap(r[0],r[1],.35);}
 await flick(await yOf('contact',-30),.25);await flick(await yOf('contact',660),.05);{for(const i of [0,1,4]){const r=await p.evaluate(i=>{const a=document.querySelectorAll('.ck')[i].getBoundingClientRect();return [a.left+17,a.top+a.height/2];},i);await tap(r[0],r[1],.12);}await rest(.35);}
 await flick(await yOf('foot',10),.15);await flick(await p.evaluate(()=>__tx.V.max),1.9);
 // the menu comes down with its own balls
 await tap(364,26,1.75);await pull([[322,790],[250,650],[190,560]],.42,1.0);
 await tap(364,26,.9);
};
