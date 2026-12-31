# Light in the dark: the warden

**In one line:** the warden waits on the avenue of his city, hears something, draws himself up and roars.
**Length, shape, use:** 6 s, 16:9, one shot without a cut; it shows how to light a dark mob in a dark place
**Place:** an ancient city in its cave (`ancient_city.py`). **Cast:** the warden. **New things to make:** the cave, pictures of soft light. **Sounds:** Minecraft's own, by name

## Research
Three tutorials gave the tools: [bWater's Studio](https://www.youtube.com/watch?v=UmvYD5Wo0V8) (a light beam out of a see-through card that only glows, beside a real spotlight) and [SharpWind](https://www.youtube.com/watch?v=Q7H78ANxC94) (a soft card over every flame; warm on the figure, cold behind it) and [Meisner studio](https://www.youtube.com/watch?v=MlXA7M8J5-0) (light edges).
Stills of well-known warden and ender dragon films all show the same thing: a dark monster is an outline before something bright and coloured, with its own glowing spots and a little of the opposite colour.

## The light, from most to least important
| Lamp | What is seen burning | Values |
|---|---|---|
| The portal behind him | a bright card in its opening | `#36DDF2`, `emissive=1`, no glow |
| The beam, with shadows | a crack in the roof, three glow cards | spotlight `#A8ECFF`, 16, radius 16, leaning 22 degrees |
| Light edges: a thin line on head and arms | the portal | two spotlights with shadows close behind him, `#7FE8FF`, 3, range 75, and `subsurface=.3` on him, not on his feelers |
| Soul fire below the portal | the fire of the city | three lamps `#1FD8F0`, 2.5 |
| Candles, on the right of the picture only | three groups of candles with a soft ring each | two lamps `#FF8A2A`, 2.2 and 1.4 |
| Soul lanterns on the pillars | the lanterns of the city, a ring each | six lamps `#2BC4E8`, 2 |
| The roof | nothing: only so that the sculk can be read | three lamps `#1C8FA8`, 1.5 |

Sun black, ambient `#0B1A24`, fog `#07222B` from 300 to 3000 units. Academy, exposure 1.25, little bloom, the background slightly blurred.

## Review
| | What was wrong, then what was done |
|---|---|
| Light 1 | he stood before a plain wall: all light, no place. The fire burnt out to white: less exposure |
| Light 2 | the beam was missing: a card hangs from its lower edge, not from its middle |
| Light 3 | a painted face with eyes: a warden has none, so `PaintedFace` without a style |
| The user | "moving him to a real ancient city probably would've been better": the whole city was grown, with cave, roof and sculk. The biggest step of all |
| City 1 | the mist covered everything evenly and the portal was lost: fog further away and darker |
| City 2 | the portal did not shine at all: a glow card with mist stood in front of it. Later the beam cut a corner off it: the portal is a plain bright card now |
| Draft 1 | taken as it was, first final render |
| Draft 2 | light edges tried on him. With `subsurface=.5` the arm on the left of the picture burnt out, because the beam shines through it too: .3 |
| The user, draft 2 | "Calmer feelers": they are thin as paper and had turned white all over. They no longer take `subsurface` from him; own light and colour unchanged |
| Draft 3 | second final render |

## What I learnt
- Look for the place first, then for the light. The same lamps before a wall looked much weaker.
- Put the camera so that the brightest place is beside his head, half hidden by him.
- Glow cards hide glow cards behind them. One big card of mist near the camera costs everything that shines further back.
- Beams and rings are seen only in high quality. A small preview with `high` is enough to judge them.
- Shadows only for the lamps that need them, the beam and the two edges. With the beam alone, 6 s in 1080p took under 3 minutes.
- Start with `plain` beside it: the same second in both versions shows at once whether the light helps.
