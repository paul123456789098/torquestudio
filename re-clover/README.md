# CloverStone concept, 2026 rebuild: a film you can control

One HTML file. Every picture is path traced (Cycles) with a real lens, then kept as short AV1 reels or as separate layers of light; the page plays them by hand.

- `site/` page source: `page.html`, `style.css`, `src/*.js` (raw WebGL2, no libraries). `tools/build.py --release OUT.html` makes the finished file.
- `film/` the set: geometry, light and cameras. `t3` meadow, `t4b` casting, `t5` numbers, `t7b` carved wall, `t8b` long table, `t9` desk and bare slab. `caustics.py` traces sunlight through the glass onto the stone, photon by photon, with dispersion and the colour of the glass. `todo/*.json` are the shot lists, `slot.py` takes them in turns on a shared render queue.
- `tools/media.py` the lab: linear light to film response, halation, glow, then AV1 (10 bit) in small groups of frames.

How the page works
- `film.js` the projector. Groups of frames are decoded around the place the visitor has reached (WebCodecs) and kept while there is room.
- Between two frames of the camera move the plane of the four-leaf clover is aligned, so it never doubles.
- First shot: eight real focal distances. A depth map tells what is under the hand, a spring turns the ring.
- Slabs (`value`, `services`, `desk`, `contact`): sky and sun are separate linear layers, so a window, moving leaves and the time of day are multiplied into the sun alone and developed with the same film response in the shader.
- The carved wall has nine positions of the sun.
- Words made of light: a transport map (Poisson solve in a worker) moves an even sheet of rays into the letters; brightness is the ratio of areas. The visitor's first name is written the same way.
- Night in the footer is day for night: the first shot, a blue filter, the sun becomes the moon.
- Grain changes 24 times a second; when nothing is touched only that and the leaves move.

Phones (up to 1000 px): the same film in a column, words of pinned shots on their own slab of stone.
Without WebGL2 or AV1 decoding the words stay on plain stone.
