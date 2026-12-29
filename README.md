# Obra Gris, rebuilt twice

`film/` is the second version, the one to build: a film that the visitor winds by hand. `site/`, `bl/`, `src/` and `tex/` belong to the first one and stay for reference.

## How the picture is made

Frames are counted by a path tracer (Cycles) at points along the camera's way. The page keeps the sets as small meshes and throws every frame back on the walls it was taken of, so the lens moves freely between them. The sun of the first and the last scene, the lamp of 22:00, the air, water, lens and film are worked out live.

**Skin and light travel apart.** A frame carries only the light that falls on the concrete. The concrete itself is a set of tone sheets (`film/tex/ship/`, 10 mm to 1.6 mm a pixel plus a fine tile) that the page lays back on the walls at the full sharpness of the screen. Blender writes the tone of the sheet and the share of concrete as two extra passes (`aov()` in `film/bl/fl.py`), `pack.py` divides the frame by them, the shader multiplies again. So a frame of 1500 pixels gives a wall that stays sharp on a retina screen, and compression has no texture left to ruin.

**A frame is one grey picture**: brightness on a log curve on top, warm and blue under it at half size. Read by `lay()` in `shaders.js`.

**Light can be moved while the wall stays.** `LIFE` in `story.js` says what is alive in every room: sheets in the wind, a swing, dancers, a passing car. The page bends the light there and the concrete keeps still.

**A person walks to the light** as the page is wound: twelve phases of half a step (`film/geo/walk.py`), the feet hold their place on the floor.

```
film/geo/        the sets, as code: hero.py (hall), slit.py, well.py, court.py, lantern.py, ivy.py, people.py, walk.py, props.py -> *.npz
film/tex/        concrete: conc.py makes it, mk_hero.py lists the sheets, ship.py turns them into the tone sheets of the page
film/bl/         Blender: fl.py (materials, light, passes), shots.py (sets, cameras, the 24 hours), job.py (one item of todo.json), run.py (the film at working size here), skin.py (tone pass for frames that have none), paths.py (cameras for the page), cams_out.py (the exact camera of every key), wide.py (one key through a wider lens)
film/todo.json   the shooting list
film/lab/        looking at frames: see.py, film.py (lens and print, reference for the shader); take.py takes finished frames into final/, letters.py lays re-rendered parts (rendered inside a border) into the full frames
film/web/src/    the page: story.js (the film as numbers along the scroll), engine.js, shaders.js, main.js (hand, inertia), dom.js, paint.js (text on the building), words.js, type.js (typed word -> openings)
film/web/tools/  pack.py (frames, meshes, sheets -> dev/assets.bin), dev_html.py, shot.py and strip.py (stills from the page), build.py (-> dist/obra-gris.html), final.py (a visitor's walk through the finished file)
```

## Build

```
cd film/web && npm i esbuild
FW=2560 Q=86 SQ=58 python3 tools/pack.py   # takes final/ first, then mid/, then draft/; FW=1536 for frames made here
npx esbuild src/main.js --bundle --format=esm --outfile=dev/app.js && python3 tools/dev_html.py    # dev page, serve dev/ and open index.html?dev
python3 tools/build.py                     # dist/obra-gris.html, everything inside
```

Scanned plaster, wood and the evening sky under `film/scans/` are CC0 (Poly Haven) and are not kept here.
