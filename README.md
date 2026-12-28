# Obskura, rebuild

One HTML file with everything inside. The idea is in IDEA.md.

- `site/` page, styles and scripts. `site/src/main.js` starts everything; every filmed place on the page is a view (`gate`, `drop`, `film`, `keep`, `fall`, `list`, `end`, `item`, `bagv`)
- `site/src/take.js` opens any picture of a take at once (WebCodecs), `cine.js` puts it on the page: motion between pictures, trail of speed, live emulsion, a lens that leans with the pointer
- `film/` the scenes in Python for Blender, the film development and the encoder
- `geo/` models; `build/pack.mjs` and `build/slim.mjs` turn them into what the x-ray needs
- `tools/` mattes, films, people
- `assets/`, `media/`, `fonts/` what goes into the file

Build: `cd build && npm i && OBS=/path/to/this/folder node make.mjs out.html`
