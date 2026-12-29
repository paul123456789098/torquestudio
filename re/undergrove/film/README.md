# Undergrove, the film version

The page is one path-traced film. Scroll is its clock, the hand moves the light, the water, the can and what grows.

- `set/` the sets and shots for Blender (Cycles). `takes.py` renders any shot, `SHOT=t1 W=1920 SPP=20 python takes.py`. With `PLAN=1` it follows `plan.json`: moments between the marks, closer together where more goes past the lens. `slot.py` works down `todo.txt` in one turn of the graphics card; `cams.py` writes the cameras without rendering. What lies beside the five cans is modelled by `goods.py` (plain python: numpy, scipy, scikit-image, OpenCV) and leaves `goods_q.npz` and the pictures of birch bark; `drop.py` lets it all fall with real physics and leaves `laid.npz`, the places where things came to rest. Run both once before the first render of the row.
- `grade/` lens, film stock and print (`grade.py`, `comp.py`), denoising of separate lamps (`dn.py`), motion between frames (`pack.py`), and the reel for the page (`bundle.py`). `cook.py` works out grades and motion as frames land. After `bundle.py`, `lids.py` gives the emerald lids of the case the lacquer of their label; `swap.py` exchanges single pictures in the finished reel.
- `page/`, `js/` the page: `film.js` plays the reel at any moment in time, `sets.js` relights three of the sets live, `live.js` draws dew, dust and fireflies through the same lens, `page.js` ties scroll to time and words to places in the set.
- `build.mjs` puts everything into one html file. `first.py` takes the opening picture as a small still, which stands in while the film is being opened.

Shots follow each other without black: the lens goes down through the ground into the cave, a waterline climbs the glass, the brew spreads in the water like ink, light fades into light. Which way it goes is the `mode` in `page.js`, how it looks is `MIX` in `main.js`.

The hand moves the lens a little. How far each point slides comes from its distance, spread so softly (`NEAR` in `film.js`) that a thing goes as a whole and what is behind it gives a little round about, so no edge can tear.

The card learns the programs one after the other (`learn` in `gl.js`): until it knows them all, frames are shown as they are, one by one.

How a moment between two frames is made: a point that stands still goes where the camera path says, what moves of its own accord goes where the tracer says, what is out of focus takes the distance under which both frames agree best, and the pool melts from one frame into the next. A small distance map per frame says which of two things a point at a border belongs to. A thing in front of the plane of focus, or a can wherever it stands, is one body and reaches as far as its blurred rim does; that rim lets the background through, which goes its own way. What is soft behind the plane of focus has no edges to keep, so there the two frames melt into each other, each along its own moves. On the page every cell is thrown to where its thing is at that moment, the nearest on top, and the colour is taken from the frames that can see it.
