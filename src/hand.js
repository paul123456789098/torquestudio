// One set of listeners for everything that can be touched. A zone says whether the point is on it; the first one that agrees gets the hand.
import { clamp, lerp } from './engine.js';
export class Hands {
  constructor(wake) {
    this.z = []; this.a = null; this.x = -1e4; this.y = -1e4; this.wake = wake; const root = document.documentElement; const pick = e => { if (e.target.closest?.('a,button,input,label,.up form,header')) return null; for (const z of this.z) if (z.hit(e.clientX, e.clientY)) return z; return null; };
    addEventListener('pointerdown', e => { if (e.button) return; const z = pick(e); if (!z) return; this.a = z; this.px = e.clientX; this.py = e.clientY; this.pt = performance.now(); z.down?.(e.clientX, e.clientY); root.classList.add('drag'); e.preventDefault(); wake(); });
    addEventListener('pointermove', e => { this.x = e.clientX; this.y = e.clientY; if (this.a) { const n = performance.now(), dt = Math.max(.004, (n - this.pt) / 1000); this.a.move?.(e.clientX - this.px, e.clientY - this.py, dt, e.clientX, e.clientY); this.px = e.clientX; this.py = e.clientY; this.pt = n; } else { const h = !!pick(e); if (h !== this.h) { this.h = h; root.classList.toggle('grab', h); } } wake(); }, { passive: true });
    const up = () => { if (!this.a) return; const still = performance.now() - this.pt > 90; const z = this.a; this.a = null; root.classList.remove('drag'); z.up?.(still); wake(); };
    addEventListener('pointerup', up); addEventListener('pointercancel', up); addEventListener('blur', up); addEventListener('selectstart', e => { if (this.a) e.preventDefault(); }); document.addEventListener('pointerleave', () => { this.x = this.y = -1e4; wake(); });
  }
  add(z) { this.z.unshift(z); return z; }
}
// a thing on a vertical spindle: the hand throws it, it slows down and settles on a face
export class Turn {
  constructor({ snap = Math.PI, slow = 1.5, k = 26, c = 7.5 } = {}) { this.u = 0; this.v = 0; this.drag = false; Object.assign(this, { snap, slow, k, c }); }
  down() { this.drag = true; this.v = 0; }
  move(da, dt) { this.u += da; this.v = lerp(this.v, da / dt, .35); }
  up(still) { this.drag = false; if (still) this.v = 0; this.v = clamp(this.v, -22, 22); }
  // calm: how strongly the page asks it back to its pose while scrolling
  step(dt, calm) {
    if (this.drag) return true; if (!this.u && !this.v) return false; this.u += this.v * dt; this.v *= Math.exp(-dt * this.slow);
    if (calm) { const s = this.snap * 2; this.u = ((this.u + s / 2) % s + s) % s - s / 2; this.u *= Math.exp(-dt * 6); this.v *= Math.exp(-dt * 6); }
    if (Math.abs(this.v) < 2.2) { const g = Math.round(this.u / this.snap) * this.snap; this.v += ((g - this.u) * this.k - this.v * this.c) * dt; if (Math.abs(g - this.u) < 2e-4 && Math.abs(this.v) < 2e-3) { this.u = g % (this.snap * 2); this.v = 0; return false; } }
    return true;
  }
}
