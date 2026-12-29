# Domain Money: a film you hold by the handle (v3)

"Domain" is a piece of land. One farmhouse stands on it, and a big orange carry handle is bolted to its ridge: your whole financial life, handled. The page is a film about that house, shot from one dawn to the next. Every frame is path traced and developed like film stock, and the visitor runs it: the scroll moves the camera, the light and the seasons, the hand holds the house.

Look: golden grass, low sun, teal shadows, orange sky. The brand palette is what the light does by itself.

| Section | Shot | What the scroll does | What the hand does |
| --- | --- | --- | --- |
| First screen | Sunrise behind the house, wheat up to the lens | lifts the house out of the field and carries it right over the camera, boards, pipes and all | parts the wheat like wind; takes the handle and lifts, lets go and it lands |
| Services | Straight down from the air | flies along the farm; the headline is mown into the crop as you pass, the way out of the maze draws itself | carries the house, its real shadow slides over everything |
| Dozens more | Sixteen mailboxes on a country road, long lens | the camera dollies sideways with an open shutter | nudges the boxes, turns the orange flags, pulls the row |
| Fee | A wheat field before harvest | thirty years, a strip a year, are cut away | 0 % gives the field back |
| Pricing | Storm, three houses on a hill | the only patch of sun walks from house to house | moves the sun |
| How it works | Locked camera, the same house | a whole day in every season: morning mist, evening sun from the other side, lamps, fireflies, first snow | life events add their things to the yard |
| Advisors | Blue hour, prints pegged under string lights | turns the focus ring | stops the focus on a face |
| 2,000 households | A lit window, then a crane over the valley | windows light up to the horizon | turns the reviews, somebody else comes to the window |
| Press | The same sky, shutter left open | stars draw their trails | four bright ones answer |
| Questions | Fog before sunrise | the fog burns off | |
| End | Sunrise, the house is set down | its long shadow reaches the viewer | lifts it once more |

Cuts are physical: the house passing over the lens, its roof, a post, a storm cloud and lightning, a flash of sun, a pulled focus, dawn over the star trails.

Technique: Cycles plates with depth and separate light groups, denoised per group and kept in a log curve, so the sun, the sky, the lamps and the moon are mixed live. The house and the mailboxes are real geometry with photographs of themselves thrown back onto it, each surface taking the picture that saw it best, so they can be moved and turned and still look shot. Wind, mist, shadows, focus, shutter, halation, gate weave and grain are live.

## Where things are

- `film/blend` sets and renders (Blender as a module): `s1.py` first screen and ending, `s2.py` farm, `s3.py` mailboxes, `s4.py` field, `s5.py` storm, `s6.py` seasons, `s6ev.py` life events, `s7.py` prints, `s8.py` and `s8b.py` valley and window
- `film/lab` developing and packing: `pack1.py`, `pack2.py`, then always `packh.py`; `pack3.py s3 s4 s5 s6 s7 s8`
- `film/web` the page: `src` engine and shots, `page` markup and styles, `a` packed pictures
- `domain-money.html` the finished page in one file

Build: `cd film/web && npm i esbuild && node page.mjs`, the page lands in `dist/page.html`. Checks: `node act.mjs`, `node shots.mjs`.

Earlier versions are in the history of this branch.
