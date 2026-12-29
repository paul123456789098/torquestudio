// the way it opens for a stranger: no test switches, a picture every moment
import{chromium}from'playwright';
const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1440,height:810}});
let net=0;p.on('request',r=>{if(!/^(file|data|blob):/.test(r.url())){net++;console.log('NET',r.url().slice(0,120))}});p.on('pageerror',e=>console.log('ERR',String(e).slice(0,300)));p.on('console',m=>{if(!/GL Driver/.test(m.text()))console.log('>',m.type(),m.text().slice(0,200))});
const t0=Date.now();p.goto('file:///home/claude/work/film/site3/dist/sonde.html').catch(e=>console.log(e));
for(const t of[250,600,1200,2500,5000,9000,16000]){const w=t-(Date.now()-t0);if(w>0)await new Promise(r=>setTimeout(r,w));await p.screenshot({path:`/tmp/s/start_${t}.jpg`,type:'jpeg',quality:85,timeout:60000}).catch(e=>console.log(String(e).slice(0,100)));console.log(t,Date.now()-t0,await p.evaluate(()=>[document.documentElement.className,!!document.querySelector('#pre')]).catch(e=>String(e).slice(0,80)))}
console.log('outside requests',net);await b.close();
