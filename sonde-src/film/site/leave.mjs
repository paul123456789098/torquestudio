// the end of the night with a real wheel: the menu has to be gone before the words reach it
import{chromium}from'playwright';
const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1512,height:827}});
p.on('pageerror',e=>console.log('ERR',String(e).slice(0,300)));
await p.addInitScript(()=>{window.__hold=true});await p.goto('file:///home/claude/work/film/site3/dist/sonde.html');await p.evaluate(()=>window.__S.all);
await p.evaluate(()=>{const S=window.__S,s=S.by.fix;S.set(s.top-innerHeight+1.5*innerHeight);const P=S.P();P.shot=()=>{};P.front=()=>{};P.develop=()=>{};P.open=()=>{};window.__hold=false});await p.waitForTimeout(500);await p.mouse.move(700,400);
const st=()=>p.evaluate(()=>{const S=window.__S,h=document.querySelector('#hdr').getBoundingClientRect(),c=[...document.querySelectorAll('.ch.on')].map(e=>Math.round(e.getBoundingClientRect().top)),t=document.querySelector('.t-morn h2').getBoundingClientRect();return[((scrollY+innerHeight-S.by.fix.top)/innerHeight).toFixed(2),'menu bottom',Math.round(h.bottom),'night words top',c.join(),'morning title top',Math.round(t.top)]});
for(let i=0;i<14;i++){await p.mouse.wheel(0,90);await p.waitForTimeout(330);console.log((await st()).join(' '))}
await p.mouse.wheel(0,-60);await p.waitForTimeout(700);console.log('back:',(await st()).join(' '));await b.close();
