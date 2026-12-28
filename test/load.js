// opens the test build of a given commit on any plain page
(async () => {
  const B = 'https://raw.githubusercontent.com/paul123456789098/torquestudio/' + window.__sha + '/'; const h = await (await fetch(B + 'test/index.html')).text();
  const T = 'window.__base="' + B + 'bin/";' + `
window.REST=async ms=>{const D=[];let l=performance.now(),go=true;const c0=__stats.cpu,n0=__stats.n;const f=t=>{D.push(t-l);l=t;if(go)requestAnimationFrame(f)};requestAnimationFrame(f);await new Promise(r=>setTimeout(r,ms));go=false;D.shift();D.sort((a,b)=>a-b);return [Math.round(D.length/ms*1000)+'fps',+D[D.length>>1].toFixed(1),+D[Math.floor(D.length*.95)].toFixed(1),+D[Math.floor(D.length*.99)].toFixed(1),'long '+D.filter(x=>x>14).length,'cpu '+((__stats.cpu-c0)/Math.max(1,__stats.n-n0)).toFixed(2)].join(' ')};
window.PERF=async(from,to,ms)=>{X.lenis.scrollTo(from,{immediate:true,force:true});X.wake();await new Promise(r=>setTimeout(r,600));X.lenis.scrollTo(to,{duration:ms/1000,easing:x=>x,force:true});X.wake();return await REST(ms)};
window.GO=async(y,w=1000)=>{__goto(y);await new Promise(r=>setTimeout(r,w));return Math.round(scrollY)};
window.ALLP=async()=>{const L=X.L,R={},v=innerHeight;R.hero=await PERF(0,L.week.top+300,2000);R.week=await PERF(L.week.top+300,L.week.bottom-v,2000);R.weekRest=await REST(1200);R.shelf=await PERF(L.week.bottom-v,L.ways.bottom,2000);R.year=await PERF(L.year.top-300,L.year.bottom-v,2000);R.lock=await PERF(L.lock.top-400,L.lock.bottom-v,2000);R.dash=await PERF(L.lock.bottom-v,L.app.top,2000);R.feat=await PERF(L.feat.top,L.feat.top+1700,1600);R.comp=await PERF(L.wins.top-700,L.wins.top+300,1600);R.back=await PERF(L.back.top-300,L.back.bottom-v,2000);R.run=await PERF(L.n1.t-700,L.fin.t,2000);R.foot=await PERF(L.fin.t,L.foot.t+400,1500);return JSON.stringify(R)};
`; const q = h.replace('<script>', '<script>' + T); setTimeout(() => { document.open(); document.write(q); document.close(); }, 30);
})();
