# Causa Prima, rebuild: The Crossing
One stone disc rolls from our shore to theirs. `node build.mjs` writes one self-contained `dist/causa-prima.html`.
- `src/story.js` choreography in numbers, `src/world.js` bodies and weather, `src/engine.js` + `src/glsl.js` renderer, `src/touch.js` hands, `src/ui.js` document side
- `tools/geo` stones as distance fields (`make.py`), `pack.py` + `pack.mjs` pack them into `assets/geo.bin`
- `tools/tex` tileable stone, timber, gold and sea textures; `cloud.c` renders the sky (volume, light from both sides)
- `tools/blend` the two coasts and reference frames for Blender 5.2, `plate.py` turns them into plates
