# Cold Night

**In one line:** a zombie comes out of the dark with his arms stretched out at Steve. He only wants to warm his hands.
**Length, shape, use:** 23.3 s, 16:9, and upright with cameras of its own; it shows calm acting on the normal Minecraft body. **Place:** a snowy clearing in a spruce wood, night, one campfire. **Cast:** Steve, a zombie, an enderman. **New things to make:** the clearing (`snowy_wood.py`), six poses, two endless arms. **Sounds:** Minecraft's own, by name

## Research (four searches on YouTube)
Nothing found with this joke. Closest by title: "Minecraft Newbie: heating system" (DO animation, 49 s): a player burns down his own house while heating it. Another story.

## The joke
Zombies hold out their arms because they are cold. Everything else follows from that.
Joined at the ends: at the start the zombie frightens Steve with his arms, at the end Steve holds out his arms at the zombie.
A rule of the game does the rest: undead burn in the sun, and you don't look at an enderman.

## Beats (24 frames per second)
| Frames | What happens | What the viewer must notice |
|---|---|---|
| 0-64 | Steve, shivering, lights the campfire with a torch | it is cold |
| 64-114 | he sits down and warms his hands | that is what arms stretched out mean |
| 114-180 | behind him a zombie comes out of the trees, arms out | he hears it and does not dare to turn |
| 180-246 | two green arms slide past both sides of his face; he squeezes his eyes shut; nothing happens; he opens one | they point at the fire |
| 246-304 | from the side: the zombie leans over him, blissful. Steve shrugs | the zombie was only cold |
| 304-374 | they sit side by side; two endless black arms come in from the right. Both look along them, up, and quickly straight ahead again | never look at an enderman |
| 374-414 | wide: the enderman stands far off between the trees | how long the arms are |
| 414-468 | the sun comes up, the fire goes out | the warmth is gone |
| 468-560 | the zombie catches fire. He looks at himself. Steve's arms and the black arms swing over from the dead fire to him. He shrugs | who is warm now |

## Made with
The new poses `torch`, `sit_floor` and `shrug` (seated), and six of its own in the script: warm, cold, cower, own_hands, light_fire, over_him.
Normal Minecraft bodies with painted faces. `python cold_night.py 960 540 fingers` builds it with fingers.

## Review
| | The worst problems | What was done |
|---|---|---|
| Try 1 | the zombie hidden behind Steve; his arms stop at Steve's hair; no black arms; smoke and flames over the faces; no snow | camera moved; the zombie bends right over him; beams as arms; fire behind and low; snow |
| Try 2 | one green arm goes through Steve's face; flakes as big as heads; Steve turned away at the end | the zombie stands square behind him; snow away from the lens; Steve half turned |
| Draft 1 | the zombie popped up a shot too early (seen before it was sent) | he comes with the cut. The user said yes to this draft |
| Final, 1080p, 12 minutes to render | a flake near the lens now and then; the lamp by the enderman makes a bright patch in the snow | left as it was: nothing was to be changed |
| Upright 1 | in the last shot the black arms were stubs at the edge, and they are the punchline; the fire cut off in the side shot | the last shot looks further to the right with a wider lens; the side shot from further away |
| Upright 2 | the user: "crossed arms". Each black arm went to the goal of the other one, in the wide film too; and one hand hung beside the fire, which from this side looked like an arm that ends in the snow | goals swapped, both hands over the fire and below the zombie's chin, worked out for all six cameras |
| Upright 3 | the arms swung in turn, so one hid the other every 20 frames | they swing together |
| The user, both films | "the trees were all floating": 15 of 119 stood right. Their height was read 8 blocks away, because `Land.blank` goes out to whole chunks | read at `z - land.z0, x - land.x0`; the set stops with an error if a trunk is not on the snow |
| Found while looking again | wide: the enderman flashed at the edge for one frame, the last one of the side shot; from the front his two arms looked like one thick one | he is switched on two frames before his own shot; one hand 4 units higher than the other |
| Second final, wide and upright, 1080p | a flake near the lens now and then, and flakes throw shadows on faces in full quality | left as it is; the user had said yes to the corrected draft |

## What I learnt
- One body bent over a sitting one: 9.6 units behind him, body leaning 40, head -35, arms -120. The chin is then just above his hair and the hands end beside his cheeks.
- After `walk` a mob looks where it went. Set it square with `place` at the next cut.
- A long arm: a black block of .14 x .14 on a folder at the shoulder; it slides out along its own length.
- Upright, people around a fire: the camera stands 40 units high on the far side of the fire and looks down a little. Then the fire is below, the faces above it, and nobody's face is behind the flames.
- Upright, something long comes in from the side (an arm, a neck): put its end in the middle of the right half. At four fifths of the way to the edge only a stub was left of it.
- Two arms of one mob: look at them from its front, or from above, before the render. From the side, crossed arms look like two arms side by side. A mob that looks to -X has its right hand at -Y.
- Look at the background too, in daylight and at full size. Two finished films went out with floating trees, because every look went to the faces.
- Look at the last shot first when a film gets new cameras. The joke is there, and it needs the most room.
