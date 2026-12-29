import { chromium } from '/opt/npm-tools/node_modules/playwright/index.mjs'; const [,,w,h,m]=process.argv;
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-gl=angle','--use-angle=swiftshader','--enable-webgl','--ignore-gpu-blocklist','--enable-unsafe-swiftshader','--no-sandbox']});
const p=await b.newPage({viewport:{width:+w,height:+h},deviceScaleFactor:1}); p.on('pageerror',e=>console.log('PAGEERR',e.message.slice(0,300))); await p.addInitScript(()=>{window.KEEP=1}); await p.goto('http://localhost:8130/dev2/index.html'+(m?'?m':'')); await p.waitForFunction('window.READY',null,{timeout:120000});
const Y=await p.evaluate(()=>({...OP.Y})); const at=async(n,y)=>{ await p.evaluate(y=>OP.set(y),y); console.log(n,await p.evaluate(()=>OP.pins.filter(p=>p.whole&&p.v).map(p=>p.el.id+' '+p.xl.toFixed(3)+'-'+p.xr.toFixed(3)+(p.s.g>.9?' on':' off')).join('  '))); };
if(m)for(let i=1;i<=6;i++)await at('case '+i,Y.hall+i*.58+.03); else { for(let i=0;i<6;i++)await at('case '+i,Y.hall+(i+.53)*.55); await at('end',Y.hall+3.36); for(const q of [3.73,4.31,4.86,5.31,5.78])await at('belt '+q,Y.line+q); }
await b.close();
