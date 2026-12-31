"""The school hall with its photo corner, before and after the bang, and four things Minecraft doesn't have: a photo camera, a sun lamp, a locker, a globe.

The hall is a small world of its own, like arena.py: x runs right, z towards the camera, in blocks; h = 1 is the first block above the floor.
The things are Java block models (.json), the kind Blockbench saves: boxes in 1/16 block with a picture on them.
"""
import json
import random
from pathlib import Path

from PIL import Image, ImageDraw

import school
from mineimator.structures import grow, stamp
from mineimator.world_map import Land, state

OUTSIDE = (-11, -9, 17, 12)  # x0, z0, x1, z1 of the whole set
X0, X1, Z0, Z1 = -9, 14, -7, 9  # the walls
CLOTH = range(-4, 5)
HX, HZ, TOP = -589, -712, 97  # where the middle of the hall stands in the landscape, and the height of its grass


def hall(ruined=False):
    land, rnd = Land.blank(*OUTSIDE), random.Random(7)

    def put(x, h, z, text):
        land.b[63 + h - land.y0, z - land.z0, x - land.x0] = land.id(state(text))
    for x in range(X0, X1 + 1):
        for z in range(Z0, Z1 + 1):
            side, end = x in (X0, X1), z in (Z0, Z1)
            pillar = (side and end) or (end and x in (-5, 5)) or (side and z == 1)
            put(x, 0, z, "birch_planks")
            put(x, 7, z, "dark_oak_log[axis=x]" if z % 5 == 1 else "spruce_planks")
            for h in range(1, 7):
                if pillar:
                    put(x, h, z, "oak_log")
                elif side or end:
                    window = 2 - (z == Z1) < h < 6 and (z == Z1 or (side and abs(z - 1) in (2, 3, 4)))
                    put(x, h, z, "air" if window else "stone_bricks" if h == 1 else "white_terracotta")
    for x in CLOTH:
        for h in range(1, 7):
            put(x, h, Z0 + 1, "light_blue_wool" if h < 6 else "dark_oak_planks")
        for z in (-5, -4):
            put(x, 1, z, "oak_planks")  # the step for the back row
    for x, z in ((-3, 3), (3, 3), (9, 3), (9, -2)):
        put(x, 7, z, "glowstone")
    if ruined:  # a hole behind the back row, black round the edge
        for x in range(X0, 9):
            for h in range(0, 8):
                for z in range(Z0, 2):
                    far = ((x - .3) ** 2 + (h - 2.5) ** 2 * 1.3 + ((z + 5) * 1.5) ** 2) ** .5 + rnd.uniform(-.7, .7)
                    if far < 4.7 and h:
                        put(x, h, z, "air")
                    elif far < 5.5 and land.b[63 + h - land.y0, z - land.z0, x - land.x0]:
                        put(x, h, z, rnd.choice(("coal_block", "cobblestone", "blackstone")))
    return land


def campus(coast):
    """The grounds: the school of lesson two across the yard, the villager's house and a village in the valley behind the hall, trees and a swing.

    `coast` is a real landscape of your own; without it the land is flat. The hall looks west there: hall x, z is block HX + z, HZ - 1 - x.
    """
    coast, rnd = Path(coast), random.Random(3)
    land = Land(coast) if coast.is_dir() else Land.flat(-880, -768, -512, -430, TOP)
    assert land.level((-573, -711), (30, 22), blend=22, clear=(30, 22)) == TOP
    low = land.level((HX - 23, HZ + 6), (8, 8), blend=10, clear=(8, 8))  # seen through the hole at the end
    yard, garden = (HX - 14, HZ - 20, -541, HZ + 22), (HX - 32, HZ - 3, HX - 14, HZ + 15)
    grow(land, "village/plains/town_centers", (HX - 42, HZ + 24), seed=2, depth=6, reach=60, step=6, keep=[yard, garden])

    def put(x, h, z, text):  # x, z in the landscape
        land.b[TOP + h - land.y0, z - land.z0, x - land.x0] = land.id(state(text))
    for x in range(X0, X1 + 1):
        for z in range(Z0, Z1 + 1):
            put(HX + z, 0, HZ - 1 - x, "air")  # the hall brings its own floor
    stamp(land, school.school(), (-562, TOP + 1, HZ + 6), turn=1)
    stamp(land, school.house(), (HX - 18, low + 1, HZ + 6))
    for x in range(HX + Z1 + 1, -565):  # the path between the two
        for z in range(HZ + 10, HZ + 13):
            put(x, 0, z, rnd.choice(("gravel", "gravel", "andesite", "coarse_dirt")))
    ground = land.ground()
    behind = [(HX - 33 - i % 2 * 4, HZ - 4 + i * 4, 7 + i % 3) for i in range(8)]  # they hide the bare slope across the valley
    for x, z, high in ((-566, HZ - 4, 5), (-566, HZ + 21, 6), (-574, HZ - 6, 5), (HX - 3, HZ - 19, 5), *behind):
        foot = int(ground[z - land.z0, x - land.x0]) - TOP
        for h in range(3, high + 3):
            r = 1 if h > high else 2 if high < 7 or h > high - 1 else 3
            for a in range(-r, r + 1):
                for b in range(-r, r + 1):
                    if abs(a) + abs(b) < 2 * r - (r == 3) or rnd.random() < .3:
                        put(x + a, foot + h, z + b, "oak_leaves[persistent=true]")
        for h in range(1, high + 1):
            put(x, foot + h, z, "oak_log")
    for a in range(3, 12):  # windows in the school's front, which was only a wall behind the blackboard in lesson two
        if a % 4:
            for h in (3, 4):
                put(-556, h, HZ + 6 + a, "glass")
    for a in range(6):  # a swing
        put(-573, 5, HZ + a, "spruce_log[axis=z]")
        for h in range(1, 5):
            if a in (0, 5):
                put(-573, h, HZ + a, "spruce_fence")
            elif a in (1, 4):
                put(-573, h, HZ + a, "iron_chain" if h > 1 else "oak_slab[type=top]")
    return land


def _tex(color, *marks, noise=9):
    """A 16x16 picture: one colour, a little uneven, with rectangles (x0, y0, x1, y1, colour)."""
    rnd, img = random.Random(color), Image.new("RGB", (16, 16), color)
    for x in range(16):
        for y in range(16):
            n = rnd.randint(-noise, noise)
            img.putpixel((x, y), tuple(max(0, min(255, c + n)) for c in img.getpixel((x, y))))
    for *box, c in marks:
        ImageDraw.Draw(img).rectangle(box, fill=c)
    return img


TEXTURES = {
    "wood": _tex("#6B4426", (0, 5, 15, 5, "#543319"), (0, 11, 15, 11, "#543319")), "black": _tex("#26262C", noise=4), "brass": _tex("#C9973A"),
    "lens": _tex("#C9973A", (3, 3, 12, 12, "#14141C"), (5, 5, 8, 7, "#5A78B0")), "steel": _tex("#5F7C9E"),
    "sun": _tex("#FFE36A", (2, 2, 13, 13, "#FFF7B8"), (4, 4, 11, 11, "#FFFFFF"), noise=2),
    "locker_top": _tex("#7C99BB", (1, 1, 14, 15, "#66829F"), (4, 4, 11, 4, "#2E3C4E"), (4, 6, 11, 6, "#2E3C4E"), (4, 8, 11, 8, "#2E3C4E")),
    "locker": _tex("#7C99BB", (1, 0, 14, 14, "#66829F"), (11, 1, 12, 4, "#E8E8E8")),
    "sea": _tex("#3A78C8", (2, 3, 6, 8, "#5FA84A"), (5, 7, 8, 12, "#5FA84A"), (10, 4, 14, 7, "#5FA84A"))}


def _box(a, b, tex, turn=None, **faces):
    """`turn` is (axis, degrees, middle); degrees in steps of 22.5. faces: another picture on one side, north=away from the camera."""
    b_ = {"from": a, "to": b, "faces": {d: {"uv": [0, 0, 16, 16], "texture": "#" + faces.get(d, tex)} for d in ("up", "down", "north", "south", "east", "west")}}
    return {**b_, "rotation": {"axis": turn[0], "angle": turn[1], "origin": turn[2]}} if turn else b_


PROPS = {
    "photo_camera": [_box([7, 0, 7], [9, 21, 9], "wood", ("z", 22.5, [8, 21, 8])), _box([7, 0, 7], [9, 21, 9], "wood", ("z", -22.5, [8, 21, 8])),
                     _box([7, 0, 7], [9, 21, 9], "wood", ("x", -22.5, [8, 21, 8])), _box([5, 20, 5], [11, 21, 13], "brass"),
                     _box([3, 21, 5], [13, 31, 14], "wood", south="black"), _box([5, 23, 1], [11, 29, 5], "black"), _box([5.5, 23.5, -1], [10.5, 28.5, 1], "brass", north="lens")],
    "sun_lamp": [_box([7, 0, 7], [9, 16, 9], "steel"), _box([2, 0, 7], [14, 1, 9], "steel"), _box([7, 0, 2], [9, 1, 14], "steel"), _box([0, 16, 7], [16, 32, 10], "steel", north="sun")],
    "locker": [_box([0, 0, 0], [16, 16, 16], "steel", south="locker"), _box([0, 16, 0], [16, 32, 16], "steel", south="locker_top")],
    "globe": [_box([4, 0, 4], [12, 1, 12], "wood"), _box([7.5, 1, 7.5], [8.5, 4, 8.5], "brass"), _box([4, 4, 4], [12, 12, 12], "sea", ("z", 22.5, [8, 8, 8]))]}


def prop(p, name, folder, label=""):
    folder = Path(folder)
    folder.mkdir(parents=True, exist_ok=True)
    used = {f["texture"][1:] for b in PROPS[name] for f in b["faces"].values()}
    for t in used:
        TEXTURES[t].save(folder / f"{t}.png")
    (folder / f"{name}.json").write_text(json.dumps({"textures": {t: t for t in sorted(used)}, "elements": PROPS[name]}))
    return p.model(folder / f"{name}.json", label=label)


def card(picture, out, gold=False):
    """A frame of the film as a photo with a white edge, or in a gold frame."""
    img = Image.open(picture).convert("RGB")
    w = img.height * 3 // 2
    img = img.crop(((img.width - w) // 2, 0, (img.width + w) // 2, img.height)).resize((720, 480))
    big = Image.new("RGB", (784, 544 if gold else 568), "#E9B838" if gold else "#F7F5EF")
    if gold:
        ImageDraw.Draw(big).rectangle((10, 10, 773, 533), outline="#FFE07A", width=6), ImageDraw.Draw(big).rectangle((24, 24, 759, 519), fill="#8A5F14")
    big.paste(img, (32, 32))
    big.save(out)
    return out


def finder(out):
    """What one sees through the photo camera: see-through, with four corners and a cross."""
    img = Image.new("RGBA", (320, 180), (0, 0, 0, 0))
    d = ImageDraw.Draw(img)
    for x, y, sx, sy in ((14, 12, 1, 1), (305, 12, -1, 1), (14, 167, 1, -1), (305, 167, -1, -1)):
        for a, b in ((26, 2), (2, 26)):
            d.rectangle((min(x, x + a * sx), min(y, y + b * sy), max(x, x + a * sx), max(y, y + b * sy)), fill="white")
    d.rectangle((153, 89, 167, 90), fill=(255, 255, 255, 200)), d.rectangle((159, 83, 160, 97), fill=(255, 255, 255, 200))
    img.save(out)
    return out
