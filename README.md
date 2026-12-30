# Obra Gris, rebuilt from scratch

`film/` is the one to build: a film that the visitor winds by hand. The branch holds its fourth version: the third one with real substances in place of clean surfaces. The third is in the history (23b28b2), the second too (74bb967). `site/`, `bl/`, `src/` and `tex/` belong to the first one and stay for reference.

## How the picture is made

Frames are counted by a path tracer (Cycles, on the graphics card of a Mac) at points along the camera's way. The page keeps the sets as small meshes and throws every frame back on the walls it was taken of, so the lens moves freely between them. The sun of the hall and of the well, the lamp of 22:00, the air, water, lens and film are worked out live.

**No grain, by construction.** A frame holds light only, on walls of one plain colour: smooth, free of noise, small to pack. Nowhere is chance used: the haze is counted at sixteen fixed depths and averaged, dither is a fixed 8x8 table at the very last step.

**The concrete is photographed.** Free scans of real plaster and concrete are taken apart into marks, stains and relief and put together as one tile (`film/tex/real.py` -> `field.avif`, 650 KB). The page cuts every panel out of another place of it, turned its own way, and adds what a wall has besides: joints with paste of varying width, tie holes, runs under the edges, worn arrises (`skin()` in `shaders.js`). The relief answers to the sun and to the open side separately, so a raking light finds it and a shadow does not (`rel()`). The depth of the big letters stands in full sun behind a dark hall: it is exposed so that its skin can still be seen (`uRv`), and the letters a visitor types are lined with the skin of the wall they are cut into. The passage from the canyon to the well is cast in the same panels as the wall it goes through: the joints run round the corner (`jamb` in `pack3.py`).

**Things in the rooms have substances, not colours** (`film/bl/stuff.py`): oak and walnut from scans, linen with hems and creases, velvet with a nap, rugs and towels strand by strand, clay with lime and damp, enamel, vinyl, latex, card. Pillows are filled and dropped, the blanket and the washing have really fallen (`film/geo/cloths2.py`, `cloths3.py`), the deck chair folds, the hammock is tied to the wall.

**The light of a place that an old frame did not see** is looked for on the side from which the camera has uncovered it, and fades into that of the next frame, so there is no step along an edge (`snap()`).

**A frame travels in two parts**: a calm one with sixteen bits at 160x88 and a sharp one as a picture over it (`frame()` in `pack3.py`, `join()` in `engine.js`).

**Everything green is alive.** Trees, creepers, reeds and bougainvillea are instances with the light of each side of each leaf counted beforehand (`film/bl/bake.py`, `film/geo/plants.py`, `garden.py`), moved by wind and lit by the live sun. A blade is curved, has veins, a thickness of its own light on each side, a reed is one ribbon from the water to its tip. Trees seen only from afar (the garden on the roof) draw every counted leaf as a twig of three or four small ones with four points each, so a crown is as fine as a real one at the same cost (`TWIG` in `engine.js`); leaves are kept a little longer from picture to picture, so a crown is calm while the lens moves.

**An opening shows the next set.** The letter I, the door, the oculus and one window of the house are cut out of the present scene and the next one is drawn through them, so there is one take from the first screen to the address. The pool of the well mirrors its walls already through the door (`geomN()`).

**Nothing empty while it loads.** What has not arrived is never shown as a blank: the film waits on its last frame, a link jumps when its place is ready.

```
film/geo/        the sets and what stands in them, as code: hero.py (hall), slit.py, well.py, court.py, lantern.py (six elevations out of elev.py; lantern_glass.npz says which window has which glass), plants.py, garden.py, grow.py, props.py, props3.py, cloths.py, cloths2.py, cloths3.py, props4.py (everything in the rooms, closer), people.py, walk.py -> *.npz
film/tex/        real.py (the tile of concrete), detail.py (cloth, wood, clay out of scans), prints.py (backs of books, the painted wall)
film/bl/         Blender: fl.py (materials, light, passes), stuff.py (substances), shots.py (sets, cameras, the 24 hours), job.py (one item of the shooting list), slot3.py (the list in slots of ten minutes), bake.py and green.py (light of the leaves), sunwell.py (the sun of the well), paths.py (cameras for the page), cams_out.py (the exact camera of every frame)
film/todo3.json  the shooting list of the sets, todo4.json of the rooms
film/bl/look.py  one room, small and quick, on any machine
film/lab/        looking at frames; take3.sh takes finished ones into final3/; the rooms go to final4/
film/web/src/    the page: story.js (the film as numbers along the scroll), engine.js, shaders.js, main.js (hand, keys, inertia), dom.js, paint.js (text on the building), words.js, type.js (typed word -> openings)
film/web/tools/  pack3.py (frames, meshes, plants -> dev/assets.bin), pool.py, dev_html.py, poster.py (the still of the first moment), strip.py (stills in motion), build.py (-> dist/obra-gris.html), final.py (a visitor's walk through the finished file)
```

## Build

```
cd film/web && npm i esbuild
FW=2560 Q=64 SP=5 python3 tools/pack3.py
npx esbuild src/main.js --bundle --format=esm --outfile=dev/app.js && python3 tools/dev_html.py    # dev page, serve dev/ and open index.html?dev
python3 tools/poster.py && python3 tools/build.py                                                  # dist/obra-gris.html, everything inside
```

Frames, meshes and the finished file are not kept here.
