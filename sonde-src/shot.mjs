// node shot.mjs out "name=pos[:js],name=pos" [w h dpr extra]   pos: 1.5b | px ; js runs before the shot (use ; and no commas -> use § for comma)
import { chromium } from 'playwright';
const [,,out,list,w='1512',h='827',dpr='1',extra='']=process.argv;
const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:+dpr});
p.on('console',m=>{if(['error','warning'].includes(m.type())&&!/GPU stall|GL Driver/.test(m.text()))console.log(m.type(),m.text().slice(0,900))}); p.on('pageerror',e=>console.log('PAGEERR',e.message.slice(0,600),(e.stack||'').slice(0,400)));
await p.goto('file:///home/claude/work/site/dist/sonde.html?test'+extra,{waitUntil:'load'}); await p.waitForFunction('window.__ready',null,{timeout:60000});
for(const s of list.split(',')){ let [n,...r0]=s.split('='); let v=r0.join('='); let js=''; const c=v.indexOf(':'); if(c>=0){js=v.slice(c+1).replace(/§/g,',');v=v.slice(0,c)} const t=Date.now(); const r=await p.evaluate(([v,js])=>{ window.__pre=js?new Function(js):null; if(window.__pre)window.__pre(); const y=v.endsWith('b')?parseFloat(v)*__beat():parseFloat(v);return __go(y,window.__steps||40)},[v,js]); await p.waitForTimeout(100); await p.screenshot({path:`${out}_${n}.jpg`,type:'jpeg',quality:84}); console.log(n,JSON.stringify(r),Date.now()-t,'ms') }
await b.close();
