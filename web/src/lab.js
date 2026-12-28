// workbench: renders single frames of the wheel for comparison with Cycles and makes the maps seen from above
import * as T from 'three';
import { bitmap, tex, lumachroma, maps } from './tex.js'; import { skins, spare } from './skins.js'; import { GL } from './gl.js';
import { uniforms } from './uni.js';
import { makeWheel, railGeo } from './wheel.js';
import { mat, PARTS } from './shade.js';
const D = '/data/', q = new URLSearchParams(location.search);
const J = u => fetch(D + u).then(r => r.json()), P = async (u, o) => { const r = await fetch(D + 'tex/' + u); if (!r.ok) return null; return tex(await bitmap(await r.blob()), o); };
const R = T.RepeatWrapping;
window.boot = async () => {
  const L = await J('lights.json'), W = await J('wheel.json'), buf = await (await fetch(D + 'wheel.bin')).arrayBuffer(), U = uniforms(L), N = { mip: false, ws: R };
  const cv = document.createElement('canvas'); document.body.append(cv); const G = new GL(cv), rr = G.r, mp = await maps(G, await (await fetch(D + 'tex/maps.bin')).arrayBuffer()), wood = lumachroma(G, await bitmap(D + 'tex/wood_alb.webp'), 1);
  const X = { wood, aux: await P('wood_lean.webp', { wrap: R, an: 8, fmt: T.RedFormat }), Econe: await P('E_cone.png', N), Eapron: await P('E_apron.png', N), Erim: await P('E_rimwood.png', N), Enum: await P('E_num.png', N), Efl: await P('E_floors.png', { mip: false }), Ecl: await P('E_cloth.png', { mip: false }), print: await P('print_live.png', { an: 8 }), back: await P('back.webp', { ws: R, mip: false }) };
  U.uFloor.value.set(.085, .010, .135); U.tN.value = mp.noise; U.tWarp = { value: mp.warp }; U.tWood = { value: wood[0] }; U.tWoC = { value: wood[1] }; U.uTab = { value: new T.Vector4(-.66, 99, .66, -99) }; U.tEnv.value = await P('env.webp', { ws: R }); U.tEnvB.value = await P('envb.png', { ws: R }); U.tTR.value = await P('turret.png', { mip: false }); U.tTop.value = await P('top.webp', {}); U.tStat.value = await P('stat.webp', { mip: false }); U.tGround.value = await P('ground.webp', {});
  for (const [k, v] of Object.entries(await skins(G, n => fetch(D + n).then(r => r.blob()).then(bitmap), {}, spare(99, 9999, false)))) U[k] = { value: v }; U.uBL = { value: ['key', 'top', 'south'].map(k => { const l = L[k]; return new T.Vector4(...l.p, l.s * l.r * l.r); }) };
  const V = U; const cloth = m => { const o = new T.Mesh(new T.PlaneGeometry(1.32, 3.37), mat(U, PARTS.CLOTH, m ? { MODE: m } : {}, { tPrint: X.print, tEc: X.Ecl, uPrint: new T.Vector4(-.66, -2.75, 0, 1 / 3.37), uEcR: new T.Vector4(-.66, -2.75, 1 / 1.32, 1 / 3.37), uC0: V3('#420c58'), uC1: V3('#5c1677'), uInk: new T.Vector3(.76, .43, .09), uCream: new T.Vector3(1, 1, 1), uOff: new T.Vector2(), uSheet: new T.Vector4(), uSheetOn: 0, uBaked: 1, uOpen: 0, tSheet: null, tInk: null, uCA: Array.from({ length: 24 }, () => new T.Vector4()), uCB: Array.from({ length: 24 }, () => new T.Vector4()), uCN: 0 })); o.geometry.setAttribute('aS', new T.BufferAttribute(new Float32Array(4), 1)); o.position.y = -1.065; return o; };
  const out = (w, h) => { const rt = new T.WebGLRenderTarget(w, h, { samples: 4, type: T.UnsignedByteType }); return rt; };
  const png = (rt, w, h) => { const a = new Uint8Array(w * h * 4); rr.readRenderTargetPixels(rt, 0, 0, w, h, a); const c = new OffscreenCanvas(w, h), g = c.getContext('2d'), im = g.createImageData(w, h); im.data.set(a); g.putImageData(im, 0, 0); return c.convertToBlob({ type: 'image/png' }).then(b => new Promise(r => { const f = new FileReader(); f.onload = () => r(f.result); f.readAsDataURL(b); })); };
  // maps from above: size in mm, mode as in shade.js. rows come out bottom first, as everything else is stored
  window.top_ = async (px, mm, mode, parts) => { const w = makeWheel(U, X, W, buf, mode); w.ball.visible = false; w.root.traverse(o => { if (o.isMesh && parts && !parts.includes(o.name)) o.visible = false; }); const s = new T.Scene(); s.add(w.root); const h = mm / 2000, c = new T.OrthographicCamera(-h, h, h, -h, .01, 2); c.up.set(0, 1, 0); c.position.set(0, 0, 1); c.lookAt(0, 0, 0); U.uBall.value.w = 0; const rt = out(px, px); rr.setRenderTarget(rt); rr.setClearColor(0, 1); rr.clear(); rr.render(s, c); return png(rt, px, px); };
  window.ground_ = async (w, h, x0, y0, x1, y1) => { const s = new T.Scene(); s.add(cloth(3)); const c = new T.OrthographicCamera(x0, x1, y1, y0, .01, 3); c.position.set(0, 0, 1); c.up.set(0, 1, 0); c.lookAt(0, 0, 0); const rt = out(w, h); rr.setRenderTarget(rt); rr.setClearColor(0, 0); rr.clear(); rr.render(s, c); return png(rt, w, h); };
  let S;
  window.shot = async (w, h, cam, ball, rot, opt = {}) => {
    if (!S) { S = new T.Scene(); const wh = makeWheel(U, X, W, buf); S.add(wh.root); S.w = wh; S.add(cloth(0)); const rail = new T.Mesh(railGeo(.66, .62, -2.75, .30), mat(U, PARTS.LEATHER, { HAS_U: 1, HAS_T: 1 }, {}, { side: T.DoubleSide })); rail.frustumCulled = false; S.add(rail); const sky = new T.Mesh(new T.SphereGeometry(20, 32, 16), mat(U, PARTS.SKY, {}, { tBack: X.back, uEye: new T.Vector3(0, -1.9285, .8292), uDim: .8, uBl: 0 }, { side: T.BackSide })); sky.geometry.setAttribute('aS', new T.BufferAttribute(new Float32Array(sky.geometry.attributes.position.count), 1)); S.add(sky); console.log('tris', wh.tris); }
    const c = new T.PerspectiveCamera(2 * Math.atan(18 / cam.f / (w / h)) * 180 / Math.PI, w / h, .02, 60); c.up.set(0, 0, 1); c.position.set(...cam.p); c.lookAt(...cam.t); c.updateMatrixWorld(); U.uCam.value.copy(c.position); U.uRot.value = rot; S.w.rot.rotation.z = rot; S.w.ball.position.set(...ball); U.uBall.value.set(...ball, .0105);
    S.traverse(o => { if (o.isMesh) o.visible = !opt.only || opt.only.includes(o.name); });
    const rt = out(w, h); rr.setRenderTarget(rt); rr.setClearColor(0, 1); rr.clear(); const t = performance.now(); rr.render(S, c); const u = await png(rt, w, h); console.log('ms', performance.now() - t, rr.info.programs.length); return u;
  };
  return true;
};
function V3(h) { const c = [1, 3, 5].map(i => parseInt(h.slice(i, i + 2), 16) / 255).map(x => x <= .04045 ? x / 12.92 : ((x + .055) / 1.055) ** 2.4); return new T.Vector3(...c); }
