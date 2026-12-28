// node tools/still.mjs <section> <js> out.png W H dpr y x0 y0 x1 y1 : the browser's own finished still, cropped in fractions
import { chromium } from '/home/claude/.npm-global/lib/node_modules/playwright/index.mjs'; import fs from 'fs';
const [, , sec = 0, js = '', out, w = 1512, h = 827, dpr = 1.4, y = 0, x0 = 0, y0 = 0, x1 = 1, y1 = 1] = process.argv;
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files', '--disable-background-networking', '--disable-component-update', '--disable-sync', '--no-first-run'] });
const p = await b.newPage({ viewport: { width: +w, height: +h }, deviceScaleFactor: +dpr }); p.on('pageerror', e => console.log('PE', (e.stack || e.message).slice(0, 600)));
await p.goto(`file:///home/claude/re-domain/site/dist/index.html?dev&y=${y}&n=60&dpr=${dpr}`); await p.waitForFunction('window.__ready', null, { timeout: 200000 });
const u = await p.evaluate(([sec, js]) => { if (js) eval(js); window.__acc = 1; C.st.textS.visible = false; const x = C.S[sec]; for (const x of C.S) if (x.g.visible) { x.pose(); x.sync(); x.after && x.after(); } C.st.render(C.v); for (let i = 0; i < 20; i++) C.st.still(C.v); C.st.paint(C.st.tAcc); return document.querySelector('#gl').toDataURL('image/png'); }, [+sec, js]);
fs.writeFileSync(out, Buffer.from(u.split(',')[1], 'base64')); await b.close(); const { execFileSync } = await import('child_process');
execFileSync('python3', ['-c', `from PIL import Image; a=Image.open('${out}').convert('RGB'); w,h=a.size; a.crop((round(w*${x0}),round(h*${y0}),round(w*${x1}),round(h*${y1}))).save('${out}')`]); process.exit(0);
