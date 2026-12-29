# Booming Games: concept site

`booming-games.html` is the finished page: one file, no outside requests, opens from disk. It is built from `film/`; the folders listed below belong to the first, real-time 3D version and are kept for reference.

- `src/` page and 3D code (three.js, Lenis, Rapier), `index.html` markup
- `geo/` Python scripts that build every mesh from vector outlines, with baked ambient occlusion
- `dist/` packed meshes, textures, fonts, opening picture
- `tools/pack.mjs` packs meshes, `tools/build.mjs` puts everything into one HTML
