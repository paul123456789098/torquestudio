// One smoothing for the page: the wheel moves window.scrollY inside the same frame the canvas is drawn in,
// so painted headings and page text never drift apart. Keys, scrollbar, anchors and touch stay native.
export class Scroller {
  constructor() {
    this.y = this.t = window.scrollY; this.v = 0; this.last = this.y; this.own = false; this.lim(); this.locked = false;
    const mq = matchMedia('(pointer:coarse)'); this.soft = !mq.matches;
    addEventListener('wheel', e => {
      if (!this.soft || e.ctrlKey || e.metaKey || e.defaultPrevented) return; let d = e.deltaY; if (e.deltaMode === 1) d *= 32; else if (e.deltaMode === 2) d *= innerHeight;
      if (Math.abs(e.deltaX) > Math.abs(e.deltaY)) return; e.preventDefault(); if (!this.max) this.lim(); this.t = Math.max(0, Math.min(this.max, this.t + d)); this.own = true; this.wake && this.wake();
    }, { passive: false });
    addEventListener('scroll', () => { if (Math.abs(window.scrollY - this.y) > 1.5) { this.t = window.scrollY; this.own = false; } this.wake && this.wake(); }, { passive: true });
  }
  lim() { return this.max = document.documentElement.scrollHeight - innerHeight; }
  to(y, jump) { this.lim(); this.t = Math.max(0, Math.min(this.max, y)); this.own = true; if (jump) { this.y = this.t; window.scrollTo(0, this.y); } this.wake && this.wake(); }
  step(dt) {
    this.lim(); const p = this.y;
    if (this.own) { const k = 1 - Math.exp(-dt * 15); this.y += (this.t - this.y) * k; if (Math.abs(this.t - this.y) < 0.25) { this.y = this.t; this.own = false; } window.scrollTo(0, this.y); }
    else this.y = window.scrollY;
    if (!this.own) this.t = this.y; const v = (this.y - p) / Math.max(dt, 1e-3); this.v += (v - this.v) * (1 - Math.exp(-dt * 14)); if (Math.abs(this.v) < 0.5) this.v = 0;
    return Math.abs(this.y - p) > 0.01 || this.own || this.v !== 0;
  }
}
