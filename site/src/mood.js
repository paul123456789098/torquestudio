import * as T from 'three';
import { U, lin } from './gl.js';
// One day on one wall: the light belongs to the place on the page, so scrolling moves the sun, brings the evening and the morning after.
// sun colour on the wall, light of the room, light on things, direction of the sun, slope of the window's shadow, how far the lamps are on
const M = {
  day: [[.47, .435, .375], [.555, .568, .592], [1, 1, 1], [-.56, .52, .645], .56, 0],
  noon: [[.46, .44, .40], [.565, .575, .59], [1, 1, 1], [-.40, .64, .655], .92, 0],
  after: [[.50, .442, .345], [.535, .552, .588], [1, .99, .97], [-.64, .43, .64], .44, 0],
  gold: [[.66, .47, .245], [.43, .45, .515], [1, .93, .87], [-.79, .27, .55], .22, 0],
  sunset: [[.40, .185, .062], [.185, .185, .27], [.46, .38, .42], [-.85, .16, .50], .12, .0],
  blue: [[.010, .012, .018], [.030, .070, .115], [.16, .22, .33], [-.85, .16, .50], .12, .45],
  blue2: [[.010, .012, .018], [.030, .070, .115], [.16, .22, .33], [-.48, .58, .66], .80, .45],
  night: [[.0006, .0095, .0175], [.0009, .0290, .0445], [.085, .150, .215], [-.48, .58, .66], .80, 1],
  dawn: [[.36, .19, .135], [.27, .275, .355], [.58, .55, .64], [-.86, .13, .50], .10, .0],
  morning: [[.53, .43, .335], [.495, .525, .60], [.96, .97, 1.04], [-.72, .35, .60], .36, 0],
};
const a = new T.Vector3(), b = new T.Vector3(), L0 = .0005, mixL = (o, p, q, t) => o.set(...p.map((x, i) => Math.exp(Math.log(Math.max(x, L0)) * (1 - t) + Math.log(Math.max(q[i], L0)) * t)));
const cl = (x, a = 0, b = 1) => Math.min(b, Math.max(a, x));
export class Mood {
  constructor(c) { this.c = c; this.keys = []; this.n = 0; }
  layout() { this.by = Object.fromEntries(this.c.S.map(x => [x.id, x])); // [section, how far its top edge has travelled up the window (0 bottom, 1 top), light]
    const c = this.c, h = c.hb = Math.min(c.H, 920 * c.s), o = c.ho = (c.H - h) / 2, at = (id, f) => this.by[id].top + (f - 1) * h - o, end = (id, f) => { const x = this.by[id]; return x.top + x.h - h + f * h - o; }; // in a very tall window the day follows its middle band
    this.keys = [[0, 'day'], [at('services', 1), 'day'], [at('more', .4), 'noon'], [at('fee', 1), 'day'], [at('pricing', 1), 'after'], [at('advisors', .7), 'after'], [end('advisors', 0), 'gold'], [at('homes', .10), 'gold'], [at('homes', .36), 'sunset'], [at('homes', .56), 'blue'], [at('homes', .60), 'blue2'], [at('homes', .86), 'night'], [end('homes', .16), 'night'], [at('press', .34), 'blue2'], [at('press', .38), 'blue'], [at('press', .60), 'dawn'], [at('press', .98), 'morning'], [at('faq', .8), 'day'], [1e9, 'day']]; this.last = null;
    for (let i = 1; i < this.keys.length; i++) this.keys[i][0] = Math.max(this.keys[i][0], this.keys[i - 1][0] + 1);
  }
  // how far each change of wall has gone; a is the travel of a section's top edge up the window (0 bottom, 1 top)
  fx(v) {
    const c = this.c, s = c.s, H = c.H, a = id => { const x = this.by[id]; return (v + H - x.top) / H; }, D = H / s; let t = cl((a('more') - .07) / .92); U.uPour.value.set(t >= 1 ? -1 : c.bk.more, t <= 0 ? -600 : -34 + (D + 190) * t ** 2.05, 34 + 118 * Math.sin(Math.PI * cl(t * 1.12)) ** .6, 0);
    t = cl((a('fee') - .07) / .95); this.roll = t <= 0 ? -200 : (D + 130) * t ** 1.72; U.uRoll.value.set(t >= 1 ? -1 : c.bk.fee, this.by.fee.top + this.roll * s, 0, 0); this.rolling = t > 0 && t < 1;
    t = cl((a('end') - .13) / .66); U.uTurn.value.set(t >= 1 ? -2 : c.bk.end, t, 63, 0); this.turn = t; const sh = t < .42 ? 1 : 0; if (sh !== this.sh) { this.sh = sh; this.by.end.el.classList.toggle('shut', !!sh); }
  }
  set(v) {
    if (v === this.last) return; this.last = v; const K = this.keys; let i = 0; while (i < K.length - 2 && v >= K[i + 1][0]) i++; const p = M[K[i][1]], q = M[K[i + 1][1]]; let t = Math.min(1, Math.max(0, (v - K[i][0]) / (K[i + 1][0] - K[i][0]))); const te = t * t * (3 - 2 * t);
    mixL(U.uSunC.value, p[0], q[0], t); mixL(U.uAmb.value, p[1], q[1], t); mixL(U.uEnvG.value, p[2], q[2], t); a.set(...p[3]).normalize(); b.set(...q[3]).normalize(); a.lerp(b, te); this.c.st.sun(a.x, a.y, a.z); U.uSlope.value = p[4] + (q[4] - p[4]) * te; U.uDim.value = p[5] + (q[5] - p[5]) * te;
    this.fx(v); const w = U.uAmb.value.y + U.uSunC.value.y * .7, n = w < .17 ? 1 : 0; if (n !== this.n) { this.n = n; document.documentElement.classList.toggle('night', !!n); } // page text changes sides when the wall is halfway to dark
  }
}
void lin;
