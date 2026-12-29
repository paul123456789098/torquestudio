import{chromium}from'playwright';
const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1512,height:827}});
p.on('pageerror',e=>console.log('ERR',String(e).slice(0,300)));
await p.addInitScript(()=>{window.__shot=true});await p.goto('file:///home/claude/work/film/site3/dist/sonde.html');await p.evaluate(()=>window.__S.all);
await p.evaluate(()=>{const S=window.__S,s=S.by.desk;S.set(s.top-innerHeight+1.05*innerHeight)});await p.waitForTimeout(6000);
const say=()=>p.evaluate(()=>document.querySelector('#pol').textContent);console.log(await say());
for(const n of['auth','edge','checkout','Act on its own','09:00']){const r=await p.evaluate(n=>{const q=document.querySelector(`#ctl button[aria-label="${n}"]`).getBoundingClientRect();return[q.x,q.y,q.width,q.height].map(Math.round)},n);await p.mouse.click(r[0]+r[2]/2,r[1]+r[3]/2);await p.waitForTimeout(500);console.log(n,r,await say())}
await p.mouse.move(5,400);await p.waitForTimeout(3500);
await p.evaluate(()=>{document.querySelectorAll('#ctl button').forEach(b=>{b.style.outline='2px solid cyan'})});await p.screenshot({path:'/tmp/s/hit.jpg',type:'jpeg',quality:88});await b.close();
