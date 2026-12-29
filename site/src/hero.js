/* one place for the portrait and the word, shared by the first picture and the canvas. vis: height that is surely visible */
/* a phone, or a tablet held upright */
export const slim = (W, H) => W < 820 || W < 1100 && H > W * 1.1;
export function heroPlace(W, H, top, vis = H) {
  if (slim(W, H)) { const hh = Math.min(vis * .215, W * .44), k = Math.max(W * .00162, (vis - top - hh * .62) / 1080 * .985), y0 = top + 8 + hh * .60 - 1080 * k * .042; return { film: [W / 2 - 960 * k, y0, 1920 * k, 1080 * k], eye: y0 + 1080 * k * .3735, word: [top + 8 + hh / 2, hh] } }
  const k = Math.max(W / 1920, (H - top + 30) / 1080), y0 = top - 1080 * k * .042 + Math.min(26, H * .03); return { film: [W / 2 - 960 * k, y0, 1920 * k, 1080 * k], eye: y0 + 1080 * k * .3735 }
}
/* the head takes the place of the K */
export function drawWord(x, W, H, D, p, ink) { x.font = '700 200px "Heros Cn"'; x.letterSpacing = '-4px'; const w = t => x.measureText(t).width, l = w('OBS') + w('K') / 2, r = w('URA') + w('K') / 2, m = Math.max(12, W * .011), sx = Math.min((W / 2 - m) / l, (W / 2 - m) / r), cap = 200 * .718, hh = p.word ? p.word[1] : Math.min(H * .50, cap * sx * 1.62), sy = hh / cap, cy = p.word ? p.word[0] : p.eye + H * .004; x.fillStyle = ink; x.setTransform(D * sx, 0, 0, D * sy, 0, 0); x.fillText('OBSKURA', (W / 2) / sx - l, (cy + hh / 2) / sy) }
