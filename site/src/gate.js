// first screen and the belt: one place, one pinned scene
import { THREE, fsq, clamp, comp, textTex, XRAY, BG } from './stage.js'; import { lerp, sm } from './gl.js'; import { LIB, Frame, xmat, VS } from './mat.js'; import { sc, go } from './scroll.js'; import { heroPlace, drawWord } from './hero.js';
export const PITCH = 282, YAW = { nulla: -7, kastel: 5, vitrine: -3.5, grava: 8, parapet: -6, subject: 4 };
const BVS = /* glsl */`varying vec3 vW; void main(){ vec4 w = modelMatrix*vec4(position,1.); vW = w.xyz; gl_Position = projectionMatrix*viewMatrix*w; }`;
const NOISE = /* glsl */`float h21(vec2 p){ p = fract(p*vec2(123.34,456.21)); p += dot(p,p+45.32); return fract(p.x*p.y); } float vno(vec2 p){ vec2 i = floor(p), f = fract(p); f = f*f*(3.-2.*f); return mix(mix(h21(i),h21(i+vec2(1.,0.)),f.x), mix(h21(i+vec2(0.,1.)),h21(i+1.),f.x), f.y); }`;
const BELT = /* glsl */`varying vec3 vW; uniform sampler2D tBelt, tTile, tScr, tPaint; uniform vec4 uPaint; uniform float uN;
${NOISE}
void main(){ vec2 w = vW.xz; float k = clamp(floor(w.x/282.+.5), 0., uN-1.); vec2 f = vec2(w.x-k*282., w.y), g = clamp(f, -139., 139.); if(abs(f.x)<=141.) g.x = f.x; float d = length(f-g); float e = textureLod(tBelt, g/282.+.5, min(log2(1.+d*.35), 4.)).r; e = e*e*3.; e = mix(e, 1.80, 1.-exp(-d*d/(2600.+d*46.)));
  vec3 a = texture2D(tTile, w/38.).xyz, b = texture2D(tTile, w.yx/137.+.3).xyz, s = texture2D(tScr, w/vec2(310.,170.)).xyz, s2 = texture2D(tScr, w/vec2(520.,260.)+.37).xyz;
  float dust = smoothstep(.35,.9,vno(w/vec2(70.,9.))*.6+vno(w/vec2(400.,3.))*.5); float sc = max(s.z, s2.z*.8);
  vec2 nn = ((a.xy-.5)*1.5+(b.xy-.5)*.6)*.62+(s.xy-.5)*.5; float seam = 1.-smoothstep(.5,1.3,abs(w.x-w.y*.32-PSEAM)); 
  vec3 N = normalize(vec3(nn.x, 1., nn.y)), V = normalize(cameraPosition-vW); vec3 base = vec3(.0125,.013,.014)*(1.+(a.z-.3)*.8); base += vec3(.0075)*dust+vec3(.04)*sc*.7; base *= 1.-.7*seam;
  vec2 q = (w-uPaint.xy)/uPaint.zw; if(q.x>0. && q.x<1. && q.y>0. && q.y<1.){ float t = texture2D(tPaint, q).a; float worn = smoothstep(.34,.62, vno(w/vec2(26.,5.))*.55+vno(w/vec2(9.,3.))*.3+a.z*.42-sc*.5); t *= mix(.60, 1., worn); base = mix(base, vec3(.70,.705,.71)*(1.-.12*a.z), t); }
  float r = .56-.10*a.z+.1*dust; float nv = max(dot(N,V),.05); vec3 R = reflect(-V,N); vec2 ab = dfg(r, nv); float so = clamp(e*.13, 0., .24);
  vec3 c = base*e*vec3(1.,.992,.975)+envS(R, r)*(.04*ab.x+ab.y)*so; gl_FragColor = vec4(show(c)+(h21(gl_FragCoord.xy)-.5)/255., 1.); }`.replace('PSEAM', '1003.');
const TRAY = /* glsl */`varying vec3 vW, vN; varying vec2 vUv, vM; varying float vD; uniform sampler2D tLM, tLE, tTile, tScr, tPrint; uniform float uEmpty, uSeed;
${NOISE}
void main(){ vec3 N = normalize(vN), V = normalize(cameraPosition-vW); vec2 w = vec2(vUv.x*242.-121., vUv.y*186.-93.);
  float up = smoothstep(-.02,.06,N.y); vec3 E = mix(texture2D(tLM, vUv).rgb, texture2D(tLE, vUv).rgb, uEmpty); E = E*E*3.; E = mix(vec3(.10), E, up); float e = dot(E, vec3(.333));
  vec3 a = texture2D(tTile, w/29.+uSeed).xyz, s = texture2D(tScr, w/vec2(150.,118.)+uSeed*1.7).xyz, s2 = texture2D(tScr, w.yx/vec2(230.,190.)+uSeed*2.9).xyz; float fl = smoothstep(.97,1.,N.y); float sc = max(s.z, s2.z)*mix(.55, 1., fl);
  float rim = smoothstep(49.,51.8,vW.y); float wear = vno(w/vec2(31.,22.)+uSeed*50.)*.6+vno(w/7.+uSeed*20.)*.4;
  vec3 base = vec3(.262,.272,.292)*(1.+(wear-.5)*.12); base = mix(base, vec3(.42,.43,.45), sc*.42+rim*smoothstep(.45,.8,wear)*.16); base *= 1.-.16*smoothstep(.55,.95,vno(w/vec2(48.,37.)+uSeed*9.))*fl;
  float ink = texture2D(tPrint, clamp((w-vec2(-94.,-66.))/vec2(188.,132.),0.,1.)).a*fl; vec3 g2 = texture2D(tTile, w/17.+uSeed*3.).xyz, g3 = texture2D(tTile, w/6.3+uSeed*5.).xyz; float wr = wear*.62+vno(w/vec2(2.6,2.1)+uSeed*70.)*.20+vno(w/.9+uSeed*30.)*.12+(g2.z-.3)*.42+(g3.z-.3)*.22; ink *= 1.-.86*smoothstep(.655,.775, wr)-.80*sc; ink = clamp(ink, 0., 1.); base = mix(base, vec3(.0135,.014,.0155), ink);
  vec3 n = normalize(N+vec3((a.x-.5)*.34+(s.x-.5)*.35, 0., (a.y-.5)*.34+(s.y-.5)*.35)*(1.-.4*rim)); float r = mix(.40, .30, ink)+.06*a.z+.12*sc; float nv = clamp(dot(n,V),.02,1.); vec2 ab = dfg(r, nv); vec3 R = reflect(-V,n);
  float so = clamp(e*.60,0.,1.); so *= mix(1., so, .35)*mix(.55, .22, ink); vec3 c = base*E*vec3(1.,.996,.985)+envS(R, r)*(.045*ab.x+ab.y)*so; gl_FragColor = vec4(show(c)+(h21(gl_FragCoord.xy)-.5)/255., 1.); }`;
const COMP = /* glsl */`precision highp float; uniform sampler2D tR, tX, tFilm, tMan, tWord; uniform vec4 uO, uFilm; uniform vec2 uCv, uPx; uniform float uQ, uD, uH, uW, uSlot, uYc, uVid, uLine, uShow; uniform vec2 uBand; uniform float uFlip;
${XRAY}
const vec3 INK = vec3(.039,.043,.047);
vec4 man(vec2 p){ vec2 q = (p-uFilm.xy)/uFilm.zw; if(q.x<=0.||q.x>=1.||q.y<=0.||q.y>=1.) return vec4(0.); if(uVid>.5){ vec3 c = texture2D(tFilm, vec2(q.x, min(q.y*.5,.4995))).rgb; float a = texture2D(tFilm, vec2(q.x, max(.5+q.y*.5,.5005))).g; a = clamp((a-.03)/.94,0.,1.); return vec4(c*a, a); } vec4 c = texture2D(tFilm, q); return vec4(c.rgb*c.a, c.a); }
vec3 real(vec2 p, vec2 w){ float t = texture2D(tWord, w).a; vec4 m = man(p); return mix(XBG, INK, t)*(1.-m.a)+m.rgb; }
vec3 scan(vec2 p, vec2 w){ float t = texture2D(tWord, w).a, b = texture2D(tWord, w, 4.5).a; vec2 q = (p-uFilm.xy)/uFilm.zw; vec3 m = q.x>0.&&q.x<1.&&q.y>0.&&q.y<1. ? texture2D(tMan, q).rgb : vec3(1.); vec3 tw = exp(-(t*.34+max(t-b,0.)*.75)*vec3(1.05,.52,.105)); return XBG*m*tw; }
void main(){ vec2 f = gl_FragCoord.xy; vec2 p = vec2((f.x-uO.x)/uD+uO.z, (uO.y-f.y)/uD+uO.w); vec2 uv = f/uCv*uQ; float dy = p.y-uYc; vec3 c;
  if(abs(dy)<uSlot){ if(p.x>uLine) c = XBG*xcol(xsee(tX, uv, uPx)); else c = texture2D(tR, uv).rgb; 
    float dl = abs(p.x-uLine); if(uLine>-1.) c = mix(c, INK, 1.-smoothstep(1.,1.55,dl)); float g = uSlot-abs(dy); float s = (1.-uFlip)*step(p.x,uLine); c *= 1.-s*(.62*exp(-g/7.)+.34*exp(-g/34.)); }
  else { p.y -= sign(dy)*uSlot; vec2 w = vec2(p.x/uW, p.y/uH); bool in1 = abs(p.x-uBand.x)<uBand.y; c = in1 ? scan(p,w) : real(p,w); }
  gl_FragColor = vec4(c, 1.); }`;
export function beltMesh(gl, mats, A, L, n) { const pl = new THREE.Mesh(new THREE.PlaneGeometry(1, 1).rotateX(-Math.PI / 2), new THREE.ShaderMaterial({ vertexShader: BVS, fragmentShader: LIB + BELT, uniforms: { ...L, tBelt: { value: A.belt }, tTile: { value: gl.tile('rubber') }, tScr: { value: mats.scr }, tPaint: { value: gl.black }, uPaint: { value: new THREE.Vector4(-1e5, 0, 1, 1) }, uN: { value: n } } })); pl.frustumCulled = false; return pl }
export function trayMesh(gl, mats, A, L, g, lm, seed) {
  const p = gl.man.tray.parts[0], geo = gl.geometry('tray', p), zc = { value: 0 }, tm = new THREE.ShaderMaterial({ vertexShader: VS, fragmentShader: LIB + TRAY, uniforms: { ...L, ...mats.geo(p), tLM: { value: lm }, tLE: { value: A.tray_empty }, tTile: { value: gl.tile('grain') }, tScr: { value: mats.scr }, tPrint: { value: gl.black }, uEmpty: { value: 0 }, uSeed: { value: seed } } });
  const t = new THREE.Mesh(geo, tm); t.frustumCulled = false; g.add(t); const xt = new THREE.Mesh(geo, xmat('pp', p, zc)); xt.frustumCulled = false; xt.layers.set(1); g.add(xt); return { tm, zc };
}
export class Gate {
  constructor(st, mats, A, data) {
    this.st = st; this.A = A; this.el = document.querySelector('#gate'); this.pin = this.el.querySelector('.pin'); const gl = st.gl; this.L = mats.light('hall'); this.L.uPose.value = 1; this.L.uExp.value = 1.0; this.L.uCon.value = .55; this.line = 1e4; this.band = { x: 0, w: 0, tx: 0, tw: 0 }; this.sweep = -1;
    this.LF = { ...this.L, uEA: { value: .46 } }; const s = this.scene = new THREE.Scene(); this.cam = new THREE.PerspectiveCamera(20, 1, 100, 2400); this.cam.up.set(0, 0, -1);
    const pl = this.pl = beltMesh(gl, mats, A, this.L, 6); s.add(pl);
    this.items = data.map((d, i) => {
      const g = new THREE.Group(); g.position.x = i * PITCH; s.add(g); const { tm, zc } = trayMesh(gl, mats, A, this.L, g, A['tray_' + d.id], i * .173 + .07);
      const f = new Frame(gl, mats, d.id, this.LF, A['map_' + d.id]); f.fold(1); const R = f.m.rest, M = new THREE.Matrix4().set(...R[0], 0, ...R[1], 0, ...R[2], 0, 0, 0, 0, 1), Y = new THREE.Matrix4().makeRotationY(YAW[d.id] * Math.PI / 180); Y.multiply(M); f.root.quaternion.setFromRotationMatrix(Y); f.root.position.set(0, 2.6 - f.m.lo, 0); g.add(f.root);
      return { d, g, f, tm, zc, lab: document.querySelector(`#frames [data-id=${d.id}]`) };
    });
    this.c2 = comp(COMP, { tR: { value: null }, tX: { value: null }, tFilm: { value: A.eyes }, tMan: { value: A.xman }, tWord: { value: gl.black }, uO: { value: new THREE.Vector4() }, uFilm: { value: new THREE.Vector4() }, uCv: { value: new THREE.Vector2() }, uPx: { value: new THREE.Vector2() }, uQ: { value: 1 }, uD: { value: 1 }, uH: { value: 1 }, uW: { value: 1 }, uSlot: { value: 0 }, uYc: { value: 0 }, uVid: { value: 0 }, uLine: { value: 1e4 }, uShow: { value: 0 }, uBand: { value: new THREE.Vector2(0, 0) }, uFlip: { value: 0 } });
    this.film = 'wait';
  }
  layout(S, top) {
    const u = this.c2.u, { W, H, D } = S; this.top = top; this.ppm = W < 820 ? Math.min(W / 274, H * .5 / 186) : Math.min(W / 572, H * .62 / 186); this.k = 2; const step = PITCH * this.ppm / this.k, n = clamp((W / this.ppm - 242 * .5) / PITCH, 1, 2) >= 1.4 ? 4.5 : 5; this.T = { a: 120, b: 290, c: 840, first: 890, step, last: 890 + n * step }; this.len = Math.round(this.T.last + 470); this.el.style.height = H + this.len + 'px'; this.y0 = this.el.getBoundingClientRect().top + scrollY;
    const pl = heroPlace(W, H, top); u.uFilm.value.set(...pl.film); this.eyeY = pl.eye; u.uYc.value = this.eyeY; u.uW.value = W; u.uH.value = H; u.uD.value = D; u.uCv.value.set(this.st.w, this.st.h); u.uPx.value.set(1 / this.st.w, 1 / this.st.h);
    // the wordmark: the head takes the place of the K
    u.tWord.value = textTex(this.st.gl, W, H, D, x => drawWord(x, W, H, D, pl, '#000'), u.tWord.value === this.st.gl.black ? null : u.tWord.value);
    const pm = this.pl.material.uniforms, th = 34 / .729, pt = 'One item per tray.'; pm.tPaint.value = textTex(this.st.gl, 520, 60, Math.min(4096 / 520, D * this.ppm * 1.25), x => { x.font = `700 ${th}px Heros`; x.letterSpacing = '-1px'; x.fillStyle = '#fff'; this.pw = x.measureText(pt).width; x.fillText(pt, 4, 30 + 17) }, pm.tPaint.value === this.st.gl.black ? null : pm.tPaint.value); this.paint = pm.uPaint.value;
    for (const it of this.items) it.tm.uniforms.tPrint.value = textTex(this.st.gl, 188, 132, Math.min(2048 / 188, D * this.ppm * 1.2), x => { x.fillStyle = '#000'; x.font = '700 60px "Heros Cn"'; x.letterSpacing = '-1.6px'; const n = it.d.name, w = x.measureText(n).width, ds = /[gjpqy]/.test(n) ? .215 : .01, sx = 170 / w, sy = Math.min(sx * 1.55, 120 / (60 * (.74 + ds))), all = 60 * (.74 + ds) * sy, y = 66 + all / 2 - 60 * ds * sy; x.save(); x.scale(sx, sy); x.fillText(n, 9 / sx - 1, y / sy); x.restore() }, it.tm.uniforms.tPrint.value === this.st.gl.black ? null : it.tm.uniforms.tPrint.value);
    const c = this.cam, vh = H / this.ppm; this.hc = 800; c.fov = 2 * Math.atan(vh / 2 / this.hc) * 180 / Math.PI; c.aspect = W / H; c.updateProjectionMatrix(); this.s = -1; for (const it of this.items) it.cw = null;
  }
  rect(S) { return { x: 0, y: clamp(S.y, this.y0, this.y0 + this.len), w: S.W, h: S.H } }
  play() { const v = this.A.film; if (this.film !== 'wait') return; this.film = 'on'; v.play().then(() => { if (this.film !== 'on') return; this.c2.u.tFilm.value = this.vt ??= new THREE.VideoTexture(v); this.vt.flipY = false; this.vt.colorSpace = THREE.NoColorSpace; this.vt.generateMipmaps = false; this.ready = false }).catch(() => this.end()) }
  end() { if (this.film === 'end') return; this.film = 'end'; this.c2.u.tFilm.value = this.A.still; this.c2.u.uVid.value = 0; this.st.need = 2; this.sweep = 0; this.vt?.dispose() }
  update(S, vis) {
    const u = this.c2.u, s = clamp(S.y - this.y0, 0, this.len), T = this.T, { W, H } = S; let dirty = false; if (s !== this.s) { this.s = s; dirty = true } this.live = false; if (!vis) return false;
    const v = this.A.film; if (this.film === 'on') { this.live = true; if (v.readyState >= 2 && v.currentTime > 0) { u.uVid.value = 1 } dirty = true; if (v.ended || s > T.c) this.end() }
    // slot at eye level
    const u1 = sm(0, 1, clamp(s / T.a)), u2 = clamp((s - T.b) / (T.c - T.b)), full = Math.max(this.eyeY, H - this.eyeY) + 4, h1 = 71 * Math.min(1.15, H / 827); const slot = u1 * h1 + (u2 * u2 * (3 - 2 * u2)) * (full - h1); u.uSlot.value = slot; this.slot = slot; u.uFlip.value = u2;
    // scanner over the portrait
    const B = this.band, bw = Math.min(W * .135, 215); if (this.sweep >= 0) { this.sweep += S.dt / 2.3; const q = this.sweep; B.tx = lerp(W + bw, W * .5, sm(0, 1, clamp(q))); B.x = B.tx; B.tw = bw; if (q >= 1 || S.over && q > .1) { this.sweep = -1; this.rested = !S.over } dirty = true } else if (S.over && !S.touch) { B.tx = S.mx; B.tw = bw; this.rested = false } else if (!this.rested) B.tw = 0;
    if (this.film !== 'end') B.tw = 0; if (slot > 8) B.tw = 0; const e = 1 - Math.exp(-S.dt * 15), x = B.x, w = B.w; if (B.w < 1) B.x = B.tx; B.x += (B.tx - B.x) * e; B.w += (B.tw - B.w) * (1 - Math.exp(-S.dt * 11)); if (Math.abs(B.x - x) + Math.abs(B.w - w) > .06) dirty = true; else { B.x = B.tx; B.w = B.tw } u.uBand.value.set(B.x, B.w < .5 ? -1 : B.w);
    // belt travel, line of the scanner
    const cx = (Math.min(s, T.last) - T.first) * this.k / this.ppm; this.cam.position.set(cx, this.hc, (H / 2 - this.eyeY) / this.ppm * (1 - sm(0, 1, u2))); this.cam.lookAt(cx, 0, this.cam.position.z); this.pl.position.x = cx; this.pl.position.z = this.cam.position.z; this.pl.scale.set(W / this.ppm * 1.1, 1, H / this.ppm * 1.1);
    const inn = sm(T.c - 230, T.first + 20, s), all = sm(T.last - T.step * .6, T.last + 60, s), out = sm(T.last + 150, T.last + 450, s); let L = lerp(lerp(W + 30, W * .5, inn), W + 30, all); if (S.over && !S.touch && s > T.c - 60 && out < .02 && !this.drag) L = lerp(L, clamp(S.mx, 0, W), sm(T.c - 60, T.first, s)); L = lerp(L, -40, out); const tl = L; if (this.line > 9e3) this.line = L; const pl = this.line; this.line += (tl - this.line) * (1 - Math.exp(-S.dt * (out > 0 || inn < 1 ? 26 : 13))); if (Math.abs(this.line - pl) > .05) dirty = true; else this.line = tl; u.uLine.value = this.line;
    this.paint.set(((T.a + 95) - T.first) * this.k / this.ppm - this.pw / 2, -34, 520, 60);
    if (dirty) this.labels(S); return dirty;
  }
  labels(S) {
    const z = this.hc / (this.hc - 50), w = 242 * this.ppm * z, y = S.H / 2 - this.cam.position.z * this.ppm + (93 * z + 5) * this.ppm, show = this.s > this.T.b && this.eyeY + this.slot > y + 36; for (const it of this.items) {
      const x = S.W / 2 + (it.g.position.x - this.cam.position.x) * this.ppm * z, on = show && x > -500 && x < S.W + 500; if (it.on !== on) { it.on = on; it.lab.style.display = on ? 'block' : 'none' } if (!on) continue;
      it.lab.style.transform = `translate3d(${(x - w / 2).toFixed(1)}px,${y.toFixed(1)}px,0)`; it.cols ??= [...it.lab.querySelectorAll('.c')]; it.cw ??= it.cols.map(c => c.offsetWidth); it.cols.forEach((c, i) => { const cx = i ? x + w / 2 - it.cw[i] / 2 : x - w / 2 + it.cw[i] / 2, sd = cx > this.line ? '1' : '0'; if (c.dataset.side !== sd) c.dataset.side = sd })
    }
  }
  real(st, c) { if (this.slot < .5) return; const L = c.x + (this.line - c.ox) * st.S.D; st.look(this.cam, this.R, c); st.into(st.rt, c); if (!st.sub(st.rt, c, c.x, L + 2)) return; this.near(); this.cam.layers.set(0); st.r.clear(false, true, false); st.r.render(this.scene, this.cam) }
  xray(st, c) { if (this.slot < .5) return; const L = c.x + (this.line - c.ox) * st.S.D; st.look(this.cam, this.R, c); st.into(st.xr, c); if (!st.sub(st.xr, c, L - 3, 1e6)) return; st.r.setClearColor(0, 0); st.r.clear(true, false, false); this.cam.layers.set(1); for (const it of this.items) { if (!it.g.visible) continue; it.f.eye(this.cam); it.zc.value = this.hc - 20 } st.r.render(this.scene, this.cam) }
  near() { const w = this.st.S.W / this.ppm / 2 + 150; for (const it of this.items) it.g.visible = Math.abs(it.g.position.x - this.cam.position.x) < w }
  comp(st, c, w) { const u = this.c2.u; u.uQ.value = st.q; u.tR.value = st.rt.texture; u.tX.value = st.xr.texture; u.uO.value.set(c.x, c.y + c.h, c.ox, c.oy); this.c2.draw(st.r, w) }
  /* where a frame lies on the screen, for the close-up that takes it from there */
  from(it) { if (!it || this.slot < 200) return null; const h = 2.6 - it.f.m.lo, z = this.hc / (this.hc - h), W = this.st.S.W, H = this.st.S.H; it.f.root.visible = false; it.tm.uniforms.uEmpty.value = 1; this.st.need = 2; return { at: () => ({ x: W / 2 + (it.g.position.x - this.cam.position.x) * this.ppm * z, y: H / 2 - this.lift(), ppm: this.ppm * z, q: it.f.root.quaternion }), back: () => { it.f.root.visible = true; it.tm.uniforms.uEmpty.value = 0; this.st.need = 2 } } }
  lift() { return Math.max(0, this.st.S.y - this.y0 - this.len) }   // how far the scene has already gone up
  hit(x, y) { if (this.slot < 200) return null; y += this.lift(); for (const it of this.items) { const px = this.st.S.W / 2 + (it.g.position.x - this.cam.position.x) * this.ppm; if (Math.abs(x - px) < 121 * this.ppm && Math.abs(y - this.st.S.H / 2) < 93 * this.ppm) return it } return null }
}
