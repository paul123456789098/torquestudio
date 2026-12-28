import { build } from 'esbuild'; import fs from 'fs'; import path from 'path';
const dev = process.argv.includes('--dev'), root = path.dirname(new URL(import.meta.url).pathname), rd = f => fs.readFileSync(path.join(root, f));
const b64 = (f, m) => `data:${m};base64,${rd(f).toString('base64')}`, mime = f => ({ webp: 'image/webp', jpg: 'image/jpeg', png: 'image/png', avif: 'image/avif', glb: 'model/gltf-binary', bin: 'application/octet-stream', json: 'application/json', woff2: 'font/woff2' })[f.split('.').pop()];
const js = await build({ entryPoints: [root + '/src/main.js'], bundle: true, minify: !dev, format: 'iife', target: 'es2022', write: false, legalComments: 'none', loader: { '.glsl': 'text' } });
const list = JSON.parse(rd('assets.json')); const A = {}; for (const [k, f] of Object.entries(list)) if (fs.existsSync(path.join(root, f))) A[k] = b64(f, mime(f));
let html = rd('src/index.html').toString(), css = rd('src/style.css').toString().replace(/url\(([^)]+)\)/g, (m, f) => f.startsWith('data:') || f.startsWith('#') ? m : `url(${b64(f, mime(f))})`);
html = html.replace('/*CSS*/', () => css).replace('/*ASSETS*/', () => 'window.__A=' + JSON.stringify(A)).replace('/*JS*/', () => js.outputFiles[0].text.replace(/<\/script/g, '<\\/script'));
html = html.replace(/src="(assets\/[^"]+)"/g, (m, f) => `src="${b64(f, mime(f))}"`);
fs.mkdirSync(root + '/dist', { recursive: true }); fs.writeFileSync(root + '/dist/index.html', html); console.log('html', (html.length / 1e6).toFixed(2), 'MB', 'js', (js.outputFiles[0].text.length / 1e3 | 0), 'KB');
