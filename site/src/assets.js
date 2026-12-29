// every picture, film and model lies in the page itself; while building they are read from the folder
import { THREE } from './gl.js';
const dir = { models: '../assets/xray.json', bin: '../assets/xray.bin.z', him: '../assets/r_him.bin', face: '../assets/r_face.bin', twin: '../assets/r_twin.bin', t_exit: '../assets/t_exit.bin', t_drop: '../assets/t_drop.bin', t_fall: '../assets/t_fall.bin', t_turn: '../assets/t_turn.bin' };
/* five letters for four bytes: denser than the usual way to write a file as text */
const AB = []; for (let i = 33; i < 127 && AB.length < 85; i++) if (!'"&\'<\\`'.includes(String.fromCharCode(i))) AB.push(i); const T85 = new Uint8Array(128); AB.forEach((c, i) => { T85[c] = i });
const un85 = (t, n) => { const k = t.length / 5 | 0, o = new Uint32Array(k); for (let i = 0, j = 0; i < k; i++, j += 5) o[i] = (((T85[t.charCodeAt(j)] * 85 + T85[t.charCodeAt(j + 1)]) * 85 + T85[t.charCodeAt(j + 2)]) * 85 + T85[t.charCodeAt(j + 3)]) * 85 + T85[t.charCodeAt(j + 4)]; return o.buffer.byteLength === n ? o.buffer : o.buffer.slice(0, n) };
export async function raw(n) {
  const s = document.getElementById('x-' + n); if (s) { const t = s.textContent, k = +s.dataset.n; if (!/^p_/.test(n)) s.remove(); if (k) return un85(t, k);
    const b = atob(t), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return u.buffer }   // the pictures are asked for twice: by the wall and by the product view
  if (window.FILES) { const f = window.FILES[n]; return Array.isArray(f) ? un85(await (await fetch(f[0])).text(), f[1]) : await (await fetch(f)).arrayBuffer() }
  return await (await fetch(dir[n] || (window.DEVDIR?.[n] || /_still$/.test(n) && `../media/${n}.webp` || '../assets/' + n + '.webp'))).arrayBuffer();
}
export const bitmap = async n => { const b = new Blob([await raw(n)], { type: 'image/webp' }); try { return await createImageBitmap(b, { colorSpaceConversion: 'none', premultiplyAlpha: 'none' }) } catch (e) { const i = new Image(); i.src = URL.createObjectURL(b); await i.decode(); return i } };
export function tex(im, o = {}) { const t = new THREE.Texture(im); t.flipY = false; t.colorSpace = THREE.NoColorSpace; t.generateMipmaps = o.mip !== false; t.minFilter = o.mip !== false ? THREE.LinearMipmapLinearFilter : THREE.LinearFilter; t.magFilter = THREE.LinearFilter; t.anisotropy = o.an || 8; if (o.wrap) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.needsUpdate = true; return t }
export const picture = async (n, o) => tex(await bitmap(n), o);
export const inflate = async b => new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer());
const made = {};   // the same picture hangs in the corridor and lies in the product view
export const url = (n, type) => made[n] ??= raw(n).then(b => URL.createObjectURL(new Blob([b], { type })));
