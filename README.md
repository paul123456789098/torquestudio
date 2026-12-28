# Vera Health, concept site

One page, one self-contained file. The body, the charts, the drawer, the journals and the books are real sheets of paper with their own positions: they slide in their own plane or keep their order, so nothing passes through anything else.

- `npm i && npm run build` puts the finished page into `build/vera.html`
- `src/` page, styles, scenes and the WebGL2 renderer; one file per scene
- `data/` sliced organs, spine, brain, hollow book, modelled book and highlighter
- `tools/slicer.py`, `heart.py`, `lungs.py`, `brain.py`, `spine.py`, `safe.py` cut the shapes into sheets
- `tools/emboss.py` presses the two tablets into paper, `tools/poster.mjs` draws the first picture
- `blender/` book, highlighter and the reference render of the first screen
- `tools/page.mjs` takes screenshots at given places of the page
