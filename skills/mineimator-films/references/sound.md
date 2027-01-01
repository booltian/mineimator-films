# Sound

- `p.sound(path, frame, volume, pitch)` starts on that exact frame. `sounds/` holds the effects of the example films, all CC0 (`sounds/LICENSES.md`).
- **Every contact has a sound**: feet, knocks, landings, doors, the grade stamped on the board. A silent contact feels like a mistake.
- On the frame of the contact, not before.

| For | File | Volume, pitch |
|---|---|---|
| Steps | `footstep_concrete_00x`, `footstep_grass_00x`, `footstep_wood_00x` | .4 to .5, change the number each step |
| Knock on wood | `impactPlank_medium_00x` | .6 to .8, 1.2 |
| Heavy hit | `impactPunch_heavy_000` | 1, .7 |
| Something wooden falls | `impactPlank_medium_000` with `impactWood_heavy_000` | 1, .6 and .5, .8 |
| Bones | `impactWood_light_00x` | .9, 1.5 |
| Door | `doorOpen_1`, `doorClose_2`, `creak1` | .9 |
| Teleport | `phaserUp3`, `phaserDown2` | .35, 1.2 |
| Explosion | `boom-impact-2.mp3` with `impactPunch_heavy_000` | .9 and .5, .5 |
| School bell | `impactBell_heavy_002`, twice, 12 frames apart | .5, 1.3 |
| Verdict | `jingles_NES00` | .5 |

- **Pitch is your sound library.** .5 to .7 makes things big, 1.3 to 2 small.
- Sounds on one frame add up. Above 1.6 in total they clip; `check` lists those frames, and `status` tells the loudest point of the finished film.
- Leave quiet: half a second of nothing before a bang makes it twice as big.
- **Minecraft's own sounds** make a mob sound like itself: `p.sound("minecraft:mob/villager/no1", frame, .8)`. They come from the user's own game; search with `catalog("sound", "creeper")`. Good ones: `mob/villager/no1` to 3 for a refusal, `random/fuse` before a bang, `random/explode1`, `mob/<name>/hurt1` for a hit (some mobs have `hit1`: search first).
- **Whose sounds:** CC0 for example films and everything in a repository. For the user's own film Minecraft's sounds or the user's files are their choice: name the source in `film.md`, and let them read Mojang's [usage guidelines](https://www.minecraft.net/en-us/usage-guidelines) before posting. Music is what gets copyright claims most often, so say that before using any.
- **A march out of note blocks** (`march` in `right_of_way.py`): one note per step, 4 frames apart, so feet and music can't drift. Pitch is `2 ** ((n - 12) / 12)` for a note block's click `n` from 0 to 24. Drum on the even steps, snare on the odd ones, then add bass, flute, trumpet, one for each mob that joins. Drum .34, bass .28, tune .32, second tune .2: together under 1.6. An own tune has no owner but the user.
- **Note blocks in tune:** every one sounds F sharp at `n` = 12. Write bass and tune with the same `n` and take the bass from the tune's chord: 12, 16, 19 is F sharp major, 7, 11, 14 is C sharp major. Compare them pair by pair: differences of 1, 6 or 11 clash. You can't hear it, so count it.
- **Music for a whole film** (after `# Music` in `right_of_way.py`), all of it at the end, when the pictures stand:
  - a tune for the hero, on the beat of its steps
  - four creeping notes, 12, 15, 19, 18, every 8 frames, each time somebody stands in the way. The same ones for everybody, tiny ones for the smallest
  - a drum roll that gets louder for "what will he do?", every 2 frames, and three notes upwards for the answer
  - it **stops** for a squawk, a growl, a stare, a peep: the quiet is what makes them funny
  - about as loud as the steps and 6 dB under the effects. No hole of more than half a second, unless it is the joke
- **An animal Minecraft doesn't have** (goose, duck): the mod that brings the model often brings its sounds too, under `assets/<mod>/sounds`. Read the mod's own page: models and sounds can have other terms than its code.
- **Long sounds end with their moment.** Some of Minecraft's go on and swell: an enderman's stare is 14.5 s, loudest after 9, and rolls over every scene that follows. `p.sound(..., start=3, length=1.6, fade=.25)` keeps the piece you want. `check` names every sound over 3 s: explain each one or cut it.
- **The film ends with its last sound**, not with its last key. Cut music the same way (`start`, `length`, `fade=2`), or the film gets as long as the song; volume .3 to .4 under effects. A short sound counts too: a step of .4 s on the last frame adds 9 frames in which nobody moves. `check` names the sound that ends last: start it earlier, cut it, or keep it if the end should fade out.
- More free effects: [Kenney](https://kenney.nl/assets?q=audio) (all CC0) and [Freesound](https://freesound.org) with the CC0 filter. Ask before downloading, and add each one to a license list.
- Voices: make short samples first and let the user pick; use only a voice whose license allows it.
- You can't hear the result. Say so, and ask the user to listen once with headphones.
