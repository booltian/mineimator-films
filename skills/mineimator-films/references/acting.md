# Acting

All numbers are for 24 frames per second. `guide("posing")` has the table of angles.

## Keys
- A pose holds only if you **repeat it** just before the next move: `arm.key(40)`. Otherwise it drifts there slowly from the last key. `check` finds the worst of these.
- Key everyone at frame 0 and again just before they first act.
- Keys go in time order. Write one mob's whole part before the next one's, beat by beat.
- Jump between two frames with `"instant"` on the last key before the jump.

**Baby mobs can be one piece**: the chick has a body, wings and legs, and no head; keys on `head` do nothing. Act with the whole mob: tilt it, hop, squash it.

## Every action has four parts
| Part | Frames | Example: a knock |
|---|---|---|
| Get ready, the other way | 4 to 10 | arm back, `rot_x=-75, bend_angle_x=55` |
| Do it, `easeinquad` | 2 to 4 | `rot_x=-88, bend_angle_x=12` |
| Contact, with sound and one effect | 1 | stand still for 2 to 4 frames on a hard hit |
| Settle | 6 to 14 | back to rest, a little too far first |

Then **hold** 10 to 20 frames. Most bad animation is a good move without its hold.

## Moves that work
- **Bodies with two arms and two legs: `walk`, `run` and `act`** do all of this with knees, feet that stay on the ground and wind-ups: `guide("walk")`. The rows below are for other mobs and for the old stiff look.
- **Walk, stiff:** legs ±28 against each other, a swing every 5 frames, `linear`, about 10 to 12 units forward per swing. A footstep on every swing.
- **Run, stiff:** ±40, a swing every 4 frames. The old look.
- **Sneak:** body leaning 12, arms up at -75 with elbows at 55, 16 frames per step, a raised knee of -55 with 70 bend, a hold after each step.
- **Jump:** `curve(f0, f1, hop(a, b, height))`; squash to `sca_z=.8` for 3 frames on landing.
- **Fight:** `act(a, f, "punch", at=b), act(b, f, "hit")`. Never the same blow twice in a row, a miss (`dodge`, `duck`) before the hit that counts, and stillness after it. Two bodies nearer than 20 units read as a hug. The one blow that decides it may get an impact flash, `p.impact(...)`: `guide("impact")`.
- **Calm acting:** `act(steve, f, "think")`; also wave, point, scratch, look_up, shrug, cheer, dance, push, carry, sit, sit_floor, open (a chest), torch, sleep, and `climb` up a ladder: `guide("calm")`. They read just as well on the plain Minecraft body; only wave, point and shrug gain from fingers. Film a wave from the front, at most 15 degrees off: from 45 on it looks like scratching his head. Between two lines of talk one of these says more than a new camera. A film made of them, with six more of its own (warming hands, cowering, leaning over somebody): `cold_night.py`.
- **Riding:** `Rider(steve, horse)`, then `ride(horse, 12, (300, 0), "trot")`; 14 mounts, all of Minecraft's jockeys, seated as in the game: `guide("riding")`. A spider runs with `cycle(spider, 0, (200, 0), 2.6)`. Ravager, strider and hoglin are stiff-legged and slow, as in the game. For the look of Minecraft itself every mount goes on straight legs with `ride(..., stiff=True)`; it then has the game's own speed, so plan the way with `pace(horse, "gallop", True)`. The third way is `stiff="rock"`: straight legs too, but the body sways, bounces and dives, at the usual speed. Not for ravager, strider and hoglin. Getting on and off a saddled horse, a camel, pig, strider or wolf: `Rider(steve, horse, on=60, off=300)`, best seen from its left side; it takes `takes(mount)` frames, 28 to 36, a camel 92, because it lies down for him and gets up again (mineimator 1.31). A camel carries two: make a second `Rider`. A bend: a list of points, `ride(horse, 12, [(300, 0), (420, 160), (300, 320)], "gallop")` (mineimator 1.29); mount and rider lean into it, most in a sharp bend at a gallop. Keep the camera still, or the bend doesn't show. A jump between two rides: `end = jump(horse, end, (300, 0))`, over the fence at that point (mineimator 1.30), out of a trot or a gallop; every mount can, and the way it needs before the fence is in the guide. Overtaking needs a lane each. A thing in a plain hand: `held(steve, "bow")`, never by eye. A spear can also be moved: `wield(spear, 40, "charge")`, or `"rest"`, `"stab"`, `"low"`, `"upright"` (mineimator 1.28).
- **A hand that has to be somewhere** (on the hip, behind the head, on a wall, both on one sword): let it follow a point instead of guessing angles, with a second point for the elbow: `guide("reach")`. A small second layer on that point gives the wind-up and the overshoot.
- **What makes a pose alive**, for own ones too: no arm and no knee quite straight, the head tipped a little to one side, the chest turned about twice as far as the hips, one arm acts and the other answers. Strength is low hips and a long back leg. For the old stiff look leave all of that out.
- **Hit, by hand:** 10 frames of wind-up with the body turned -35, 4 to the hit, 6 held. The other one starts to fly **on** the hit frame.
- **At a desk:** both arms `rot_x=-60, bend_angle_x=30`, the desk .3 blocks in front of the middle of the body. Hands must be seen on the table: arms that end inside it look like stubs, and `check` only sees hands inside the own head.
- **Facepalm:** right arm `rot_x=-125, rot_z=35`, head `rot_x=14`.
- **Double take:** look, look away for 8 frames, snap back in 4 with `easeoutback` and the brows up.
- **Knocked back by a blast:** body `rot_x=-16` in 4 frames, back in 18; everyone a little different.
- **Fall apart:** each part gets its own `hop` with a spin, 1 or 2 frames apart.

## Hair and clothes
`Wear(alex, "long hair")`, `Wear(alex, "cape", "#3B6E8F")`; also `hair`, `ponytail`, `scarf`, `coat`. They swing by themselves with what the mob does: put them on, never key them. A cape or a ponytail makes a run, a turn and a blow read twice as strong, and tells two players apart from behind. `wind=(45, 10)` for a storm, a cliff, a hero shot. All of it: `guide("hair")`.

## Hands
`h = Hands(mob)`, `h.pose(24, "point", "right")`, `h.hold("right", p.item("diamond_sword"))`. All poses: `guide("hands")`.
- One style per film. `block` stays closest to Minecraft; without any hands is right for the old Monster School look.
- A grip shuts on the frame of the contact, with a sound.
- Between two actions: `relaxed`. An `open` hand held for long looks like a glove.
- A sword in both hands: `sword = h.both(p.item("diamond_sword"))`, then key only the sword. Look at both fists in a close-up, in the guard, at the top and at the blow.
- **A thing that changes in the hand** (a bucket fills, a bow is drawn, a cake is eaten bite by bite): another picture on its key, `item_name=` or a sheet of your own with `item_slot=`: `guide("items")`.
- Things held in front of the face hide it: forearm at `rot_x=-36, bend_angle_x=72`, filmed from the other side.
- A hand at the mouth stops in front of the chin, never beside the cheek. `check` measures it; look from above when unsure.

## Faces
Two kinds; pick one per film:

| Kind | Looks like | Take it for |
|---|---|---|
| `Face(mob, "#skin color")` | flat cubes, a square mouth | the old Monster School look, wide shots |
| `PaintedFace(mob)` | painted, every mob its own eyes and mouth, or one of eight styles for all; 24 feelings, talks; `depth=True` for holes and lids in a close-up of people, zombies, skeletons, piglins, villagers | close-ups, dialogue, jokes that live on a face |

**Painted:** `f.pose(24, "scared")`, `f.blink(60)`, `end = f.say(90, "Boom.")`. All styles, feelings and values: `guide("painted")`. Choosing a style: `pixel` stays closest to Minecraft; `block` is the look of most face rigs, square eyes and thick brows; `cartoon` reads from furthest away; `comic` for slapstick; `anime` for drama played too big; `dots` for cute; `horror` once, for the turn; `screen` for robots.
- **Start without a style.** Every mob then keeps its own look (cat slits, sheep bars, a ghast that sleeps until it is angry). A style is for a film where all should look drawn by the same hand.
- **A mob keeps its trademark.** People who draw these mobs exaggerate what the game gives them and add nothing: no eyes for a warden, no mouth for an enderman until it screams, no human mouth beside a snout. Unsure about a mob? Look at how others draw it first; learn from it, copy nothing.
- **Animals act with the eyes and the body.** The jaw opens only for sound: `end = f.voice(90, "minecraft:mob/cow/say1")` moves it with the loudness. Add the head up 3 frames before the sound, ears, a step.
- Feeling first, body 3 to 6 frames later. Hold a feeling at least 10 frames, or nobody reads it.
- Blink every 40 to 90 frames, and when the head turns. Never two mobs on the same frame.
- Small changes keep a face alive: `gaze` to the next thing it will do, 6 frames before it does it.
- Build up: worried, scared, shocked is a joke. Shocked three times is not.
- One extreme (`love`, `dizzy`, `dead`, `vein`) per scene.

**Cubes:**
`f = Face(mob, "#skin color")` for human, zombie and skeleton heads; key it with `f.pose(frame, ...)`.

| Feeling | Values |
|---|---|
| Neutral | `brow=0, lids=0, eyes=1, mouth=(2.4, 0)` |
| Shocked | `eyes=1.4, brow=-26, mouth=(3, 2.6)` |
| Tired of this | `lids=.55, brow=4` |
| Sneaky | `lids=.3, brow=22, mouth=(3, 0)` |
| Hungry, about to act | `lids=.15, brow=30, mouth=(4.6, 2.2)` |
| Worried | `brow=-14, gaze=(.6, 0)` |
| Talking | mouth height between .4 and 1.6 every 5 frames |

Change a face in 4 to 6 frames, a few frames **before** the body: we think, then move. Mobs without a face act with the head: a tilt (`rot_y`), a slow turn, a look into the camera.

## The others in the picture
- Nobody freezes. A slime bounces every 26 frames, heads follow the action 3 to 7 frames late, each a little later than the last.
- Eyes and heads tell the viewer where to look. When everyone looks at the door, so do we.
- Dead still is a joke too: use it once, for the one who did it.

## A small library of mob acting
From the example films; copy the code from the file named.

| What | How | Where |
|---|---|---|
| Can't take it any more | shake that grows: `mouth` part `rot_z` from 0 to 10, changing side every 2 frames, for 20 frames; jaw drops 4 units at the end | `tremble`, `mob_photo.py` |
| Heads follow | each head 2 frames after the last, 6 to 8 frames per turn | `heads`, `mob_photo.py` |
| Too happy | slime: flat to .8 on the ground, 1.1 tall in the air, each hop higher: 5, 9, 14, 22 units | `bounce`, `mob_photo.py` |
| On fire | arms up, changing every 4 frames, body turning 22 left and right, eyes 1.35 | `mob_photo.py`, 246 |
| Blind | hands feel their way at different heights, head turns the wrong way, then one hand finds it | `mob_photo.py`, 372 |
| Is that good? | three heads tilt 14 degrees, one to the left, one to the right, 4 frames apart | `mob_photo.py`, 476 |
| Notices the viewer | the whole body turns slowly in 8 frames, then nothing for 4, then the shaking starts | `mob_photo.py`, 514 |
| Sorry | head down 28 in 6 frames, held 8 | `mob_photo.py`, 135 |
| Pushing something heavy | body 10 forward, straight arms at -85, one step every 5 frames | `mob_photo.py`, 204 |
| Blown up | everybody reaches a **different** pose in 6 frames; that frame must work as a photo | `mob_photo.py`, 424 |
| Crouching enderman | see `staging.md` | `mob_knocking.py` |
| Waddling, also by people | a step every 4 frames, the whole body tilting `rot_y` 7 to 9 to each side; arms back `rot_x=38` and out `rot_y` 18 to 52, changing with the step. A head that goes along like a chicken's: 1 back and 1 forwards, soft, once in 8 frames; on every step and in one frame it looks like a mistake | `walk`, `right_of_way.py` |
| Stepping aside, both the same way | a hop of 6 frames to the side; the other one follows 5 frames later. Twice is enough, then the answer | `dodge`, `right_of_way.py` |
| Puffing itself up (a chicken) | three jerks, 4 frames apart, never back in between: body `sca` 1.2, 1.4, 1.62 (head and wings grow with it, the legs stay thin), 20 forward, head up again, wings 80 out, then shaking 3 degrees every 2 frames | `right_of_way.py`, 238 |
| A squawk (a chicken) | breath in: 2.4 lower, leaning back 14; then in 2 frames 24 back, `sca` 1.5, on its toes (legs `sca_z=1.5`, body 2.5 higher, and turned out 45: they are flat, and from the side nobody sees them), wings 105 out, a hop, feathers; it shakes for 12 frames | `right_of_way.py`, 128 |
| Staring like a chicken | first one eye, then the other: the head tilts 24 to 38 and turns 10 to 14 in 4 frames, then nothing for 3 | `right_of_way.py`, 355 |
| Running into each other | each walks on until his own contact frame, 4 or 5 frames after the last one, tips 8 forward and comes back; a sound for each | `right_of_way.py`, 636 |
| A tiny one speaks up | breath in: flat to .78 in 4 frames; then stretched to 1.2, leaning back 24, off the ground for 3 frames, held 6 | `right_of_way.py`, 685 |
| "Mine" | the arm shoots out straight, one finger, then small jabs of 6 to 8 degrees; the other one shakes his head 18, 18 and 12 degrees, one way every 4 frames | `golden_carrot.py`, 84 |
| Shaking hands | 17 units apart, both right arms `rot_x=-76, bend_angle_x=10, rot_z=24`; three shakes between -66 and -84, 6 frames each way | `golden_carrot.py`, 440 |
| Biting into something | the hand stops in front of the chin: `rot_x=-60, bend_angle_x=58, rot_z=28`, head down 10 | `golden_carrot.py`, 486 |

Tried by others and not by us yet (from public skills for other programs): before a jump 5 frames of crouching and 2 of stretching; head 2 frames before the body; walkers swaying 25 degrees every 6 frames.

**Stiff reaching** (old block look): `Stiff(fenn, "right_arm", brow, 20, 96)` keeps a straight arm on a moving thing while the body works: holding somebody off by the forehead, pushing a crate, pointing at a bird. Let the one held off bend over like a bull, or the near arm covers the one that matters. The hand on it: `hands.press("right", 14, 104)`, never `open`, whose fingers go into the forehead; measure it with `hands.into(...)`. Guide, "Limbs that reach".
