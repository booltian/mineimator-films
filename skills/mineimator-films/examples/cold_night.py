"""Cold Night, 23 s at 24 fps: a zombie comes out of the dark with his arms stretched out. He is only cold.
usage: python cold_night.py [width height] [fingers]; 1080 1920 makes the upright film

Calm acting on the normal Minecraft body: sitting, warming hands, shrugging, with poses of its own; a campfire, snow, night and
sunrise, a mob on fire, endless arms. Needs mineimator 1.13 or later. Its plan, with the review: cold_night.md

0-64    Steve lights the campfire with a torch, shivering
64-114  he sits down and warms his hands
114-180 a zombie comes out of the trees behind him, arms out
180-246 two green arms slide past his face, and nothing happens
246-304 from the side: the zombie leans over him and warms his hands; Steve shrugs
304-374 side by side; two endless black arms come in; they look along them, up, and away
374-414 the enderman, far off
414-468 the sun comes up, the fire goes out
468-560 the zombie burns, and now everyone warms his hands on him
"""
import math
import sys

from mineimator import Hands, PaintedFace, Project, act, place, walk
from mineimator.config import work
from mineimator.moves import POSES
from mineimator.world_map import fresh

import snowy_wood

fingers = "fingers" in sys.argv
w, h = map(int, sys.argv[1:3]) if len(sys.argv) > 2 else (1920, 1080)
TALL = h > w  # upright, for Shorts: the same acting, other cameras
p = Project("Cold Night" + " tall" * TALL + " fingers" * fingers + ", example", w, h, 24, "balanced")
END = 560

# poses of this film
_sit = dict(root=(0, 10, 0, 0), right_foot=(8.4, 2, 1), left_foot=(11, 2, 1.4))
POSES["warm"] = dict(**_sit, body=(3, 0, 0), head=(4, 0, 3), right_arm=(-88, 4, 10, 0), left_arm=(-84, -4, 14, 0))
POSES["cold"] = dict(**_sit, body=(8, 0, 0), head=(16, 0, -3), right_arm=(-50, 30, 70, 0), left_arm=(-50, -30, 70, 0))
POSES["seat_shrug"] = dict(**_sit, body=(-4, 0, 0), head=(2, 0, 12), right_arm=(-16, -52, 100, -10), left_arm=(-16, 52, 100, 10))
POSES["own_hands"] = dict(**_sit, body=(2, 0, 0), head=(16, 0, 0), right_arm=(-52, 6, 62, 0), left_arm=(-52, -6, 62, 0))
POSES["light_fire"] = dict(root=(1, 3, 0, 0), right_foot=(-3, 0, .6), left_foot=(4, 0, .8), body=(36, 14, 0), head=(-12, -8, 0), right_arm=(-62, 0, 6, 0), left_arm=(8, 0, 30, 10))
POSES["reach"] = dict(root=(0, 0, 0, 0), right_foot=(0, 0), left_foot=(0, 0), body=(0, 0, 0), head=(0, 0, 0), right_arm=(-88, 0, 0, 0), left_arm=(-84, 0, 0, 0))
POSES["over_him"] = dict(root=(0, .4, 0, 0), right_foot=(-2.4, 0, .6), left_foot=(1, 0, .6), body=(40, 0, 0), head=(-35, 0, 0), right_arm=(-120, -5, 2, 0), left_arm=(-117, 5, 2, 0))  # his chin just above the other one's hair
POSES["cower"] = dict(root=(0, 11.4, 0, 0), right_foot=(8, 2, 1), left_foot=(9.6, 2, 1.4), body=(8, 0, 0), head=(3, 0, 0), right_arm=(-24, 34, 96, 0), left_arm=(-24, -34, 96, 0))
for name, like in (("under_shrug", "seat_shrug"), ("under_warm", "warm")):  # the same with somebody's chin on his head: only the arms move
    POSES[name] = {**POSES["cower"], **{k: POSES[like][k] for k in ("right_arm", "left_arm")}}

# the clearing
LAND = work() / "worlds/snowy-wood/region"
if not fresh(LAND, snowy_wood.__file__):
    snowy_wood.wood().save(LAND)
p.world(LAND, (-56, 62, -56), (56, 110, 56), origin=(0, snowy_wood.TOP + 1, 0))
DAY = 440
sky = p.sky()
sky.key(0, "linear", bg_ground_show=False, bg_sky_clouds_show=False, bg_sky_time=180, bg_ambient_color="#33406A", bg_sunlight_strength=.75, bg_fog_distance=1400, bg_fog_size=900)
sky.key(414, "easeinoutsine").key(452, bg_sky_time=291, bg_ambient_color="#707CA0", bg_sunlight_strength=.55)
for high in (34, 60, 90):  # so that it snows from the first frame on
    p.particles("Snow", spawn_amount=5000, spawn_region_box_size=[340, 0, 210]).at(0, -150 if TALL else -112, high)  # none near the lens: there a flake is as big as a head

wood_dead, wood_lit = p.block("campfire", label="Logs", lit=False).at(0, 0, 0), p.block("campfire", label="Campfire", lit=True).at(0, 0, 0)
LIT = 38
wood_dead.key(0, "instant", visible=True).key(LIT, "instant", visible=False).key(DAY, "instant", visible=True)
wood_lit.key(0, "instant", visible=False).key(LIT, "instant", visible=True).key(DAY, "instant", visible=False)
glow = p.light().at(0, 0, 19, light_color="#FF9A40", light_range=150, light_strength=0, visible=False)
glow.key(LIT - 1, "instant").key(LIT, "linear", visible=True, light_strength=3.4)
for i, f in enumerate(range(LIT + 5, DAY - 8, 4)):
    glow.key(f, "linear", light_strength=2.1 + .22 * math.sin(i * 2.3) + .14 * math.sin(i * 5.1))
glow.key(DAY - 6, "linear").key(DAY, "instant", light_strength=0, visible=False)
smoke = p.particles("Smoke", label="Smoke of the fire", size=.6).at(0, 0, 8, spawn=False)
smoke.key(0, "instant").key(DAY - 4, "instant", spawn=True).key(DAY + 14, "instant", spawn=False).key(468, "instant", clear=True).key(469, "instant", clear=False)

# cast
steve, zombie, ender = p.char("human", "Steve").at(-6, -20, 0), p.char("zombie", "Zombie").at(0, -700, 0), p.char("enderman", "Enderman").at(118, -30, 0)
sf, zf, ef = PaintedFace(steve), PaintedFace(zombie), PaintedFace(ender)
sh, zh = (Hands(steve), Hands(zombie)) if fingers else (None, None)
SEAT, SEAT2 = (-9, -27), (13, -27)
turn_to = lambda a, b: math.degrees(math.atan2(b[0] - a[0], b[1] - a[1]))
TURN, TURN2 = turn_to(SEAT, (0, 0)), turn_to(SEAT2, (0, 0))


def sound(name, frame, volume=1.0, pitch=1.0, **piece):
    p.sound("minecraft:" + name, frame, volume, pitch, **piece)


def hands(h, frame, name, side=None, over=4):
    if h:
        h.pose(frame, name, side, over=over)


def sway(mob, start, end, x=(-88, -84), by=3, every=9):
    """Hands over a fire: up and down in turn."""
    for i, f in enumerate(range(start, end, every)):
        for side, a, m in (("right", x[0], 1), ("left", x[1], -1)):
            mob[f"{side}_arm"].key(f, "easeinoutsine", rot_x=a + by * m * (-1) ** i)


def shiver(mob, start, end, by=1.6):
    for i, f in enumerate(range(start, end, 2)):
        mob["body"].key(f, "linear", rot_z=mob["body"].last.get("ROT_Z", 0) + by * (-1) ** i * (1 if i else .5))


# 1. cold
place(steve, 0, (-6, -20), turn_to((-6, -20), (0, 0)), "torch")
torch = p.block("torch", parent=steve["right_arm"], label="Torch").at(0, -3, -8.6, rot_x=90)
torch.key(0, "instant").key(64, "instant", visible=False)
spark = p.light(parent=steve["right_arm"]).at(0, 9, -9, light_color="#FFB060", light_range=70, light_strength=1.3).set(shadows=False)
spark.key(0, "instant").key(64, "instant", visible=False, light_strength=0)
hands(sh, 0, "relaxed", over=0), hands(sh, 0, "grip", "right", over=0)
sf.pose(0, "worried", over=0, teeth="clench", gaze=(0, -.3))
shiver(steve, 1, 22)
act(steve, 34, "light_fire")
sf.pose(40, "surprised", over=3).pose(52, "happy")
sound("entity/player/hurt/freeze_hurt1", 6, .35), sound("fire/ignite", LIT - 1, .9)
for f in range(LIT + 4, DAY - 30, 44):
    sound("fire/fire", f, .32)

# 2. warm
place(steve, 64, SEAT, TURN, "cold")
hands(sh, 64, "open", over=0)
act(steve, 78, "warm")
sf.pose(64, "worried", over=0).pose(76, "relieved", sweat=0)
sway(steve, 87, 124)

# 3. behind you
zombie.key(0, "instant", visible=False).key(113, "instant", visible=True)  # he comes with the cut, not before
back = 9.6
BEHIND = (SEAT[0] - back * math.sin(math.radians(TURN)), SEAT[1] - back * math.cos(math.radians(TURN)))
place(zombie, 114, (0, -102), turn_to((0, -102), BEHIND), "reach")
hands(zh, 114, "relaxed", over=0)
there = walk(zombie, 115, BEHIND, free=("right_arm", "left_arm"))
sway(zombie, 116, 178, x=(-103, -99), by=3, every=12)
zf.pose(100, "neutral", over=0)
sound("mob/zombie/say1", 124, .9)
for i, f in enumerate(range(120, 178, 12)):
    sound(f"step/snow{i % 4 + 1}", f, .3 + .05 * i)
sf.pose(128, "neutral", gaze=(0, 0), over=2).pose(140, "worried", gaze=(1, .1), sweat=1).pose(156, "scared", gaze=(0, .2))
steve["head"].key(127, "easeoutcubic").key(131, rot_x=-2, rot_y=0).key(150)

# 4. two arms
place(zombie, 180, BEHIND, TURN, "reach")  # square behind him, so that one arm passes on each side of his head
sway(zombie, 180, 190, x=(-103, -99), by=1)
act(zombie, 206, "over_him")
hands(zh, 196, "open")
sway(zombie, 215, 300, x=(-120, -117), by=2.5)
act(steve, 198, "cower")
sf.pose(190, "shocked", over=2).pose(200, "scared", eyes="squeeze", teeth="clench", over=2).pose(224, "worried", eyes="", left=0, right=1, gaze=(1, 0), over=2).pose(236, "neutral", gaze=(1, 0), over=3)
shiver(steve, 199, 221)
sound("mob/zombie/say2", 194, .7)

# 5. he is only cold
zf.pose(238, "relieved", sweat=0, over=0)
sound("mob/zombie/say3", 254, .55, .8)
sf.pose(248, "neutral", gaze=(-.8, .8)).pose(270, "bored", gaze=(0, 0)).pose(292, "relieved", sweat=0)
steve["head"].key(248, "easeinoutsine").key(256, rot_z=-9).key(266).key(272, rot_z=0)
act(steve, 282, "under_shrug")
act(steve, 298, "under_warm")

# 6. side by side
place(zombie, 304, SEAT2, TURN2, "warm")
sway(steve, 305, 344), sway(zombie, 308, 344, x=(-84, -88))
zf.pose(304, "relieved", sweat=0, over=0)
ender.key(0, "instant", visible=False).key(372, "instant", visible=True, rot_z=turn_to((118, -30), (8, -4)))  # not at 304: the side shot before it would see him
ender["body"].key(0, rot_x=6)


def long_arm(side):
    """A black beam from his shoulder; a body part can't be stretched. Gives a function that points it at a place, `short` units too short."""
    m, face = 1 if side == "right" else -1, math.radians(turn_to((118, -30), (8, -4)))
    ender[f"{side}_arm"].key(0, "instant", visible=False)
    root = (118 - 5 * m * math.cos(face), -30 + 5 * m * math.sin(face), 40)
    pivot = p.folder(f"Long arm, {side}").at(*root)
    beam = p.block("concrete", parent=pivot, label=f"Beam, {side}", color="black").at(0, 0, 0, sca_x=.14, sca_y=.14, sca_z=7)
    beam.key(0, "instant", visible=False)

    def point(f, to, short=0, ease="easeinoutsine", nod=0):
        d = [b - a for a, b in zip(root, to)]
        flat = math.hypot(*d[:2])
        pivot.key(f, ease, rot_z=math.degrees(math.atan2(d[0], d[1])), rot_x=-90 + math.degrees(math.atan2(-d[2], flat)) + nod)
        beam.key(f, ease, pos_z=-math.hypot(flat, d[2]) + short, visible=f > 304)
    return point


BURN = 476
for side, m in (("right", 1), ("left", -1)):
    point, over_fire, over_him = long_arm(side), (7, 2 - 3 * m, 11.8 + 2 * m), (24, -23 - 3.5 * m, 14.5 + 1.5 * m)  # he looks to -X: his right is -Y, or the arms cross
    point(304, over_fire, 80), point(316, over_fire, 80, "easeoutcubic"), point(334, over_fire)
    for i, f in enumerate(range(344, BURN + 34, 10)):
        point(f, over_fire, nod=.6 * (-1) ** i)  # both together: in turn, one hides the other
    point(BURN + 38, over_fire), point(BURN + 50, over_him)
    for i, f in enumerate(range(BURN + 60, END, 10)):
        point(f, over_him, nod=.6 * (-1) ** i)
ef.pose(300, "neutral", over=0)
ender["head"].key(0, emissive=.8)
p.light().at(88, 24, 60, light_color="#7FA0FF", light_range=130, light_strength=1.1).set(shadows=False).key(0, "instant", visible=False).key(374, "instant", visible=True).key(414, "instant", visible=False)
for who, face, look in ((steve, sf, -1), (zombie, zf, -1)):
    face.pose(328, "surprised", gaze=(look, -.2), over=3).pose(342, "surprised", gaze=(look, .5)).pose(354, "worried", gaze=(0, 0), over=2, sweat=1)
    hd = who["head"]
    hd.key(328, "easeoutcubic").key(334, rot_z=22 if who is steve else 30, rot_x=6).key(340, "easeinoutsine").key(347, rot_z=52 if who is steve else 60, rot_x=-16).key(352, "easeoutcubic").key(356, rot_z=-4, rot_x=2)
sound("mob/endermen/idle3", 338, .8)
for who in (steve, zombie):
    for side in ("right", "left"):
        who[f"{side}_arm"].key(414, "easeinoutsine")

# 8. morning
for face in (sf, zf):
    face.pose(414, "relieved", sweat=0, over=0).pose(DAY + 1, "surprised", gaze=(0, -.4), over=2).pose(DAY + 14, "sad", gaze=(0, -.5))
for who in (steve, zombie):
    who["head"].key(414, "instant", rot_z=0, rot_x=4, rot_y=0).key(DAY + 6, "easeinoutsine").key(DAY + 16, rot_x=16)
sound("random/fizz", DAY - 2, .5)

# 9. the new fire
for name, y, wide, deep, high in (("behind", -6, 1.2, .5, 1.7), ("on", 0, 1, .8, .62)):  # his face stays free
    flame = p.block("fire", label=f"Fire {name} him").at(SEAT2[0], SEAT2[1] + y, 0, sca_x=wide, sca_y=deep, sca_z=high, visible=False)
    flame.key(0, "instant").key(BURN, "instant", visible=True)
sound("fire/ignite", BURN - 1, 1), sound("fire/fire", BURN + 6, .5), sound("fire/fire", BURN + 46, .5, length=(END - BURN - 47) / 24), sound("mob/zombie/hurt1", BURN + 5, .7)
zf.pose(BURN + 1, "shocked", over=2).pose(BURN + 14, "surprised", gaze=(.6, -.7)).pose(BURN + 26, "surprised", gaze=(-.6, -.7)).pose(BURN + 44, "neutral", gaze=(.8, 0)).pose(BURN + 52, "neutral", gaze=(-.8, 0)).pose(BURN + 60, "bored", gaze=(0, 0))
zh_ = zombie["head"]
act(zombie, BURN + 10, "own_hands")
zh_.key(BURN + 14, "easeinoutsine").key(BURN + 19, rot_x=16, rot_z=-24, rot_y=0).key(BURN + 24).key(BURN + 30, rot_z=24).key(BURN + 42).key(BURN + 47, rot_z=-14, rot_x=2).key(BURN + 52).key(BURN + 56, rot_z=14).key(BURN + 60)
act(zombie, BURN + 68, "seat_shrug")
sf.pose(BURN + 2, "surprised", gaze=(-1, 0), over=2).pose(BURN + 24, "thinking", gaze=(-1, 0)).pose(BURN + 40, "relieved", sweat=0)
steve["head"].key(BURN, "easeoutcubic").key(BURN + 5, rot_z=44, rot_x=0).key(BURN + 32)
steve["body"].key(BURN + 28, "easeinoutsine").key(BURN + 38, rot_z=38)
steve["head"].key(BURN + 38, rot_z=-18, rot_x=2, rot_y=5)
for side in ("right", "left"):
    steve[f"{side}_arm"].key(BURN + 28, "easeinoutsine").key(BURN + 37, rot_z=20)
sway(steve, BURN + 38, END, by=2.5)

# camera
cam = p.camera()
WIDE = (
        (0, 64, (66, 84, 36), (56, 70, 31), (-4, -16, 13), 36),
        (64, 114, (-44, 56, 20), (-41, 50, 19), (-6, -24, 11), 33),
        (114, 180, (-46, 30, 17), (-44, 27, 17), (-8, -46, 17), 40),
        (180, 246, (-19, 19, 21), (-18.5, 16, 21), (-10, -30, 18.5), 34),
        (246, 304, (-72, 38, 25), (-67, 35, 24), (-7, -26, 15), 32),
        (304, 374, (6, 88, 27), (6, 84, 26), (5, -27, 14), 34),
        (374, 414, (-24, 140, 52), (-18, 132, 49), (50, -20, 25), 42),
        (414, 468, (6, 96, 32), (6, 90, 30), (3, -27, 16), 36),
        (468, END, (16, 74, 25), (16, 68, 24), (8, -27, 13), 36))
UPRIGHT = (  # one above the other: the fire at the bottom, faces in the upper half, the lowest quarter empty
        (0, 64, (38, 74, 38), (30, 60, 33), (-3, -14, 8), 44),
        (64, 114, (10, 54, 46), (9, 49, 43), (-6, -20, 4), 44),
        (114, 180, (-32, 42, 34), (-30, 38, 33), (-4, -40, 7), 50),
        (180, 246, (-17, 24, 22), (-16.5, 20, 22), (-9, -29, 16), 42),
        (246, 304, (-46, 72, 36), (-43, 66, 35), (-2, -17, 6), 54),
        (304, 374, (8, 82, 44), (8, 76, 42), (5, -24, 6), 48),
        (374, 414, (-72, 42, 40), (-67, 38, 38), (30, -28, 10), 60),
        (414, 468, (4, 86, 42), (4, 80, 40), (3, -25, 8), 48),
        (468, END, (28, 85, 41), (27, 76, 38), (11, -26, 8), 54))
for a, b, src, src2, dst, fov in UPRIGHT if TALL else WIDE:
    cam.look(a, src, dst, "easeinoutsine", cam_fov=fov).look(b - 1, src2, dst, "instant")
cam.key(END)
print(p.save(), END, "frames")
