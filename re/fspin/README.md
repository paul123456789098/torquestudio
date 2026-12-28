# Formula Spin, sources of the page

One idea: the slot's reels are three racing slicks on one axle. `../../IDEA.md` has the short version.

- `site/` is the page. `npm i`, then `node build.mjs --prod` writes `dist.html`, one file with everything inside. `node build.mjs` writes `page.html` for work on a local server.
- `site/assets/` holds what the page packs: meshes, baked light, textures, game covers, fonts.
- `geometry/`, `textures/`, `symbols/`, `blender/` are the scripts that made those files (models, maps, tiles of the reels, light baked in Cycles).
- `site/tools/` packs raw meshes and light into `site/assets/`.
- Hooks for checks: `?dev` opens `window.__v`, `?bench` scrolls the page and writes frame times into the title, `?still=<vh>` draws one still frame.
