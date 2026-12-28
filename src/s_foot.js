// The name, struck in steel at the bottom of the page. The light follows the hand.
import * as THREE from 'three'; import { Sprite, Spring, clamp, lerp, deg } from './engine.js'; import { $ } from './util.js';
export function foot(X) {
  const { E, L, hands } = X; const spot = new THREE.Vector4(-3, -1.4, 1.2, 0); const s = E.add(new Sprite({ margin: 5.72, ax: 1, ay: .32, dist: 26, lift: .0, depth: 5, z: 4, visible: false, maxAcc: 20, light: { env: 'main', eye: .5, spot, expo: .74 } })); const g = new THREE.Group(); g.rotation.x = Math.PI / 2; s.scene.add(g); for (const k in X.props) if (X.props[k].group === 'word') { const h = { ...X.props[k], mat: 'wordS' }; g.add(new THREE.Mesh(h.geometry, X.mat(h))); }
  const px = new Spring(-3, 40), pz = new Spring(.8, 40), ry = new Spring(0, 30), rx = new Spring(0, 30);
  return {
    sprites: [s],
    layout() { const r = $('#mark').getBoundingClientRect(), y = scrollY; L.mark = { l: r.left, w: r.width, top: r.top + y, h: r.height }; },
    tick(dt, t, y) {
      const { vh, vw } = L, M = L.mark; const top = M.top - y, vis = L.m ? L.near(top, top + M.h) : top < vh * 1.02 && top + M.h > 0; s.visible = vis; if (!vis) return false; s.R = M.w / 10.8; s.x = M.l + M.w / 2; s.y = top + M.h / 2;
      const near = hands.x > -1e3 && s.on; const q = clamp((vh - top) / (vh * .9)); px.t = near ? clamp((hands.x - s.x) / s.R, -5.6, 5.6) : lerp(-5, 5, q); pz.t = near ? clamp((s.y - hands.y) / s.R, -2, 2.2) : .9; ry.t = near ? clamp((hands.x - s.x) / vw, -.5, .5) * .30 : lerp(-.10, .10, q); rx.t = near ? clamp((hands.y - s.y) / vh, -.8, .8) * .11 : 0; const b = [px, pz, ry, rx].map(e => e.step(dt)).some(Boolean); spot.set(px.x, -1.1, pz.x, 1.5); if (b || s.n === 0) { g.rotation.z = 0; s.scene.rotation.set(rx.x, 0, ry.x); s.touch(); } return b;
    }
  };
}
