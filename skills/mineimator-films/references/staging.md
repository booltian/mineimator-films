# Staging: sets, scale and ground

## Sizes, in units (16 = 1 block)
| Thing | Height |
|---|---|
| Doorway, 2 blocks | 32 |
| Human, zombie, skeleton | 32 |
| Villager | 34, so he does not fit through a door at full size |
| Creeper | 26 |
| Enderman | 50 |

- The game draws players, villagers and witches at **.9375**: key `sca_x=sca_y=sca_z=.9375` at frame 0, or a villager's head is in the wall above every door.
- An enderman at a door **crouches**: legs `rot_x=-61, bend_angle_x=122`, body `rot_x=45`, `mouth` part `rot_x=-45`, and 14.6 units lower. Never sink him into the floor.
- Folded arms are 15 wide, an open door leaves 13: `villager["arms"]` at `sca_x=.8`, standing 1.6 away from the door.

## Four kinds of place
1. **Blocks** with `p.block`: a room or yard. Quick and tidy. Fewer than 60 calls.
2. **Ready-made scenery** with `p.scenery("Hamlet")`; `catalog("scenery")` lists all 89.
3. **A set as its own small world**: `Land.blank`, a `put` function, `save`, `p.world`. For anything with more than about 100 single blocks. See `school.py`, `arena.py`.
4. **Real land** out of a Java world, with Minecraft's own villages grown on it: `structures.grow`. Without a world, `Land.flat(...)` gives a meadow to grow them on. See the start of `mob_knocking.py`, and `guide("worlds")`.

## Every room needs a place around it
Through a window, a door or a hole in the wall the viewer sees whether there is a world. `campus()` in `hall.py` does it in about 40 lines:
1. Take real land (or `Land.flat`), `level()` a yard and a garden, and `grow` a village in the valley with `keep=` around them.
2. `stamp` one or two buildings where the **windows** look, not where they look nice from above: another example's school, a villager's house.
3. Trees in front of bare slopes, a swing, a path, a few flowers.
4. Load it once with `p.world(..., turn=)`, cut the room's floor out of its grass, and preview one frame per window in `high`.
Fog far away (`bg_fog_distance=5200`), `bg_ground_show=False`.

## Rules learnt the hard way
- **Nothing floats.** Real ground is never flat. `land.level()` first, then the set at the returned height + 1. Look along the ground from low down, not from above. Made land is bigger than you asked for, because `Land.blank` goes out to whole chunks: always read and write at `[z - land.z0, x - land.x0]`, and let the set stop with an error if a trunk is not on the ground (last lines of `wood` in `snowy_wood.py`).
- **A path is one unit lower than grass**, and so is farmland. Grass is at 0, so whoever walks on a path is at -1, or he floats one pixel above it and his shadow lies apart from his feet. When nearly everybody is on the path, raise the land by one unit instead, and those on grass with it (`right_of_way.py`). `check` reports who floats. It doesn't see a shoe that goes into the edge of the grass beside the path: look at the feet in full size.
- **No stone under the grass.** `level()` moves soil only. Don't dig deeper by hand.
- **Wind** in grass, wheat and leaves: take the calm numbers of `guide("wind")`; fast wind looks nervous. One blow in a shot is enough, so lay the shot where one comes. Capes, rain and snow don't feel it and get numbers of their own there.
- **Logs stand up.** `state("oak_log")` is upright. A log on its side means the block settings got lost.
- **Two surfaces at one height flicker.** Lift the upper one by .02 (blocks) or .2 (units), or take the lower one away.
- **Sizes with a fraction are squeezed.** A board of 5.6 blocks is 6 blocks made a little narrower, so its edge is even all round.
- **`p.world` leaves its `end` out.** Go one block further, or the last wall is missing.
- Things that vanish or change (a house that explodes) are a world of their own, switched with `visible` and an `"instant"` key.
- A door that moves hangs in a folder that stands on the hinge. Turn the folder.
- `bg_ground_show=False` with real land; fog hides where the box ends.

## Laying out a scene
- Camera on the +Y side, so +X is screen right. Leave 6 to 10 blocks free in front of the action.
- Actors 1 to 2 blocks apart, facing three-quarters to the camera (`rot_z` around 30 to 60), never in perfect profile for long.
- The class watches from behind, a little higher or further away. They react; they never do nothing.
- Preview the empty set from high and from low before anyone acts in it.
