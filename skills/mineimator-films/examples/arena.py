"""A stone arena with a sand floor and four rows of stands, built from Minecraft blocks into empty land.

It keeps the axes of the scene, so it goes in with its own p.world(..., origin=(0, 64, 0)) and the landscape behind it can be turned freely.
x runs right, z towards the camera, in blocks; the sand's top is height 0 of the scene.
"""
import random

from mineimator.world_map import Land, state

X0, X1, Z0, Z1, CUT = -8, 13, -7, 10, 5  # the sand, first and last block, and how far the corners are cut
GATE = range(1, 6)  # the box above the gate, in the middle of the back wall
WALL, OUTER = 1, 6  # rings: 1 the wall round the sand, 2-5 rows, 6 the outer wall
BOX = 4             # height of the floor of the box
OUTSIDE = (X0 - OUTER, Z0 - OUTER, X1 + OUTER, Z1 + OUTER)


def ring(x, z):
    """0 on the sand, then how many blocks outside it."""
    dx, dz = max(X0 - x, x - X1), max(Z0 - z, z - Z1)
    return max(0, dx, dz, round((dx + dz + CUT) / 2 ** .5))


def in_box(x, z):
    return x in GATE and z < Z0 and ring(x, z) <= 3


def height(x, z):
    """Where a spectator's feet are, in blocks above the sand."""
    return BOX if in_box(x, z) else ring(x, z) + 1


def build():
    land, rnd = Land.blank(OUTSIDE[0] - 1, OUTSIDE[1] - 1, OUTSIDE[2] + 4, OUTSIDE[3] + 2), random.Random(4)

    def put(x, h, z, text):  # h = 1 is the first block above the sand
        land.b[63 + h - land.y0, z - land.z0, x - land.x0] = land.id(state(text))

    def stone():
        return rnd.choices(("stone_bricks", "cracked_stone_bricks", "mossy_stone_bricks", "andesite"), (12, 2, 1, 1))[0]

    for x in range(OUTSIDE[0], OUTSIDE[2] + 1):
        for z in range(OUTSIDE[1], OUTSIDE[3] + 1):
            r = ring(x, z)
            if r > OUTER:
                continue
            along = x if ring(x, z) == max(Z0 - z, z - Z1) else z
            if r == 0:
                put(x, 0, z, "sand" if rnd.random() < .93 else "sandstone")
                put(x, -1, z, "sandstone")
                continue
            for h in range(-1, 1):
                put(x, h, z, "stone_bricks")
            if r == WALL:
                for h in (1, 2, 3):
                    put(x, h, z, "red_wool" if along % 4 == 0 and h > 1 else "polished_andesite" if h == 3 else stone())
            elif r < OUTER:
                for h in range(1, r + 1):
                    put(x, h, z, stone())
                put(x, r + 1, z, "stone_bricks" if along % 8 == 4 else "spruce_planks")
            else:
                straight = r > round((max(X0 - x, x - X1) + max(Z0 - z, z - Z1) + CUT) / 2 ** .5)
                for h in range(1, 10):
                    arch = straight and h in (7, 8) and along % 4 in (1, 2, 3) and not (h == 8 and along % 4 != 2)
                    put(x, h, z, "air" if arch else "chiseled_stone_bricks" if h == 6 else stone())
                if along % 2 == 0 or not straight:
                    put(x, 10, z, "stone_bricks")
                if straight and along in (-4, 2, 8):  # flags
                    for h in range(11, 15):
                        put(x, h, z, "dark_oak_fence")
                    for dx, h in ((1, 14), (1, 13), (2, 14)):
                        put(x + dx, h, z, "red_wool")
    # the gate, and above it the box for the guests of honour
    for x in GATE:
        for r in (1, 2, 3):
            z = Z0 - r
            for h in range(1, 4):
                bars = x in (2, 3, 4)
                put(x, h, z, "iron_bars[east=true,west=true]" if bars and r == 1 else "black_concrete" if bars else "polished_andesite")
            put(x, BOX, z, "polished_andesite" if r == 1 else "red_wool")
            for h in range(BOX + 1, 9):
                put(x, h, z, "air")
            if x in (1, 5) and r in (1, 3):
                for h in range(BOX + 1, 8):
                    put(x, h, z, "dark_oak_log")
            elif r == 1:
                put(x, BOX + 1, z, "dark_oak_fence[east=true,west=true]")
            put(x, 8, z, "red_wool" if x % 2 else "white_wool")
    for x in (0, 6):
        put(x, 4, Z0 - 1, "lantern")
    for x, z in ((X0 - 1, -4), (X0 - 1, 5), (X1 + 1, -4), (X1 + 1, 5)):
        put(x, 4, z, "lantern")
    return land


if __name__ == "__main__":
    a = build()
    a.save("worlds/arena/region")
    for h in (3, 9):  # self-check: the wall and the outer wall are closed all round, so nothing can be seen through a corner
        ok = {(x, z) for x in range(OUTSIDE[0] - 1, OUTSIDE[2] + 2) for z in range(OUTSIDE[1] - 1, OUTSIDE[3] + 2) if not a.b[63 + h - a.y0, z - a.z0, x - a.x0]}
        seen, todo = set(), [(OUTSIDE[0] - 1, OUTSIDE[1] - 1)]
        while todo:
            c = todo.pop()
            if c in ok and c not in seen:
                seen.add(c)
                todo += [(c[0] + 1, c[1]), (c[0] - 1, c[1]), (c[0], c[1] + 1), (c[0], c[1] - 1)]
        assert (2, 0) not in seen, h
    for z in range(OUTSIDE[1], OUTSIDE[3] + 1):
        print("".join(" .#1234O"[ring(x, z) + 1] if ring(x, z) <= OUTER else " " for x in range(OUTSIDE[0], OUTSIDE[2] + 1)))
