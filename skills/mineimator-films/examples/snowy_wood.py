"""A snowy clearing in a spruce wood: land for cold_night.py. Height 0 of the scene is on top of the snow, the trees begin 9 blocks away."""
import random

import numpy as np

from mineimator.config import work
from mineimator.world_map import Land, state

TOP, R = 70, 56  # height 0 of the scene is on top of the snow; half the size of the land


def wood():
    land, rnd = Land.blank(-R, -R, R, R), random.Random(11)
    zz, xx = np.meshgrid(np.arange(land.b.shape[1]) + land.z0, np.arange(land.b.shape[2]) + land.x0, indexing="ij")
    far = np.hypot(xx, zz)
    high = TOP + np.round(np.clip((far - 14) / 40, 0, 1) * (7 + 3 * np.sin(xx / 9 + 1) + 3 * np.sin(zz / 7 + xx / 17))).astype(int).clip(0)
    for y in range(60, int(high.max()) + 1):
        layer = land.b[y - land.y0]
        layer[y < high], layer[y == high] = land.id(state("dirt")), land.id(state("snow_block"))

    def put(x, y, z, text, over=False):
        if -R <= x < R and -R <= z < R and (over or not land.b[y - land.y0, z - land.z0, x - land.x0]):
            land.b[y - land.y0, z - land.z0, x - land.x0] = land.id(state(text))

    def spruce(x, z, tall):
        foot = int(high[z - land.z0, x - land.x0])  # the land is bigger than R: it goes out to whole chunks
        for h in range(3, tall + 2):
            r = 0 if h > tall else (1, 2, 3)[min(2, (tall - h) // 3)] - (h % 2 if h < tall - 1 else 0)
            for a in range(-r, r + 1):
                for b in range(-r, r + 1):
                    if abs(a) + abs(b) <= r + (r > 1):
                        put(x + a, foot + h, z + b, "spruce_leaves[persistent=true]", True)
        for h in range(1, tall):
            put(x, foot + h, z, "spruce_log", True)
        for a in range(-3, 4):  # snow on every branch that has nothing above it
            for b in range(-3, 4):
                for h in range(tall + 2, 2, -1):
                    if -R <= x + a < R and -R <= z + b < R and land.b[foot + h - land.y0, z + b - land.z0, x + a - land.x0]:
                        put(x + a, foot + h + 1, z + b, "snow")
                        break
    taken = []
    for x, z, tall in [(-7, -7, 9), (6, -9, 10), (-2, -12, 11), (11, -5, 8), (-12, -3, 9), *((rnd.randrange(-R + 4, R - 4), rnd.randrange(-R + 4, 12), rnd.randrange(8, 13)) for _ in range(260))]:
        if (np.hypot(x, z) > 9 or len(taken) < 5) and all(np.hypot(x - a, z - b) > 4 for a, b in taken) and not (abs(x + 1) < 2 and z > -10) and not (z > -2 and abs(x) < 13):
            taken.append((x, z))
            spruce(x, z, tall)
    below = land.b[:-1][(land.b[1:] == land.id(state("spruce_log"))) & (land.b[:-1] != land.id(state("spruce_log")))]
    assert (below == land.id(state("snow_block"))).all(), "a tree does not stand on the snow"
    return land


if __name__ == "__main__":
    wood().save(work() / "worlds/snowy-wood/region")
