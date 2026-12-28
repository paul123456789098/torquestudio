export const $ = s => document.querySelector(s), $$ = s => [...document.querySelectorAll(s)];
// a light tick in the hand, where the phone allows it
let lab; export const buzz = () => { try { if (navigator.vibrate) { navigator.vibrate(7); return; } if (!matchMedia('(pointer: coarse)').matches) return; if (!lab) { lab = document.createElement('label'); lab.hidden = true; lab.innerHTML = '<input type="checkbox" switch>'; document.head.appendChild(lab); } lab.click(); } catch {} };
const T = new Set(); export function tween(ms, f, done) { const t0 = performance.now(); const h = { f, ms, t0, done }; T.add(h); f(0); hook.wake?.(); return h; } export const hook = {};
export function stepTweens() { if (!T.size) return false; const n = performance.now(); for (const h of [...T]) { const q = Math.min(1, (n - h.t0) / h.ms); h.f(1 - Math.pow(1 - q, 3)); if (q >= 1) { T.delete(h); h.done?.(); } } return T.size > 0; }
export const money = (v, s = '€', d = 2) => (v < 0 ? '-' : '') + s + Math.abs(v).toLocaleString('en-US', { minimumFractionDigits: d, maximumFractionDigits: d });
