import { THREE } from './gl.js';
const E = new THREE.Euler();
/* turned by hand, keeps its swing for a while */
export class Spin {
  constructor() { this.q = new THREE.Quaternion(); this.w = new THREE.Vector3(); this.t = new THREE.Quaternion() }
  push(dx, dy) { this.w.set(dy, dx, 0); this.apply(this.w.x, this.w.y) }
  apply(x, y) { this.t.setFromEuler(E.set(x, y, 0, 'XYZ')); this.q.premultiply(this.t).normalize() }
  tick(dt, held) { const m = Math.abs(this.w.x) + Math.abs(this.w.y); if (held) { this.w.multiplyScalar(Math.exp(-dt * 18)); return m > 1e-5 } if (m < 2e-5) { this.w.set(0, 0, 0); return false } this.w.multiplyScalar(Math.exp(-dt * 2.6)); this.apply(this.w.x * dt * 60, this.w.y * dt * 60); return true }
}
