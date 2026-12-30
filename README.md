# Obra Gris, rebuilt three times

`film/` is the one to build: a film that the visitor winds by hand. The branch holds its third version; the second is in the history (up to 74bb967). `site/`, `bl/`, `src/` and `tex/` belong to the first one and stay for reference.

## How the picture is made

Frames are counted by a path tracer (Cycles, on the graphics card of a Mac) at points along the camera's way. The page keeps the sets as small meshes and throws every frame back on the walls it was taken of, so the lens moves freely between them. The sun of the hall and of the well, the lamp of 22:00, the air, water, lens and film are worked out live.

**No grain, by construction.** A frame holds light only, on walls of one plain colour: smooth, free of noise, small to pack. Joints, tie holes and the tone of the concrete are drawn by the page at the sharpness of the screen (`skin()` in `shaders.js`). Nowhere is chance used: the haze is counted at sixteen fixed depths and averaged, dither is a fixed 8x8 table at the very last step.

**A frame travels in two parts**: a calm one with sixteen bits at 160x88 and a sharp one as a picture over it (`frame()` in `pack3.py`, `join()` in `engine.js`).

**Everything green is alive.** Trees, creepers, reeds and bougainvillea are instances with the light of each side of each leaf counted beforehand (`film/bl/bake.py`, `film/geo/plants.py`, `garden.py`), moved by wind and lit by the live sun.

**An opening shows the next set.** The letter I, the door, the oculus and one window of the house are cut out of the present scene and the next one is drawn through them, so there is one take from the first screen to the address.

**Nothing empty while it loads.** What has not arrived is never shown as a blank: the film waits on its last frame, a link jumps when its place is ready.

```
film/geo/        the sets and what stands in them, as code: hero.py (hall), slit.py, well.py, court.py, lantern.py, plants.py, garden.py, grow.py, props.py, props3.py, cloths.py, people.py, walk.py -> *.npz
film/bl/         Blender: fl.py (materials, light, passes), shots.py (sets, cameras, the 24 hours), job.py (one item of the shooting list), slot3.py (the list in slots of ten minutes), bake.py and green.py (light of the leaves), sunwell.py (the sun of the well), paths.py (cameras for the page), cams_out.py (the exact camera of every frame)
film/todo3.json  the shooting list
film/lab/        looking at frames; take3.sh takes finished ones into final3/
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
