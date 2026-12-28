# Obskura, rebuild

One HTML file with everything inside. The idea is in IDEA.md.

- `site/` page, styles and scripts. `site/src/main.js` starts everything; every 3D place on the page is a view (`gate`, `hand`, `film`, `towers`, `list`, `end`, `item`, `bagv`)
- `geo/` models and light in Python for Blender (`frames.py`, `tray.py`, `bag.py`, `env.py`, `bake.py`), `export_raw.py` writes the raw buffers
- `build/pack.mjs` turns raw buffers into `assets/models.*`, `build/dev.mjs` makes a development page, `build/make.mjs` the final file
- `tools/` mattes, films, people, light maps
- `assets/`, `media/`, `fonts/` what goes into the file

Build: `cd build && npm i && OBS=/path/to/this/folder node make.mjs out.html`
