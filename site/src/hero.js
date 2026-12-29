/* one place for the portrait and for the words on the wall behind it, shared by the first picture and the canvas. vis: height that is surely visible */
import { gauge, ink } from './type.js';
/* a phone, or a tablet held upright */
export const slim = (W, H) => W < 820 || W < 1100 && H > W * 1.1;
/* how much of the picture is free beside him, from its left and from its right edge, by height */
const SH = [[640, 835, 830], [720, 791, 775], [760, 735, 710], [800, 655, 616], [840, 554, 527], [880, 497, 476], [920, 459, 444], [960, 435, 421], [1000, 412, 396], [1080, 380, 370]], clamp1 = v => Math.max(640, Math.min(1080, v)), at = (v, r) => { let i = 0; while (i < SH.length - 2 && SH[i + 1][0] < v) i++; const a = SH[i], b = SH[i + 1], t = (v - a[0]) / (b[0] - a[0]); return a[1 + r] + (b[1 + r] - a[1 + r]) * t };
const LEFT = 'PLEASE REMOVE', RIGHT = 'YOUR EYEWEAR';
export function heroPlace(W, H, top, vis = H) {
  if (slim(W, H)) {
    const m = 20, w = W - m * 2, a = w / gauge(LEFT).w * 1.3, b = w / gauge(RIGHT).w * 1.3, fs = Math.max(16, Math.min(24, W * .043)), pad = Math.round(W * .05), ph = pad + a + 9 + b + 15 + fs * 1.2 + pad, py = vis - ph, hh = Math.min(vis * .215, W * .44), k = Math.max(W * .00162, (py + 40 - top - hh * .62) / 1080 * 1.06), y0 = top + 8 + hh * .60 - 1080 * k * .042;
    return { film: [W / 2 - 960 * k, y0, 1920 * k, 1080 * k], word: [top + 8, hh], plate: [py, a, b, fs, m, w, pad] };
  }
  const k = Math.max(W / 1920, (H - top + 30) / 1080), y0 = top - 1080 * k * .042 + Math.min(26, H * .03), fs = Math.max(18, Math.min(27, W * .0148)), yi = vis - 24 - fs * 2.44, f0 = W / 2 - 960 * k, yb = yi - H * .029, /* the words end where his shoulders begin */ v = clamp1((yb - y0) / k), fw = Math.min(W / 2 - 360 * k - 44, f0 + at(v, 0) * k - 42, W - f0 - (1920 - at(v, 1)) * k - 42), fh = Math.min(Math.max(46, Math.min(100, H * .088)), fw / 4.9), fy = yb - fh, wt = top + (H - top) * .13, wb = fy - H * .032;
  return { film: [W / 2 - 960 * k, y0, 1920 * k, 1080 * k], word: [wt, wb - wt], flank: [fy, fh, fw], info: [yi, fs, W - f0 - (1920 - at(clamp1((vis - y0) / k), 1)) * k - 40] };
}
/* on the wall: the name with the head in the place of its K, and the order he is given */
export function drawWall(x, W, H, D, p, col) {
  x.font = '700 200px "Heros Cn"'; x.letterSpacing = '-4px'; const w = t => x.measureText(t).width, l = w('OBS') + w('K') / 2, r = w('URA') + w('K') / 2, m = Math.max(12, W * .011), sx = Math.min((W / 2 - m) / l, (W / 2 - m) / r), cap = 200 * .718, sy = p.word[1] / cap; x.fillStyle = col; x.setTransform(D * sx, 0, 0, D * sy, 0, 0); x.fillText('OBSKURA', (W / 2) / sx - l, (p.word[0] + p.word[1]) / sy); x.letterSpacing = '0px';
  if (!p.flank) return; const [fy, fh, fw] = p.flank, [yi, fs, free] = p.info; ink(x, LEFT, 24, fy, fw, fh, D); ink(x, RIGHT, W - 24 - fw, fy, fw, fh, D); x.setTransform(D, 0, 0, D, 0, 0); x.letterSpacing = (-.012 * fs) + 'px'; const T = (s, X, n, b) => { x.font = `${b ? 700 : 400} ${fs}px Heros`; x.fillText(s, X, yi + fs * (.93 + n * 1.22)) }; T('Drop 04,', 24, 0, 1); T('autumn 2026.', 24, 1, 1); x.font = `400 ${fs}px Heros`; let a = 'Six frames, 640 pairs, made', b = 'until the batch runs out.'; if (x.measureText(a).width > free) { a = 'Six frames,'; b = '640 pairs.' } const X = W - 24 - x.measureText(a).width; T(a, X, 0); T(b, X, 1); x.letterSpacing = '0px';
}
/* on a narrow screen the order stands in front of him, on a plate of its own */
export function drawFront(x, W, H, D, p, plate, col) {
  if (!p.plate) return; const [y, a, b, fs, m, w, pad] = p.plate; x.setTransform(D, 0, 0, D, 0, 0); x.fillStyle = plate; x.fillRect(0, y, W, H - y + 4); x.fillStyle = col; ink(x, LEFT, m, y + pad, w, a, D); ink(x, RIGHT, m, y + pad + a + 9, w, b, D); x.setTransform(D, 0, 0, D, 0, 0); x.font = `400 ${fs}px Heros`; x.letterSpacing = (-.012 * fs) + 'px'; x.fillText('Drop 04. Six frames, 640 pairs.', m, y + pad + a + 9 + b + 15 + fs * .92); x.letterSpacing = '0px';
}
