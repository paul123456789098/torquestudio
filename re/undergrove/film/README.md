# Undergrove, the film version

The page is one path-traced film. Scroll is its clock, the hand moves the light, the water and what grows.

- `set/` the sets and shots for Blender (Cycles). `takes.py` renders any shot, `SHOT=t1 W=1920 SPP=20 python takes.py`; `slot.py` works down `todo.txt` in one turn of the graphics card; `cams.py` writes the cameras without rendering.
- `grade/` lens, film stock and print (`grade.py`, `comp.py`), denoising of separate lamps (`dn.py`), motion between frames (`pack.py`), and the reel for the page (`bundle.py`).
- `page/`, `js/` the page: `film.js` plays the reel at any moment in time, `sets.js` relights three of the sets live, `live.js` draws dew, dust and fireflies through the same lens, `page.js` ties scroll to time and words to places in the set.
- `build.mjs` puts everything into one html file.
