// The movement by night. A lamp goes over it on a rail, and the hand holds the lamp.
import { clamp, lerp, path } from './move.js'; import { cover, Head } from './film.js'; import { $, buzz } from './util.js';
const P0 = [['index', 'Index Ventures', 'Venture capital firm'], ['nea', 'NEA', 'Venture capital firm'], ['revolut', 'Nikolay Storonsky', 'CEO - Revolut'], ['blackstone', 'Lionel Assant', 'Global Co-CIO - Blackstone'], ['wise', 'Harsh Sinha', 'CTO - Wise'], ['alan', 'Jean-Charles Samuelian-Werve', 'CEO - Alan'], ['pennylane', 'Arthur Waller', 'CEO - Pennylane'], ['kyriba', 'Jean-Luc Robert', 'Founder - Kyriba']];
const A = 827 / 1512, N = 53, AT = [.22, .30, .37, .45, .53, .62, .75, .87], X2T = path([[.226, 0], [.384, .14], [.513, .28], [.633, .40], [.736, .52], [.808, .64], [.846, .76], [.927, .88], [1.079, 1]]);
export function back(X) {
  const { S, F, L, hands } = X, H = new Head(0, 7); let P = null, on = false, ty = 0, act = -1, pick = -1, lx = 0, hx = -1, tour = 0; const bl = $('#bl'), tag = $('#tag'), ti = $('#tagi'), tn = $('#tagn'), tr = $('#tagr');
  const B = P0.map((p, i) => { const b = document.createElement('button'); b.type = 'button'; b.setAttribute('aria-label', p[1]); b.innerHTML = `<img src="${$('#bk-' + p[0]).src}" alt="">`; bl.appendChild(b); b.addEventListener('click', () => { pick = i; tour = 99; hx = hands.x; buzz(); X.wake(); }); return b; });
  const set = i => { if (i === act) return; act = i; B.forEach((b, k) => b.classList.toggle('on', k === i)); ti.src = $('#bk-' + P0[i][0]).src; tn.textContent = P0[i][1]; tr.textContent = P0[i][2]; tag.classList.remove('go'); void tag.offsetWidth; tag.classList.add('go'); };
  const zone = hands.add({ hit: (x, y) => { if (!on) return false; const u = (x - P.x) / P.w, w = (y - ty - P.y) / P.h; return u > .24 && w > .24 && w < 1; }, down: () => { pick = -1; tour = 99; }, move: () => { pick = -1; }, up: () => {} });
  return {
    layout() { const y = scrollY, r = $('#back').getBoundingClientRect(); L.back = { top: r.top + y, bottom: r.bottom + y }; P = cover(0, 0, L.vw, Math.max(L.vh, r.height), A, .5, .5); if (L.m) { const q = $('#sBack').getBoundingClientRect(), W = L.vw / .66, H = W * A; P = { x: -.30 * W, y: q.bottom - r.top - H, w: W, h: H }; } },
    tick(dt, t, y) {
      const K = L.back, vh = L.vh; on = this.on = K.top - y < vh && K.bottom - y > 0; if (!on) return false; ty = L.m ? K.top - y : Math.max(0, K.top - y); const u = clamp((y - (K.top - vh * .75)) / (vh * 1.45)); if (Math.abs(y - lx) > 1) { if (!L.m) { pick = -1; hx = hands.x; } } lx = y;
      let g = lerp(AT[0] - .06, AT[7] + .04, u); if (L.m) { if (!tour && K.top - y < vh * .5) tour = 1e-3; if (tour && tour < 99) { tour += dt; g = lerp(AT[0] - .06, AT[7], clamp(tour / 6.5)); if (tour > 6.5) { tour = 99; pick = 0; } } }
      // the hand takes the lamp as soon as it moves over the picture
      if (hands.x > -1e3 && zone.hit(hands.x, hands.y) && (Math.abs(hands.x - hx) > 3 || hands.a === zone)) { hx = -1e9; pick = -1; } if (hx === -1e9 && hands.x > -1e3 && zone.hit(hands.x, hands.y)) g = X2T((hands.x - P.x) / P.w); if (pick >= 0) g = AT[pick];
      H.t = g * N; const b = H.step(dt); let i = 0, d = 9; AT.forEach((q, k) => { const e = Math.abs(q - H.x / N); if (e < d) { d = e; i = k; } }); set(i); return b || (L.m && tour > 0 && tour < 99);
    },
    draw(y) { const K = L.back, p = { ...P, y: P.y + ty }, R = F.reel('night'); S.clip(K.top - y, L.m ? p.y + p.h : Math.min(L.vh, K.bottom - y)); const f = R && (R.hold(H.x), R.at(H.x)); if (!f) S.drawStill(F.still('night'), p, { up: L.m ? Math.max(0, P.y) : 0 }); else S.drawFilm(f, p, { grain: .034, up: L.m ? Math.max(0, P.y) : 0 }); }
  };
}
