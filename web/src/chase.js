// the ball of the second wheel: a rolling lap that belongs to the scroll, then a real throw recorded once and played by the scroll
import { numberAt, PITCH } from './geo.js'; import { clamp, lerp, T } from './world.js';
const R = .3392, Z = .1296, TAU = Math.PI * 2;
export class Chase {
  constructor(D, laps = 2.25, want = 7, at = 78 * Math.PI / 180) {
    this.laps = laps; const N = D.n, F = this.F = []; for (let i = 0; i < N; i++) F.push(D.f.slice(i * 8, i * 8 + 8).map((v, k) => v / D.q[k])); this.dt = D.dt; this.w = D.w; this.spin = D.spin; this.T = (N - 1) * D.dt; const f0 = F[0];
    // turn the whole recording so the ball ends where the camera looks, and renumber the pockets so it ends in the wanted one
    const L = F[N - 1], end = Math.atan2(L[1], L[0]), turn = at - end; let j = 0; while (numberAt(j) !== want) j++; const pocket = Math.round((end - L[7]) / PITCH); this.turn = turn; this.shift = (pocket - j) * PITCH; this.a0 = Math.atan2(f0[1], f0[0]) + turn; this.r0 = f0[7] + turn + this.shift; this.end = at;
  }
  // u < 0: seconds before the recording, the ball still on the rim, back radians away from where the recording starts; u >= 0: seconds into it
  at(u, o, back = 0) { if (u <= 0) { const a = this.a0 + back; o.a = a; o.p = [R * Math.cos(a), R * Math.sin(a), Z]; o.rot = this.r0 + this.spin * u; const s = -back * R / .0105; o.q = [Math.sin(s / 2) * Math.cos(a), Math.sin(s / 2) * Math.sin(a), 0, Math.cos(s / 2)]; return o; } const x = clamp(u / this.dt, 0, this.F.length - 1.001), i = Math.floor(x), f = x - i, A = this.F[i], B = this.F[i + 1], c = Math.cos(this.turn), s = Math.sin(this.turn), X = lerp(A[0], B[0], f), Y = lerp(A[1], B[1], f); o.p = [X * c - Y * s, X * s + Y * c, lerp(A[2], B[2], f)]; o.a = Math.atan2(o.p[1], o.p[0]); o.rot = lerp(A[7], B[7], f) + this.turn + this.shift; if (u > this.T) o.rot += 0; o.q = [A[3], A[4], A[5], A[6]]; return o; }
}
