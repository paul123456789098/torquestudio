// the very first frame as a picture, shown until the projector is ready
import{chromium}from'playwright';import fs from'fs';import{execSync}from'child_process';
const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist','--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1512,height:827},deviceScaleFactor:1.25});
await p.addInitScript(()=>{window.__shot=true;window.__hold=true});await p.goto('file:///home/claude/work/film/site3/dist/sonde.html');await p.evaluate(()=>window.__S.all);
const u=await p.evaluate(async()=>{const S=window.__S,P=S.P();S.set(0);S.hand.in=false;S.c.hx=S.c.hy=0;P.size(Math.round(innerWidth*1.25),Math.round(innerHeight*1.25));for(let i=0;i<3;i++)S.draw(.4+i*.04,.04);P.gl.finish();return document.querySelector('#gl').toDataURL('image/png')});
fs.writeFileSync('/tmp/pre.png',Buffer.from(u.split(',')[1],'base64'));await b.close();
execSync('ffmpeg -y -v error -i /tmp/pre.png -c:v libaom-av1 -still-picture 1 -crf 33 -cpu-used 4 -pix_fmt yuv420p -colorspace bt709 -color_primaries bt709 -color_trc iec61966-2-1 assets/pre.avif');console.log('pre.avif',fs.statSync('assets/pre.avif').size>>10,'KB');
