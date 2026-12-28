// the belt comes round once more: painted words and one last tray
import { THREE, clamp, comp, textTex } from './stage.js'; import { lerp, sm } from './gl.js'; import { beltMesh, trayMesh } from './gate.js';
const COMP = `precision highp float; uniform sampler2D tR; uniform vec2 uCv; uniform float uQ; void main(){ gl_FragColor = vec4(texture2D(tR, gl_FragCoord.xy/uCv*uQ).rgb, 1.); }`;
export class End {
  constructor(st, mats, A) {
    this.st = st; this.el = document.querySelector('#end'); this.box = document.querySelector('.tqc-end'); this.h2 = this.el.querySelector('h2'); const L = this.L = mats.light('hall'); L.uPose.value = 1; L.uCon.value = .55; this.scene = new THREE.Scene(); this.cam = new THREE.PerspectiveCamera(20, 1, 100, 3000); this.cam.up.set(0, 0, -1); this.pl = beltMesh(st.gl, mats, A, L, 1); this.scene.add(this.pl); this.g = new THREE.Group(); this.scene.add(this.g); this.tm = trayMesh(st.gl, mats, A, L, this.g, A.tray_empty, .61).tm; this.c2 = comp(COMP, { tR: { value: null }, uCv: { value: new THREE.Vector2() }, uQ: { value: 1 } });
  }
  layout(S) {
    const r = this.el.getBoundingClientRect(), { W, H, D } = S; this.y0 = r.top + scrollY; this.h = r.height; const P = W < 820, tw = P ? (W - 34) / 1.075 : Math.min(W * .435, this.h * .80); this.ppm = tw / 242; this.tw = tw; this.tx = P ? W / 2 : W - 30 - tw / 2 * 1.075; this.ty = P ? this.h * .585 : this.h * .455; this.hc = 800; const c = this.cam; c.fov = 2 * Math.atan(this.h / this.ppm / 2 / this.hc) * 180 / Math.PI; c.aspect = W / this.h; c.updateProjectionMatrix(); this.c2.u.uCv.value.set(this.st.w, this.st.h);
    this.el.style.setProperty('--ex', (this.tx - 91 * this.ppm).toFixed(1) + 'px'); this.el.style.setProperty('--ey', (this.ty - 63 * this.ppm).toFixed(1) + 'px'); this.el.style.setProperty('--ew', (182 * this.ppm).toFixed(1) + 'px'); this.el.style.setProperty('--eh', (126 * this.ppm).toFixed(1) + 'px'); this.el.style.setProperty('--em', this.ppm + 'px');
    const u = this.pl.material.uniforms, lines = ['Collect', 'your', 'belongings.'], pw = (P ? W - 44 : this.tx - tw / 2 * 1.075 - 24 - 44) / this.ppm, ph = this.h * (P ? .30 : .74) / this.ppm; u.tPaint.value = textTex(this.st.gl, pw, ph, D * this.ppm, x => { x.font = '700 100px Heros'; x.letterSpacing = '-5.5px'; const w = Math.max(...lines.map(t => x.measureText(t).width)), f = Math.min(100 * (pw - 4) / w, ph / 2.80); x.font = `700 ${f}px Heros`; x.letterSpacing = -.055 * f + 'px'; x.fillStyle = '#fff'; lines.forEach((t, i) => x.fillText(t, 1, f * (.76 + i * .91))) }, u.tPaint.value === this.st.gl.black ? null : u.tPaint.value); this.pw = pw; this.ph = ph; this.p = null;
    this.tm.uniforms.tPrint.value = textTex(this.st.gl, 188, 132, Math.min(2048 / 188, D * this.ppm * 1.1), x => { x.fillStyle = '#000'; const f = S.W < 820 ? 22 : 26.5; x.font = `700 ${f}px Heros`; x.letterSpacing = -.05 * f + 'px';['Want this', 'level of design', 'every month?'].forEach((t, i) => x.fillText(t, 3, f * .81 + i * f * .92)) }, this.tm.uniforms.tPrint.value === this.st.gl.black ? null : this.tm.uniforms.tPrint.value);
  }
  rect(S) { return { x: 0, y: this.y0, w: S.W, h: this.h } }
  update(S, vis) {
    if (!vis) return false; const p = clamp((S.y + S.H - this.y0) / Math.min(this.h, S.H)); if (p === this.p) return false; this.p = p; const e = 1 - Math.pow(1 - p, 2.2), off = (1 - e) * S.W * .62; this.off = off; const x0 = -(this.tx - S.W / 2) / this.ppm, z0 = (this.h / 2 - this.ty) / this.ppm; this.cam.position.set(x0 - off / this.ppm, this.hc, z0); this.cam.lookAt(this.cam.position.x, 0, z0); this.pl.position.set(this.cam.position.x, 0, z0); this.pl.scale.set(S.W / this.ppm * 1.1, 1, this.h / this.ppm * 1.1);
    this.pl.material.uniforms.uPaint.value.set((24 - this.tx) / this.ppm, (this.h * .085 + 34 - this.ty) / this.ppm, this.pw, this.ph); this.box.style.transform = `translate3d(${off.toFixed(1)}px,0,0)`; return true;
  }
  real(st, c) { st.look(this.cam, this.R, c); st.into(st.rt, c, 2); this.cam.layers.set(0); st.r.render(this.scene, this.cam) }
  comp(st, c, w) { this.c2.u.uQ.value = st.q; this.c2.u.tR.value = st.rt.texture; this.c2.draw(st.r, w) }
}
