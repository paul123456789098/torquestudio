# CloverStone concept, 2026 rebuild

"From raw stone, a clear clover." The page is a white studio table seen from directly above. Everything printed on it is real type; a glass clover, light, stone and materials act on that type.

- `site/` page source: `page.html`, `style.css`, `src/*.js` (raw WebGL2, no libraries). Built with esbuild into one HTML file.
- `tools/` packing and build scripts, screenshot helpers.
- `bake/`, `blender/` generators: leaf shape, agate palette, Blender 5.2 scripts for the studio panorama, the stone, four materials and three objects (all captured from above as colour, normal, height, occlusion).
- `pk/` packed assets that go into the final file.

How it works
- Glass: signed distance field of four leaves and a stem, traced with refraction, internal reflection, absorption and dispersion.
- Light: a photon grid is traced through the same glass every frame and drawn as a mesh; brightness is the ratio of areas. The same photons are re-aimed by a transport map (Poisson solve in a worker, advection on the GPU) to write numbers and the visitor's name.
- Stone: height field lapped down by a cutting plane; the face is a solid agate texture grown around the clover's distance field.
- Text: every `.k` element is measured in the DOM and printed into page tiles, the DOM copy stays selectable and accessible.

Notes
- The agate colour is a small 2D table (`bake/agate_lut2.py`): columns run with the distance from the clover, rows drift slowly around the stone, so bands fade and sharpen like in a real slice.
- The traced logo is smoothed along its contour (`tools/logo_smooth.py`), corners are kept.
- Moving frames can be drawn smaller on a machine that cannot keep up; the resting picture is always full size and averaged over 24 frames.
- `python3 tools/build.py --release OUT.html` makes the finished file, `tools/final.py` opens it from disk and goes through the page.

Phone (window up to 1000 px wide)
- Own column layout and own choreography (`sceneM` in `site/src/main.js`): every glass object has an empty place in the column and crosses text only on the way to the next one.
- The canvas is a little taller than the window and lies in the page inside a sticky holder, so the browser itself carries it along with the finger; the scene only corrects what moves on top of that.
- A vertical swipe scrolls, a sideways drag that starts on glass, stone or a portrait takes that object.
- Graphics lost in the background are rebuilt from kept data, the text stays readable meanwhile. A phone on its side gets the calm page without the live scene.
- `tools/pm.py` phone screens, `tools/touch.py` gestures, `tools/lose.py` lost graphics and turning, `tools/wk.py` the same page in WebKit, `tools/film.py` a frame-by-frame screen recording.
