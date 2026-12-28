export const clamp = (v, a = 0, b = 1) => v < a ? a : v > b ? b : v, lerp = (a, b, t) => a + (b - a) * t, deg = Math.PI / 180;
export const smooth = (x, a = 0, b = 1) => { const t = clamp((x - a) / (b - a)); return t * t * (3 - 2 * t); }, outC = (x, a = 0, b = 1) => 1 - Math.pow(1 - clamp((x - a) / (b - a)), 3);
export class Spring {
  constructor(x = 0, k = 120, z = 1) { this.x = this.t = x; this.v = 0; this.k = k; this.z = z; }
  step(dt) { if (this.x === this.t && !this.v) return false; const w = Math.sqrt(this.k); let n = Math.max(1, Math.ceil(dt / .006)); const h = dt / n; while (n--) { const a = this.k * (this.t - this.x) - 2 * this.z * w * this.v; this.v += a * h; this.x += this.v * h; } if (Math.abs(this.v) < 1e-3 && Math.abs(this.t - this.x) < 1e-4) { this.x = this.t; this.v = 0; return false; } return true; }
}
// a curve through points: [[x, y], ...], straight pieces with soft corners
export const path = P => x => { if (x <= P[0][0]) return P[0][1]; for (let i = 1; i < P.length; i++) if (x < P[i][0]) { const a = P[i - 1], b = P[i], h = b[0] - a[0], t = (x - a[0]) / h; const s = i => { if (i <= 0 || i >= P.length - 1) return i <= 0 ? (P[1][1] - P[0][1]) / (P[1][0] - P[0][0]) : 0; const l = (P[i][1] - P[i - 1][1]) / (P[i][0] - P[i - 1][0]), r = (P[i + 1][1] - P[i][1]) / (P[i + 1][0] - P[i][0]); return l * r <= 0 ? 0 : 2 * l * r / (l + r); }; const m0 = s(i - 1), m1 = s(i), t2 = t * t, t3 = t2 * t; return (2 * t3 - 3 * t2 + 1) * a[1] + (t3 - 2 * t2 + t) * h * m0 + (3 * t2 - 2 * t3) * b[1] + (t3 - t2) * h * m1; } return P[P.length - 1][1]; };
