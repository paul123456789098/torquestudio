// a thin layer over WebGL2: programs with their uniforms, targets, textures
const VS = `#version 300 es
precision highp float; uniform vec4 uRect; out vec2 v; void main(){ vec2 p = vec2((gl_VertexID << 1) & 2, gl_VertexID & 2); v = p; gl_Position = vec4(p * 2. - 1., 0., 1.); }`;
export const HEAD = `#version 300 es
precision highp float; precision highp int; precision highp sampler2D; in vec2 v; `;
export class GL {
  constructor(cv) {
    const gl = this.gl = cv.getContext('webgl2', { alpha: false, antialias: false, depth: false, stencil: false, powerPreference: 'high-performance', preserveDrawingBuffer: !!window.__keep, desynchronized: false }); if (!gl) throw new Error('no webgl2');
    this.cf = gl.getExtension('EXT_color_buffer_float') || gl.getExtension('EXT_color_buffer_half_float'); gl.getExtension('OES_texture_float_linear'); this.par = gl.getExtension('KHR_parallel_shader_compile'); this.an = gl.getExtension('EXT_texture_filter_anisotropic'); if (!this.cf) throw new Error('no float targets');
    this.vao = gl.createVertexArray(); gl.bindVertexArray(this.vao); gl.disable(gl.DEPTH_TEST); gl.disable(gl.BLEND); gl.pixelStorei(gl.UNPACK_COLORSPACE_CONVERSION_WEBGL, gl.NONE); gl.pixelStorei(gl.UNPACK_ALIGNMENT, 1); this.max = gl.getParameter(gl.MAX_TEXTURE_SIZE); this.P = new Set(); this.black = this.tex(null, { w: 1, h: 1, data: new Uint8Array([0, 0, 0, 0]) }); this.white = this.tex(null, { w: 1, h: 1, data: new Uint8Array([255, 255, 255, 255]) });
  }
  prog(fs, vs) { const gl = this.gl, mk = (t, s) => { const o = gl.createShader(t); gl.shaderSource(o, s); gl.compileShader(o); return o; }, p = gl.createProgram(), a = mk(gl.VERTEX_SHADER, vs || VS), b = mk(gl.FRAGMENT_SHADER, fs.startsWith('#version') ? fs : HEAD + fs); gl.attachShader(p, a); gl.attachShader(p, b); gl.linkProgram(p); const o = { p, a, b, u: null }; this.P.add(o); return o; }
  ready() { const e = this.par && this.par.COMPLETION_STATUS_KHR; for (const o of this.P) if (!o.u && e && !this.gl.getProgramParameter(o.p, e)) return false; return true; }
  fin(o) { // first use: read the uniforms
    const gl = this.gl; if (!gl.getProgramParameter(o.p, gl.LINK_STATUS)) throw new Error('shader: ' + (gl.getShaderInfoLog(o.a) || '') + (gl.getShaderInfoLog(o.b) || '') + gl.getProgramInfoLog(o.p)); o.u = {}; const n = gl.getProgramParameter(o.p, gl.ACTIVE_UNIFORMS); let t = 0;
    for (let i = 0; i < n; i++) { const a = gl.getActiveUniform(o.p, i), k = a.name.replace(/\[0\]$/, ''), q = { l: gl.getUniformLocation(o.p, a.name), t: a.type, n: a.size }; if (a.type === gl.SAMPLER_2D || a.type === gl.SAMPLER_2D_ARRAY) { q.s = t; t += a.size; } o.u[k] = q; }
  }
  set(o, U) {
    const gl = this.gl; for (const k in U) { const q = o.u[k]; if (!q) continue; const x = U[k]; switch (q.t) {
      case gl.FLOAT: q.n > 1 ? gl.uniform1fv(q.l, x) : gl.uniform1f(q.l, x); break; case gl.FLOAT_VEC2: gl.uniform2fv(q.l, x); break; case gl.FLOAT_VEC3: gl.uniform3fv(q.l, x); break; case gl.FLOAT_VEC4: gl.uniform4fv(q.l, x); break; case gl.FLOAT_MAT3: gl.uniformMatrix3fv(q.l, false, x); break; case gl.FLOAT_MAT4: gl.uniformMatrix4fv(q.l, false, x); break; case gl.INT: case gl.BOOL: gl.uniform1i(q.l, x | 0); break;
      case gl.SAMPLER_2D: case gl.SAMPLER_2D_ARRAY: gl.activeTexture(gl.TEXTURE0 + q.s); gl.bindTexture(q.t === gl.SAMPLER_2D ? gl.TEXTURE_2D : gl.TEXTURE_2D_ARRAY, (x && x.tex) || (x && x.t) || this.black.t); gl.uniform1i(q.l, q.s); break; } }
  }
  to(t) { const gl = this.gl; if (t) { gl.bindFramebuffer(gl.FRAMEBUFFER, t.f); gl.viewport(0, 0, t.w, t.h); } else { gl.bindFramebuffer(gl.FRAMEBUFFER, null); gl.viewport(0, 0, gl.drawingBufferWidth, gl.drawingBufferHeight); } }
  draw(o, U, t, blend, box) { // box: x0, y0, x1, y1 of the target in 0..1, y up
    const gl = this.gl; if (!o.u) this.fin(o); this.to(t); gl.useProgram(o.p); this.set(o, U); if (blend) { gl.enable(gl.BLEND); blend === 'add' ? gl.blendFunc(gl.ONE, gl.ONE) : gl.blendFunc(gl.ONE, gl.ONE_MINUS_SRC_ALPHA); } if (box) { const w = t ? t.w : gl.drawingBufferWidth, h = t ? t.h : gl.drawingBufferHeight, x = Math.max(0, Math.floor(box[0] * w)), y = Math.max(0, Math.floor(box[1] * h)), X = Math.min(w, Math.ceil(box[2] * w)), Y = Math.min(h, Math.ceil(box[3] * h)); if (X <= x || Y <= y) { if (blend) gl.disable(gl.BLEND); return; } gl.enable(gl.SCISSOR_TEST); gl.scissor(x, y, X - x, Y - y); }
    gl.drawArrays(gl.TRIANGLES, 0, 3); if (box) gl.disable(gl.SCISSOR_TEST); if (blend) gl.disable(gl.BLEND);
  }
  clear(t, c = [0, 0, 0, 0]) { this.to(t); this.gl.clearColor(...c); this.gl.clear(this.gl.COLOR_BUFFER_BIT); }
  target(w, h, f = 'RGBA16F', lin = true, mip = false) { const gl = this.gl, t = gl.createTexture(), F = { RGBA16F: [gl.RGBA16F, gl.RGBA, gl.HALF_FLOAT], R11F: [gl.R11F_G11F_B10F, gl.RGB, gl.HALF_FLOAT], RG16F: [gl.RG16F, gl.RG, gl.HALF_FLOAT], R16F: [gl.R16F, gl.RED, gl.HALF_FLOAT], RGBA8: [gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE] }[f]; w = Math.max(1, Math.round(w)); h = Math.max(1, Math.round(h)); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, t); gl.texStorage2D(gl.TEXTURE_2D, mip ? Math.floor(Math.log2(Math.max(w, h))) + 1 : 1, F[0], w, h); this.par2(lin, mip); const b = gl.createFramebuffer(); gl.bindFramebuffer(gl.FRAMEBUFFER, b); gl.framebufferTexture2D(gl.FRAMEBUFFER, gl.COLOR_ATTACHMENT0, gl.TEXTURE_2D, t, 0); gl.clearColor(0, 0, 0, 0); gl.clear(gl.COLOR_BUFFER_BIT); return { t, f: b, w, h }; }
  par2(lin, mip, rep) { const gl = this.gl, T = gl.TEXTURE_2D; gl.texParameteri(T, gl.TEXTURE_MIN_FILTER, mip ? gl.LINEAR_MIPMAP_LINEAR : lin ? gl.LINEAR : gl.NEAREST); gl.texParameteri(T, gl.TEXTURE_MAG_FILTER, lin ? gl.LINEAR : gl.NEAREST); gl.texParameteri(T, gl.TEXTURE_WRAP_S, rep ? gl.REPEAT : gl.CLAMP_TO_EDGE); gl.texParameteri(T, gl.TEXTURE_WRAP_T, rep ? gl.REPEAT : gl.CLAMP_TO_EDGE); }
  mips(t) { const gl = this.gl; gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, t.t); gl.generateMipmap(gl.TEXTURE_2D); }
  tex(src, o = {}) { // picture or numbers -> texture
    const gl = this.gl, t = gl.createTexture(), w = o.w || src.width, h = o.h || src.height; gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, t); const [a, b, c] = o.r16f ? [gl.R16F, gl.RED, gl.FLOAT] : o.r8 ? [gl.R8, gl.RED, gl.UNSIGNED_BYTE] : o.rgba16f ? [gl.RGBA16F, gl.RGBA, gl.FLOAT] : [gl.RGBA8, gl.RGBA, gl.UNSIGNED_BYTE]; gl.pixelStorei(gl.UNPACK_FLIP_Y_WEBGL, false); gl.pixelStorei(gl.UNPACK_PREMULTIPLY_ALPHA_WEBGL, false);
    gl.texStorage2D(gl.TEXTURE_2D, o.mip ? Math.floor(Math.log2(Math.max(w, h))) + 1 : 1, a, w, h); if (o.data) gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, w, h, b, c, o.data); else gl.texSubImage2D(gl.TEXTURE_2D, 0, 0, 0, b, c, src); this.par2(!o.near, o.mip, o.rep); if (o.mip) gl.generateMipmap(gl.TEXTURE_2D); return { t, w, h };
  }
  store(w, h, r8) { const gl = this.gl, t = gl.createTexture(); gl.activeTexture(gl.TEXTURE0); gl.bindTexture(gl.TEXTURE_2D, t); gl.texStorage2D(gl.TEXTURE_2D, 1, r8 ? gl.R8 : gl.RGBA8, w, h); this.par2(true); return { t, w, h }; }
  drop(x) { if (!x) return; if (x.f) this.gl.deleteFramebuffer(x.f); this.gl.deleteTexture(x.t); }
}
// ---- numbers
export const V = { add: (a, b) => [a[0] + b[0], a[1] + b[1], a[2] + b[2]], sub: (a, b) => [a[0] - b[0], a[1] - b[1], a[2] - b[2]], mul: (a, k) => [a[0] * k, a[1] * k, a[2] * k], dot: (a, b) => a[0] * b[0] + a[1] * b[1] + a[2] * b[2], cross: (a, b) => [a[1] * b[2] - a[2] * b[1], a[2] * b[0] - a[0] * b[2], a[0] * b[1] - a[1] * b[0]], len: a => Math.hypot(...a), norm: a => { const l = Math.hypot(...a) || 1; return [a[0] / l, a[1] / l, a[2] / l]; } };
// 3x3 and rigid 4x4 kept as rows; col() turns them round for the shader
export const M = {
  mul3: (a, b) => a.map(r => [0, 1, 2].map(j => r[0] * b[0][j] + r[1] * b[1][j] + r[2] * b[2][j])), t3: a => [0, 1, 2].map(i => [a[0][i], a[1][i], a[2][i]]), v3: (a, v) => a.map(r => r[0] * v[0] + r[1] * v[1] + r[2] * v[2]), rx: a => { const c = Math.cos(a), s = Math.sin(a); return [[1, 0, 0], [0, c, -s], [0, s, c]]; }, ry: a => { const c = Math.cos(a), s = Math.sin(a); return [[c, 0, s], [0, 1, 0], [-s, 0, c]]; }, rz: a => { const c = Math.cos(a), s = Math.sin(a); return [[c, -s, 0], [s, c, 0], [0, 0, 1]]; },
  col3: a => [a[0][0], a[1][0], a[2][0], a[0][1], a[1][1], a[2][1], a[0][2], a[1][2], a[2][2]], euler: (x, y, z) => M.mul3(M.rz(z), M.mul3(M.ry(y), M.rx(x))) };
export const clamp = (x, a = 0, b = 1) => x < a ? a : x > b ? b : x, mix = (a, b, t) => a + (b - a) * t, ss = (a, b, x) => { x = clamp((x - a) / (b - a)); return x * x * (3 - 2 * x); }, lin = (a, b, x) => clamp((x - a) / (b - a));
export class Spring { constructor(x = 0, k = 60, c = 12) { this.x = this.t = x; this.v = 0; this.k = k; this.c = c; } step(dt) { const n = Math.max(1, Math.ceil(dt / .008)), h = dt / n; for (let i = 0; i < n; i++) { this.v += ((this.t - this.x) * this.k - this.v * this.c) * h; this.x += this.v * h; } return this.x; } set(x) { this.x = this.t = x; this.v = 0; } }
