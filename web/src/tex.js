import * as T from 'three';
// every picture is stored bottom row first, so nothing is flipped on upload
export async function bitmap(src) { const b = src instanceof Blob ? src : await (await fetch(src)).blob(); return createImageBitmap(b, { colorSpaceConversion: 'none', premultiplyAlpha: 'none' }); }
export function tex(img, o = {}) {
  const t = new T.Texture(img); t.flipY = false; t.premultiplyAlpha = false; t.colorSpace = T.NoColorSpace; t.wrapS = o.ws || o.wrap || T.ClampToEdgeWrapping; t.wrapT = o.wt || o.wrap || T.ClampToEdgeWrapping;
  t.generateMipmaps = o.mip ?? true; t.minFilter = t.generateMipmaps ? T.LinearMipmapLinearFilter : T.LinearFilter; t.magFilter = T.LinearFilter; t.anisotropy = o.an ?? 1; if (o.fmt) t.format = o.fmt; t.needsUpdate = true; return t;
}
