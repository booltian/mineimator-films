"""The mob school with its yard, and the villager's house across it, before and after the bang.

Built like arena.py: x runs right, z towards the camera, in blocks; block 64 is the first layer above the ground. The house's door is in
block x = -1, z = 0, faces the yard (+x) and is left out, so the film can hang its own.
"""
import random

from mineimator.structures import parts
from mineimator.world_map import Land, state

OUTSIDE = (-8, -15, 16, 11)  # x0, z0, x1, z1 of the whole set
HOUSE = "village/plains/houses/plains_small_house_1"
X0, X1, Z0, Z1 = 1, 14, -14, -6  # the school's walls


def putter(land):
    def put(x, h, z, text):  # h = 1 is the first block above the ground
        land.b[63 + h - land.y0, z - land.z0, x - land.x0] = land.id(state(text))
    return put


def school():
    land, rnd = Land.blank(*OUTSIDE), random.Random(2)
    put = putter(land)
    for x in range(1, 15):  # the yard
        for z in range(-5, 5):
            if rnd.random() > (z - 2) * .3 and rnd.random() > (x - 11) * .22:
                put(x, 0, z, rnd.choices(("gravel", "andesite", "cobblestone"), (8, 2, 1))[0])
    for x in range(X0, X1 + 1):
        for z in range(Z0, Z1 + 1):
            wall, corner = x in (X0, X1) or z in (Z0, Z1), x in (X0, X1) and z in (Z0, Z1)
            put(x, 0, z, "spruce_planks")
            for h in range(1, 8):
                if corner:
                    put(x, h, z, "spruce_log")
                elif wall:
                    pane = (x in (X0, X1) and (z - Z0) % 3 and h in (3, 4))
                    put(x, h, z, "glass" if pane else "cobblestone" if h == 1 else "spruce_planks" if h == 7 else "stone_bricks" if rnd.random() < .9 else "cracked_stone_bricks")
    mid = (Z0 + Z1) // 2  # gable roof, ridge along x
    for x in range(X0 - 1, X1 + 2):
        for k in range(6):
            for z, face in ((Z0 - 1 + k, "south"), (Z1 + 1 - k, "north")):
                if z != mid:
                    put(x, 7 + k, z, f"dark_oak_stairs[facing={face}]")
            for z in range(Z0 + k, Z1 - k + 1):
                if x in (X0, X1) and z != mid:
                    put(x, 7 + k, z, "white_terracotta" if k else "spruce_planks")
        put(x, 12, mid, "dark_oak_slab")
    for x in range(X0, X1 + 1):  # the front wall goes on up to the eaves
        put(x, 7, Z1, "spruce_planks")
    for x, z in ((12, mid + 1), (12, mid - 1), (14, mid + 1), (14, mid - 1)):  # bell tower
        for h in range(10, 16):
            put(x, h, z, "spruce_fence" if h > 12 else "stone_bricks")
    for x in range(12, 15):
        for z in range(mid - 1, mid + 2):
            put(x, 16, z, "dark_oak_planks")
    put(13, 17, mid, "dark_oak_slab")
    put(13, 15, mid, "gold_block")
    for x, z in ((15, 3), (15, -4)):  # lamp posts
        for h in (1, 2, 3):
            put(x, h, z, "spruce_fence")
        put(x, 4, z, "lantern")
    for z in range(-3, 3):
        put(15, 1, z, "oak_fence[north=true,south=true]")
    for h, half in ((1, "lower"), (2, "upper")):
        put(13, h, Z1, f"spruce_door[facing=north,half={half}]")
    for x, h, z, f in ((-7, 1, 6, "poppy"), (1, 1, 6, "dandelion"), (3, 1, 7, "cornflower"), (6, 1, 6, "poppy")):
        put(x, h, z, f)
    return land


def house(ruined=False):
    land, rnd = Land.blank(-9, -6, 3, 8), random.Random(5)
    put = putter(land)
    for x, y, z, s in parts(HOUSE, 2)[0]:
        z, name = z + 3, s["Name"][10:]
        if name in ("air", "oak_door") or (x, y) == (0, 0):
            continue
        frame = x == -1 and abs(z) <= 1 and y <= 3
        if ruined and y and not frame:
            if y > 1 or rnd.random() < .45 or name not in ("cobblestone", "oak_planks", "stripped_oak_log"):
                continue
            s = state("coal_block" if rnd.random() < .4 else "cobblestone") if land.b[62 + y - land.y0, z - land.z0, x - land.x0] else state("air")
        land.b[63 + y - land.y0, z - land.z0, x - land.x0] = land.id(s)
    for h in (1, 2):
        put(-1, h, 0, "air")
    return land


if __name__ == "__main__":
    a, b = house(), house(True)
    for h in range(1, 5):
        print(h, *("".join("%-22s" % a.states[a.b[63 + h - a.y0, z - a.z0, x - a.x0]]["Name"][10:] for x in range(-7, 2)) for z in range(-4, 5)), sep="\n")
    assert not a.b[64 - a.y0:66 - a.y0, 0 - a.z0, -1 - a.x0].any() and b.b[64 - b.y0, -1 - b.z0, -1 - b.x0], "the doorway is open, its frame stands"
