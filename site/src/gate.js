// first screen: he takes the glasses off under the hand of the visitor, puts them down behind the scanner, the camera sinks along its front, and they come out below on the belt. one place, one move
import { THREE, clamp, comp, textTex } from './stage.js'; import { lerp, sm } from './gl.js'; import { heroPlace, drawWall, drawFront } from './hero.js'; import { Projector } from './cine.js'; import { Reel } from './film.js'; import { Rows } from './rows.js'; import { gauge, ink } from './type.js';
/* the wall with the name, the man in front of it, and on a narrow screen a plate in front of him */
const WALL = /* glsl */`precision highp float; uniform sampler2D tFilm, tEyes, tWord; uniform vec4 uO, uFilm; uniform float uD, uH, uW, uUp, uVid, uTop; uniform vec2 uBand; uniform float uV;
const vec3 BG = vec3(.957,.965,.969), INK = vec3(.039,.043,.047);
vec4 man(vec2 p){ vec2 q = (p-uFilm.xy)/uFilm.zw; if(q.x<=0.||q.x>=1.||q.y<=0.||q.y>=1.) return vec4(0.); if(abs((uV>.5 ? p.y : p.x)-uBand.x) < uBand.y){ vec4 c = texture2D(tEyes, q); return vec4(c.rgb*c.a, c.a); }
  if(uVid>.5){ vec3 c = texture2D(tFilm, vec2(q.x, min(q.y*(2./3.), .6661))).rgb; float a = texture2D(tFilm, vec2(q.x*.5, clamp(2./3.+q.y/3., .6672, .9995))).g; a = clamp((a-.03)/.94, 0., 1.); return vec4(c*a, a); } vec4 c = texture2D(tFilm, q); return vec4(c.rgb*c.a, c.a); }
void main(){ vec2 f = gl_FragCoord.xy, p = vec2((f.x-uO.x)/uD+uO.z, (uO.y-f.y)/uD+uO.w); if(p.y > uTop) discard; p.y += uUp; vec4 t = texture2D(tWord, vec2(p.x/uW, p.y/uH)), m = man(p); vec3 c = mix(BG, INK, t.a-t.r); c = c*(1.-m.a)+m.rgb; c = c*(1.-t.r)+mix(INK*t.r, vec3(t.g), t.g/max(t.r, 1e-4)); gl_FragColor = vec4(c, 1.); }`;
/* the front of the machine above its mouth: the same camera, the same lamps as the film below it. the letters are white paint on the sheet, lit as the sheet is */
const HOOD = /* glsl */`precision highp float; uniform sampler2D tH0, tH1, tL, tWr; uniform vec4 uO, uP, uLb; uniform float uD, uEx; const vec3 AT = vec3(-275.,352.,925.); uniform vec3 uR, uU, uF;
void main(){ vec2 f = gl_FragCoord.xy, p = vec2((f.x-uO.x)/uD+uO.z, (uO.y-f.y)/uD+uO.w), k = (p-uP.xy)/uP.z; /* pixels of the film: x from its left edge, y from its upper one */ vec2 q = vec2(k.x/1920., (k.y+729.)/929.); if(q.y<0.||q.y>1.) discard;
  float top = clamp((k.y+mix(710.2, 708.6, q.x))*uP.z*uD+.5, 0., 1.), end = 1.-smoothstep(40., 170., k.y), a = top*end; vec3 c = texture2D(tH0, q).rgb;
  /* where on the sheet this point lies, in millimetres */ vec3 d = uF+(k.x-960.)/4106.6667*uR-(k.y-540.)/4106.6667*uU; vec2 m = AT.xy+d.xy*((-160.-AT.z)/d.z), u = vec2((m.x-uLb.x)/uLb.z, (uLb.y-m.y)/uLb.w); float t = texture2D(tL, u).a*step(0., u.x)*step(u.x, 1.)*step(0., u.y)*step(u.y, 1.);   /* read everywhere, not only inside: at the border a card would else guess the wrong size and leave a dashed line */ /* the paint has been in use: knocks, hairlines, a film of dust that somebody wiped */ vec3 z = texture2D(tWr, vec2((m.x+470.)/940., (354.-m.y)/164.)).rgb, w = min(texture2D(tH1, q).rgb*1.07, 1.); c += w*(.020*z.g+.045*z.b+.05*z.r*(1.-t)); c = mix(c, w*(1.-.05*z.g-.12*z.b), t*(1.-.93*z.r)); gl_FragColor = vec4(c*uEx*a, a); }`;
export const OFF = [[0, .30], [.05, .92], [.10, .10], [.17, .55], [.21, 0]], ON = [[0, .42], [.05, 0], [.13, .78], [.19, .10], [.28, 1]];
/* a tube that goes out or comes on: never evenly */
export class Lamp { constructor(v) { this.v = this.to = v; this.t = 9 } go(to, dt, calm) { if (to !== this.to) { this.to = to; this.t = 0; if (calm) { this.t = 9; this.v = to } } if (this.t > .5) return false; this.t += dt; let v = to ? 0 : 1; for (const [a, b] of to ? ON : OFF) if (this.t >= a) v = b; if (this.t > .5) v = to; const d = v !== this.v; this.v = v; return d } }
const HERO = 20, DW = .62; export const PITCH = 470;
/* a curve through points, without overshoot: x and y grow */
const curve = P => { const n = P.length, d = [], m = []; for (let i = 0; i < n - 1; i++) d.push((P[i + 1][1] - P[i][1]) / (P[i + 1][0] - P[i][0])); for (let i = 0; i < n; i++) m.push(i === 0 || i === n - 1 ? 0 : d[i - 1] * d[i] <= 0 ? 0 : 2 * d[i - 1] * d[i] / (d[i - 1] + d[i])); return x => { if (x <= P[0][0]) return P[0][1]; if (x >= P[n - 1][0]) return P[n - 1][1]; let i = 0; while (x > P[i + 1][0]) i++; const h = P[i + 1][0] - P[i][0], t = (x - P[i][0]) / h, a = t * t; return (2 * a * t - 3 * a + 1) * P[i][1] + (a * t - 2 * a + t) * h * m[i] + (3 * a - 2 * a * t) * P[i + 1][1] + (a * t - a) * h * m[i + 1] } };
/* his film: without them, up come the hands, on, the hands go, rest */
const FILM = { calm: 0, rise: 42, on: 150, hands: 212, rest: 256, end: 280 }, RATE = [[42, 48], [150, 96], [212, 48], [256, 96], [280, 42]];
const F3 = (() => { const a = new THREE.Vector3(-275, 352, 925), f = new THREE.Vector3(2, 44, -56).sub(a).normalize(), r = f.clone().cross(new THREE.Vector3(0, 1, 0)).normalize(); return { f, r, u: r.clone().cross(f) } })();
/* a point of the sheet in pixels of the film */
const onFilm = (x, y) => { const d = new THREE.Vector3(x + 275, y - 352, -160 - 925), z = d.dot(F3.f); return [960 + 4106.6667 * d.dot(F3.r) / z, 540 - 4106.6667 * d.dot(F3.u) / z] };
export class Gate {
  constructor(st, A, data, take, his) {
    this.st = st; this.A = A; this.el = document.querySelector('#gate'); this.band = { x: 0, w: 0 }; this.pj = new Projector(st, take); this.lamp = new Lamp(1); this.reel = his; this.at = 0; this.slot = 0; this.film = 'wait'; this.C = 0;
    this.rail = document.querySelector('#rail'); this.rows = new Rows(this.rail, this.rail.querySelectorAll('.rw')); this.items = data.map((d, i) => ({ d, i }));
    this.c2 = comp(WALL, { tFilm: { value: A.eyes }, tEyes: { value: A.eyes }, tWord: { value: st.gl.black }, uO: { value: new THREE.Vector4() }, uFilm: { value: new THREE.Vector4() }, uD: { value: 1 }, uH: { value: 1 }, uW: { value: 1 }, uUp: { value: 0 }, uVid: { value: 0 }, uTop: { value: 1e5 }, uBand: { value: new THREE.Vector2(0, -1) }, uV: { value: 0 } });
    this.hd = comp(HOOD, { tH0: { value: A.hood0 }, tH1: { value: A.hood1 }, tWr: { value: A.wear }, tL: { value: st.gl.black }, uO: { value: new THREE.Vector4() }, uP: { value: new THREE.Vector4() }, uLb: { value: new THREE.Vector4(0, 0, 1, 1) }, uD: { value: 1 }, uEx: { value: 1 }, uR: { value: F3.r }, uU: { value: F3.u }, uF: { value: F3.f } });
  }
  layout(S, top) {
    const u = this.c2.u, { W, H, D } = S, V = this.V = S.P, gl = this.st.gl; this.top = top; const pl = this.pl = heroPlace(W, H, top, S.Hs); this.eye = pl.film[1] + pl.film[3] * .3735;
    // the film of the belt: as wide as the page, and what lies in front of the tray goes under the band with the words
    const hs = this.hs = this.rows.layout(S), R = this.R0 = H - hs, k = this.k = V ? /* the sheet with the words reaches up to the edge of the screen */ Math.max(Math.min(H * .62, W * 1.12) / 1080, (R + 10) / 1713.4) : Math.max(W / 1920, R / .93 / 1080), fw = 1920 * k, fh = 1080 * k; this.fr = [clamp(W / 2 - fw * (V ? .553 : .5), W - fw, 0), Math.min(R - .93 * fh, V ? 1e4 : 0), fw, fh];
    /* how far the camera has to sink: the upper edge of the machine comes from below the page */
    this.L = H + 6 + 709 * k - this.fr[1]; const q = this.L / 1563, a = V ? H * .17 : 215 * H / 827, e = V ? .84 : 1; this.B = a; this.crane = curve([[0, 0], [130 * q * e, 62 * q], [470 * q * e, H * (V ? .56 : .640)], [700 * q * e, H * (V ? .56 : .640) + (this.L - H * (V ? .56 : .640)) * .26], [980 * q * e, H * (V ? .56 : .640) + (this.L - H * (V ? .56 : .640)) * .80], [1230 * q * e, this.L]]);
    const c = Math.round(a + 1230 * q * e), step = V ? Math.min(390, H * .48) : 430; this.T = { v: a + 520 * q * e, c, first: c + 30, step, last: c + 30 + 5 * step }; this.len = Math.round(this.T.last + 230); this.el.style.height = H + this.len + 'px'; this.y0 = this.el.getBoundingClientRect().top + scrollY;
    /* his film by the page: hands up, glasses off and down, then he only looks */
    const g = V ? H / 827 * .92 : H / 827; this.play1 = curve([[0, 0], [46 * g, 24], [138 * g, 68], [205 * g, 130], [500 * g, 238], [1000 * g, 280]]);
    u.uFilm.value.set(...pl.film); u.uW.value = W; u.uH.value = H; u.uD.value = D; u.uV.value = 0; u.tWord.value = textTex(gl, W, H, D, x => { drawWall(x, W, H, D, pl, '#000'); drawFront(x, W, H, D, pl, '#f00', '#ff0') }, u.tWord.value === gl.black ? null : u.tWord.value);
    /* the words on the sheet fill what can be seen of it */
    const X = (px, y) => { let l = -400, r = 420; for (let i = 0; i < 30; i++) { const m = (l + r) / 2; onFilm(m, y)[0] < px ? l = m : r = m } return l }, fx = v => (v - this.fr[0]) / k, m = V ? 20 : 24, xa = Math.max(X(fx(m), 344), X(fx(m), 200)), xb = Math.min(X(fx(W - m), 344), X(fx(W - m), 200)), w = xb - xa, y1 = 345, y0 = 200, gap = 8.4, h = (y1 - y0 - gap) / 2, pm = Math.min(4096 / w, 3.4 * k * D * 1.15), hu = this.hd.u; hu.uLb.value.set(xa - 4, y1 + 4, w + 8, y1 - y0 + 8); hu.tL.value = textTex(gl, w + 8, y1 - y0 + 8, pm, x => { x.fillStyle = '#000'; ink(x, 'ONE ITEM', 4, 4, w, h, pm); ink(x, 'PER TRAY', 4, 4 + h + gap, w, h, pm) }, hu.tL.value === gl.black ? null : hu.tL.value);
    this.s = -1; this.pk = '';
  }
  rect(S) { return S.y > this.y0 + this.len + .5 ? null : { x: 0, y: clamp(S.y, this.y0, this.y0 + this.len), w: S.W, h: S.H } }
  play() { if (this.film === 'wait') this.film = 'on' }
  end() { if (this.film === 'end') return; this.film = 'end'; this.at = FILM.end; this.st.need = 2 }
  /* page to belt: slow where a frame stands well, quick in between */
  travel(s) {
    const T = this.T, k = PITCH * (1 - DW) / T.step; if (s < T.first) { const h = T.first - T.v, u = clamp((s - T.v) / h), a = -345, b = HERO, m0 = .10 * h, m1 = k * h; return ((2 * u - 3) * u * u + 1) * a + ((u - 2) * u + 1) * u * m0 + (3 - 2 * u) * u * u * b + (u - 1) * u * u * m1 }
    const u = (s - T.first) / T.step; if (u > 5) return Math.min(PITCH * 5 + HERO + (s - T.last) * k, PITCH * 5 + 75); return HERO + PITCH * (u - DW / (2 * Math.PI) * Math.sin(2 * Math.PI * u));
  }
  /* is this height of the window dark ground by now */
  dark(y) { return this.edge < y }
  update(S, vis) {
    const u = this.c2.u, s = clamp(S.y - this.y0, 0, this.len), T = this.T, { W, H, dt } = S, R = this.reel; let dirty = false; if (s !== this.s) { this.s = s; dirty = true } this.live = true; if (!vis) { if (S.y > this.y0 + this.len) { this.slot = 1; this.edge = -1e4; this.rail.style.visibility = 'hidden' } return false }
    // the camera
    const C = this.C = this.crane(s - this.B), y = this.edge = H + 6 - C, fy = this.fy = y + 709 * this.k; this.slot = fy < H ? 1 : 0; u.uUp.value = C * .2; u.uTop.value = y + 2; this.rail.style.transform = `translate3d(0,${Math.max(0, this.L - C).toFixed(2)}px,0)`; /* when the lamps are out the empty band goes with them */ this.rail.style.visibility = this.L - C < this.hs && (s < T.last + 150 || this.lamp.v > 0) ? 'visible' : 'hidden';
    // the man: by himself at first, then by the page
    if (y > -8) {
      const E = FILM.end; if (this.film === 'on') { this.live = true; dirty = true; if (s < 2) { const r = RATE.find(q => this.at < q[0]) || [0, 42]; this.at = Math.min(E, this.at + r[1] * dt); if (this.at >= E) this.film = 'end' } else this.film = 'end' }
      if (this.film === 'end') { let to = E - this.play1(s); const v = Math.abs(s - (this.s0 ?? s)) / Math.max(dt, .004); this.s0 = s; /* when the hand stops while his hands are only a blur, he finishes the move */ if (v < 4 && s > 2) { if (to > FILM.hands + 3 && to < FILM.rest + 14) to = to > FILM.hands + 24 ? FILM.rest + 14 : FILM.hands + 3 } const d = to - this.at, m = 620 * dt; if (Math.abs(d) > .02) { this.at += clamp(d * (1 - Math.exp(-dt * 22)), -m, m); if (Math.abs(to - this.at) < .3) this.at = to; dirty = true } }
      /* at both ends of the film a photograph takes its place */ const still = this.at >= E - .01 || this.at < .02 || R.lost, k = this.film === 'wait' || this.at < (R.lost ? E * .5 : 1); if (!still || s > 0 && s < T.v) R.go(this.at); if (still) { if (u.uVid.value !== 0 || u.tFilm.value !== (k ? this.A.eyes : this.A.still)) { u.uVid.value = 0; u.tFilm.value = k ? this.A.eyes : this.A.still; dirty = true } } else if (R.cur >= 0) { if (R.fresh || u.tFilm.value !== R.tex) { R.fresh = false; dirty = true } u.uVid.value = 1; u.tFilm.value = R.tex }
      // under the pointer the glasses are not there
      const B = this.band, w0 = Math.min(W * .062, 96), over = still && !k && s < 3 && S.over && !S.touch && Math.abs(S.my - this.eye) < pl(this) * .13; const tw = over ? w0 : 0, x = B.x, w = B.w, e = 1 - Math.exp(-dt * 16); if (B.w < 1) B.x = S.mx; B.x += (S.mx - B.x) * e; B.w += (tw - B.w) * (1 - Math.exp(-dt * 13)); if (B.w < .5 && !tw) B.w = 0; if (B.w && Math.abs(B.x - x) + Math.abs(B.w - w) > .05 || w && !B.w) dirty = true; u.uBand.value.set(B.x, B.w || -1);
    }
    // the belt
    if (this.slot || S.y < 4) {
      const P = this.pj, F = this.fr; P.u.uFit.value.set(F[0], this.slot ? fy : F[1], F[2], F[3]); this.z = this.travel(s); if (this.lamp.go(s < T.last + 150 ? 1 : 0, dt, S.calm)) dirty = true; P.u.uEx.value = this.lamp.v; const c = sm(.86, 1, C / this.L); if (P.lean(S, 16 * c, 9 * c, .62)) dirty = true; if (P.go(this.z, dt, S.calm)) dirty = true; this.z = P.T.value(P.pos); if (P.busy) this.live = true;
      // the name painted on the belt runs in under the band, and there it stands up
      let n = 0; for (let i = 0; i < 6; i++) n += sm(-104, 8, this.z - PITCH * i); this.rows.set(n - 1, sm(T.last + 62, T.last + 146, s)); this.now = n > .5 && s < T.last + 130 ? this.items[clamp(Math.round(n) - 1, 0, 5)] : null;
    }
    return dirty;
  }
  real(st, c) { if (this.slot && this.lamp.v > 0) this.pj.work(st, c, { band: [Math.max(0, this.fy), this.R0 + Math.max(0, this.L - this.C)] }) }
  comp(st, c) {
    const r = st.r, D = st.S.D, y = this.edge, cut = (a, b, f) => { const y1 = c.y + c.h - (a - c.oy) * D, y0 = c.y + c.h - (b - c.oy) * D, p = Math.max(c.y, Math.floor(y0)), q = Math.min(c.y + c.h, Math.ceil(y1)); if (q > p) { r.setScissor(c.x, p, c.w, q - p); f() } }, H = st.S.H;
    if (y > -4) cut(-200, Math.min(H + 200, y + 2), () => { this.c2.u.uO.value.set(c.x, c.y + c.h, c.ox, c.oy); this.c2.draw(r, 0) });
    if (this.slot) cut(Math.max(-200, this.fy), H + 200, () => this.pj.draw(st, c)); const fy = this.fy + 175 * this.k; if (y < H + 4 && fy > -200) cut(y - 2, fy, () => { const u = this.hd.u; u.uD.value = D; u.uO.value.set(c.x, c.y + c.h, c.ox, c.oy); const F = this.pj.u.uFit.value; u.uP.value.set(this.fr[0], this.fy, this.k, 0); u.uEx.value = this.lamp.v; this.hd.draw(r, 0) }); r.setScissor(c.x, c.y, c.w, c.h);
  }
  lift() { return Math.max(0, this.st.S.y - this.y0 - this.len) }
  hit(x, y) { if (!this.now || this.C < this.L - 4) return null; const F = this.pj.u.uFit.value, a = (x - F.x) / F.z, b = (y - F.y) / F.w; return a > .16 && a < .9 && b > .36 && y < this.R0 ? this.now : null }
}
const pl = g => g.pl.film[3];
