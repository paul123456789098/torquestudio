# Vera Health, concept site

One page, one self-contained file. Every picture on it is a real path traced frame (Blender, Cycles); the page is a projector for them. The wheel moves the camera and the time, the mouse leans the lens and carries the lamp, the hand walks round the object.

- `npm i && npm run build` puts the finished page into `dist/index.html`
- `page/` the page: `reel.js` the projector (WebCodecs + WebGL2), `film.js` which take is in the gate at every point of the page, `ui.js` everything that can be pressed, `style.css`, `index.html`
- `reel/` the takes: 10 bit AV1 in a log curve plus depth, one `.bin` and one `.json` with the camera of every key
- `film/` how the takes are made: `carve.py` cuts organs out of bound volumes leaf by leaf, `bl/` sets, light and cameras for Blender (`props.py` the desk of dyed veneer, its paper and the things on it; the grain comes from the CC0 scan `walnut_veneer` of Poly Haven), `flow.py` what moves by itself between two keys, `encode.py` bloom, halation, log curve and encoding, `veins.py` a small retouch on the first screen, `stills.py` pictures for the page without film
- `v1/` the first version of the page (live paper in WebGL): the shapes of the organs and the texts of the books still come from there
- phones and browsers without the decoder get the same page on stills

Between two keys every pixel is found again in both neighbours through its depth, so the camera is continuous; when the page rests the projector settles on a real frame.

Type: one scale (168, 128, 80, 56 for the serif, 26, 20, 16 for the sans), words only on calm parts of the frame. A flag on a stand takes the light off that side of the picture, window bars throw no shadow on anything that has to be read, and there is no grain anywhere. `film/t/read.mjs` with `film/t/read.py` measures the contrast of every line against the pixels behind it.
