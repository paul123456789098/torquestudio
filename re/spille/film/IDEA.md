# Spillehallen: a film you drive

One idea for the whole page: the hall is filmed, and the visitor is the crew. Nothing flies; every scene is a still camera with one real control, and the scroll is the hand on it.

| Section | What the scroll does | What the hand does |
| --- | --- | --- |
| 100% dansk online casino | switches the hall off, lamp row by lamp row; the marquee stays last | lamps near the pointer burn brighter |
| Danske spilleautomater | turns the focus ring past eight hanging glasses at eight depths | point at a glass to pull focus to it |
| De originale | lets the machine play, cuts the power, walks a torch over its insides: 1972, 1977, 2010, 2012 | START, HOLD, NUDGE; the torch follows the pointer |
| Slots / Casino | spins five film drums, each with its own gearing and weight | press a drum to spin it on |
| Med på en kigger | swings the round mirror over the door | drag the mirror |
| Super Jackpots | a dimmer that wanders over four filaments | point at a bulb, tap it |
| Velkomstbonus | rolls the number wheels and turns the knob on its dial | turn the knob, arrow keys |
| Kampagner | feeds the printer, the head writes the week | days jump to their campaign, the strip is the link |
| Spilleautomater på mobilen | moves the sun from one afternoon to the next | |
| Spil online med omtanke | closing time | press the hall for the light switch |

## How it is made
- Every set is path traced in Blender (`bl/*.py`): one sharp picture with every lamp as its own light group. The page keeps the picture once and a small map of each lamp's share, so any lamp can be dimmed live.
- What moves is put into the rendered light, not drawn over it. The reels, drums, wheels and paper are rendered twice, white and black; the page works out where the ray of each pixel hits the cylinder and multiplies the light by the printed colour. The mirror reflects a path traced panorama of the hall. The torch is a grid of 28 rendered lamp positions, the sun 60.
- One lens for everything, titles included (`src/lens.js`): disc blur, halation, bloom, falloff, colour fringes, AgX curve, grain at 24 frames.
- The five lamps over the logo are the thread of the film. When a set goes dark they leave it, hang in the dark for a moment as discs of blur and become the lamps of the next set: spots on the teak, dots in the round mirror, reflections in the enamel, the row in the hall (`garland()` in `src/scenes.js`; every position is computed with the camera of the set, so they land exactly on the rendered lamps).
- Every set has a distance map: the picture leans with the hand and creeps in with the scroll like a camera on a slider, near things more than far ones.
- Upright windows get their own frames of the hall, machine, drums, mirror and counter (`SP_V=1`).

## Build
`tasks.py` writes the render list, `pack_film.py <set…>` turns EXR into `pk/*.avif`, `build.py` makes the single file.
