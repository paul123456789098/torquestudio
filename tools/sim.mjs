// node tools/sim.mjs [frames] : drives the first scene through several ways of scrolling and measures how calm the lift is
import { chromium } from '/home/claude/.npm-global/lib/node_modules/playwright/index.mjs'; import fs from 'fs';
const [, , film = '', only = ''] = process.argv;
const b = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist', '--allow-file-access-from-files', '--disable-background-networking', '--disable-component-update', '--disable-sync', '--no-first-run'] });
const p = await b.newPage({ viewport: { width: 1512, height: 771 }, deviceScaleFactor: 1 }); p.on('pageerror', e => console.log('PE', (e.stack || e.message).slice(0, 600))); p.on('console', m => { if (m.type() === 'log') console.log('LOG', m.text().slice(0, 600)); });
await p.goto('file:///home/claude/re-domain/site/dist/index.html?dev&y=0&n=1&dpr=.6'); await p.waitForFunction('window.__ready', null, { timeout: 150000 });
await p.evaluate(() => {
  window.__drive = (name, wheel, T, cap) => { // wheel(t) -> scroll target at time t
    const h = C.S[0], w = h.w; h.go = false; h.rise = h.riseT = 0; h.first = true; C.y = 0; h.layout(); h.go = true; const M = { tilt: 0, swing: 0, fly: 0, left: 1e9, hit: 0, vmax: 0 }, log = []; let y = 0, v0 = 0; const dt = 1 / 60; let lastBusy = 0; const F = [];
    const rad = { umbrella: 66, acorn: 40, bobber: 34, house: 60, taxes: 58, will: 56, bootie: 42 };
    for (let i = 0; i < T * 60; i++) { const t = i * dt; const k = 1 - Math.exp(-dt * 15), tg = wheel(t); y += (tg - y) * k; __step(y, dt); let tl = 0, sw = 0, fl = 0, le = 1e9, ov = 0, vm = 0, n = 0;
      for (const a of w.arms) if (a.lie < 1) { tl = Math.max(tl, Math.abs(Math.atan2(a.A.y - a.B.y, Math.hypot(a.A.x - a.B.x, a.A.z - a.B.z))) * 57.3); }
      for (const L of w.loads) if (!L.on) { const f = L.from, d = Math.hypot(f.x - L.p.x, f.z - L.p.z), dy = f.y - L.p.y, an = Math.atan2(d, dy) * 57.3; if (L.taut > .97) sw = Math.max(sw, an); if (dy < 0) fl++; le = Math.min(le, L.p.x - rad[L.name] * .9); vm = Math.max(vm, Math.hypot(L.p.vx, L.p.vy, L.p.vz)); n++; }
      for (let i = 0; i < w.loads.length; i++) for (let j = i + 1; j < w.loads.length; j++) { const a = w.loads[i], b = w.loads[j]; if (a.on || b.on) continue; const d = Math.hypot(a.p.x - b.p.x, a.p.y - b.p.y, a.p.z - b.p.z), R = (rad[a.name] + rad[b.name]) * .8; if (d < R) ov++; }
      M.tilt = Math.max(M.tilt, tl); M.swing = Math.max(M.swing, sw); M.fly += fl ? dt : 0; M.left = Math.min(M.left, le); M.hit += ov ? dt : 0; M.vmax = Math.max(M.vmax, vm); if (tl > 9 || sw > 8 || h.hp.v > 20) lastBusy = t; if (i % 15 === 0) log.push([+t.toFixed(2), Math.round(y), Math.round(h.hp.y), Math.round(h.hp.v), Math.round(tl), Math.round(sw), fl, ov, Math.round(le), n]); if (cap && cap.includes(i)) F.push(i); if (window.__cap && window.__cap(i)) {} }
    for (const k in M) M[k] = Math.round(M[k] * 100) / 100; M.calm = +lastBusy.toFixed(2); return { name, M, log }; };
});
const P = { slow: ['t=>Math.min(870,Math.max(0,(t-2.4)*300))', 8], mid: ['t=>Math.min(870,Math.max(0,(t-2.4)*900))', 7], flick: ['t=>t<2.4?0:t<2.5?150:t<2.6?300:t<3.4?300:t<3.5?500:t<3.6?700:870', 8], early: ['t=>t<.2?0:t<.5?435:870', 6], jerk: ['t=>t<2?0:t<2.6?500:t<3.1?100:t<3.7?870:t<4.3?300:870', 9] };
for (const k in P) { if (only && k !== only) continue; const r = await p.evaluate(`__drive('${k}',${P[k][0]},${P[k][1]})`); console.log(k, JSON.stringify(r.M)); fs.writeFileSync(`/home/claude/work/sim/${k}.json`, JSON.stringify(r.log)); if (film === 'log') console.log(r.log.map(v => v.join(' ')).join('\n')); }
await b.close(); process.exit(0);
