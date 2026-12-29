# Booming Games: the film

One night on a wet street, filmed shot by shot and played by the scroll.

- `scenes/` Blender scenes (Cycles, run with the `bpy` wheel): street, blast, slot machine, tokens, news wall, city, hall, aftermath. `phero`, `pboom`, `pgames`, `psky` are the tall versions for phones.
- `fluid/` a small smoke and fire solver with a volume renderer: the fuse smoke loop and the fireball.
- `tools/` render queue, cleaning of every light by itself, packing into log-encoded AVIF.
- `web/` the page: every shot is a photograph split by lights, seen through a living camera, with rain, sparks, smoke, reels and fireworks alive in WebGL2. `node build.mjs out.html` makes one self-contained file.

Outside pictures used by the scenes (night panorama, asphalt, brick, metal, scratches) are free CC0 scans and are not kept in this folder.
