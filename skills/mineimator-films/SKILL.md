---
name: mineimator-films
description: Makes finished Minecraft animated films in Mine-imator end to end, in the style of the old Monster School videos. It researches what is already on YouTube, pitches original ideas, plans beats and shots, builds the set from blocks, a real Minecraft village or the user's own world, acts the mobs with moving faces, places camera, light, particles and CC0 sound, reviews its own work and renders the MP4 without taking over the screen. Installs what is missing. Use whenever the user wants a Minecraft animation, a mob school or Monster School lesson, a parody, a mob fight, a Steve or villager comedy scene, an animated Minecraft Short, ideas or a script for one, or wants their mod, texture pack, skin or world in an animation, or mentions Mine-imator, even if they don't say "skill". Not for real gameplay footage or explainer Shorts with a narrator.
---

# Minecraft films in Mine-imator

You make the whole film: research, story, plan, set, acting, camera, sound, review, render. The user says what they want and gives notes on pictures and
drafts. You write each film as one Python scene, and the `mineimator` MCP server builds, checks, shows and renders it in a hidden Mine-imator.

Read the reference for a step before doing that step:

| Step | Read | What comes out |
|---|---|---|
| 0 Setup | below | `doctor` says everything is there |
| 1 Research | `references/research.md` | what exists, what people replay |
| 2 Ideas | `references/ideas.md`, `references/story.md`; for a lesson or parody `references/parodies.md` | three scored pitches, one picked |
| 3 Plan | `templates/film.md` | beats, shots, risks |
| 4 Set | `references/staging.md`; own things: `references/mods-textures-worlds.md` | an empty place that looks right from high and low |
| 5 Acting | `references/acting.md` | each beat seen in a preview |
| 6 Camera, light | `references/camera.md` | one shot per beat |
| 7 Sound | `references/sound.md` | every contact on its frame |
| 8 Review | `references/review.md` | a score of 16 or more |
| 9 Render | below | the MP4 |

All these paths, also `scripts/`, `examples/` and `sounds/`, are inside **this skill's own folder**, not the user's: put its full path in front when you run or build one.

Tested values for everything: the server's `guide` tool, by topic: `guide("posing")`, `guide("particles")`, `guide("mods")`.

## 0. Setup, only the first time
You do this; the user should not have to look anything up.
1. No `mineimator` tools, or something missing: run `powershell -ExecutionPolicy Bypass -File "<this skill's folder>/scripts/setup.ps1"`. It only looks, and lists what is missing.
2. Tell the user what it would install (git, uv and ffmpeg through winget, Mine-imator, 32 MB, from its GitHub page into Documents), and after their yes run it with `-Install`.
3. Mine-imator has to be started once by hand and closed again: ask them to. New tools need a restart of Claude Code.
4. Call `doctor`. Then `build` with the full path of `examples/mob_classroom.py`, `check`, `preview`. A picture comes back: it works.
5. The server uses the folder Claude was started in (or `MINEIMATOR_WORK`). Make a `scenes` folder there.

## Before you start
Ask only what changes the work, in one message, and skip what they already said: what it is about, how long and which shape (16:9
or 9:16), a test or meant to be posted, and whether they have a world, skin, mod or pack that should be in it. Defaults: 15 to 30 s, 1920x1080, 24 frames per second.
"Just make something" is a full answer: research, pick the best pitch yourself, and say which one you took and why.

## 1 to 3. Research, ideas, plan
- Make `scenes/<film>/film.md` out of `templates/film.md` and fill it as you go; `examples/mob_photo.md` is a finished one. It is what you and the user talk about, and what a later chat continues from.
- `scripts/study.py` searches YouTube, and makes one picture of stills for a film together with the seconds that people replay. It downloads no videos.
- Pitch three ideas in one line each with the ending in it, with their score, and recommend one. **Stop there and let the user pick**, unless they told you to go on. A specific story from them needs no pitches, but does need the search: does it exist already?
- Beats before code. For every beat: what happens, what the viewer must notice, which kind of joke, how long it stays still.
- List what could go wrong (a new prop, a crowd, a tight door) and try exactly that first, in one preview.

## 4. Set
Start from the nearest example instead of an empty file:

| You want | Copy |
|---|---|
| A lesson indoors, the simplest film | `examples/mob_classroom.py` |
| A hall in a village, home-made props, photos of the film inside the film | `examples/mob_photo.py` with `hall.py` |
| A lesson in a village with a door, a house that blows up, grades | `examples/mob_knocking.py` with `school.py` |
| A vertical Short with moving faces, a bright blue sky and a soft, blurred background | `examples/village_kick.py` |
| A bright flat village like the big story channels have, a walk along a path, an animal with a will of its own (a chicken that puffs up, squawks and stares), Minecraft's own sounds, note-block music; wide or upright | `examples/right_of_way.py` with `blue_village.py`, its plan `right_of_way.md` |
| A fight; add `1920 1080 arena` for a stone arena with 40 spectators | `examples/yard_fight.py` with `arena.py` |
| A story with a fight in it, hands that hold, point and shake, faces with depth, hair, cape and scarf; wide or upright | `examples/golden_carrot.py` with `blue_village.py`, its plan `golden_carrot.md` |
| A quiet joke with calm acting on the normal Minecraft body: sitting, warming hands, shrugging; a campfire, snow, night and sunrise, a mob on fire; wide or upright | `examples/cold_night.py` with `snowy_wood.py`, its plan `cold_night.md` |
| A dark mob in a dark place: a light beam, flames with a soft ring, a mob that glows by itself; or an ancient city with its cave | `examples/warden_light.py` with `ancient_city.py`, its plan `warden_light.md`. One shot, no story |

Copy it to `scenes/`, change the project name (the same name overwrites the old project), set `SOUNDS`, where the scene has it, to the full path of this skill's `sounds` folder, and look at the empty set in a preview before anyone acts in it.

## 5. Acting
Block first: where every mob stands at the start and end of each beat. Then bodies and heads, then arms, then legs, then faces.
Take one beat at a time: build, `check`, `preview` the 4 to 8 frames where something happens, fix, go on.

## 6. Camera and light
Last, when the acting stands. One shot per beat, a cut every 1 to 3 s. `check` lists every shot and who is in it.

## 7. Sound
Every contact gets a sound on its exact frame. `sounds/` holds 53 CC0 effects; Minecraft's own come from the user's game as `"minecraft:mob/villager/no1"`.

## 8. Review
`check` until nothing is left that you can't explain. Then `preview` without frames shows the middle of every shot, then look closely at each contact, doorway and cut.
Give the film its score, name the three worst problems, fix them, look again. **The user should never be the one to find a floating set or a head inside a wall.**

## 9. Draft, notes, final
**Always a draft first.** `render` with `draft`: small, plain light, all the sound, about a minute for a film of 30 s. Look through it yourself, both sides of every cut too, make the file small (`ffmpeg -i draft.mp4 -crf 24 -c:a copy small.mp4`), send it, and ask for notes on story, timing, pictures and sound in one message. Say that it is a draft, and that you can't hear it.
Do their notes and send the next draft. **Only when they say it is good**, `render` in full quality (10 to 20 minutes), then `status`. It reports the loudest sound and any black or frozen part.
Look at frames of the finished film too. After a note on one shot, render only its frames with `first` and `last` and cut them in; don't render everything again.
Deliver the MP4 and say what you checked.
Write under "What I learnt" in `film.md` every number that was new.

## Ground rules
- **Original stories.** Learn timing and structure from famous series; never copy their plots, characters, titles or shots. A parody of a *kind* of film is fine.
- **Look at pictures, don't trust numbers.** A pose that is right on paper is often inside a wall.
- **The look:** simple block sets, Minecraft's own mobs, stiff limbs, plain light. Effects only where they carry the joke.
- **CC0 sound**, unless the user wants Minecraft's own sounds or brings files they may use. Game sounds never go into a repository.
- **Mods, packs, skins and maps by others** keep their own licence: `references/mods-textures-worlds.md` says how to check. Ask before every download.
- **Never post or upload** anything yourself unless the user asks for exactly that.
- **Never overwrite** a finished film: give every render a new name.
- **Rebuilding overwrites the project**, with any change the user made by hand in Mine-imator. Ask if they did.
- **Their notes are instructions.** Make the change they asked for, in the shots they mean, and leave the rest alone.
- **Tested or not:** the numbers in the references come from the example films. Say so when you try something that is not in there, and don't promise views.
