# CloverStone concept, 2026 rebuild: a film you can control

One HTML file. Every picture is path traced (Cycles) with a real lens, then kept as short AV1 reels or as separate layers of light; the page plays them by hand.

- `site/` page source: `page.html`, `style.css`, `src/*.js` (raw WebGL2, no libraries). `tools/build.py --release OUT.html` makes the finished file.
- `film/` the set: geometry, light and cameras. `t3` meadow, `t4b` casting (`vein.py`: fold, ribs and veins cut into the mould), `t5` numbers, `t7b` carved wall, `t8b` long table, `t9` desk and bare slab. `t4d` is the slab under powder, `leaflight.py` the directions of light behind the flat leaf. `caustics.py` traces sunlight through the glass onto the stone, photon by photon, with dispersion and the colour of the glass. `todo/*.json` are the shot lists, `slot.py` takes them in turns on a shared render queue.
- `tools/media.py` the lab: linear light to film response, halation, glow, then AV1 (10 bit) in small groups of frames.

How the page works
- `film.js` the projector. Groups of frames are decoded around the place the visitor has reached (WebCodecs) and kept while there is room.
- The camera move is shot every second step. For any place in between, each point of the picture is found in both neighbours by its distance from the lens (`film/zdolly.py`, small depth maps), so nothing doubles and the move is continuous.
- `between.js`: in the casting shot both the camera and the glass move from frame to frame. The ground of two neighbours is brought together by its homography, the leaf by its own movement on a net (`film/castgeo.py`), then they are mixed; no double picture. When the page stops, the film runs on to a whole frame.
- `carry.js`: the hand over the stone. The slab starts under its own powder (`film/dustf.py`, plate `kdust`): the page sweeps it off, the pointer wipes a trail with ridges, slopes and shadows worked out in the plane of the stone and seen by the same lens. Then a glass leaf is held between the sun and the stone: `film/leaflight.py` knows where every small piece of the leaf sends its ray, a net of 96 000 pieces is laid on the stone for the height of the hand, brightness is again the ratio of areas, each colour with its own refraction. The same light goes over every slab after that.
- First shot: fifteen real focal distances. A depth map tells what is under the hand, a spring turns the ring. The meadow sways by the same depth map, water in the distance never stands still, the sun floods the lens when it comes out between two leaves.
- The shutter is open for 1/48 s: a fast scroll blurs the camera move and the slide along the table.
- Where the film stands still (`kfocus`, `knums`, `kcast`) a plate of 3072 px replaces the frame.
- Slabs (`value`, `services`, `desk`, `contact`): sky and sun are separate linear layers, so a window, moving leaves and the time of day are multiplied into the sun alone and developed with the same film response in the shader.
- The carved wall has nine positions of the sun.
- Words made of light: a transport map (Poisson solve in a worker) moves an even sheet of rays into the letters; brightness is the ratio of areas. The visitor's first name is written the same way.
- Night in the footer is day for night: the first shot, a blue filter, the sun becomes the moon.
- Grain changes 24 times a second; when nothing is touched only that and the leaves move.

Phones (up to 1000 px): the same film in a column, words of pinned shots on their own slab of stone.
Without AV1 decoding a handful of stills from each reel stands in; without WebGL2 the words stay on plain stone.
