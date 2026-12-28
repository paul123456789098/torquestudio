// one frame on a steel plate, filmed from every side. the hand turns the plate, the scanner looks under the skin
import { clamp } from './stage.js'; import { lerp, sm } from './gl.js'; import { DATA, EUR } from './data.js'; import { Projector } from './cine.js'; import { TurnRays, monitor } from './rays.js'; import { OFF, ON } from './gate.js';
const mark = u => { try { history.replaceState(null, '', u) } catch (e) { } };   // a page shown inside another one may not be allowed to
const flick = (t, S, z) => { let v = z; for (const [a, b] of S) if (t >= a) v = b; return v }, OUT = .24, UP = .31;
export class Item {
  constructor(st, take, src, api) {
    this.over = true; this.st = st; this.src = src; this.api = api; this.el = document.querySelector('#item'); this.pj = new Projector(st, take); this.T = take; const h = take.h; this.per = h.per; this.a0 = h.a[0]; this.da = h.a[1] - h.a[0]; this.a1 = h.a[h.a.length - 1]; this.rays = new TurnRays(st.gl); this.mon = monitor(); this.win = { k: 0, x: 0, y: 0 }; this.k = 0; this.to = 0; this.t = 0; this.v = 0; this.a = -30; this.w = 0;
    this.el.innerHTML = `<div class="ihead"><button type="button" data-go="-1" aria-label="Previous frame"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M11 4 3 12l8 8M4 12h17"/></svg></button><button type="button" data-go="1" aria-label="Next frame"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="m13 4 8 8-8 8M20 12H3"/></svg></button><button type="button" class="x" data-close aria-label="Close"><svg viewBox="0 0 24 24" aria-hidden="true"><path d="M4 4l16 16M20 4 4 20"/></svg></button></div><h2 class="in"></h2><div class="ibody"><p class="ik"></p><dl></dl><p class="buy"><button type="button" class="btn inv" data-add></button></p></div><div class="iph"></div>`;
    this.el.addEventListener('click', e => { const b = e.target.closest('button'); if (!b) return; if (b.dataset.close !== undefined) this.close(); else if (b.dataset.go) this.swap(+b.dataset.go); else if (b.dataset.add !== undefined) this.api.add(this.d.id, b) });
  }
  fill(d) {
    const $ = s => this.el.querySelector(s); this.d = d; this.i = DATA.indexOf(d); $('h2').textContent = d.name; this.el.setAttribute('aria-label', d.name); $('.ik').textContent = d.kind; $('dl').innerHTML = [['Frame', d.mat], ['Lens', d.lens], ['Weight', d.g + ' g'], ['Size', d.size], ['In the batch', d.n + ' pairs']].map(r => `<div><dt>${r[0]}</dt><dd>${r[1]}</dd></div>`).join(''); this.label(); const P = $('.iph'); P.innerHTML = [3, 1, 2, 4].map(i => `<img alt="${d.name}, picture" class="${i === 3 ? 'w' : ''}" data-n="p_${d.id}${i}">`).join(''); P.querySelectorAll('img').forEach(async i => { i.src = await this.src(i.dataset.n) });
    this.rays.use(d.id); this.a = this.a0; this.w = 0; this.born = 0; this.idle = true; this.pj.pos = this.pj.p0 = this.place(); this.pj.off = 0; this.pj.bl = 0; this.pj.key = null
  }
  label() { const b = this.el.querySelector('[data-add]'), n = this.api.count(this.d.id); b.textContent = n ? `In your bag, ${n}. Add one more` : `Add to bag, ${EUR(this.d.price)}` }
  place() { return this.i * this.per + clamp((this.a - this.a0) / this.da, 0, this.per - 1) }
  open(id) { const d = DATA.find(x => x.id === id); if (this.to === 1 && this.d === d) return; if (this.to === 1) { this.next = d; this.mode = 'swap'; this.t = 0; return } this.el.hidden = false; this.fill(d); this.to = 1; this.mode = 'in'; this.t = 0; this.k = 0; this.v = 0; this.api.lock(this, true); this.el.querySelector('.x').focus({ preventScroll: true }); if (location.hash !== '#' + id) mark('#' + id) }
  close() { if (!this.to) return; this.to = 0; this.mode = 'out'; this.t = 0; this.v0 = this.v; this.el.classList.remove('on'); mark(location.pathname + location.search) }
  swap(s) { this.next = DATA[(DATA.indexOf(this.next || this.d) + s + DATA.length) % DATA.length]; if (this.mode !== 'swap') { this.mode = 'swap'; this.t = 0 } mark('#' + this.next.id) }
  layout(S, top) { this.top = top - 40; const { W, H } = S, P = this.pj; if (S.P) { const h = Math.min(H * .50, W * 1.15); P.fit(W, h, .515, .5, 1); P.u.uFit.value.y += this.top * .55; this.fh = h + this.top * .55 } else { P.fit(W, H, .5, .5); this.fh = H } }
  rect(S) { return this.k > 0 || this.to || this.mode ? { x: 0, y: S.y, w: S.W, h: S.H } : null }
  hit(x, y) { if (this.k < .99 || this.v < .9) return false; const F = this.pj.u.uFit.value, a = (x - F.x) / F.z, b = (y - F.y) / F.w; return a > .20 && a < .80 && b > .30 && b < .92 }
  push(dx) { this.idle = false; const d = dx * .19 * 1512 / Math.max(this.pj.u.uFit.value.z, 900); this.w = this.w * .5 + d * 30; this.a += d }
  update(S, vis) {
    if (!vis) return false; const dt = S.dt; this.t += dt; const t = this.t; let d = false, k0 = this.k, v0 = this.v; this.live = true;
    // lamps: the page goes dark, the table lights up. and the other way round
    if (this.mode === 'in') { if (t < OUT) this.k = 1 - flick(t, OFF, 1); else { this.k = 1; this.mode = 'up'; this.t = 0 } } else if (this.mode === 'swap') { this.v = Math.min(this.v, flick(t, OFF, 1)); if (t > OUT) { this.fill(this.next); this.next = null; this.v = 0; this.mode = 'up'; this.t = 0 } } else if (this.mode === 'up') { if (!this.ok) this.t = 0; this.v = S.calm && this.ok ? 1 : flick(this.t, ON, 0); if (this.ok && this.t > UP) { this.v = 1; this.mode = 'on' } } else if (this.mode === 'out') { this.v = Math.min(this.v0, flick(t, OFF, 1)); if (t > OUT) this.k = 1 - flick(t - OUT, ON, 0); if (t > OUT + UP) { this.k = 0; this.v = 0; this.mode = ''; this.api.lock(this, false); this.el.hidden = true; return true } }
    if (this.k !== k0 || this.v !== v0) d = true; const lit = this.v > .6 && this.to === 1; if (this.lit !== lit) { this.lit = lit; this.el.classList.toggle('on', lit) }
    // the plate: comes round when the lamps come on, wanders by itself until a hand takes it
    if (this.v > 0 || this.mode === 'up') { this.born += this.v > .05 ? dt : 0; const b = this.born; if (this.idle) { if (S.calm) this.a = -30; else { const u = clamp(b / 2.1); this.a = lerp(this.a0, -30, 1 - Math.pow(1 - u, 3.2)) } } else if (!this.held) { this.a += this.w * dt; this.w *= Math.exp(-dt * 2.4); const e = 5, o = this.a > this.a1 - e ? this.a - this.a1 + e : this.a < this.a0 + e ? this.a - this.a0 - e : 0; if (o) { this.w *= Math.exp(-dt * 9); this.a -= o * (1 - Math.exp(-dt * 7)) } if (Math.abs(this.w) < .02) this.w = 0 } this.a = clamp(this.a, this.a0, this.a1) }
    const p = this.place(); if (this.pj.go(p, dt, S.calm, this.held)) d = true; this.av = this.a0 + (this.pj.pos - this.i * this.per) * this.da; const g = this.pj.got; this.ok = g && !(g.late > .6) && Math.floor(g.i / this.per) === this.i; this.pj.u.uEx.value = this.v; if (this.watch(S)) d = true; return d;
  }
  watch(S) {
    const M = this.win, F = this.pj.u.uFit.value, over = S.over && !S.touch && !S.P && !this.held && S.my > this.top && !S.ui, q = this.rays.at(this.av < 4 ? 66 : -66, 22, 26, this.av, F), e0 = 1 - Math.exp(-S.dt * 8), wt = S.P ? S.W * .34 : Math.min(400, S.W * .25) * (over ? 1 : .60), w = this.ww = M.k ? (this.ww || wt) + (wt - (this.ww || wt)) * e0 : wt, h = w * .66, at = this.dodge(S, over ? S.mx : q[0], over ? S.my : q[1], w, h), tx = at[0], ty = at[1], on = this.v > .5 && this.to ? 1 : 0; if (!M.k) { M.x = tx; M.y = ty } const e = 1 - Math.exp(-S.dt * (over ? 16 : 6)), x = M.x, y = M.y, k = M.k; M.x += (tx - M.x) * e; M.y += (ty - M.y) * e; M.k = on; M.w = w; M.h = h; M.bx = [clamp(M.x - w / 2, 0, S.W - w), clamp(M.y - h / 2, 0, S.H - h), w, h]; return Math.abs(M.x - x) + Math.abs(M.y - y) > .05 || k !== M.k;
  }
  /* the window never lies on the words or on the pictures: it is pushed out of them the short way */
  dodge(S, x, y, w, h) {
    if (this.v < .5 || S.P) return [x, y]; const g = 14; let a = clamp(x - w / 2, 0, S.W - w), b = clamp(y - h / 2, this.top, S.H - h); for (const e of this.keepout ??= [...this.el.querySelectorAll('.ibody,.iph,.ihead,h2')]) { const r = e.getBoundingClientRect(), L = r.left - g - w, R = r.right + g, U = r.top - g - h, D = r.bottom + g; if (a <= L || a >= R || b <= U || b >= D) continue; const c = [[a - L, L, b], [R - a, R, b], [b - U, a, U], [D - b, a, D]].filter(q => q[1] >= 0 && q[1] <= S.W - w && q[2] >= this.top && q[2] <= S.H - h).sort((m, n) => m[0] - n[0])[0]; if (c) { a = c[1]; b = c[2] } }
    return [a + w / 2, b + h / 2];
  }
  xray(st, c) { const M = this.win; if (!M.k) return; const D = Math.min(st.S.D * 1.5, 3); M.sz = this.rays.draw(st, st.xr, this.av, this.pj.u.uFit.value, M.bx, Math.min(D, st.w / M.w, st.h / M.h)) }
  comp(st, c) {
    const r = st.r; if (this.k < 1 || !this.pj.got) { this.dark(r, this.k); if (this.k < 1) return } this.pj.draw(st, c, 0); const M = this.win; if (!M.k) return; const q = this.mon.u; q.tX.value = st.xr.texture; q.uO.value.set(c.x, c.y + c.h, c.ox, c.oy); q.uW.value.set(...M.bx); q.uCv.value.set(st.w, st.h); q.uSz.value.set(...M.sz); q.uGo.value.copy(this.pj.u.uGo.value); q.uD.value = st.S.D; this.mon.draw(r, 0);
  }
  dark(r, k) { this.bl ??= this.st.sheet(); this.bl.u.uA.value = k; this.bl.draw(r, 0) }
}
