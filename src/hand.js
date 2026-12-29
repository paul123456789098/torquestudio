// One set of listeners for everything that can be touched. A zone says whether the point is on it; the first one that agrees gets the hand.
import { clamp, lerp } from './move.js';
export class Hands {
  constructor(wake) {
    this.z = []; this.a = null; this.x = -1e4; this.y = -1e4; this.wake = wake; const root = document.documentElement; const pick = e => { if (e.target.closest?.('a,button,input,label,header,.drop')) return null; for (const z of this.z) if (z.hit(e.clientX, e.clientY)) return z; return null; };
    const take = (z, x, y) => { this.a = z; this.px = this.x0 = x; this.py = this.y0 = y; this.pt = performance.now(); this.far = 0; z.down?.(x, y); root.classList.add('drag'); wake(); }; let wait = null;
    addEventListener('pointerdown', e => { if (e.button || this.a) return; const z = pick(e); if (!z) return; if (e.pointerType === 'mouse') { take(z, e.clientX, e.clientY); e.preventDefault(); return; } const x = e.clientX, y = e.clientY; clearTimeout(wait?.t); wait = { z, x, y, id: e.pointerId, t: setTimeout(() => { if (wait) { this.x = x; this.y = y; wait = null; take(z, x, y); } }, 130) }; });
    addEventListener('pointermove', e => { if (wait && e.pointerId === wait.id && Math.abs(e.clientX - wait.x) > 5) { const w = wait; clearTimeout(w.t); wait = null; take(w.z, w.x, w.y); } this.x = e.clientX; this.y = e.clientY; if (this.a) { const n = performance.now(), dt = Math.max(.004, (n - this.pt) / 1000); this.far = Math.max(this.far, Math.hypot(e.clientX - this.x0, e.clientY - this.y0)); this.a.move?.(e.clientX - this.px, e.clientY - this.py, dt, e.clientX, e.clientY); this.px = e.clientX; this.py = e.clientY; this.pt = n; } else if (e.pointerType === 'mouse') { const z = pick(e), h = !!z; z?.brush?.(e.movementX || 0, e.movementY || 0); if (h !== this.h) { this.h = h; root.classList.toggle('grab', h); } } wake(); }, { passive: true });
    const up = (e, lost) => { const touch = e.pointerType && e.pointerType !== 'mouse'; if (wait) { const w = wait; clearTimeout(w.t); wait = null; if (!lost) take(w.z, w.x, w.y); } if (this.a) { const still = performance.now() - this.pt > 90; const z = this.a; this.a = null; root.classList.remove('drag'); z.up?.(still, lost); if (!lost && this.far < 9) z.tap?.(this.x0, this.y0); wake(); } if (touch) { this.x = this.y = -1e4; wake(); } };
    addEventListener('pointerup', e => up(e, false)); addEventListener('pointercancel', e => up(e, true)); addEventListener('blur', e => up(e, true)); addEventListener('selectstart', e => { if (this.a) e.preventDefault(); }); document.addEventListener('pointerleave', () => { this.x = this.y = -1e4; wake(); });
  }
  add(z) { this.z.unshift(z); return z; }
}
// a thing on a vertical spindle: the hand throws it, it slows down and settles on a face
export class Turn {
  constructor({ snap = Math.PI, slow = 1.5, k = 26, c = 7.5 } = {}) { this.u = 0; this.v = 0; this.drag = false; Object.assign(this, { snap, slow, k, c }); }
  down() { this.drag = true; this.v = 0; }
  move(da, dt) { this.u += da; this.v = lerp(this.v, da / dt, .35); }
  // half a turn from a tap
  flip() { this.v = 6.3; }
  up(still) { this.drag = false; if (still) this.v = 0; this.v = clamp(this.v, -22, 22); }
  // calm: how strongly the page asks it back to its pose while scrolling
  step(dt, calm) {
    if (this.drag) return true; if (!this.u && !this.v) return false; this.u += this.v * dt; this.v *= Math.exp(-dt * this.slow);
    if (calm) { const s = this.snap * 2; this.u = ((this.u + s / 2) % s + s) % s - s / 2; this.u *= Math.exp(-dt * 6); this.v *= Math.exp(-dt * 6); }
    if (Math.abs(this.v) < 2.2) { const g = Math.round(this.u / this.snap) * this.snap; this.v += ((g - this.u) * this.k - this.v * this.c) * dt; if (Math.abs(g - this.u) < 2e-4 && Math.abs(this.v) < 2e-3) { this.u = g % (this.snap * 2); this.v = 0; return false; } }
    return true;
  }
}
