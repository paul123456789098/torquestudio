// the same places at the whole size and at the small one, side by side
import{chromium}from'playwright';
const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1512,height:827},deviceScaleFactor:2});
p.on('pageerror',e=>console.log('ERR',String(e).slice(0,400)));p.on('console',m=>{if(m.type()==='error')console.log('>',m.text().slice(0,300))});
await p.addInitScript(()=>{window.__shot=true;window.__hold=true});await p.goto('file:///home/claude/work/film/site3/dist/sonde.html');await p.evaluate(()=>{document.documentElement.classList.add('live');return window.__S.all});
for(const[id,x]of[['night',1.02],['night',2.4],['fix',1.2],['final',1.1]])for(const z of[1,.66]){await p.evaluate(async([id,x,z])=>{const S=window.__S,s=S.by[id];S.scale=z;S.set(s.top-innerHeight+x*innerHeight);S.size();S.tell();for(let i=0;i<4;i++)S.draw(3+i*.04,.04);S.P().gl.finish()},[id,x,z]);await p.screenshot({path:`/tmp/s/low_${id}${x}_${z}.jpg`,type:'jpeg',quality:92});console.log(id,x,z,await p.evaluate(()=>{const P=window.__S.P();return[P.w,P.h,P.cv.width,P.cv.height]}))}
await b.close();
