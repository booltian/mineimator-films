"""Light in the dark: the warden on the avenue of an ancient city, the portal behind him. One shot of 6 s at 24 fps. usage: python warden_light.py [plain]

Needs mineimator 1.11.1 or later. How the light was found, and what went wrong: warden_light.md
The beam and the soft rings show only in high quality: preview with `high`, and don't judge the light by a normal draft.

0-72     he breathes, head low, and sniffs to one side and the other
72-88    he draws himself up
88-130   he roars; every flame burns stronger
130-144  he looks at us

With `plain` the same shot has a night sky and one white lamp, to compare.
"""
import math
import random
import sys

import numpy as np
from PIL import Image

from mineimator import PaintedFace, Project
from mineimator.config import assets_dir, work
from mineimator.world_map import fresh

import ancient_city as city

LIT = "plain" not in sys.argv
END = 144
p = Project("Warden light, example" if LIT else "Warden light, plain example", 1920, 1080, 24, "balanced")
LAND = work() / "worlds/ancient-city-cave/region"
if not fresh(LAND, city.__file__):
    city.city()[0].save(LAND)
p.world(LAND, (-84, 60, -100), (110, 131, 100), origin=city.SPOT, turn=90)  # the camera looks east
ART = work() / "scenes/warden_light"  # pictures of soft light, made below
ART.mkdir(parents=True, exist_ok=True)

# the warden, and two copies of him that show only what glows in the game; their skins are the ones Mine-imator unpacks at its first start
skin = assets_dir() / "textures/entity/warden"
warden = p.char("warden", "Warden").at(0, 0, 0)
spots, heart = (p.char("warden", n, skin=skin / f).at(0, 0, 0) for n, f in (("Spots", "warden_bioluminescent_layer.png"), ("Heart", "warden_heart.png")))
ALL = (warden, spots, heart)
face = PaintedFace(warden)  # without a style: a warden has no eyes


def pose(part, f, ease="easeinoutsine", **v):
    for w in ALL:
        w[part].key(f, ease, **v)


for f in range(0, 73, 24):  # he breathes, head low
    pose("body", f, rot_x=4 if f % 48 else 6)
pose("head", 0, rot_x=16, rot_z=-14), pose("head", 30, rot_x=16, rot_z=-14), pose("head", 48, rot_x=12, rot_z=12), pose("head", 66, rot_x=14, rot_z=10)
pose("body", 80, "easeinquad", rot_x=-8), pose("body", 90, rot_x=22), pose("body", 128, rot_x=20), pose("body", 143, rot_x=8)
pose("head", 80, "easeinquad", rot_x=-14, rot_z=0), pose("head", 90, rot_x=-26), pose("head", 128, rot_x=-24), pose("head", 143, rot_x=6)
for side, s in (("right", -1), ("left", 1)):
    a = f"{side}_arm"
    pose(a, 0, rot_x=0, rot_y=4 * s), pose(a, 66), pose(a, 80, "easeinquad", rot_x=10, rot_y=8 * s), pose(a, 90, rot_x=34, rot_y=26 * s), pose(a, 128, rot_x=32, rot_y=24 * s), pose(a, 143, rot_x=6, rot_y=8 * s)

face.pose(0, "neutral", over=0).pose(66, "neutral").pose(84, "furious", over=5, open=1, wide=1, vein=0).pose(126, "angry", over=8)
for w in (spots, heart):  # the face moves his feelers; the copies follow
    for part in ("right_tendril", "left_tendril"):
        w[part].d["keyframes"] = {f: dict(k) for f, k in warden[part].d["keyframes"].items()}

cam = p.camera()
view = dict(cam_fov=40)
if LIT:
    view |= dict(cam_light_management=True, cam_tonemapper=2, cam_exposure=1.25, cam_gamma=2.2, cam_bloom=True, cam_bloom_threshold=.95, cam_bloom_radius=6, cam_bloom_intensity=.22,
                 cam_vignette=True, cam_vignette_softness=.9, cam_vignette_strength=.55, cam_dof=True, cam_dof_depth=115, cam_dof_range=50, cam_dof_fade_size=900, cam_dof_blur_size=.006)
cam.last.update({k.upper(): v for k, v in view.items()})
cam.look(0, (26, 176, 20), (8, 0, 42), "easeinoutsine")
cam.look(84, (20, 146, 13), (8, 0, 44), "linear", cam_shake=True, cam_shake_strength_x=1.6, cam_shake_strength_y=0, cam_shake_strength_z=1.6, cam_shake_speed_x=6, cam_shake_speed_z=6)
cam.look(128, (18, 136, 12), (8, 0, 45), "linear", cam_shake=False)
cam.look(END - 1, (18, 134, 12), (8, 0, 45), "instant")

BEATS = [0, 30, 60, 78, 96, 106, 116, 126]  # his heart, for the ear and for the light
left = lambda f, most: min(most, (END - f) / 24)  # no sound longer than the picture
for i, f in enumerate(BEATS):
    p.sound(f"minecraft:mob/warden/heartbeat_{i % 4 + 1}", f, .8, length=left(f, 1), fade=.1)
p.sound("minecraft:ambient/cave/cave14", 0, .35, length=END / 24, fade=1)
p.sound("minecraft:mob/warden/sniff_2", 32, .5, length=2, fade=.2)
p.sound("minecraft:mob/warden/roar_1", 82, 1, length=left(82, 9), fade=.5)

for x, y, n in ((2, 1, 4), (2, 0, 2), (2, -3, 3)):  # the source of the warm light has to be seen
    p.block("candle", (x, y, 0), label="Candles", candles=n, lit=True)

if not LIT:
    p.sky().key(0, bg_ground_show=False, bg_sky_time=180, bg_ambient_color="#50505A")
    p.light("Lamp").at(60, 160, 120, light_color="#FFFFFF", light_range=500, light_strength=1.5)
    for w in (spots, heart):
        w.key(0, visible=False)
    print(p.save(), END)
    sys.exit()

# ---- the light
p.sky().key(0, bg_ground_show=False, bg_sky_time=-40, bg_sky_rotation=0, bg_sky_clouds_show=False, bg_sky_color="#020709", bg_sunlight_color="#000000", bg_ambient_color="#0B1A24",
            bg_fog_distance=3000, bg_fog_size=2700, bg_fog_custom_color=True, bg_fog_color="#07222B", bg_fog_custom_object_color=True, bg_fog_object_color="#07222B")


def card(name, w, h, fn):
    """A picture of soft light: fn gives 0 to 1 for x and y from -1 to 1 (y: 1 is the top)."""
    y, x = np.mgrid[1:-1:h * 1j, -1:1:w * 1j]
    a = np.zeros((h, w, 4), np.uint8)
    a[..., :3], a[..., 3] = 255, (np.clip(fn(x, y), 0, 1) * 255).astype(np.uint8)
    Image.fromarray(a).save(ART / f"{name}.png")
    return ART / f"{name}.png"


def glow(name, image, color, strength, foot, wide, high, **turn):
    """A card that is only light: drawn as anything but glow it would hide what is behind it. Its handle is the middle of its lower edge."""
    s = p.shape("surface", name, image=image).set(glow=True, only_render_glow=True, shadows=False, ssao=False, fog=False, backfaces=True, texture_blur=True)
    return s.at(*foot, sca_x=wide / 16, sca_z=high / 16, mix_color=color, mix_percent=1, glow_color=color, alpha=strength, **turn)


beam = card("beam", 128, 256, lambda x, y: np.exp(-(x / (.62 - .2 * y)) ** 2 * 2.2) * (1 - x * x) ** 2 * np.clip((y + 1) / 1.4, 0, 1) ** .8)
mist = card("mist", 128, 128, lambda x, y: np.clip(1 - np.hypot(x, y), 0, 1) ** 1.6)
TILT = 22  # degrees the beam leans, for the light and for what is seen of it
FOOT = (-6, -6, 0)
HIGH = 440  # the crack in the roof
SRC = (FOOT[0] - math.tan(math.radians(TILT)) * HIGH, FOOT[1] - 40, HIGH)
p.light("Beam", spot=True).look(0, SRC, FOOT, light_color="#A8ECFF", light_range=2000, light_strength=16, light_spot_radius=16, light_spot_sharpness=.6)
for i, (dx, dy, wide, k) in enumerate(((0, -26, 120, .75), (-8, -8, 54, .55), (10, 14, 40, .35))):  # three at different depths, so it has a body
    glow(f"Shaft {i}", beam, "#7FDFFF", k, (FOOT[0] + dx, FOOT[1] + dy, -4), wide, 600, rot_y=TILT)
# the brightest place, right behind him. A glow card hides every glow card behind it, and the beam passes before the portal: so this one is a plain bright card
glow("Portal", mist, "#36DDF2", 1, (16, -1050, 60), 620, 300, emissive=1).set(only_render_glow=False, glow=False)
rnd = random.Random(3)
for i in range(40):  # dust in the light
    x, y, z, d = rnd.uniform(-75, 60), rnd.uniform(-160, 40), rnd.uniform(4, 130), rnd.uniform(-9, 9)
    p.shape("cube", f"Dust {i}").set(shadows=False, ssao=False, fog=False).at(x, y, z, 0, sca_x=(q := rnd.uniform(.015, .035)), sca_y=q, sca_z=q, mix_color="#BFF4FF", mix_percent=1, emissive=1, alpha=rnd.uniform(.3, .9), ease="linear").key(END - 1, pos_x=x + d, pos_z=z + rnd.uniform(-10, 4))


def flicker(name, at, color, range_, strength, seed, step=4):
    """A lamp for something that can be seen burning. It is brighter while he roars."""
    l, rnd = p.light(name).set(shadows=False), random.Random(seed)
    for f in range(0, END, step):
        l.key(f, "linear", pos_x=at[0], pos_y=at[1], pos_z=at[2], light_color=color, light_range=range_, light_strength=strength * rnd.uniform(.85, 1.15) * (1.6 if 88 <= f < 130 else 1))


east = lambda x, y, z: ((z + .5 - city.SPOT[2]) * 16, -(x + .5 - city.SPOT[0]) * 16, (y - city.SPOT[1]) * 16)  # from the world to the picture
for i, z in enumerate((-7, 0, 7)):
    flicker(f"Soul fire {i}", east(3, 77, z), "#1FD8F0", 520, 2.5, i)
LANTERNS = ((-54, 70, -13), (-51, 70, 13), (-44, 70, 13), (-41, 70, -13), (-34, 70, -13), (-31, 70, 13))
for i, at in enumerate(LANTERNS):
    flicker(f"Soul lantern {i}", east(*at), "#2BC4E8", 220, 2, 20 + i, 8)
flicker("Candles near", (44, 8, 22), "#FF8A2A", 130, 2.2, 10, 3)
flicker("Candles far", (40, 56, 16), "#FF8A2A", 90, 1.4, 11, 3)
for i, (x, y, z, wide, color) in enumerate([(32, -16, 10, 40, "#FF9A3A"), (32, 0, 9, 32, "#FF9A3A"), (32, 48, 9, 34, "#FF9A3A")] + [(*east(*at), 60, "#39D8FF") for at in LANTERNS]):
    glow(f"Halo {i}", mist, color, .5, (x, y + 9, z - wide / 2), wide, wide)  # a soft ring round every flame
for i, x in enumerate((-420, 0, 420)):  # so that the sculk above can be read
    p.light(f"Roof {i}").set(shadows=False).at(x, -420 - abs(x) / 2, 300, light_color="#1C8FA8", light_range=900, light_strength=1.5)

# a thin line of light along his outline, as if from the portal: lamps with shadows close behind him, and a little light goes through his edges
warden.key(0, subsurface=.3)  # more, and the beam from above burns his arm out to white
for side in ("right", "left"):  # not through his feelers: they are thin as paper and would turn white all over
    d = warden[f"{side}_tendril"].d
    d["inherit"] = {**d["inherit"], "subsurface": False}
for s in (-1, 1):
    p.light(f"Edge {s}", spot=True).look(0, (s * 22, -42, 58), (0, 0, 34), light_color="#7FE8FF", light_range=75, light_strength=3, light_size=0, light_fade_size=0, light_spot_radius=50, light_spot_sharpness=.5)

for w in (spots, heart):
    w.set(shadows=False)
    for q in w.parts.values():
        q.set(shadows=False, glow=True)
for side in ("right", "left"):  # his feelers glow all the time
    warden[f"{side}_tendril"].d["glow"] = True
    for k in warden[f"{side}_tendril"].d["keyframes"].values():
        k["EMISSIVE"] = 1
spots.key(0, emissive=1)
for f, g in zip(BEATS, BEATS[1:] + [END]):
    heart.key(f, "easeoutquad", emissive=1, alpha=1).key(f + (g - f) * .6, "easeinquad", alpha=.15)
print(p.save(), END)
