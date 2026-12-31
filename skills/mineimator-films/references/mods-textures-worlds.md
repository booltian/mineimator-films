# Mods, textures, skins and own worlds

The code for each is in the server's guide: `guide("mods")`. This page is about choosing, asking and staging.

## First: may we?
Everything others made has a licence, also when it was free to download. Before using a pack, mod, skin, map or building in a film that gets posted:
1. Read the licence on its page, and tell the user in one line what it allows: private, posted, posted with adverts.
2. "All rights reserved", or nothing said: fine to try at home, ask the maker before posting. Offer to draft the message; the user sends it.
3. Put the credits in the film's `film.md`, ready for the description.
4. Downloads: name the file, the site and the size, and wait for a yes. Never copy someone's files into a repository.

Own drawings, own skins and own builds need none of that. **Making it is often quicker than finding it**: the four props of `mob_photo.py` are 25 lines in `hall.py`.

## What each one is good for
| Wish of the user | Best way |
|---|---|
| "It should look like my server" | their world: `p.world`, plus their texture pack |
| "I want to be in it" | their skin on `p.char("human", skin=...)`; the face pieces of `Face` need their skin colour |
| "Like the trailers" | a pack with flat, solid textures and the light of `village_kick.py` |
| "Winter, autumn, haunted" | recolour 5 to 10 textures into an own small pack; it changes the whole place in one go |
| "The mob from my mod" | `mineimator.mods list` tells at once whether its shape is a file; if not, the nearest normal mob with a new skin |
| "A thing Minecraft doesn't have" | own block model: boxes with 16 x 16 pictures. `PROPS` in `examples/hall.py` |
| "The house from this download" | `p.scenery("house.schem")`, on levelled ground or stamped into the land |
| A sign, poster, screen, photo | `p.shape("surface", image=...)` |

## Staging with them
- **The same pixels everywhere.** One block is 16 pixels. A poster of 640 pixels next to them looks wrong, unless it is meant to be a photo.
- **One new thing per film** is enough to make it special, and it should be in the joke. The rest stays plain Minecraft.
- **Try it alone first**: one preview of the new thing next to a player, from the side the film will see. Wrong way round is the usual mistake.
- Their world: ask for the place in block numbers (F3), or draw the map and let them point. Look for a flat spot with `land.best`, and level a copy. The original is never touched.
- With a pack, look at faces, doors and glass again: packs change those most.

## Finding some
Looked at and tried, with free licences: Lucky's Cozy Home (MIT, furniture), Minecraft CityGen (Apache 2.0, a world with dozens of medieval and modern buildings and a stadium). Read the mod's own page too, not only the licence a shop shows: Untitled Duck Mod (goose and duck) says MIT there, but its page says that only the code is, and that models and sounds are for work on that mod only.
- Mobs work when the mod has `.geo.json` files (most that need GeckoLib do). Of the furniture mod, 218 of 277 blocks worked. `mineimator.mods list` tells before you plan a scene around it.
- Worlds: GitHub projects say their licence; map pages often don't, so ask the maker.
- Minecraft brings nine players of its own, with wide and slim arms: a whole class without a download.

## When something does not work
| You see | It is |
|---|---|
| holes in the world | blocks from a mod: `mineimator.mods world <region>`, then `swap` or `mod_blocks` |
| Mine-imator closes while loading | a world from 26.3 or newer opened directly: copy it with `world_map convert` first |
| the model lies in the floor or in the air | its foot is not at height 0 in Blockbench |
| "no such picture" | the `.png` has another name than the model says, or lies elsewhere |
| a mod's lamp or cushion has the wrong colour | the game dyes that texture itself: give the colour with `tint=` |
| a poster hangs too high | a surface stands on its lower edge: `z - 8 * sca_z` |
