// Puts the page together from this branch inside an empty tab, for a look on a real graphics card.
(async (sha, qs = '?bench') => {
  const B = `https://raw.githubusercontent.com/paul123456789098/torquestudio/${sha}/site/`, g = async f => (await fetch(B + f)).text();
  const [h, c, j, m] = await Promise.all([g('src/index.html'), g('src/style.css'), g('try/bundle.js'), g('assets.json')]), A = {};
  await Promise.all(Object.entries(JSON.parse(m)).map(async ([k, f]) => { const r = await fetch(B + f); if (r.ok) A[k] = URL.createObjectURL(await r.blob()); }));
  const head = '<head><script>window.__err=[];addEventListener("error",e=>__err.push(e.message));addEventListener("unhandledrejection",e=>__err.push(String(e.reason&&e.reason.stack||e.reason)));{const ce=console.error;console.error=(...a)=>{__err.push(a.join(" ").slice(0,300));ce(...a)}}window.__long=[];new PerformanceObserver(l=>l.getEntries().forEach(e=>__long.push([Math.round(e.startTime-(window.__t0||0)),Math.round(e.duration)]))).observe({entryTypes:["longtask"]});<\/script>';
  const html = h.replace('/*CSS*/', () => c.replace(/url\((assets[^)]+)\)/g, (x, f) => `url(${B + f})`)).replace('/*ASSETS*/', () => 'window.__A=' + JSON.stringify(A)).replace('/*JS*/', () => 'window.__t0=performance.now();' + j.replace(/<\/script/g, '<\\/script')).replace(/src="(assets\/[^"]+)"/g, (x, f) => `src="${B + f}"`).replace('<head>', head);
  history.replaceState(null, '', location.pathname + qs); document.open(); document.write(html); document.close(); let rd = 0; const t0 = performance.now(); while (!window.__loaded && performance.now() - t0 < 30000) { if (!rd && document.documentElement.classList.contains('ready')) rd = performance.now(); await new Promise(r => setTimeout(r, 20)); }
  return { size: [innerWidth, innerHeight, devicePixelRatio], first: Math.round(rd - window.__t0), all: Math.round(performance.now() - window.__t0), err: window.__err, long: window.__long, lg: window.__lg };
})
