# Right of way

**In one line:** a chicken struts through the village and steps aside for nobody; whoever loses has to waddle behind it, until somebody even smaller stands in the way: a chick.
**Length, shape, use:** 33.7 s, 16:9, and upright with cameras of its own
**Place:** a yellow path through a bright green village, far houses in blue. **Cast:** chicken, Steve, creeper, enderman, iron golem, a chick, all Minecraft's own.
**New things to make:** flat textures out of the user's own game, note-block march, a village set along a path

## Research
| Film, link | Where people replay | What I take over |
|---|---|---|
| [Blue Monkey, Steve the Chicken](https://www.youtube.com/watch?v=EfUt81EgN9M) | 21 s, 123 s (the end) | the look: hard sun, flat colours, yellow path, far houses in blue; two sides and the cut to the reaction |
| [Blue Monkey, OM NOM NOM](https://www.youtube.com/watch?v=ea0wr94f0yM) | 32 s, 69 s | the same thing again, each time bigger |
| [Blue Monkey, Don't Dig Down](https://www.youtube.com/watch?v=TSsHG7p0jjU) | 34 s, 40 s | warned, does it anyway; the start comes back at the end |

**Left alone:** Alex and Steve as a pair, their stories, titles and shots.

**Done before?** The film was first made with a goose out of a mod (see the notes on version 1). For the chicken there was a new search, titles and stills only: "minecraft chicken animation right of way", "chicken won't move out of the way", "chicken bully nobody can pass", "chicken boss of the village", "chicken leads mobs marching line", "chicken vs iron golem poppy" and a few more.
| Film | What it tells | How ours differs |
|---|---|---|
| Blue Monkey, Steve the Chicken (link above) | Alex and Steve play with a pearl that swaps places; Steve gets mixed up and ends as a chicken with his own face and hair, seen from the front on the path before blue houses | ours is the game's plain chicken, white, with heavy lids; nobody changes shape. Alone in the picture it is seen once, from above, with grass behind it |
| [Prompt Base, The Chick Who Followed Steve](https://www.youtube.com/watch?v=kP8zBncwm7w) | Steve hatches a chick, and a row of chicks walks behind him over a meadow | theirs follow out of love, with Steve in front; ours are losers behind a chicken |
| [Alberti, Mine Imator - Chicken](https://www.youtube.com/watch?v=RXSj2xdlL8k) | a chicken's face close to the lens frightens Steve | our squawk is seen from the side, with both in the picture |

The rest are gameplay and dances (Lava Chicken). A chicken with right of way was not found.

## Pitches
1. **Right of way.** Nobody gets past the bird, not even the iron golem; the losers waddle behind it; a chick stops them all. 12 of 12
2. **The new guard.** The village swaps its golem for the bird; it also guards against the villagers; at night they knock at the zombies' door. 9 of 12: needs many places
3. **The golden egg.** The enderman offers more and more for an egg; the egg hatches: a creeper. 8 of 12: trading is hard to read without words
**Picked:** 1. One place, no words, each try funny for another reason, and the beginning comes back at the end.

## Beats (24 frames per second, 33.7 s)
| Frames | What happens | What the viewer must notice | Kind of joke |
|---|---|---|---|
| 0-64 | Down into the village; the chicken struts along the path, a chick jumps out of its way | it makes room for nobody, and there is a chick | |
| 64-150 | Steve comes the other way. Left: chicken left. Right: chicken right. It looks at him with one eye. SQUAWK | he only wanted to pass | everybody knows this |
| 150-186 | Side shot: Steve waddles behind it. Drum | he walks like it | result |
| 186-286 | The creeper swells up. The chicken swells up more, and growls. The creeper shrinks | it can do that too | nature against nature |
| 286-322 | Side shot: three. Drum and bass | the line grows | |
| 322-430 | The enderman is stared at, first with one eye, then with the other; he trembles, his jaw drops, he is gone, and turns up at the end of the line | who hates being looked at | rule of the game |
| 430-466 | Side shot: four. Plus flute | | |
| 466-560 | The iron golem raises both arms ... and holds out a poppy. A peck, and it is in the beak | expected the blow, gets a gift | rule of the game |
| 560-636 | Everybody, in step. Plus trumpet | the picture of the film | |
| 636-716 | The chicken stops, everyone runs into everyone. The chick. Left, left, right, right. "Peep". The poppy falls out of the beak, the chicken steps aside and bows | now the chicken stands where Steve stood, and the only one it makes room for is one of its own | the beginning comes back |
| 716-808 | The chick leads, with the poppy on its head; the villager who watched every time walks along. The same tune on one small bell | small beats big | |

**Running joke:** the villager behind the fence sees every parade, and is in the last one.
**Sounds:** all Minecraft's own: steps, fuse, enderman, golem, note blocks for the march with a tune of our own. The squawk is three of the chicken's at once, about an octave down (`picky/death`, `hurt1`, `picky/hurt1` at pitch .55, .5 and .4). The growl is a low cluck (`picky/ambient7` at .45, three times at once, the file is a quiet one) with a cat's hiss under it. In the march it clucks where the tune rests.
**Files of others in it:** only Minecraft's sounds and textures, taken from the user's own game when the script runs. `packs/flat.zip` is made from it too: not for sharing.

## Shots
27 shots of .5 to 2.7 s, all in the code at `# Camera`. Three ideas carry them:
- the same side shot after every meeting, one mob wider each time
- over the small one's shoulder when somebody wants to get by: first the chicken's, at the end the chick's
- close on the face before each defeat: the chicken before the squawk, creeper, enderman, golem from below

## Risks, and how each was tested first
| Risk | Test | Result |
|---|---|---|
| Blue look with flat textures | one frame of the empty set, with and without | flat pack kept; grass and path needed to be a third lighter |
| A chicken has no neck to act with | sixteen poses and faces side by side | the body does it: leaning back is proud, low and forward is angry, puffed up is furious; the head jerks and then waits. A `PaintedFace` with heavy lids (`droop=.12`) makes it look down on everybody |
| A line of six in one picture | the side shot first | 1.4 to 1.8 blocks apart, camera 10 away |
| The real enderman is 3 blocks high | previews of all his shots | he fits when the camera is low behind the chicken and looks up; from the front the others stay in the picture 5.8 blocks away |
| 100 sounds with the march | `check`, loudness per shot | loudest -3.9 dB, at the squawk |

## Review
| | Score | The three worst problems, then what was done |
|---|---|---|
| Draft 1 | 15 | The squawk was seen from behind, so nobody saw the open beak: now from the side. The poppy stood up behind the head like a comb: now it lies across the beak. 10 frames too long, because the golem's last step rang on after the last picture: no new sounds in the last 14 frames |
| Draft 2 | 16 | Steve's hand hung into the golem's shot: he waits behind the camera until the cut. His hands were 1.8 units inside his head: arms further out. The blossom hid the chicken's face: it points away from the side camera now |
| Draft 3 | 17 of 20 | place 2, goal 2, jokes 2, bodies 1 (Steve slides a little in the pile-up), faces 2, camera 1 (the chicken is small in the wide side shots), light 2, sound 1 (nobody has listened yet), ending 2, fair play 2 |
| Draft 4, 5 | | The legs turn out at the squawk, or the chicken floats when seen from the side. The heads go slower and softer (note on draft 4) |
| Final | | 1920x1080, 808 frames, loudest -3.9 dB, no black or frozen part |
| Draft 6, final 2 | everybody floated one pixel above the path (seen by the user in the finished film) | The land is one unit higher, those on grass went up with it, and Steve steps aside less far, or his shoe is in the grass |

## Notes on version 1, with the goose
The first version had a goose from a mod in the lead. The mod's shop page said MIT, its own page said that models and sounds are only for work on that mod: so the part went to an animal of the game. What was learnt with it still counts:
- "The enderman sounds go on for a long time and get louder": his stare is a file of 14.5 s, loudest after 9, and it ran on over 12 cuts. Now 1.67 s of it, until he is gone. Nothing in the review had asked how long a sound is: `check` does now
- Upright (1080x1920), the same acting: every camera new, houses and trees on the other side of the path too
- A small quick draft first, the full quality only after the notes
- "Music would add to it, it could act for the silence": note blocks between the marches, a drum roll in the golem's silence, one creeping motif for everybody who stands in the way. The march's bass was in another key than its tune: now it follows the tune's chords
- The chick's peep was 20 dB quieter than all the rest: five times at once

## What I learnt
- A path is one unit lower than grass. One pixel is enough: the shadow comes off the feet, and somebody sees it
- A head that jerked forwards on every step, within one frame, looked like a mistake (note on draft 4). Now it goes 1 forwards and 1 back, soft, once in 8 frames.
- A new actor needs new acting, not the old one's: a goose stretches its neck, a chicken puffs itself up, jerks, and looks with one eye. Look at what the animal really does, then make it bigger
- `sca` on the chicken's body makes head and wings grow with it, and the thin legs stay: that is a puffed-up hen. `sca_z` on the legs, with the body as much higher, puts it on its toes. The head comes off the body when it is pushed more than 1 unit forward
- Three voices of the same animal at once, an octave down, are as big a surprise as a sound made for it
- A flower in a beak lies across it, with the blossom on the side away from the camera that sees it longest; otherwise it hides the face, or looks like an X
- In a film with a texture pack, like this one, Mine-imator shows a mob one frame late when it is switched on for the first time. At a cut `check` finds it. Switch it on 2 frames earlier, already in its new place
- The baby chicken is one piece: act with the whole of it
- A note every 4 frames is a step every 4 frames: feet and music can't drift apart
- A place is worth more when it comes back with the roles swapped
- Upright, a line of five fits when the camera looks along the path; from the side it doesn't
