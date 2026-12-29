// the band under the picture: solid ground, one big line, one plain line. what comes next presses the last one flat against the lower edge
import { Line, gauge } from './type.js';
const TALL = 1.3;
export class Rows {
  constructor(el, list) { this.el = el; this.R = [...list].map(e => ({ e, on: false, k: '', b: [...e.querySelectorAll('.bg')].map(s => ({ s, l: new Line(s, s.dataset.t), r: s.classList.contains('r'), t: s.dataset.t })) })); this.key = '' }
  /* returns how high the band is */
  layout(S) {
    const { W, H } = S, P = S.P, m = P ? 20 : 24; let fs = P ? Math.max(15.5, Math.min(22, W * .0425)) : Math.max(18, Math.min(30, W * .0152)); const safe = H - S.Hs, gap = P ? 18 : 40; let cap = P ? Math.min(W * .152, H * .085) : Math.max(84, Math.min(H * .152, W * .092));
    /* the widest pair decides: all names are equally tall */
    for (const r of this.R) { const one = r.b.length === 1, w = r.b.reduce((a, b) => a + gauge(b.t).w, 0) / TALL * cap * (one ? .78 : 1) + gap * (r.b.length - 1); if (w > W - m * 2) cap *= (W - m * 2 - gap * (r.b.length - 1)) / (w - gap * (r.b.length - 1)) }
    /* the plain line has to fit into its lines */ const n = P ? 2 : 1, lh = 1.26, F = this.R.map(r => r.e.querySelector('.ft')).filter(Boolean), st = this.el.style; st.setProperty('--m', m + 'px'); for (let i = 0; i < 7; i++) { st.setProperty('--fs', fs.toFixed(2) + 'px'); if (F.every(f => f.tagName === 'UL' || f.offsetHeight < fs * (P ? 1.28 : lh) * (n + .5))) break; fs *= .97 }
    const a = P ? 17 : Math.round(H * .031), g = P ? 13 : Math.round(H * .024), z = P ? 18 : Math.round(H * .027); this.cap = cap; this.fs = fs; const hs = this.hs = Math.round(a + cap + g + fs * lh * n + z) + safe; st.setProperty('--hs', hs + 'px'); st.setProperty('--fs', fs.toFixed(2) + 'px'); st.setProperty('--ft', (a + cap + g).toFixed(1) + 'px'); st.setProperty('--cap', cap.toFixed(1) + 'px'); st.setProperty('--ct', a + 'px');
    for (const r of this.R) for (const b of r.b) { /* a line that is alone takes the whole width */ const w = r.b.length === 1 ? W - m * 2 : gauge(b.t).w / TALL * cap; b.l.size(cap); b.w = w; b.l.put(b.r ? W - m - w : m, a, w, cap) } this.key = ''; return hs;
  }
  /* n: which row stands, a share between two of them. out: how far all of it is pressed down */
  set(n, out = 0) {
    const k = n.toFixed(3) + '|' + out.toFixed(3); if (k === this.key) return; this.key = k; const i = Math.floor(n), w = n - i, q = 1 - out; this.R.forEach((r, j) => { let a = 0, b = 0; if (j === i) { a = w; b = 1 } else if (j === i + 1) b = w; const h = (b - a) * q, on = h > .004, t = on ? `translate3d(0,${((out + a * q) * this.hs).toFixed(2)}px,0) scaleY(${h.toFixed(4)})` : ''; if (on !== r.on) { r.on = on; r.e.classList.toggle('on', on) } if (on && t !== r.k) { r.k = t; r.e.style.transform = t } r.e.inert = !(h > .9) });
  }
}
