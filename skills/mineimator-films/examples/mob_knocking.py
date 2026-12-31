"""Mob school, lesson two: knocking on a door. 27 s at 24 fps. usage: python mob_knocking.py [width height]

0-66    down into the village; Steve points at the board: TODAY: KNOCKING
66-170  the zombie knocks gently and the door falls in
170-262 the skeleton loses the arm it knocks with, then its head
262-398 the enderman is gone whenever the villager looks, and ends up locking him out
398-506 the creeper has no arms, so it does it its own way
506-566 only the door is left; the villager opens it politely
566-631 the grades
"""
import math
import random
import sys
from pathlib import Path

import school
from mineimator import B, Face, Project, hop
from mineimator.structures import grow, stamp
from mineimator.world_map import Land, fresh

random.seed(4)
w, h = map(int, sys.argv[1:3]) if len(sys.argv) > 2 else (1920, 1080)
p = Project("Mob knocking", w, h, 24, "balanced")
SOUNDS = Path(__file__).parents[1] / "sounds"  # all CC0
DOOR = B / 2  # y of the middle of the doorway; the door's front is at x = 0
BOOM = 480


def sfx(name, frame, volume=1.0, pitch=1.0):
    p.sound(SOUNDS / (name if name.endswith(".mp3") else f"{name}.ogg"), frame, volume, pitch)


def pose(mob, f, ease="easeinoutquad", **parts):
    """right_arm=(rot_x, bend) or a dict of values."""
    for part, v in parts.items():
        mob[part].key(f, ease, **(v if isinstance(v, dict) else dict(rot_x=v[0], bend_angle_x=v[1])))


def cut(mob, f, **values):
    """Jump to a new place between two frames."""
    mob.key(max(f - 1, max(map(int, mob.d["keyframes"]))), "instant").key(f, **values)


# 1. The place: a real valley, levelled, with a village grown round the school. The film looks west, so right is north
worlds = Path("worlds")
coast = worlds / "coast-1.21/region"  # a real landscape of your own; without it the land is flat
ox, oz, top = -574, -708, 97
x0, z0, x1, z1 = school.OUTSIDE
if not fresh(worlds / "school-land/region", school.__file__, coast):
    land = Land(coast) if coast.is_dir() else Land.flat(-880, -768, -512, -430, 97)
    assert land.level((ox - 2, oz - 3.5), (14, 14), -90, blend=20, clear=(13, 14)) == top
    grow(land, "village/plains/town_centers", (ox - 18, oz + 22), seed=2, depth=6, reach=55, step=5, keep=[(ox + z0, oz - x1 - 1, ox + z1, oz - x0)])
    stamp(land, school.school(), (ox, top + 1, oz - 1), turn=3)
    land.save(worlds / "school-land/region")
for name, ruined in (("house", False), ("house-ruined", True)):
    if not fresh(worlds / name / "region", school.__file__):
        school.house(ruined).save(worlds / name / "region")
p.world(worlds / "school-land/region", (-880, 60, -768), (-512, 218, -430), origin=(ox, top + 1, oz), turn=-90)
# the house's floor lies in the top layer of the land: lift it a hair so the two don't flicker
house, ruin = (p.world(worlds / n / "region", (-9, 63, -6), (3, 80, 8), origin=(0, 64, 0), label=n) for n in ("house", "house-ruined"))
for o in (house, ruin):
    o.key(0, "instant", pos_z=o.last["POS_Z"] + .2, visible=o is house).key(BOOM, "instant", visible=o is ruin)
p.sky().key(0, bg_ground_show=False, bg_fog_distance=5200, bg_fog_size=3500, bg_sky_time=-40, bg_sky_rotation=-25, bg_sunlight_strength=1.2, bg_ambient_color="#5A6A9A")

room = p.folder("Board")
p.block("planks", (2.5, -5.95, 1.5), (9, 1, 5), "Board frame", room)
p.block("concrete", (3, -5.9, 2), (8, 1, 4), "Board", room, color="green")
TEXT_Y = -4.85 * B
title = p.text("TODAY: KNOCKING", parent=room).at(7 * B, TEXT_Y, 4.1 * B, sca_x=1.45, sca_y=1.45, sca_z=1.45, ease="instant").key(566, visible=False)

fall = p.folder("Door falls").at(-3, 0, .3)
hinge = p.folder("Door hinge", fall).at(1.5, 1.5, 0)
for z, half in ((0, "lower"), (1, "upper")):
    p.block("door", (-1 + 1.5 / B, -1.5 / B, z), (1, 1, 1), f"Door {half}", hinge, half=half, facing="north", hinge="right")


def swing(f0, f1, open_, ease="easeoutquad"):
    hinge.key(f0, ease).key(f1, rot_z=-92 if open_ else 0)
    sfx("doorOpen_1" if open_ else "doorClose_2", f0 if open_ else f1 - 1, .9)


# 2. Cast. In the row they look towards the door
steve = p.char("human", "Professor Steve").at(2.4 * B, -2.6 * B, 0, rot_z=20)
p.item("written_book", "Lesson book", steve["left_arm"]).at(0, 3, -10, rot_x=90, sca_x=.6, sca_y=.6, sca_z=.6, ease="instant").key(348, "instant", visible=False).key(398, visible=True)  # it would float in at the edge of that shot
ROW = {"zombie": 4.2, "skeleton": 5.8, "creeper": 7.4, "slime": 9, "spider": 10.7, "enderman": 12.7}
mobs = {n: p.char(n, n.title()).at(x * B, -3.6 * B, 0, rot_z=-40) for n, x in ROW.items()}
zombie, skeleton, creeper, slime, spider, enderman = mobs.values()
villager = p.char("villager", "Villager").at(-2.4 * B, -.4 * B, 0, rot_z=100)
GAME = dict.fromkeys(("sca_x", "sca_y", "sca_z"), .9375)  # Minecraft draws players and villagers at this size; without it his head sticks into the wall over the door
steve.key(0, **GAME), villager.key(0, **GAME)
villager["arms"].key(0, sca_x=.8)  # his folded arms are wider than what an open door leaves free
sf = Face(steve, "#B3795E", pupil="#523D89", brow="#2B1E0D")
zf = Face(zombie, "#6E9859", brow="#2C4A22")
for m in (*mobs.values(), steve):
    for part in m.parts.values():
        part.key(0, rot_x=0)
AT = 13.5  # x of someone knocking


def to_door(mob, f, x=AT):
    cut(mob, f, pos_x=x, pos_y=DOOR, rot_z=-90)


def to_row(mob, name, f):
    cut(mob, f, pos_x=ROW[name] * B, pos_y=-3.6 * B, rot_z=-40)


def walk(mob, f0, f1, x, legs=(("right_leg", 1), ("left_leg", -1)), deg=28, sound="footstep_concrete"):
    mob.key(f0, "linear").key(f1, pos_x=x)
    for part, _ in legs:
        mob[part].key(f0 - 1, "instant")
    s = 1
    for f in range(f0, f1 - 1, 5):
        for part, side in legs:
            mob[part].key(f, "linear", rot_x=deg * s * side)
        s = -s
        sfx(f"{sound}_00{f // 5 % 5}", f, .4)
    for part, _ in legs:
        mob[part].key(f1, rot_x=0)


def knock(mob, frames, rest, hit, arm="left_arm", volume=.8):
    mob[arm].key(frames[0] - 8)
    pose(mob, frames[0] - 6, **{arm: rest})
    for f in frames:
        pose(mob, f - 3, "easeinquad", **{arm: rest})
        pose(mob, f, "easeoutquad", **{arm: hit})
        pose(mob, f + 2, **{arm: rest})
        sfx(f"impactPlank_medium_00{f % 5}", f, volume, 1.2)


# 0-66 the lesson
pose(steve, 0, right_arm=(0, 0), left_arm=(-50, 0), head=dict(rot_x=0, rot_z=0))
pose(steve, 28, right_arm=(0, 0), head=dict(rot_z=0))
pose(steve, 36, "easeinoutsine", right_arm=dict(rot_x=-30, rot_y=-130), head=dict(rot_z=35, rot_x=-6))
for i, f in enumerate((42, 48, 54)):
    steve["right_arm"].key(f, rot_y=-112 if i % 2 == 0 else -130)
pose(steve, 64, "instant", right_arm=dict(rot_y=-130))
pose(steve, 66, right_arm=dict(rot_x=0, rot_y=0), head=dict(rot_z=-60, rot_x=0))
steve.key(65, "instant").key(66, rot_z=-20)
sf.pose(30).pose(36, brow=-6, mouth=(3, 1.6)).pose(42, mouth=(3, .4)).pose(47, mouth=(3, 1.6)).pose(52, mouth=(3, .4)).pose(57, mouth=(3, 1.4)).pose(62, mouth=(3, 0), brow=6)
sfx("impactBell_heavy_002", 4, .5, 1.3), sfx("impactBell_heavy_002", 16, .45, 1.3)
for f in range(0, 620, 26):
    slime.key(f, "easeoutquad", pos_z=0, sca_x=1.15, sca_y=1.15, sca_z=.8).key(f + 8, "easeinquad", pos_z=7, sca_x=.92, sca_y=.92, sca_z=1.12).key(f + 16, "linear", pos_z=0, sca_x=1, sca_y=1, sca_z=1)
for i, m in enumerate((spider, enderman, creeper, skeleton)):
    m["head"].key(0, rot_z=0).key(30 + i * 3).key(37 + i * 3, rot_z=30).key(60, rot_z=0)

# 66-170 the zombie
zf.pose(0, brow=4).pose(66, brow=-4, mouth=(2.4, 0))
to_door(zombie, 66, 4 * B)
walk(zombie, 66, 86, AT)
pose(zombie, 66, left_arm=(0, 0), right_arm=(0, 0), head=dict(rot_x=0, rot_z=0))
knock(zombie, (94, 100, 106), (-75, 55), (-88, 12), volume=.6)
sfx("creak1", 110, .9)
fall.key(110, "easeinquad").key(114, "easeinquad", rot_y=5).key(124, "easeoutquad", rot_y=90).key(127, "easeinquad", rot_y=86).key(130, rot_y=90)
sfx("impactPlank_medium_000", 124, 1, .6), sfx("impactWood_heavy_000", 124, .8, .8)
p.particles("Explosion", "Door dust", size=.06).at(-20, DOOR, 3, spawn=False, ease="instant").key(124, "instant", spawn=True).key(126, "instant", spawn=False).key(150, "instant", clear=True)
zf.pose(112).pose(116, eyes=1.3, brow=-20).pose(140).pose(145, gaze=(.6, 0), mouth=(3.4, .8), brow=-24)
pose(zombie, 134, left_arm=(-75, 55))
pose(zombie, 144, left_arm=(0, 0))
villager["head"].key(0, rot_x=0, rot_z=0).key(126, "easeoutquad").key(131, rot_x=35, rot_z=15).key(137).key(142, rot_x=0, rot_z=0)
villager.key(0).key(124, "easeoutquad").key(127, "easeinquad", pos_z=5).key(130, pos_z=0)
# Steve sighs
sf.pose(149).pose(150, "instant", brow=-14, eyes=1.2).pose(156).pose(160, eyes=1, lids=.55, brow=4)
steve["head"].key(156).key(162, rot_x=12, rot_z=-40)
steve["right_arm"].key(156).key(162, rot_x=-125, rot_z=35).key(169, "instant").key(170, rot_x=0, rot_z=0)
sfx("impactPunch_medium_000", 162, .4, 1.3)
to_row(zombie, "zombie", 170)
zf.pose(169, "instant").pose(170, gaze=(0, 0), eyes=1, brow=-10, mouth=(2.4, 0))
steve["head"].key(169, "instant").key(170, rot_x=0, rot_z=-50)
sf.pose(169, "instant").pose(170, lids=.1, brow=6)
fall.key(169, "instant").key(170, rot_y=0)

# 170-262 the skeleton
to_door(skeleton, 170, 2.6 * B)
walk(skeleton, 170, 180, AT)
pose(skeleton, 170, left_arm=(0, 0), right_arm=(0, 0))
knock(skeleton, (188, 193, 198), (-75, 55), (-88, 12), volume=.7)
arm = skeleton["left_arm"]
drop = hop((0, 0, 0), (9, 1, -21), 5)
arm.curve(201, 210, lambda t: {**drop(t), "rot_x": -75 - 15 * t, "bend_angle_x": 55 * (1 - t)}).key(213, "easeinquad", pos_z=-19).key(216, pos_z=-21)
sfx("impactWood_light_001", 210, .9, 1.5), sfx("impactWood_light_003", 216, .5, 1.6)
skeleton["head"].key(170, rot_x=0, rot_z=0).key(212).key(217, rot_x=30, rot_z=20).key(226).key(231, rot_x=0, rot_z=0)
villager.key(200, "instant").key(201, pos_x=-24, pos_y=DOOR + 1.6, rot_z=90)
swing(206, 212, True)
villager.key(212).key(219, pos_x=-7)
villager["head"].key(201, rot_x=0, rot_z=0).key(219).key(224, rot_x=32, rot_z=-15).key(231).key(235, rot_x=0, rot_z=0)
villager.key(239).key(244, pos_x=-24)
swing(244, 248, False, "easeinquad")
skull = hop((0, 0, 0), (-4, 11, -23), 4)
skeleton["head"].curve(249, 257, lambda t: {**skull(t), "rot_x": 100 * t, "rot_z": 50 * t}).key(259, "easeinquad", pos_z=-21.5).key(261, pos_z=-23)
sfx("impactWood_light_002", 257, 1, 1.3)
for part, zero in ((arm, dict(rot_x=0, pos_x=0, pos_y=0, pos_z=0, bend_angle_x=0)), (skeleton["head"], dict(rot_x=0, rot_z=0, pos_x=0, pos_y=0, pos_z=0))):
    part.key(261, "instant").key(262, **zero)
to_row(skeleton, "skeleton", 262)

# 262-398 the enderman
FAR = 29


def vanish(f, there):
    enderman.key(f - 1, "instant").key(f, "instant", visible=there)
    p.particles("teleport", f"Teleport {f}", size=.6).at(enderman.last["POS_X"], enderman.last["POS_Y"], 24, frame=0, spawn=False, ease="instant").key(f, "instant", spawn=True).key(f + 1, "instant", spawn=False).key(f + 11, "instant", clear=True)
    sfx("phaserUp3" if there else "phaserDown2", f, .35, 1.2)


to_door(enderman, 262, FAR)
knock(enderman, (270, 275, 280), (-40, 0), (-62, 0))
swing(285, 290, True)
vanish(289, False)
villager.key(290).key(297, pos_x=-5)
villager["head"].key(299).key(304, rot_z=55).key(309).key(315, rot_z=-55).key(319).key(323, rot_z=0)
villager.key(319).key(324, pos_x=-24)
swing(324, 328, False)
vanish(330, True)
knock(enderman, (334, 339), (-40, 0), (-62, 0))
swing(341, 345, True)
vanish(344, False)
villager.key(345, "easeinquad").key(352, "easeoutquad", pos_x=8).key(355, pos_x=23, pos_y=-3)  # this time he comes out to look
villager["head"].key(354).key(358, rot_z=-60).key(361).key(366, rot_z=50).key(369).key(372, rot_z=0)
for i, f in enumerate((345, 348, 351, 354)):
    villager["right_leg"].key(f, "linear", rot_x=20 * (-1) ** i * (i < 3))
    villager["left_leg"].key(f, "linear", rot_x=-20 * (-1) ** i * (i < 3))
cut(enderman, 358, pos_x=-2 * B, pos_y=6, pos_z=-14.6, rot_z=90)  # crouching: he is three blocks high, the doorway two
CROUCH = {"body": (45, 0), "mouth": (-45, 0), "right_leg": (-61, 122), "left_leg": (-61, 122), "right_arm": (5, 90), "left_arm": (5, 90)}
for part, (rot, bend) in CROUCH.items():
    enderman[part].key(357, "instant").key(358, "instant", rot_x=rot, bend_angle_x=bend).key(398, rot_x=0, bend_angle_x=0)
enderman["head"].key(357, "instant").key(358, "instant", emissive=1).key(398, emissive=0)  # eyes in the dark
vanish(360, True)
swing(371, 374, False, "easeinquad")
villager.key(374, "easeoutquad").key(376, "easeinquad", pos_z=3).key(378, pos_z=0).key(385, rot_z=-90, pos_y=DOOR, pos_x=15)
for f in (388, 395):  # no free hands: he knocks with his head
    villager["body"].key(f - 3, "easeinquad", rot_x=0).key(f, "easeoutquad", rot_x=22).key(f + 3, rot_x=0)
    sfx("impactPlank_medium_002", f, .8, 1.1)
sfx("gasp-surprise.mp3", 374, .9, 1.1)
to_row(enderman, "enderman", 398)
enderman.key(398, pos_z=0)
villager.key(397, "instant").key(398, pos_x=-24, pos_y=DOOR + 1.6, rot_z=90)

# 398-486 the creeper
FEET = (("right_front_foot", 1), ("left_front_foot", -1), ("right_back_foot", -1), ("left_back_foot", 1))
to_door(creeper, 398, 3.8 * B)
walk(creeper, 398, 416, 17, FEET)
creeper["head"].key(398, rot_x=0, rot_z=0).key(420).key(425, rot_x=30, rot_z=50).key(429).key(435, rot_z=-50).key(439).key(445, rot_x=0, rot_z=78).key(458).key(463, rot_z=0)
sfx("bong_001", 446, .5)
for f in range(460, BOOM, 4):
    k = (f - 456) / 70
    creeper.key(f, "linear", mix_color="#FFFFFF", mix_percent=0).key(f + 2, "linear", mix_percent=.75, sca_x=1 + k, sca_y=1 + k)
sfx("phaserUp1", 461, .3, .5)
creeper.key(BOOM - 1, "instant").key(BOOM, "instant", visible=False)
sf.pose(459, "instant").pose(460, "easeoutquad").pose(465, eyes=1.4, brow=-26, mouth=(3, 2.6), lids=0)
zf.pose(462, "easeoutquad").pose(467, eyes=1.3, brow=-24, mouth=(2.6, 2))
steve.key(461, "easeoutquad").key(469, pos_x=3.1 * B)
steve["right_arm"].key(461, "easeoutquad").key(467, rot_x=-95)
for i, (x, z) in enumerate(((-3, 20), (-1, 40), (-4, 52), (0, 14))):
    p.particles("Explosion", f"Boom {i}").at(x * B, DOOR, z, spawn=False, ease="instant", sca_x=2, sca_y=2, sca_z=2).key(BOOM, "instant", spawn=True).key(BOOM + 9, "instant", spawn=False).key(506, "instant", clear=True)
for i in range(34):  # the house goes up
    a = (random.uniform(-5, 0) * B, random.uniform(-2, 3) * B, random.uniform(.5, 5) * B)
    out = random.uniform(0, 2 * math.pi), random.uniform(4, 13) * B
    b = (a[0] + math.cos(out[0]) * out[1], a[1] + math.sin(out[0]) * out[1], 1)
    if b[0] > -B and b[1] < -4 * B:  # not into the school
        b = (b[0], -b[1], 1)
    kind = random.choice((("planks", {}), ("planks", {}), ("stairs", {}), ("cobblestone", {}), ("log", {})))
    d = p.block(kind[0], (0, 0, 0), label=f"Piece {i}", **kind[1])
    size = random.uniform(.4, .95)
    d.last.update(SCA_X=size, SCA_Y=size, SCA_Z=size)
    d.at(*a, frame=0, visible=False, ease="instant").key(BOOM, "linear", visible=True)
    fly, spin = hop(a, b, random.uniform(50, 130)), random.choice((-360, 270, 450))
    d.curve(BOOM + 1, BOOM + random.randint(19, 24), lambda t: {**fly(t), "rot_x": spin * t, "rot_z": spin * t / 2}, 2)
    if abs(b[0] - 40) < 60 and -20 < b[1] < 110:  # out of the way of the next shot
        d.key(505, "instant").key(506, visible=False)
sfx("boom-impact-2.mp3", BOOM, .9), sfx("impactPunch_heavy_000", BOOM, .5, .5)
for i in range(6):
    sfx(f"impactPlank_medium_00{i % 5}", BOOM + 17 + 2 * i, .4, .7 + .1 * i)
for m, x in ((zombie, -16), (skeleton, -18), (enderman, -14), (spider, -10), (steve, -24)):
    m["body"].key(BOOM, "easeoutquad", rot_x=0).key(BOOM + 4, rot_x=x).key(BOOM + 22, rot_x=0)
for m, soot in ((steve, "#6A6462"), (zombie, "#8A8482"), (skeleton, "#8A8482"), (villager, "#9A928E")):
    m.key(BOOM, "linear").key(BOOM + 2, rgb_mul=soot)

# 506-546 only the door is left
swing(520, 532, True, "easeinoutquad")
sfx("creak2", 519, .8)
villager.key(532).key(539, pos_x=-5)
villager["head"].key(540).key(545, rot_z=50).key(549).key(554, rot_z=-50).key(557).key(560, rot_z=0)
villager.key(565, "instant").key(566, visible=False)

# 566-611 the grades
sf.pose(565, "instant").pose(566, eyes=1, lids=.4, brow=8, mouth=(3, 0)).pose(608).pose(614, gaze=(.8, 0), lids=.2, brow=-16, mouth=(3.4, .5))
steve.key(565, "instant").key(566, pos_x=2 * B, pos_y=-3.9 * B, rot_z=15)
for a in ("right_arm", "left_arm"):
    steve[a].key(565, "instant").key(566, rot_x=0 if a == "right_arm" else -50)
steve["head"].key(565, "instant").key(566, rot_z=40).key(608).key(614, rot_z=-10)
for i, (f, name, grade, color) in enumerate(((572, "ZOMBIE", "F", "#FF6A5A"), (580, "SKELETON", "F", "#FF6A5A"), (588, "ENDERMAN", "F", "#FF6A5A"), (600, "CREEPER", "A+", "#7CFF6A"))):
    z = (5.05 - .82 * i) * B
    p.text(name, parent=room).at(3.7 * B + len(name) * 3.9, TEXT_Y, z, sca_x=1.3, sca_y=1.3, sca_z=1.3, visible=False, ease="instant").key(566, visible=True)
    p.text(grade, parent=room).at(9.6 * B, TEXT_Y, z, sca_x=3, sca_y=3, sca_z=3, visible=False, ease="instant", mix_color=color, mix_percent=1).key(f, "easeinquad", visible=True).key(f + 4, sca_x=1.5, sca_y=1.5, sca_z=1.5)
    sfx("impactWood_heavy_000", f + 4, .8, 1.1)
sfx("jingles_NES00", 604, .5)

# 3. Camera, in blocks
cam = p.camera()


def shot(f0, f1, src, dst, src2=None, dst2=None, settle=None, **extra):
    s = lambda q: [c * B for c in q]
    cam.look(f0, s(src), s(dst), cam_shake=False, **{"cam_fov": 40, **extra})
    if settle:
        cam.look(settle, s(src2), s(dst2))
    cam.look(f1 - 1, s(src2 or src), s(dst2 or dst), "instant")


SIDE = (4.7, 7, 2.1), (1, .3, 1.25), (4.2, 6.1, 1.9), (.7, .3, 1.2)
shot(0, 66, (17, 46, 27), (0, -8, 1), (6.4, 7.6, 3.5), (6, -5, 2.7), settle=48)
shot(66, 113, *SIDE)
shot(113, 150, (-3.8, .8, 1.75), (2, .35, 1.1), (-3.75, .7, 1.7), (2, .4, 1.25), cam_fov=50)
shot(150, 170, (1.75, 1.5, 1.75), (2.4, -2.6, 1.35))
shot(170, 204, *SIDE)
shot(204, 262, (4.2, 4.6, 1.8), (.3, .4, 1.05), (3.8, 4.1, 1.7), (.3, .4, 1))
shot(262, 293, (4.6, 8, 2.3), (.9, .2, 1.6))
shot(293, 330, (5.4, 1.9, 1.7), (-1, .5, 1.25), (4.6, 1.6, 1.65), (-1, .5, 1.25))
shot(330, 348, (4.6, 8, 2.3), (.9, .2, 1.6))
shot(348, 398, (6.4, 2.6, 1.8), (0, .4, 1.2), (5.7, 2.3, 1.75), (0, .4, 1.2), cam_fov=36)
shot(398, 460, *SIDE)
shot(460, 474, (2.3, 2.1, 1.85), (3.9, -3, 1.35), (2.5, 1.5, 1.85), (3.9, -3, 1.35))
shot(474, 506, (10.5, 14.5, 5.5), (-.5, -1.5, 2.2), (11, 15.5, 5.8), (-.5, -1.5, 2.2))
shot(506, 566, (6.2, 5, 2.1), (-1.2, .3, 1.35), (4.9, 4, 1.9), (-1.2, .4, 1.2))
shot(566, 631, (6.6, 5, 4), (6.4, -5, 3.9), (6.6, 4.2, 4), (6.4, -5, 3.9))
shake = cam.d["keyframes"]
for f, on in ((BOOM, True), (BOOM + 14, False)):  # between the two keys of its shot
    before = shake["474"]
    after = shake["505"]
    t = (f - 474) / 31
    t = t * t * (3 - 2 * t)
    shake[str(f)] = {**before, **{k: before[k] + (after[k] - before[k]) * t for k in ("POS_X", "POS_Y", "POS_Z", "ROT_X", "ROT_Z")}, "CAM_SHAKE": on, "CAM_SHAKE_STRENGTH_X": 4, "CAM_SHAKE_STRENGTH_Y": 1, "CAM_SHAKE_STRENGTH_Z": 4, "TRANSITION": "linear"}
cam.d["keyframes"] = dict(sorted(shake.items(), key=lambda i: int(i[0])))
if len(sys.argv) > 4:  # width height first last: only this part is selected in the timeline
    p.data["project"]["timeline"] = {"marker": int(sys.argv[3]), "region_start": int(sys.argv[3]), "region_end": int(sys.argv[4])}
print(p.save())
