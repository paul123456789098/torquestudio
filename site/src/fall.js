// six hundred and forty trays go over one after another and write their own number. the page is the hand that pushes the first one, and it can take it back
import { clamp } from './stage.js'; import { lerp, sm } from './gl.js'; import { Projector, SHOW } from './cine.js'; import { WALLV } from './keep.js'; import { Rows } from './rows.js'; import { Wall, Line, gauge } from './type.js';
/* the wall with slits still stands in front when the film starts and opens up. at the end the reel runs out into white */
const FRAG = SHOW + /* glsl */`uniform float uSl, uL, uSw, uP, uW, uWh;
float cv(float x, float w){ return floor(x/uP)*w+min(mod(x, uP), w); }
void main(){ vec2 f = gl_FragCoord.xy, p = vec2((f.x-uO.x)/uD+uO.z, (uO.y-f.y)/uD+uO.w), q = (p-uFit.xy)/uFit.zw; vec3 c;
  if(uWh<.999){ vec3 y = q.y>0.&&q.y<1. ? up(clear(f))*uEx : vec3(0.); float k = clamp(uWh*1.5-.5*(1.-q.x)*(1.-uWh), 0., 1.); y = y*(1.+k*k*9.)+(vec3(1.,.30,.05)*2.6*k+vec3(1.,.86,.66)*14.*k*k*k)*k; c = dn(y); } else c = vec3(1.);
  c = clamp(dith(c, f), 0., 1.); c = mix(c, vec3(.957,.965,.969), smoothstep(.55, .84, uWh));
  if(uSl<.999){ float w = mix(uW, uP, uSl), L = max(uL, 1./uD), s = p.x-uSw, a = (cv(s+L*.5, w)-cv(s-L*.5, w))/L; a = min(a*mix(1., uP/w, smoothstep(.12, 1.05, L/uP)), 1.); c = sqrt(mix(vec3(.00038,.00038,.00055), c*c, a)); }
  gl_FragColor = vec4(c, 1.); }`;
const COUNT = '640 PAIRS LEFT';
export class Fall {
  constructor(st, take, keep) {
    this.st = st; this.keep = keep; this.el = document.querySelector('#batch'); this.band = document.querySelector('#count'); this.rows = new Rows(this.band, this.band.querySelectorAll('.rw')); this.nl = new Line(document.querySelector('#num'), COUNT); this.end = document.querySelector('#never'); this.words = [this.end.dataset.lines.split('|'), this.end.dataset.m.split('|')];
    this.pj = new Projector(st, take, null, { uSl: { value: 1 }, uWh: { value: 0 }, ...WALLV }, FRAG); this.lag = take.h.lag || Array.from({ length: 10 }, (_, r) => Math.abs(r - 4.6) * 1.25 + .8); this.u = 0;
  }
  layout(S) {
    const { W, H } = S, h = this.hh = Math.min(H, 900), P = this.V = S.P; this.hs = this.rows.layout(S); this.len = Math.round(P ? H * 1.62 : h * 2.16); this.el.style.height = H + this.len + 'px'; this.y0 = this.el.getBoundingClientRect().top + scrollY; this.s = -1; this.n = -1;
    const m = P ? 20 : 24, cap = this.rows.cap; this.nl.size(cap); this.nx = [m, parseFloat(this.band.style.getPropertyValue('--ct')), W - m * 2, cap]; if (this.wp !== P || !this.wall) { this.wp = P; this.wall = new Wall(this.end, this.words[P ? 1 : 0]) } this.wall.layout(W - m * 2, { tall: P ? 1.25 : Math.min(1.12, (H - 96) / ((W - 48) * .468)) }); this.e = -1;
  }
  rect(S) { return { x: 0, y: clamp(S.y, this.y0, this.y0 + this.len), w: S.W, h: S.H } }
  /* how many still stand: the front runs through ten rows of sixty-four */
  standing(u) { let n = 640; for (const l of this.lag) n -= clamp(Math.ceil(u * 82 - l - .6), 0, 64); return n }
  /* the digits change, the words behind them stay where they are */
  count(n) { if (n === this.n) return; this.n = n; const s = String(n), l = this.nl, [x, y, w, h] = this.nx; l.say(s + COUNT.slice(3)); l.key = ''; const g = gauge(COUNT), d = gauge('00').w - gauge('0').w; l.put(x + (3 - s.length) * d / g.w * w, y, w, h); this.band.setAttribute('aria-label', n + ' pairs left') }
  update(S, vis) {
    if (!vis) return false; const { W, H } = S, h1 = this.hh, y = S.y - this.y0, L = this.len - h1 * (this.V ? .46 : .54), s = clamp((y - h1 * .03) / (L - h1 * .20)); let d = y !== this.s; this.s = y; this.live = true; const u = this.u = s, P = this.pj, q = P.u; this.keep.wall(S);
    q.uSl.value = S.calm ? 1 : sm(.0, 1, clamp((y + H * .40) / (H * .48))); q.uWh.value = clamp((y - L + h1 * .13) / (h1 * .28)); this.white = q.uWh.value > .5; if (q.uSl.value < 1 && this.keep.L > 0) d = true;
    // nothing is left: the band goes down flat, the reel burns out, and the words stand up in the white
    const o = sm(L - h1 * .02, L + h1 * .13, y), t = clamp((y - L - h1 * .10) / (h1 * (this.V ? .24 : .30))); this.rows.set(0, sm(0, .8, o)); this.band.style.transform = o ? `translate3d(0,${(o * 100).toFixed(2)}%,0)` : ''; this.band.style.visibility = o > .998 ? 'hidden' : ''; if (t !== this.e) { this.e = t; const w = this.wall, n = w.n; this.end.style.visibility = t > 0 ? 'visible' : 'hidden'; let a = 0; w.L.forEach((l, i) => { const k = sm(i * .5 / n, .5 + (i + 1) * .5 / n, t), h = w.a[i] * k; l.put(0, a, w.W, Math.max(h, .01)); a += h + w.gap * Math.min(1, k * 6) }) }
    // the trays lie in the middle of what the band leaves free. on a narrow screen the picture is a window that walks along the row and then steps back
    const R = H - this.hs; if (this.V) { const h = R, w = lerp(.17, .83, sm(.06, .80, u)), z = lerp(1, W / 1920 / Math.max(W / 1920, h * .86 / 1080) * 1.02, sm(.82, 1, u)); P.fit(W, h * .86, w, .5, z); const F = P.u.uFit.value; F.y = R * .06 + (h - F.w) * .5; F.x = z < .999 ? lerp(F.x, (W - F.z) / 2, sm(.82, 1, u)) : F.x } else { P.fit(W, H, .5, .5); const F = q.uFit.value; F.y = Math.min(0, R * .5 - .505 * F.w) }
    if (P.lean(S, 14, 8, .5)) d = true; if (P.go(u, S.dt, S.calm)) d = true; this.count(this.standing(u)); return d;
  }
  real(st, c) { if (this.pj.u.uWh.value < .999) this.pj.work(st, c) }
  comp(st, c) { this.pj.draw(st, c, this.pj.u.uWh.value >= .999) }
}
