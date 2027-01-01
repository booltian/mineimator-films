# Camera and light

## Shots
| Shot | Lens `cam_fov` | Where, in blocks | For |
|---|---|---|---|
| Swoop in | 40 | from 40 away and 27 up, down to 8 away, 48 frames, then hold | the first 3 s: where are we? |
| Side of the action | 40 | 7 to 8 away, about eye height (2) | the task |
| Face | 40 to 50 | 1.5 to 3 away, a hair above the eyes | the reaction |
| From inside, looking out | 50 | behind the one who gets surprised | doors, attacks |
| Far and low | 40 | 15 away | explosions, falls |

- **Cut every 1 to 3 s**, on the move or just before the reaction, never in the middle of a hold.
- Come back to the **same** side shot for each new try: sameness makes the difference funny.
- In a held shot push in slowly, by 10 to 15 % of the distance. No other moves without a reason.
- Stay on one side of the action, so left stays left.
- `look(f0, ...)`, then a second `look(f1 - 1, ..., "instant")`; the next shot starts at `f1`. Copy the `shot` helper out of an example.
- Check the first and last frame of each shot: a leaf, a wall or a shoulder in front of the lens is the usual mistake. `check` can't see walls.
- Shake: 6 frames for a hit, 14 for an explosion, off again on a key of its own.
- 9:16: actors one behind the other or one above the other, the face in the upper half; keep the lowest quarter free for the app's buttons.
- **An upright version of a finished wide film**: the acting and the sound stay, every camera is new (`TALL` in `right_of_way.py`). Lens 50. The side shots turn into shots along the path: 3 to 9 blocks in front of the first one, 1.5 to 4.5 to the side, 1.5 to 4.5 up, further away for each one more. The set needs something on **both** sides of the path, because the camera now looks along it. Two who fight fit when seen 35 to 45 degrees off the side from 5 to 6 blocks away, changing sides with who is ahead (`fight` in `golden_carrot.py`). Upright shows only 15 degrees to each side: anyone who stretches (wings, arms, a long neck) needs 4 to 6 blocks of distance. People around a fire: 40 units high, across the fire, looking down a little, so the fire is below and the faces above it (`UPRIGHT` in `cold_night.py`). One who runs into another: go along with the runner alone, and stop on the frame of the contact, when the other one comes into the picture. Film a touch from the side on which hand and face are both seen.

## Shots that count
- **The same side shot, wider by one each time** (`along` in `right_of_way.py`): the camera goes along at the speed of the walkers, 6 blocks away for two, 10 for five. The viewer counts without being told.
- **Over the small one's shoulder**: camera 2.5 to 3 blocks behind it, low, the big one behind it facing us. Steps to the side read as left and right there; from the side nobody sees them.
- **Use a composition twice with the roles swapped**: first the chicken blocks Steve, at the end the chick blocks the chicken. The second time needs no explaining.
- **A camera that rides along**: through a mob's eyes, `p.camera("eyes", zombie["head"])`, for 2 to 3 seconds, because it sways with every step. On the whole mob, a horse or a boat it is steady and can stay longer: `guide("camera")`.

## Through a lens, on a wall
- **Looking through a camera, window or keyhole**: a see-through picture on a surface 8 units in front of the film camera (`finder` in `hall.py`). The camera must be level and stand still.
- **Flash**: a white surface just behind it, `emissive=1`, for 4 to 5 frames, then the cut. It reads better than a fade. For a fade give it `.set(depth=2)`, or it shows the sky in place of the room.
- **Freeze as a photo**: take that frame out of a first render and hang it up in the scene. The cut from flash to photo is a punch line by itself.
- A wide shot from **behind** the ones who look at something shows both them and it.

## Light
| Look | Values |
|---|---|
| Plain old day | nothing; the `performance` preset |
| Soft clear day | `balanced`, `bg_sky_time=-40, bg_sky_rotation=-25, bg_sunlight_strength=1.2, bg_ambient_color="#5A6A9A"` |
| Blue trailer look, for Shorts | see `village_kick.py`: strong blue sky, blue fog, bloom, blurred background |
| Bright flat village, hard colours | the blue trailer look with `flat_pack` of `blue_village.py`: every block of the user's own game in 3 plain colours, lighter grass, a yellow path. Fog 1900 far and 1300 deep, so near houses stay clear and far ones turn blue |
| Night | `bg_sky_time=180`, a warm key in front (2), a weak blue fill (.4), a strong blue light from behind (4). By a campfire: one flickering orange lamp above it (about 2.1, range 150) and a blue `bg_ambient_color`, nothing else (`cold_night.py`) |
| Dark monster in a cave | sun black, `bg_ambient_color="#0B1A24"`, dark blue-green fog that begins behind the figure (3000 far, 2700 deep), Academy with exposure 1.25; the brightest place straight behind the figure, one hard cold spotlight from above, candles on one side only. All of it in `warden_light.py`; add `plain` to compare |

- **A dark monster is an outline before something bright**, plus its own glowing spots, plus a little of the opposite colour. The warden: a shining portal behind him, turquoise feelers and heart, two warm candle lamps. The ender dragon: a purple or orange sky behind it. Light on its front only makes it grey.
- **Light edges** lift a dark figure off a dark background: two spotlights with shadows close behind it, short range, and `subsurface=.3` to `.7` on the figure, but not on parts as thin as paper. Values in the guide, "Light edges"; done in `warden_light.py`.
- **To show one figure, or for a thumbnail**: `room = p.studio("#FF7F9C")`, a pale floor that runs up into the wall, with lamps for the wall, the shadow and both edges. Turn the figure, change `room["wall"]` at a cut. Guide, "Photo studio".
- **Its own spots glow**: a second copy of the mob in the same pose, with the game's glow picture as its skin (`warden_bioluminescent_layer.png`, `warden_heart.png`), `emissive=1` and no shadows. They lie in `assets_dir() / "textures/entity/warden"`, which Mine-imator unpacks at its first start; never put them in a repository. A heart that swells with its sound (`alpha` 1 to .15) reads at once.
- **Every lamp needs something that is seen burning**: lantern, soul fire, candle, a crack in the roof. A soft round glow card on it makes it a flame. Let the lamps flicker by 15% and burn 1.6 times stronger in the roar.
- **The place tells who he is.** The same light before a plain wall looked much weaker than on the avenue of his own city, with the portal behind him and the sculk roof above.
- **Indoors**: a room with a ceiling is dark. One spotlight from the front makes the shadows, lamps with `.set(shadows=False)` fill the rest. Every normal lamp with shadows makes the render several times slower.
- Turn the sun (`bg_sky_rotation`) until faces are lit and shadows fall to one side.
- Dark mob in a dark room: `emissive=1` on its head makes the eyes show.
- Fog must be further away than the subject, or the picture turns white.
- Blurred background only on faces: `cam_dof_depth` is the distance to the subject.
- Compare two looks by building the same frame twice under two project names and previewing both with `high`.
