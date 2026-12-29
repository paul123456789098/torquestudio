# Formula Spin, sources of the page

One idea: the reels of the slot are three racing slicks on one axle, and the page is a film you can hold in your hands. Every set is path traced in Cycles once for every lamp on it; the browser adds the lamps up, so light, focus, camera and the moving parts stay live.

## cine/ is the page

- `npm i`, then `node build.mjs --prod` writes `dist.html`, one file with everything inside. `node build.mjs` writes `page.html` for work on a local server.
- `src/main.js` runs the stages, `src/shots/` has one file per shot: `grid` (the start), `still` (four things on the wet lane), `lane` (asphalt from above, printed words, scratch cards), `wheel` (pit stop and brake), `board` (shutter with news), `contact` and `contactm` (last shot on desktop and on the phone).
- `src/reel.js` draws the live tyres, `src/layer.js` and `src/plates.js` add the lamps up, `src/post.js` is glow, print curve and grain.
- `assets/` holds what the page packs: grey pictures per lamp, atlases of the turning parts, game covers, the font.
- Hooks for checks: `?bench` walks through every shot and leaves graphics times and errors in the title, `?still=<vh>` draws one still frame.

## film/ makes the pictures

- `film.py`, `hero.py`, `set2.py`, `ground.py` build the sets, `shot_*.py` film them (Blender 5.1, Cycles, light groups, OpenEXR).
- `pack_*.py` turn the raw frames into the files in `cine/assets/`.

## older parts

`site/` is the first version of the page with live geometry. `geometry/`, `textures/`, `symbols/`, `blender/` are the scripts that made its models, maps and baked light; the film uses the same models.
