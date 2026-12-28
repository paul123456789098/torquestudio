// every picture, film and model lies in the page itself; while building they are read from the folder
import { THREE } from './gl.js';
const dir = { models: '../assets/models.json', bin: '../assets/models.bin.z', film: '../media/hero.mp4', face: '../media/face.h264', twin: '../media/twin.h264' };
export async function raw(n) {
  const s = document.getElementById('x-' + n); if (s) { const t = s.textContent; s.remove(); try { return await (await fetch('data:application/octet-stream;base64,' + t)).arrayBuffer() } catch (e) { const b = atob(t), u = new Uint8Array(b.length); for (let i = 0; i < b.length; i++) u[i] = b.charCodeAt(i); return u.buffer } }
  return await (await fetch(dir[n] || (window.DEVDIR?.[n] || '../assets/' + n + '.webp'))).arrayBuffer();
}
export const bitmap = async n => { const b = new Blob([await raw(n)], { type: 'image/webp' }); try { return await createImageBitmap(b, { colorSpaceConversion: 'none', premultiplyAlpha: 'none' }) } catch (e) { const i = new Image(); i.src = URL.createObjectURL(b); await i.decode(); return i } };
export function tex(im, o = {}) { const t = new THREE.Texture(im); t.flipY = false; t.colorSpace = THREE.NoColorSpace; t.generateMipmaps = o.mip !== false; t.minFilter = o.mip !== false ? THREE.LinearMipmapLinearFilter : THREE.LinearFilter; t.magFilter = THREE.LinearFilter; t.anisotropy = o.an || 8; if (o.wrap) t.wrapS = t.wrapT = THREE.RepeatWrapping; t.needsUpdate = true; return t }
export const picture = async (n, o) => tex(await bitmap(n), o);
export const inflate = async b => new Uint8Array(await new Response(new Blob([b]).stream().pipeThrough(new DecompressionStream('deflate-raw'))).arrayBuffer());
const made = {};   // the same picture hangs in the corridor and lies in the product view
export const url = (n, type) => made[n] ??= raw(n).then(b => URL.createObjectURL(new Blob([b], { type })));
