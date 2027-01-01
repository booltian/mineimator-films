# Mob photo

**In one line:** Professor Steve wants one good class photo, and every photo shows why this class can't have one.
**Length, shape, use:** 23.4 s, 16:9, example film for the skill
**Place:** the school hall: two steps in front of a blue cloth, a photo camera on legs, a green board on the right where the photos get pinned. Outside: a real landscape with a school, a swing, a villager's house and a village in the valley.
**Cast:** Steve, zombie, skeleton, creeper, slime, spider, enderman. **New things to make:** photo camera, flash lamp, lockers, globe; the photos themselves are pictures from this film.

## Research
| Film, link | Where people replay | What I take over |
|---|---|---|
| [Willcraft, Acrobatics](https://www.youtube.com/watch?v=cTR0X1jGpjI) | 75 s, 60 s | the same wide camera for each try |
| [Haha Animations, Got Talent](https://www.youtube.com/watch?v=FqbZqhBs_c0) | 411 to 416 s | the wait before the verdict |
| [Element Animation, Dentist](https://www.youtube.com/watch?v=Uu8_AilyUvw) | 12 s | close-up first, then the cut to what really happened |

**Done before?** Searched "monster school class photo", "minecraft mobs picture day", "monster school photography lesson": drawing lessons yes, a class photo no.

## Pitches
1. **Class photo.** The enderman can't stand being looked at, not even by a camera; the picture that finally works is taken in the explosion. 12 of 12
2. **Whispering.** The creeper's hiss counts as whispering. 10 of 12: needs sound, so it fails test 1 a little
3. **Hairdresser.** The skeleton has nothing to cut. 8 of 12: one joke, told once
**Picked:** 1. Each photo is a punch line of its own, and it can be read without words.

## Beats (24 frames per second)
| Frames | What happens | What the viewer must notice | Kind of joke | Still afterwards |
|---|---|---|---|---|
| 0-66 | Down into the hall. Steve points at the board: TODAY: CLASS PHOTO | the class is ready, the board has room for photos | | 12 |
| 66-108 | Through the lens: all look at us. Flash | the enderman looks into the lens, trembles, is gone | nature: never look at an enderman | |
| 108-132 | Photo 1 is pinned: a gap with purple dust | the gap | result | 18 |
| 132-190 | He is back. This time the slime is too happy | it bounces higher and higher | nature: can only bounce | |
| 190-214 | Photo 2: only slime | nothing but green | result | 18 |
| 214-290 | Steve brings a lamp as bright as the sun | zombie and skeleton burn in it | game rule: undead burn in daylight | 6 |
| 290-314 | Photo 3: two flames, one of them waves | | result | 18 |
| 298-400 | Steve puts on a pumpkin, so the enderman stays. Everybody stands still, for the first time | it could work | game rule: a pumpkin lets you look at an enderman | 16 |
| 400-436 | The creeper is so proud that it starts to glow | Steve sees nothing in his pumpkin | dread | |
| 436-514 | Photo 4 in a gold frame: everybody in the air, the enderman stands perfectly still. A+ | the class stands before it, black with soot | unfair verdict | 40 |
| 514-561 | The enderman turns round, looks into **our** camera, trembles, is gone | it was about being looked at all along | the beginning comes back | 18 |

## Risks, and how each will be tested first
- Photos inside the film: render the four frames first, then build again with them
- The spider on the wall and the enderman under the ceiling: one preview of the empty hall with the class in it
- Two rows of mobs hide each other: preview through the lens before any acting

## Shots
| Frames | Camera | Why the cut |
|---|---|---|
| 0-66 | from the top corner down to Steve at the board | where are we, what is the task |
| 66-84, 130-150 | **the same** wide shot from behind the photo camera | a new try |
| 84-108, 150-182, 252-276, 330-372, 400-436 | through the lens, level, never moving | sameness makes the difference funny |
| 108-130, 182-204, 276-298 | the board, on the new photo | punch line |
| 204-252 | wide from higher up, lamp left, class right | room for the lamp |
| 298-330, 372-400 | Steve, three quarters, by the photo camera | his turn |
| 436-470 | the gold frame, slowly closer | the wait before the verdict |
| 470-561 | behind the class, slowly closer | verdict, then the last surprise |

## Review
| | Score | The three worst problems, then what was done |
|---|---|---|
| First pictures | 9 | Front row stood inside the step: moved. Steve pointed away from the board: other arm. Flames hid the faces: half as high |
| Second | 13 | Lamp hid the creeper: own camera for that shot. Smoke hid photo 4: one small explosion instead of three. The enderman stood in front of the grade: moved to the edge |
| First render | 17 | The flash showed the sky while it faded: white until the cut. The film ran on to frame 999 because of one hidden key: `check` finds that now. The green A+ vanished on the green slime: red, on the blue |
| Second render | 17 | Behind the slime you saw sky and meadow, not the class: render depth 1. In nearly every shot, so the whole film once more |
| Third render | 18 | In the very last frame the hall was hidden already: frame cut off, script corrected |
| The user's notes on the third | | Very funny, but: Steve stood in the step (moved, and `check` finds that now); a flat world behind the windows (a real landscape with a school and a village); the last photo cut through the title and sat off center (title goes away, photo centered on the board) |

Score of the final: place 2, goal 2, jokes 2, bodies 1 (the two walks are short and simple), heads 2, camera 2, light 2, sound 1 (nobody has listened yet), ending 2, fair play 2: **18 of 20**

## What I learnt
- Half see-through things (the slime, a fading flash) show the sky in place of the set unless they have `.set(depth=1)`. Flash: fully white, then cut.
- A render that begins in the middle of an effect has no smoke or sparks yet: give it a run-up.
- A surface stands on its lower edge.
- Three lamps with shadows: eight times slower. One spotlight with shadows and lamps without: 561 frames in about 11 minutes.
- Photos of the film in the film: render once, `python mob_photo.py photos <film>`, build again, render again.
- The carved pumpkin is `p.block("jack_o_lantern", lit=False)`; on a head it has to face `west`.
- I had looked at the mobs, never at the windows. Now one preview per window belongs to every indoor set.
- 5.6 blocks were silently 5: that is why the board's edge was uneven.
- The slime has no head part: turn its `body`.
- A crowd standing perfectly still for 40 frames is funny only because nobody stood still before.
