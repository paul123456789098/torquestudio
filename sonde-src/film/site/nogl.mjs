import{chromium}from'playwright';
const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--disable-gpu','--disable-3d-apis','--allow-file-access-from-files']}),p=await b.newPage({viewport:{width:1440,height:810}});
p.on('pageerror',e=>console.log('ERR',String(e).slice(0,300)));p.on('console',m=>console.log('>',m.type(),m.text().slice(0,200)));
await p.goto('file:///home/claude/work/film/site3/dist/sonde.html');await p.waitForTimeout(800);let i=0;
for(let k=0;k<12;k++){await p.screenshot({path:`/tmp/s/ng_${String(k).padStart(2,'0')}.jpg`,type:'jpeg',quality:80});for(let q=0;q<8;q++){await p.mouse.wheel(0,200);await p.waitForTimeout(40)}await p.waitForTimeout(700)}
console.log(await p.evaluate(()=>[document.documentElement.className,scrollY]));await b.close();
