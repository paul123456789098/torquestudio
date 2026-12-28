// a dark corridor of light boxes. each one wakes up as you come near; the paper inside rolls on to the second picture
import { clamp } from './gl.js'; import { sc } from './scroll.js';
export class Walk {
  constructor(data, src) {
    this.el = document.querySelector('#walk'); this.row = document.querySelector('#row'); this.row.innerHTML = data.map(d => `<button type="button" class="lb" data-open="${d.id}" aria-label="${d.name}, open"><span class="pp"><img alt="${d.name}, first picture" data-src="p_${d.id}1" draggable="false"><img alt="" data-src="p_${d.id}4" draggable="false"></span></button>`).join(''); this.b = [...this.row.children]; this.im = [...this.row.querySelectorAll('img')]; this.src = src; this.x = 0; this.v = 0; this.drag = 0; this.on = this.b.map(() => false);
    let px = 0, id = null, mv = 0; this.row.addEventListener('pointerdown', e => { if (e.button) return; id = e.pointerId; px = e.clientX; mv = 0; this.v = 0; this.held = true }); addEventListener('pointermove', e => { if (!this.held || e.pointerId !== id) return; const d = e.clientX - px; px = e.clientX; mv += Math.abs(d); if (mv > 5) { this.row.classList.add('grab'); this.moved = true } this.drag += d; this.v = d * 60 }); const up = () => { if (!this.held) return; this.held = false; this.row.classList.remove('grab'); setTimeout(() => this.moved = false, 30) }; addEventListener('pointerup', up); addEventListener('pointercancel', up);
  }
  async load() { if (this.ld) return; this.ld = 1; for (const i of this.im) { i.src = await this.src(i.dataset.src); await i.decode().catch(() => { }) } }
  layout(S) { const r = this.row.getBoundingClientRect(); this.y0 = r.top + scrollY; this.h = r.height; this.w = this.row.scrollWidth; this.W = S.W; this.bx = this.b.map(b => b.offsetLeft + b.offsetWidth / 2); this.p = null }
  tick(S, night) {
    const near = S.y + S.H * 2.2 > this.y0 && S.y < this.y0 + this.h + S.H; if (!near) return; this.load(); const p = clamp((S.y + S.H - this.y0) / (this.h + S.H)); if (!this.held && this.v) { this.drag += this.v * S.dt; this.v *= Math.exp(-S.dt * 3.4); if (Math.abs(this.v) < 4) this.v = 0 }
    const span = this.w - this.W + 48, base = 24 + this.W * .16 - p * (span + this.W * .32), lo = this.W * .5 - this.w - base, hi = this.W * .5 - base; if (!this.held) this.drag += (clamp(this.drag, lo, hi) - this.drag) * (1 - Math.exp(-S.dt * 9)); const x = base + this.drag; if (Math.abs(x - this.x) > .02 || this.p === null) { this.x = x; this.p = p; this.row.style.transform = `translate3d(${x.toFixed(2)}px,0,0)` }
    const vy = S.y + S.H * .86 > this.y0 && S.y < this.y0 + this.h * .8; this.b.forEach((b, i) => { const c = this.bx[i] + x, on = !night || (vy && c > -this.W * .02 && c < this.W * .93); if (on !== this.on[i]) { this.on[i] = on; b.classList.toggle('on', on) } });
  }
}
