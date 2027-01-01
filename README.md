# mineimator-films: Minecraft animations by Claude

Say *"make a mob school lesson about whispering"* and get a finished film. This Claude Code skill looks at what already exists, pitches original ideas, plans the shots,
builds the set, acts the mobs with moving faces, places camera, light and sound, reviews its own work and renders the MP4 in Mine-imator.
**Your screen stays free**: everything happens in a hidden copy of the program. You pick an idea and give notes.

> **NOT AN OFFICIAL MINECRAFT PRODUCT. NOT APPROVED BY OR ASSOCIATED WITH MOJANG OR MICROSOFT.**
> Made by [booltian](https://github.com/booltian), who is responsible for it. Contact: [booltian.projects@proton.me](mailto:booltian.projects@proton.me). Bugs: the [issues page](https://github.com/booltian/mineimator-films/issues).

![Steve kicks a piglin down, smiles at his golden carrot, shakes hands with the loser, whose other hand reaches for the carrot, and bites into nothing; the piglin runs off with it, laughing, and Steve runs after him](docs/golden_carrot.webp)
*The golden carrot, 9 of its 24 seconds, here without the sound: [`examples/golden_carrot.py`](skills/mineimator-films/examples/golden_carrot.py)*

![Nine frames of the class photo lesson: an enderman who can't be looked at, a slime in front of the lens, burning undead, a pumpkin against staring, and the one photo that worked](docs/photo.jpg)
*The class photo, 23 s, in a school hall above a village, made with this skill from start to end: `examples/mob_photo.py`*

![Six frames of the knocking lesson](docs/knocking.jpg)
*Knocking on a door, 27 s, in a village grown by Minecraft's own rules: `examples/mob_knocking.py`*

![Six frames of the chicken film: a chicken squawks at Steve with feathers flying, puffs itself up while Steve rolls his eyes, looks up at an iron golem, leads everybody, meets a chick, and follows it](docs/chicken.jpg)
*Right of way, 34 s: a chicken that steps aside for nobody, a bright flat village, Minecraft's own mobs and sounds and a march out of note blocks. The script also makes the upright film: `examples/right_of_way.py`*

![Six frames of the golden carrot: a piglin points at Steve's carrot, Steve says no, an uppercut, a handshake with a thieving hand, Steve bites into nothing, the thief runs off laughing](docs/carrot.jpg)
*The golden carrot, 24 s: a fight with hands that hold and point, faces with depth, and hair, cape and scarf that swing by themselves. The script also makes the upright film for Shorts: `examples/golden_carrot.py`*

![Six frames of Cold Night: Steve warms his hands at a campfire, a zombie comes out of the dark with his arms out, he leans over Steve and only warms his hands, endless black arms reach for the fire, an enderman stands far off, and in the morning everyone warms his hands on the burning zombie](docs/cold_night.jpg)
*Cold Night, 23 s: calm acting on the normal Minecraft body, by a campfire in the snow, wide or upright: `examples/cold_night.py`*

## What it can do
- **Research:** searches YouTube, makes a picture of stills of any film and lists the seconds people replay, without downloading the video
- **Ideas:** knows the traditions of Monster School and ten other kinds of Minecraft parody, what has been done too often, and scores its pitches
- **Plan:** one page per film with beats, shots, risks and a review, so you can go on in another chat
- **Your things in the film:** [mods, texture packs, skins, your own world, downloaded buildings, posters](skills/mineimator-films/references/mods-textures-worlds.md), and props it makes itself
- **Quality:** a check for mistakes, previews before every render, and a score it has to reach before you see the film
- **Draft first:** you get a small, quick version with sound in about a minute, say what to change, and only then does the slow full quality start

## Install
You need Windows 10 or 11, [Claude Code](https://claude.com/claude-code) and git, because Claude Code fetches plugins with it: `winget install Git.Git`, then open a new terminal. Then:
```
/plugin marketplace add booltian/mineimator-films
/plugin install mineimator-films@mineimator-films
```
Restart Claude Code in the folder your films should go to and say **"set up mineimator-films"**. It looks for what is missing (uv, ffmpeg and
[Mine-imator 2.0.2 Continuation Build 1.0.14](https://github.com/mbandersmc/Mine-imator-2.0.2-Continuation-Build/releases/tag/1.0.14), free), asks, and installs it.
Only one thing is up to you: start Mine-imator once by hand and close it again.
For real villages, the newest blocks and Minecraft's own sounds: Minecraft Java Edition, started once.

The plugin brings its server, [mineimator-mcp](https://github.com/booltian/mineimator-mcp). By hand instead: copy `skills/mineimator-films` to `~/.claude/skills/` and add the server as its own README says.
If you had added the server by hand before you got the plugin, run `claude mcp remove mineimator` in the folder where you did that. Otherwise two versions of it run side by side after the next update.

## Things to say
| Say | You get |
|---|---|
| "Give me ideas for a mob school lesson" | three pitches with their endings, after a look at what exists |
| "A 10 second vertical Short with a chicken and a zombie" | 1080x1920, moving faces, a bright blue sky and a soft, blurred background |
| "A villager and a creeper argue, with anime faces" | painted faces: eight styles, 24 feelings, mouths that talk |
| "A fight between two endermen in my own world" | your world, copied and levelled; the original is not touched |
| "A film with a mob from my mod, in a bright village" | the mod's model as an actor, with the sounds it brings along, and a word about what its makers allow |
| "Use the real Minecraft sounds" | creeper hiss, hurt sounds, doors and more from your own game |
| "Use my skin and this texture pack" | both, and a word about the pack's licence |
| "The enderman should wait longer before he runs" | only that shot is rendered again |

## What's inside `skills/mineimator-films`
| Folder | What it is |
|---|---|
| `SKILL.md` | The method, from research to finished film |
| `references/` | Research, ideas, parodies, story, staging, mods and worlds, acting, camera and light, sound, review: with the numbers that worked |
| `templates/` | The planning page for a film |
| `examples/` | Eight complete films, 9 to 34 s, and a single shot of 6 s that shows light in the dark, all as Python scenes; plus a school, a village, a hall with home-made props, a stone arena, a snowy wood and an ancient city in its cave |
| `scripts/` | `study.py` for the research, `setup.ps1` for the first day |
| `sounds/` | The 53 sound effects they use, all CC0 |

## Good to know
- Claude can't hear. Listen to a film once before you post it.
- A film of 25 s takes 10 to 20 minutes to render in full quality, a draft about a minute, previews seconds to a minute.
- The example films are for learning: make your own stories with them.
- Views can't be promised by anyone. The research says what people replayed, not what will be a hit.

## Joining in
Bug reports, ideas and code are welcome: [CONTRIBUTING.md](CONTRIBUTING.md) says how.

## Licence
Code and texts: MIT, see [LICENSE](LICENSE). Sounds: CC0, see `sounds/LICENSES.md`. The films you make are yours; for posting them, Mojang's
[usage guidelines](https://www.minecraft.net/en-us/usage-guidelines) apply.
Not connected to the makers of Mine-imator or any film named in the references either.
