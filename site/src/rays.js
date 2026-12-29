// the shape of a frame as it stands on the turning table: it tells where every point of a photograph goes in the next one
import { THREE } from './stage.js'; import { xmat } from './matter.js'; import { zmat } from './between.js';
const RAD = Math.PI / 180;
export class XFrame {
  constructor(gl, id) {
    const m = gl.man[id]; this.m = m; this.root = new THREE.Group(); this.arms = {}; this.zc = { value: 0 }; for (const [g, sx] of [['tl', 1], ['tr', -1]]) { const o = this.arms[g] = new THREE.Group(); o.position.set(m.pivot[0] * sx, m.pivot[1], m.pivot[2]); this.root.add(o) }
    for (const p of m.parts) { const o = new THREE.Mesh(gl.geometry(id, p), xmat(p.m, p, this.zc)); o.frustumCulled = false; o.xm = o.material; o.zm = zmat(p); (this.arms[p.g] || this.root).add(o) }
  }
}
export class TurnRays {
  constructor(gl) { this.gl = gl; this.scene = new THREE.Scene(); this.cam = new THREE.PerspectiveCamera(20, 16 / 9, 50, 4000); this.cam.position.set(-70, 186, 905); this.cam.lookAt(13, 25, 40); this.cam.fov = 2 * Math.atan(18 / 96 * 9 / 16) / RAD; this.cam.updateProjectionMatrix(); this.t = new THREE.Group(); this.t.position.set(0, 7.1, 64); this.scene.add(this.t); this.f = {} }
  use(id) { this.now = this.f[id] ??= (() => { const f = new XFrame(this.gl, id), P = this.gl.man[id].stand; f.root.applyMatrix4(new THREE.Matrix4().set(...P.R[0], P.t[0], ...P.R[1], P.t[1] - 2.38, ...P.R[2], P.t[2] - 6, 0, 0, 0, 1)); this.t.add(f.root); return f })(); for (const k in this.f) this.f[k].root.visible = this.f[k] === this.now }
}
