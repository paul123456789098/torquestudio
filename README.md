# Obra Gris, rebuilt twice

`film/` is the second version, the one to build: a film that the visitor winds by hand. `site/`, `bl/`, `src/` and `tex/` belong to the first one and stay for reference.

## How the picture is made

Frames are counted by a path tracer (Cycles) at points along the camera's way. The page keeps the sets as small meshes and throws every frame back on the walls it was taken of, so the lens moves freely between them. The sun of the first and the last scene, the lamp of 22:00, the air, water, lens and film are worked out live.

```
film/geo/        the sets, as code: hero.py (hall), slit.py, well.py, court.py, lantern.py, ivy.py, people.py, props.py -> *.npz
film/tex/        concrete: conc.py makes it, mk_hero.py lists the sheets
film/bl/         Blender: fl.py (materials, light), shots.py (sets, cameras, the 24 hours), job.py (one item of todo.json), batch.py (drafts), paths.py (cameras for the page)
film/todo.json   the shooting list
film/lab/        looking at frames: see.py, film.py (lens and print, reference for the shader)
film/web/src/    the page: story.js (the film as numbers along the scroll), engine.js, shaders.js, main.js (hand, inertia), dom.js, paint.js (text on the building), words.js, type.js (typed word -> openings)
film/web/tools/  pack.py (frames, meshes -> dev/assets.bin), dev_html.py, shot.py (stills from the page), build.py (-> dist/obra-gris.html)
```

## Build

```
cd film/web && npm i esbuild
python3 tools/pack.py                      # takes final/ first, draft/ where something is missing
npx esbuild src/main.js --bundle --format=esm --outfile=dev/app.js && python3 tools/dev_html.py    # dev page, serve dev/ and open index.html?dev
python3 tools/build.py                     # dist/obra-gris.html, everything inside
```

Scanned plaster, wood and the evening sky under `film/scans/` are CC0 (Poly Haven) and are not kept here.
