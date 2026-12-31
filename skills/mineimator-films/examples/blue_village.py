"""The blue village: a yellow path along the picture, houses behind it, a grown village and hills further back. And flat textures out of the user's own game.

The finished world and the pack hold Minecraft's own things: use them in films, don't pass them on. usage: python blue_village.py"""
import io
import json
import random
import zipfile
from collections import Counter

import numpy as np
from PIL import Image, ImageEnhance

from mineimator.config import work
from mineimator.scene import assets_dir
from mineimator.structures import grow, place
from mineimator.world_map import Land, state

TOP = 70  # the grass; the scene's height 0 is on top of it
X0, X1, Z0, Z1 = -144, 144, -176, 32


def hills(x, z):
    """Flat where people walk, then waves that get higher the further away they are."""
    far = np.clip((-z - 62) / 60, 0, 1) + np.clip((np.abs(x) - 80) / 50, 0, 1) * np.clip((-z - 6) / 30, 0, 1)
    return np.round(TOP + np.clip(far, 0, 1.3) * (13 + 8 * np.sin(x / 19 + 1) + 6 * np.sin(z / 13 + x / 31))).astype(int)


def village(front=False):
    """`front`: the meadow on the other side of the path gets trees and houses too, for a film that looks along the path."""
    land, rnd = Land.blank(X0, Z0, X1, Z1), random.Random(4)
    zz, xx = np.meshgrid(np.arange(land.b.shape[1]) + land.z0, np.arange(land.b.shape[2]) + land.x0, indexing="ij")
    high = np.maximum(hills(xx, zz), TOP)
    for y in range(50, int(high.max()) + 1):
        layer = land.b[y - land.y0]
        layer[y < high - 3], layer[(y >= high - 3) & (y < high)], layer[y == high] = land.id(state("stone")), land.id(state("dirt")), land.id(state("grass_block"))

    def put(x, h, z, text):  # h = 1 stands on the grass of the flat part
        land.b[TOP + h - land.y0, z - land.z0, x - land.x0] = land.id(state(text))
    grow(land, "village/plains/town_centers", (6, -44), seed=5, depth=5, reach=46, keep=[(X0, -27, X1, Z1)])
    for name, x, z, turn in ROW + FRONT * front:
        place(land, f"village/plains/houses/plains_{name}", (x, z), turn=turn)
    ground = land.ground()

    def tree(x, z, high):
        foot = int(ground[z - land.z0, x - land.x0]) - TOP
        for h in range(3, high + 3):
            r = 1 if h > high else 2
            for a in range(-r, r + 1):
                for b in range(-r, r + 1):
                    if abs(a) + abs(b) < 2 * r or rnd.random() < .4:
                        put(x + a, foot + h, z + b, "oak_leaves[persistent=true]")
        for h in range(1, high + 1):
            put(x, foot + h, z, "oak_log")
    for x, z, high in TREES + FRONT_TREES * front:
        tree(x, z, high)
    taken = land.like("oak", "cobblestone", "log", "planks", "path").any(0)
    for _ in range(230):  # woods on the hills
        x, z = rnd.randrange(X0 + 4, X1 - 4), rnd.randrange(Z0 + 4, -70)
        if not taken[z - 3 - land.z0:z + 4 - land.z0, x - 3 - land.x0:x + 4 - land.x0].any():
            tree(x, z, rnd.randrange(5, 8))
    for x in range(X0, X1):  # the path, with a worn edge
        for z in range(-2, 3):
            if abs(z) < 2 or rnd.random() < .35:
                put(x, 0, z, "dirt_path")
        if not any(abs(x - a) < 3 for a in GAPS):
            put(x, 1, -6, "oak_fence[east=true,west=true]")
    for _ in range(520):  # flowers and grass behind the path; in front of it they would hide feet
        x, z = rnd.randrange(-70, 70), rnd.randrange(-26, -2)
        if land.b[TOP + 1 - land.y0, z - land.z0, x - land.x0] == 0 and ground[z - land.z0, x - land.x0] == TOP and land.states[land.b[TOP - land.y0, z - land.z0, x - land.x0]]["Name"].endswith("grass_block"):
            put(x, 1, z, rnd.choice(("short_grass", "short_grass", "short_grass", "poppy", "dandelion", "cornflower", "oxeye_daisy")))
    for x, z in ((-13, -8), (-12, -8), (18, -9)):
        put(x, 1, z, "hay_block")
    put(-13, 2, -8, "hay_block")
    more = random.Random(7)
    for _ in range(420 * front):
        x, z = more.randrange(-70, 70), more.randrange(3, 28)
        if land.b[TOP + 1 - land.y0, z - land.z0, x - land.x0] == 0 and ground[z - land.z0, x - land.x0] == TOP:
            put(x, 1, z, more.choice(("short_grass", "short_grass", "poppy", "dandelion", "cornflower", "oxeye_daisy")))
    return land


FRONT = (("small_house_2", -31, 15, 2), ("small_house_3", -17, 18, 2), ("medium_house_2", 1, 19, 2), ("small_house_8", 14, 17, 2), ("small_house_1", 27, 16, 2))
FRONT_TREES = ((-24, 11, 6), (-38, 10, 5), (-9, 20, 6), (8, 11, 5), (21, 12, 6), (34, 10, 5), (43, 13, 6), (-46, 12, 6))
ROW = (("small_house_1", -24, -14, 0), ("small_house_4", -8, -15, 0), ("medium_house_1", 7, -17, 0), ("small_house_3", 21, -14, 0), ("big_house_1", 38, -18, 0), ("small_house_6", -41, -15, 0))
TREES = ((-16, -10, 5), (14, -11, 6), (29, -10, 5), (-33, -9, 6), (-2, -24, 6), (47, -10, 6), (-50, -9, 5))
GAPS = (-24, 7, 38)


LIGHTER = {"grass_block_top": (1.3, 1.22, 1.0), "grass_block_side_overlay": (1.3, 1.22, 1.0), "short_grass": (1.3, 1.22, 1.0), "oak_leaves": (1.15, 1.12, 1.0), "dirt_path": (1.38, 1.36, 1.15)}  # the yellow-green and the pale path of a bright day


def flat_pack(out):
    """A resource pack with every block of the user's own Minecraft in 3 to 4 plain colours: noise goes, lines stay."""
    def plain(img):
        img = img.convert("RGBA")
        a = np.array(img.getchannel("A"))
        seen = a > 0
        if len({*map(tuple, np.array(img)[seen][:, :3])}) < 4:
            return img
        n = 3
        rgb = np.array(img.convert("RGB"))
        flat = Image.fromarray(rgb[seen].reshape(1, -1, 3)).quantize(n, Image.Quantize.MEDIANCUT, kmeans=3)
        colours, idx = np.array(flat.getpalette()[:n * 3]).reshape(-1, 3), np.full(a.shape, -1)
        idx[seen] = np.array(flat).ravel()
        for _ in range(2):  # a pixel alone among others takes their colour
            old = idx.copy()
            for y, x in zip(*np.nonzero(seen)):
                near = [old[(y + dy) % a.shape[0], (x + dx) % a.shape[1]] for dy, dx in ((0, 1), (0, -1), (1, 0), (-1, 0))]
                if near.count(old[y, x]) < 2:
                    c, k = Counter(v for v in near if v >= 0).most_common(1)[0] if any(v >= 0 for v in near) else (old[y, x], 0)
                    idx[y, x] = c if k > 1 else old[y, x]
        colours = colours.mean(0) + .7 * (colours - colours.mean(0))  # calmer
        new = colours[idx.clip(0)].astype(np.uint8)
        return ImageEnhance.Color(Image.merge("RGBA", (*Image.fromarray(new).split(), Image.fromarray(a)))).enhance(1.12)
    out.parent.mkdir(parents=True, exist_ok=True)
    with zipfile.ZipFile(out, "w") as z:
        z.writestr("pack.mcmeta", json.dumps({"pack": {"pack_format": 34, "description": "flat"}}))
        for f in sorted((assets_dir() / "textures/block").glob("*.png")):
            img = Image.open(f)
            if img.width == img.height == 16:
                b = io.BytesIO()
                img = plain(img)
                if light := next((v for k, v in LIGHTER.items() if f.stem.startswith(k)), None):
                    img = Image.merge("RGBA", [c.point(lambda v, m=m: min(255, int(v * m))) for c, m in zip(img.split(), (*light, 1))])
                img.save(b, "PNG")
                z.writestr(f"assets/minecraft/textures/block/{f.name}", b.getvalue())


if __name__ == "__main__":
    village().save(work() / "worlds/blue-village/region")
    flat_pack(work() / "packs/flat.zip")
