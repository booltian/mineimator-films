"""A whole ancient city in its cave: land for warden_light.py.

The city grows out of the pieces of the Minecraft on this PC, by the game's own rules. They come without a cave, so the rock, the uneven roof and
the sculk on it are made here. SPOT is a place to stand on the raised avenue that leads to the portal; there the holes in it are mended.
"""
import numpy as np

from mineimator.structures import grow
from mineimator.world_map import Land, state

TOP, HALF = 64, 144  # the streets lie on the floor; half the side of the land
SPOT = (-60, 72, 0)  # on the raised avenue, before the portal
HOLE = (-57, -12, 4)  # x, z, radius of the crack in the roof that the light falls through


def wave(rnd, size, step):
    """Smooth hills between -1 and 1, one every `step` blocks."""
    n = size // step + 3
    g, t = rnd.uniform(-1, 1, (n, n)), np.arange(size) / step
    i, f = t.astype(int), t % 1
    f = f * f * (3 - 2 * f)
    rows = g[i] * (1 - f)[:, None] + g[i + 1] * f[:, None]
    return rows[:, i] * (1 - f) + rows[:, i + 1] * f


def city(seed=4):
    land, rnd, n = Land.blank(-HALF, -HALF, HALF, HALF), np.random.default_rng(seed), 2 * HALF
    rock, sculk, tuff, rubble = (land.id(state(s)) for s in ("deepslate", "sculk", "tuff", "cobbled_deepslate"))
    z, x = np.mgrid[-HALF:HALF, -HALF:HALF]
    far = np.hypot(x, z) / 128 + .05 * wave(rnd, n, 30)
    roof = TOP + 41 * np.clip(1 - far ** 6, 0, 1) + 6 * wave(rnd, n, 22) + 3 * wave(rnd, n, 7) + rnd.random((n, n))
    floor = TOP + np.clip((far - .86) * 60, 0, 12) + np.clip(wave(rnd, n, 18) * 2.5 - 1, 0, 2)
    roof[np.hypot(x - HOLE[0], z - HOLE[1]) < HOLE[2] + .8 * wave(rnd, n, 3)] = 130
    y = np.arange(land.y0, land.y0 + 384)[:, None, None]
    solid = (y <= floor) | (y >= roof)
    land.b[:] = np.where(solid & (y > TOP - 4) & (y < 130), rock, 0)
    # what lies open to the cave: patches of sculk, more of them near the middle, tuff and rubble between
    b, a = land.b > 0, np.s_[1:-1]
    skin = np.zeros_like(b)
    skin[a, a, a] = b[a, a, a] & ~(b[2:, a, a] & b[:-2, a, a] & b[a, 2:, a] & b[a, :-2, a] & b[a, a, 2:] & b[a, a, :-2])
    for at, up in ((y <= TOP + 16, 0), (y > TOP + 16, 1)):
        spot = wave(rnd, n, 9) + .5 * wave(rnd, n, 4) + .25 * rnd.uniform(-1, 1, (n, n))
        land.b[skin & at & (spot > .22 + .25 * far)] = sculk
        land.b[skin & at & (spot < -.75)] = tuff
        land.b[skin & at & (np.abs(spot + .5) < .06)] = rubble
    grown = grow(land, "ancient_city/city_center", (0, 0), y=TOP, seed=seed, depth=7, reach=110)
    tiles = [land.id(state(s)) for s in ("deepslate_tiles", "deepslate_tiles", "cracked_deepslate_tiles", "deepslate_bricks")]
    x0, z0 = SPOT[0] + HALF, SPOT[2] + HALF  # mend the avenue where he stands and the camera is; the rest stays a ruin
    way = land.b[SPOT[1] - 1 - land.y0, z0 - 2:z0 + 3, x0 - 14:x0 + 7]
    way[way == 0] = rnd.choice(tiles, way.shape)[way == 0]
    land.b[SPOT[1] - land.y0:SPOT[1] - land.y0 + 6, z0 - 2:z0 + 3, x0 - 14:x0 + 7] = 0
    return land, grown


if __name__ == "__main__":
    from mineimator.config import work
    land, grown = city()
    land.save(work() / "worlds/ancient-city-cave/region")
    print(len(grown), "pieces;", len({n for n, _ in grown}), "kinds")
