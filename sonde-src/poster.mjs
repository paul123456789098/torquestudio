// the first picture: the same shot from the live scene, lamp on, moon still down
import { chromium } from 'playwright';
const [,,W='2150',H='827',D='2']=process.argv;
const b=await chromium.launch({executablePath:'/opt/pw-browsers/chromium-1243/chrome-linux64/chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});
const p=await b.newPage({viewport:{width:+W,height:+H},deviceScaleFactor:+D}); p.on('pageerror',e=>console.log('PAGEERR',e.message.slice(0,300)));
await p.goto('file:///home/claude/work/site/dist/sonde.html?test&n=24',{waitUntil:'load'}); await p.waitForFunction('window.__ready',null,{timeout:120000});
await p.addStyleTag({content:'main,.hdr,#lab,#pre,footer{visibility:hidden!important}'});
await p.evaluate(()=>{ window.__pre=()=>{ dbg().S1.st.on=.45; dbg().G.uTx.value[0].set(-2,-2,2,2) }; __go(0,60) }); await p.waitForTimeout(300); await p.screenshot({path:'shots/poster.png',timeout:240000}); await b.close();
