# The golden carrot

**In one line:** Steve wins a hard fight for his golden carrot, gives the loser his hand, and has no carrot any more.
**Length, shape, use:** 24.2 s, 16:9, and upright with cameras of its own; it shows hands, faces with depth, hair and clothes, walk, run and the fight moves
**Place:** a path through a village. **Cast:** Steve, a piglin. **New things to make:** nothing, all from the tool. **Sounds:** Minecraft's own, by name

## Research
**Done before?** One quick YouTube search (steve, piglin, golden carrot, fight, steals): nothing with this story in the first eight. Not a proof.
Timing taken over from fight videos: about a third of a second held back before a blow, the blow within one frame, then stillness.

**Picked:** the user asked for "a good realistic fight", so one story instead of three pitches.

## Beats (24 frames per second)
| Frames | What happens | What the viewer must notice |
|---|---|---|
| 0-84 | Steve walks home, a piglin comes the other way | the carrot |
| 84-150 | the finger says "mine", Steve shakes his head | two people who want one thing |
| 150-208 | the piglin misses, Steve hits | Steve is ahead |
| 208-250 | a punch into the guard, then a kick in the stomach | the piglin is ahead |
| 250-306 | the big slam hits the path; uppercut | he put too much into it |
| 306-336 | the kick, he flies | over |
| 336-440 | out of breath, checks the carrot, holds out his hand | a good winner |
| 440-486 | they shake; the other hand opens beside the carrot | where the piglin's hand is |
| 486-532 | Steve bites: air. The thief runs past behind him | the empty hand |
| 532-579 | the piglin runs at us with the carrot, Steve after him | |

## Review
| | Score | The three worst problems, then what was done |
|---|---|---|
| Draft 1 | 15 | flowers in front of the lens: own copy of the village without them. A kick from too near: leg on our side, more distance. Hands that did not meet: nearer |
| Draft 2 | 17 | the user: hands look off, two colours in one pupil |
| Draft 3 | 18 | rebuilt hands, pupils in one colour, the hands really meet in the handshake |
| Draft 4 | 18 | fingers 1 pixel thick, a clean hole for the handle. The user saw in a still that the hand goes into his cheek at the bite |
| Draft 5, 6 | 18 | the bite stops in front of the mouth; cover, duck, swing, hook, uppercut and overhead blow no longer cut into the head |
| Draft 7 | 18 | Steve with hair and a red cape, the piglin with a coat and a purple scarf. The coat still flapped right after a cut: clothes now hang at rest there |
| Draft 8 | 18 | both faces with depth (eyes and mouths are holes, lids stand out). Same acting, cameras and sounds |
| Final | 18 | the last 0.4 s stood still, because the last footsteps sounded longer than anybody ran: cut off in the film, and in the script the steps are cut to the last frame |
| Upright | - | the same acting and sound, 18 new cameras. Fixed: the piglin hid behind Steve while getting up, his back hid the handshake, the thief was hardly seen behind Steve |

## What I learnt
- Two bodies nearer than 20 units read as a hug, not as a fight. Blows at 28, kicks at 20.
- The leg or arm that hits has to be the one on the camera's side.
- Things held in a hand hide in front of the face: forearm at `rot_x=-36, bend_angle_x=72`, seen from the other side, shows them.
- A handshake: 17 units apart, both right arms at `rot_x=-76, bend_angle_x=10, rot_z=24`. Look at it from above too: from the side, hands that pass each other look joined.
- A picture on one body part has to be a resource of type `skin`. Mine-imator ignores a `texture` there without an error, so the arm's end was never cut off in drafts 1 and 2 and covered the fingers.
- A bite: the hand comes up in front of the chin (`rot_x=-60, bend_angle_x=58, rot_z=28`), never beside the cheek. From the front a hand inside the head looks almost right; seen from above it is plain. `check` measures it now.
- A film lasts until its last sound has faded. Cut the last sounds to the last frame of the acting, or everybody freezes; look at the last ten frames of every draft.
- Full quality adds real shadows: what a hand holds can lie in the shade and look darker than in the draft. That is right.
- Upright, two who fight: 35 to 45 degrees off the side, 75 to 95 units away, lens 50 (`fight`). One stands behind the other and both fit. For a kick that sends somebody flying, cut to the front, so he lands at our feet.
- Upright, somebody sneaking past behind: put the one in front in the right third, or he covers the thief all the time.
