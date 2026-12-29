// development page: same markup, files read from the folder
import fs from 'fs'; import { build } from './node_modules/esbuild/lib/main.js';
const N = '/home/claude/work/build/node_modules/'; const r = await build({ entryPoints: ['/home/claude/work/site/src/main.js'], bundle: true, write: false, format: 'iife', logLevel: 'warning', alias: { three: N + 'three', meshoptimizer: N + 'meshoptimizer' } });
const bt = (await build({ entryPoints: ['/home/claude/work/site/src/boot.js'], bundle: true, write: false, format: 'iife' })).outputFiles[0].text;
let css = fs.readFileSync('/home/claude/work/site/style.css', 'utf8'); for (const f of ['hr', 'hb', 'hc']) css = css.replace('FONT_' + f, `../fonts/${f}.woff2`); let h = fs.readFileSync('/home/claude/work/site/page.html', 'utf8');
fs.writeFileSync('/home/claude/work/site/app.js', r.outputFiles[0].text); h = h.replace('/*CSS*/', () => css).replace('/*BOOT*/', () => bt).replace('<script>/*JS*/</script>', `<script>window.MANUAL=/manual/.test(location.search);window.DEVDIR={eyes:'../media/eyes.webp',still:'../media/still.webp'}</script><script src="app.js"></script>`); fs.writeFileSync('/home/claude/work/site/dev.html', h);
