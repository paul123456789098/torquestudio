# Obra Gris, rebuilt

One html file: a concrete building where every headline is an opening and the sun writes it. Raw WebGL2, no library except Lenis for the wheel.

```
src/          lettering (stencil bridges) and texture generators
bl/           Blender: the building (zones.py), props, six models (maq.py), unwrap, light bakes
site/src/     the page: engine.js, shaders.js, world.js (camera, sun, rooms along the scroll), main.js, paint.js
site/tools/   pack_all.py (bakes, geometry, textures -> dev/assets.bin), stills.py, build.py (-> dist/obra-gris.html)
site/stills/  the pictures for the phone page and the first moment of the desktop one
```

## Build

```
cd site && npm i
npx esbuild src/app.js --bundle --outfile=dev/app.js && python3 tools/dev_html.py   # dev page, serve site/dev and open index.html?dev
python3 tools/build.py                                                              # dist/obra-gris.html, everything inside
```

`site/dev/assets.bin` holds the baked light, geometry, textures and lettering fields, so the page can be built without baking again.
To bake again: `bl/finish.py <zone>` unwraps and packs a room, `bl/run.py` bakes it in Cycles (`go(zone)`, `ao(model)`), then `site/tools/pack_all.py`.

## Scroll, in screens

0 to 1 the terrace, camera goes down with the page. 1 to 12.2 one walk through the building. 12.2 to 17.9 the bench with six models, sideways.
18.9 to 21.4 one wall over ten years. 22.4 the last wall: typed words become openings, and under it the foundation with the last line cut through to the soil. Menu jumps are a lift between floors.
The page is as long as what has loaded: rooms arrive in the order of the walk and the scroll grows with them (`built()` in main.js).

## Checks

`site/tools`: fin_walk.py (the finished file, any window), final.py (errors, requests, timings), wheel.py, ride.py, spin.py, lastword.py, early.py (scrolling before everything has loaded), ends.py, phone.py, swap.py (still against live).
Walks through the geometry: deep.py, slits.py, hair.py (cracks), overrun.py (walls that stick out into the next room), black.py, leaks.py.
