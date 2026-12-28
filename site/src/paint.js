import * as T from 'three';
// Headings are painted on the wall: each line is drawn once into a mask and lit with the plaster.
export class Painter {
  constructor(st) { this.st = st; this.items = []; }
  clear() { for (const i of this.items) { this.st.textS.remove(i.mesh); i.mesh.material.uniforms.uMask.value.dispose(); i.mesh.material.dispose(); i.mesh.geometry.dispose(); } this.items = []; }
  build(top) { // top(box) -> where this section starts on the wall
    this.clear(); const dpr = this.st.dpr, c = document.createElement('canvas'), x = c.getContext('2d', { willReadFrequently: false });
    for (const h of document.querySelectorAll('[data-paint]')) {
      const box = h.closest('.stick') || h.closest('section'), br = box.getBoundingClientRect(), off = top(box), ink = h.dataset.ink || getComputedStyle(h).getPropertyValue('--ink').trim() || '#00303C', ink2 = h.dataset.ink2 || '#FF6B1A';
      for (const l of h.querySelectorAll('.l')) {
        const mk = document.createElement('i'); mk.style.cssText = 'display:inline-block;width:0;height:0'; l.appendChild(mk); const by = mk.getBoundingClientRect().bottom; mk.remove(); const lr = l.getBoundingClientRect(), fs = parseFloat(getComputedStyle(l).fontSize), pad = Math.ceil(fs * .3), W = Math.ceil(lr.width + pad * 2), H = Math.ceil(fs * 1.7), bx = Math.floor(lr.left - pad), yy = Math.floor(by - fs * 1.2);
        const cv = document.createElement('canvas'); cv.width = Math.round(W * dpr); cv.height = Math.round(H * dpr); const g = cv.getContext('2d', { willReadFrequently: true }); g.scale(cv.width / W, cv.height / H); g.fillStyle = '#000'; g.fillRect(0, 0, W, H); g.globalCompositeOperation = 'lighter'; g.textBaseline = 'alphabetic';
        const run = n => { if (n.nodeType === 3) { const s = n.textContent; if (!s.trim()) return; const r = document.createRange(); r.selectNodeContents(n); const q = r.getClientRects(); if (!q.length) return; const cs = getComputedStyle(n.parentNode); g.font = `${cs.fontStyle} ${cs.fontWeight} ${cs.fontSize} ${cs.fontFamily}`; g.letterSpacing = cs.letterSpacing === 'normal' ? '0px' : cs.letterSpacing; g.fontKerning = 'normal'; g.fillStyle = n.parentNode.closest('.o') ? '#ff0' : '#f00'; g.fillText(s.replace(/\s+$/, ''), q[0].left - bx, by - yy); } else n.childNodes.forEach(run); }; l.childNodes.forEach(run);
        const t = new T.CanvasTexture(cv); t.colorSpace = T.NoColorSpace; t.minFilter = T.LinearFilter; t.magFilter = T.LinearFilter; t.generateMipmaps = false; const y0 = yy - br.top + off, m = this.st.textMat(t, ink, ink2, new T.Vector4(bx, y0, W, H), h.dataset.lit ? 1 : h.dataset.roll ? -1 : h.dataset.turn ? -2 : 0); const me = new T.Mesh(new T.PlaneGeometry(1, 1), m); me.frustumCulled = false; this.st.textS.add(me); this.items.push({ mesh: me, y0, y1: y0 + H, el: h });
      }
    }
    void x;
  }
  cull(v, h) { for (const i of this.items) i.mesh.visible = i.y1 > v - 20 && i.y0 < v + h + 20; }
}
