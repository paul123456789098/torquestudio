# Obskura, rebuild

One HTML file with everything inside. The idea is in IDEA.md.

- `site/` page, styles and scripts. `site/src/main.js` starts everything; every filmed place on the page is a view (`gate`, `drop`, `film`, `keep`, `fall`, `list`, `end`, `item`, `bagv`)
- `site/src/take.js` opens any picture of a take at once (WebCodecs), `cine.js` puts it on the page: motion between pictures, trail of speed, a lens that leans with the pointer
- `site/src/type.js` the lettering: lines drawn out to their place; `rows.js` the band under a film whose rows press each other flat
- `film/` the scenes in Python for Blender, the film development and the encoder
- `film/hoodpack.py`, `film/endpack.py`, `film/unstain.py`, `film/recolour.py` what is cleaned after the camera: lint, dust, weave and swirls go, letters get lighter
- `site/walk.py` the whole page on one sheet in any size, `site/seams.py` thin lines where scenes meet, `site/dead.py` where scrolling moves nothing, `site/pass.py` with `site/paths/` films a pass; `probe/` a copy of the page that measures its own speed (press F9)
- `geo/` models; `build/pack.mjs` and `build/slim.mjs` turn them into what the x-ray needs
- `tools/` mattes, films, people; `tools/hero/` the film of the first screen
- `assets/`, `media/`, `fonts/` what goes into the file

Build: `cd build && npm i && OBS=/path/to/this/folder node make.mjs out.html`
