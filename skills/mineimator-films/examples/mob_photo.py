"""Mob school, lesson three: the class photo. 23 s at 24 fps. usage: python mob_photo.py [width height]

0-66    down into the hall; Steve points at the board: TODAY: CLASS PHOTO
66-130  the enderman can't stand being looked at, not even by a camera: photo 1 has a gap
130-204 the slime is too happy: photo 2 is only slime
204-298 a lamp as bright as the sun: zombie and skeleton catch fire
298-436 with a pumpkin on his head Steve can look at the enderman, but not at the creeper
436-560 photo 4 in a gold frame: A+. Then the enderman notices you

The photos on the board are frames of this film. Build it, render a draft, then: python mob_photo.py photos scenes/<draft>.mp4, and build again.
"""
import math
import random
import subprocess
import sys
from pathlib import Path

import hall
from mineimator import B, Face, Project, hop, look
from mineimator.world_map import fresh

random.seed(11)
HERE = Path("scenes/mob_photo")  # photos and props of this film
HERE.mkdir(parents=True, exist_ok=True)
PHOTOS = (99, 174, 268, 430)
if sys.argv[1:2] == ["photos"]:
    for i, f in enumerate(PHOTOS):
        subprocess.run(["ffmpeg", "-y", "-v", "error", "-i", sys.argv[2], "-vf", f"select=eq(n\\,{f})", "-frames:v", "1", str(HERE / f"frame{i}.png")], check=True)
        hall.card(HERE / f"frame{i}.png", HERE / f"photo{i}.png", gold=i == 3)
    sys.exit("photos are ready, build the scene again")
w, h = map(int, sys.argv[1:3]) if len(sys.argv) > 2 else (1920, 1080)
p = Project("Mob photo", w, h, 24, "balanced")
SOUNDS = Path(__file__).parents[1] / "sounds"  # all CC0
BANG = 424


def sfx(name, frame, volume=1.0, pitch=1.0):
    p.sound(SOUNDS / (name if name.endswith(".mp3") else f"{name}.ogg"), frame, volume, pitch)


def pose(mob, f, ease="easeinoutquad", **parts):
    """right_arm=(rot_x, bend) or a dict of values."""
    for part, v in parts.items():
        mob[part].key(f, ease, **(v if isinstance(v, dict) else dict(rot_x=v[0], bend_angle_x=v[1])))


def cut(mob, f, **values):
    """Jump to a new place between two frames."""
    mob.key(max(f - 1, max(map(int, mob.d["keyframes"]))), "instant").key(f, **values)


def show(thing, *spans):
    """Visible only from a to b, for each (a, b). b None: to the end."""
    thing.key(0, "instant", visible=any(a == 0 for a, _ in spans))
    for a, b in spans:
        if a:
            thing.key(a, "instant", visible=True)
        if b:
            thing.key(b, "instant", visible=False)


# 1. The place
for name, ruined in (("hall", False), ("hall-ruined", True)):
    folder = Path("worlds") / name / "region"
    if not fresh(folder, hall.__file__):
        hall.hall(ruined).save(folder)
    x0, z0, x1, z1 = hall.OUTSIDE
    place = p.world(folder, (x0, 63, z0), (x1, 72, z1), origin=(0, 64, 0), label=name)
    show(place, (436, None) if ruined else (0, 436))
coast, folder = Path("worlds/coast-1.21/region"), Path("worlds/campus/region")
if not fresh(folder, hall.__file__, hall.school.__file__, coast):
    hall.campus(coast).save(folder)
p.world(folder, (-880, 60, -768), (-512, 218, -430), origin=(hall.HX, hall.TOP + 1, hall.HZ), turn=-90, label="campus")
p.sky().key(0, bg_ground_show=False, bg_fog_distance=5200, bg_fog_size=3500, bg_sky_time=-40, bg_sky_rotation=20, bg_sunlight_strength=1.2, bg_ambient_color="#8A8FA8")
for x in (-1, 9):
    p.light(f"Ceiling {x}").at(x * B, 1.5 * B, 6 * B, light_color="#FFE9C4", light_range=230, light_strength=.8).set(shadows=False)  # shadows of a lamp cost much time
KEY = (3.5 * B, 6 * B, 5.8 * B)
p.light("Studio lamp", spot=True).key(0, **look(KEY, (0, -5 * B, 1.8 * B)), light_color="#FFF3DC", light_range=330, light_strength=.9)
for i in range(4):
    hall.prop(p, "locker", HERE / "props", f"Locker {i}").at(-7.5 * B, (-5.5 + i) * B, 0, rot_z=90)
p.block("bookshelf", (12, -6, 0), (2, 1, 2), "Books")
p.block("planks", (-6.4, -5.9, 0), (1, 1, 1), "Small table", variant="spruce")
hall.prop(p, "globe", HERE / "props").at(-5.9 * B, -5.4 * B, B)

BX, BY = 9 * B, -5.4 * B  # middle and front of the board
p.block("planks", (5.6, -6.6, 1), (6.2, 1, 4.6), "Board frame", variant="dark_oak")
p.block("concrete", (5.9, -6.5, 1.3), (5.6, 1, 4), "Board", color="green")
BX = 8.7 * B
title = p.text("TODAY: CLASS PHOTO").at(BX - 3, BY, 4.45 * B, sca_x=.74, sca_y=.74, sca_z=.74, ease="instant").key(436, visible=False)
WHERE = ((6.95, 3), (8.7, 2.8), (10.45, 3.05))
HIGH = 568 / 784  # height of a photo card for a width of 1


def middle(z, tall):
    """A surface stands on its lower edge; this puts its middle at height z."""
    return z - 8 * tall


for i, f in enumerate((110, 185, 279)):
    pic = HERE / f"photo{i}.png"
    c = p.shape("surface", f"Photo {i + 1}", image=pic if pic.is_file() else None)
    s = 1.55
    x, z = WHERE[i][0] * B, WHERE[i][1] * B
    c.at(x, BY + .2 + i * .1, middle(z, s * HIGH * 1.5), rot_y=(-4, 3, -3)[i], sca_x=s * 1.5, sca_z=s * HIGH * 1.5, visible=False, ease="instant").key(f, "easeinquad", visible=True).key(f + 4, "instant", pos_z=middle(z, s * HIGH), sca_x=s, sca_z=s * HIGH).key(436, visible=False)  # the last photo gets the board for itself
    sfx("impactWood_medium_000", f + 4, .7, 1.3)
pic = HERE / "photo3.png"
WIDTH = 4.9  # an even green edge all round
best = p.shape("surface", "Photo 4", image=pic if pic.is_file() else None).at(BX, BY + 1.5, middle(3.3 * B, WIDTH * 544 / 784), visible=False, ease="instant", sca_x=WIDTH, sca_z=WIDTH * 544 / 784).key(436, visible=True)

# 2. Cast. The class looks at the photo camera, which stands south of it
ROW = {"skeleton": (-1.9, -4.6, 1), "enderman": (0, -4.6, 1), "zombie": (1.9, -4.6, 1), "creeper": (-.4, -2.3, 0), "slime": (1.7, -2.3, 0), "spider": (-2.45, -2.3, 0)}
mobs = {n: p.char(n, n.title()).at(*(c * B for c in ROW[n]), rot_z=(0, 25)[n == "spider"]) for n in ROW}
skeleton, enderman, zombie, creeper, slime, spider = mobs.values()
CAM = (0, 2.8)  # the photo camera
photo_camera = hall.prop(p, "photo_camera", HERE / "props").at(CAM[0] * B, CAM[1] * B, 0)
steve = p.char("human", "Professor Steve").at(6 * B, -3.4 * B, 0, rot_z=30,  # clear of the step
     sca_x=.9375, sca_y=.9375, sca_z=.9375)
sf = Face(steve, "#B3795E", pupil="#523D89", brow="#2B1E0D")
zf = Face(zombie, "#6E9859", brow="#2C4A22")
for m in (*mobs.values(), steve):
    for part in m.parts.values():
        part.key(0, rot_x=0)
AT = dict(pos_x=1.15 * B, pos_y=3.5 * B, rot_z=190)  # Steve next to the photo camera

# through the lens: a level camera, with the finder and the flash hanging in front of it
EYE = (0, 2, 1.7)
near = (EYE[0] * B, EYE[1] * B - 8)
view = p.shape("surface", "Finder", image=hall.finder(HERE / "finder.png")).at(*near, middle(EYE[2] * B, .445), sca_x=.79, sca_z=.445, emissive=1)
flash = p.shape("surface", "Flash").at(near[0], near[1] + .2, middle(EYE[2] * B, .5), sca_x=.9, sca_z=.5, emissive=1, visible=False)


def snap(f):
    """The photo is frame f itself, without the finder; then white until the cut. No fading: a half see-through surface hides the room behind it."""
    flash.key(f, "instant", visible=False).key(f + 1, "instant", visible=True).key(f + 6, "instant", visible=False)
    sfx("tick_001", f, .9)
    sfx("phaserUp1", f + 1, .3, 2)


show(view, (84, 99), (150, 174), (252, 268), (330, 372), (400, 430))
for f in PHOTOS:
    snap(f)


def dust(f, x, y, z):
    p.particles("teleport", f"Teleport {f}", size=1.3).at(x, y, z, spawn=False, ease="instant").key(f, "instant", spawn=True).key(f + 3, "instant", spawn=False).key(f + 12, "instant", clear=True)


def vanish(f, there):
    enderman.key(f - 1, "instant").key(f, "instant", visible=there)
    dust(f, enderman.last["POS_X"], enderman.last["POS_Y"], enderman.last["POS_Z"] + 24)
    sfx("phaserUp3" if there else "phaserDown2", f, .35, 1.2)


def tremble(f0, f1, much=1.0):
    """Shorter and shorter breaths: he holds out as long as he can."""
    for f in range(f0, f1, 2):
        k = much * (f - f0) / (f1 - f0)
        enderman["mouth"].key(f, "linear", rot_z=7 * k * (1 if f // 2 % 2 else -1), rot_x=0)
    enderman["mouth"].key(f1, rot_z=0)


def head(m):
    return m["body" if m is slime else "head"]


def heads(f0, f1, turn, *who, late=2):
    """Heads turn one after the other."""
    for i, m in enumerate(who):
        head(m).key(f0 + i * late).key(f1 + i * late, rot_z=turn)


def bounce(f, height, land=8, squash=.8):
    slime.key(f, "easeoutquad", sca_z=BIG * squash, sca_x=BIG * 1.12, sca_y=BIG * 1.12).key(f + land // 2, "easeinquad", pos_z=height, sca_z=BIG * 1.1, sca_x=BIG * .94, sca_y=BIG * .94).key(f + land, "linear", pos_z=0, sca_z=BIG, sca_x=BIG, sca_y=BIG)
    sfx(f"impactSoft_medium_00{f % 2}", f + land, min(.8, .25 + height / 40), 1.3)


BIG = 1.9
slime.key(0, sca_x=BIG, sca_y=BIG, sca_z=BIG)

# 0-66 the lesson
pose(steve, 0, right_arm=(0, 0), left_arm=(0, 0), head=dict(rot_x=0, rot_z=0))
pose(steve, 28, left_arm=(0, 0), head=dict(rot_z=0))
pose(steve, 36, "easeinoutsine", left_arm=dict(rot_x=-30, rot_y=118), head=dict(rot_z=35, rot_x=-6))
for i, f in enumerate((42, 48, 54)):
    steve["left_arm"].key(f, rot_y=100 if i % 2 == 0 else 118)
sf.pose(30).pose(36, brow=-6, mouth=(3, 1.6)).pose(42, mouth=(3, .4)).pose(47, mouth=(3, 1.6)).pose(52, mouth=(3, .4)).pose(57, mouth=(3, 1.4)).pose(62, mouth=(3, 0))
sfx("impactBell_heavy_002", 4, .5, 1.3), sfx("impactBell_heavy_002", 16, .45, 1.3)
heads(24, 31, 40, zombie, slime, skeleton, creeper, spider)
heads(60, 66, 0, zombie, slime, skeleton, creeper, spider, late=1)
for f in range(4, 60, 26):
    bounce(f, 5)

# 66-108 photo 1: the enderman is gone
cut(steve, 66, **AT)
pose(steve, 65, "instant", left_arm=dict(rot_y=118), right_arm=(0, 0), head=dict(rot_z=35))
pose(steve, 66, right_arm=dict(rot_x=0, rot_y=0), left_arm=dict(rot_x=-62, rot_y=0, bend_angle_x=20), head=dict(rot_z=0, rot_x=0), body=(0, 0))
pose(steve, 72, right_arm=(-172, 0))
pose(steve, 78, body=(10, 0), head=dict(rot_x=6))
bounce(82, 6)
enderman["head"].key(84, pos_z=0).key(88).key(94, pos_z=4)  # his jaw drops
tremble(74, 95, 1.4)
vanish(96, False)
for m, turn in ((skeleton, 60), (zombie, -60)):
    head(m).key(97, "easeoutquad").key(103, rot_z=turn).key(131, rot_z=0)

# 130-182 photo 2: the slime
pose(steve, 129, "instant", right_arm=(-172, 0), body=(10, 0), head=dict(rot_x=6))
pose(steve, 130, right_arm=(-60, 20), body=(0, 0), head=dict(rot_x=0))
for i, f in enumerate((136, 141, 146, 151)):  # both hands: down, down
    pose(steve, f, right_arm=(-88 if i % 2 else -50, 10), left_arm=(-88 if i % 2 else -50, 10))
vanish(134, True)
enderman["head"].key(135, pos_z=0)
enderman["mouth"].key(135, "easeoutquad").key(141, rot_x=28).key(149).key(154, rot_x=0)  # sorry
for f, height in ((131, 5), (140, 9), (149, 14), (158, 22)):
    bounce(f, height, 9)
leap = hop((slime.d["keyframes"]["0"]["POS_X"], -2.3 * B, 0), (0, .72 * B, 19.6), 5)
slime.curve(168, 174, leap).key(176, "instant").key(182, pos_x=1.7 * B, pos_y=-2.3 * B, pos_z=0)
for m, turn in ((zombie, -30), (skeleton, 35), (creeper, 40)):
    head(m).key(158).key(164, rot_z=turn, rot_x=-10).key(204).key(208, rot_z=0, rot_x=0)
sfx("impactSoft_medium_000", 173, .8, .9)

# 204-276 photo 3: the lamp
LX, LY = -4.5, .9
lamp = p.folder("Sun lamp").at(-6.8 * B, LY * B, 0, rot_z=-38, sca_x=1.25, sca_y=1.25, sca_z=1.25, visible=False, ease="instant")
hall.prop(p, "sun_lamp", HERE / "props").d.update(parent=lamp.id)
lamp.key(204, "linear", visible=True).key(228, "easeoutquad", pos_x=(LX - .1) * B).key(231, pos_x=LX * B)
cut(steve, 204, pos_x=-7.9 * B, pos_y=(LY + .3) * B, rot_z=100)
for part in ("right_arm", "left_arm", "right_leg", "left_leg"):
    steve[part].key(203, "instant")
pose(steve, 204, right_arm=(-85, 0), left_arm=(-85, 0), head=dict(rot_x=0, rot_z=0), body=dict(rot_x=10, bend_angle_x=0))
steve.key(204, "linear").key(228, pos_x=(LX - 1.35) * B)
swing = 1
for f in range(204, 228, 5):
    pose(steve, f, "linear", right_leg=dict(rot_x=28 * swing), left_leg=dict(rot_x=-28 * swing))
    swing = -swing
    sfx(f"footstep_concrete_00{f % 5}", f, .4)
pose(steve, 229, right_leg=dict(rot_x=0), left_leg=dict(rot_x=0))
pose(steve, 230, body=dict(rot_x=10), right_arm=(-85, 0), left_arm=(-85, 0))
pose(steve, 234, body=dict(rot_x=0), right_arm=(-130, 0), left_arm=(0, 0))
pose(steve, 237, "easeoutquad", right_arm=(-80, 0))
steve["right_arm"].key(246).key(252, rot_x=0)
sfx("tick_001", 237, .9, .7), sfx("phaserUp1", 237, .3, .6)
ON = 237
p.light("Sun lamp light").at((LX + .8) * B, (LY - 1) * B, 30, light_color="#FFF1B0", light_range=170, light_strength=3.2, visible=False, ease="instant").key(ON, "instant", visible=True).key(298, "instant", visible=False)
lamp.key(ON - 1, "instant").key(ON, "instant", emissive=1).key(298, "instant", visible=False, emissive=0)
heads(208, 216, -45, spider, creeper, skeleton, enderman, zombie, slime)
heads(236, 241, 0, spider, creeper, skeleton, enderman, zombie, slime, late=0)
for i, m in enumerate((zombie, skeleton)):
    m["right_arm"].key(247 + i), m["left_arm"].key(247 + i)
    head(m).key(242 + i).key(245 + i, rot_x=35)  # what is that smell?
    burning = p.folder("Fire", m).at(0, 0, 0, visible=False, ease="instant").key(246 + i, "instant", visible=True).key(292, "instant", visible=False)
    p.block("fire", (-.5, -.5, 0), (1, 1, 1), "Flames", burning).key(0, emissive=1, sca_x=1.25, sca_y=1.25, sca_z=1.2)
    head(m).key(248 + i).key(251 + i, rot_x=-15)
    for k, f in enumerate(range(249 + i, 277, 4)):
        up = -165 if k % 2 else -120
        pose(m, f, right_arm=(up, 0), left_arm=(-285 - up, 0))
        m.key(f, rot_z=22 * (-1) ** k)
    sfx("cloth1" if i else "cloth3", 246 + i, .9, .7)
zf.pose(243).pose(248, eyes=1.35, brow=-24, mouth=(3, 2.4), lids=0).pose(297, "instant").pose(298, eyes=1, brow=0, lids=.35, mouth=(2.4, 0))
heads(254, 260, 40, creeper, spider), heads(254, 260, -40, slime)
for m in (zombie, skeleton):
    m.key(297, "instant").key(298, rot_z=0, rgb_mul="#857A74")
    pose(m, 297, "instant", right_arm=dict(rot_x=m["right_arm"].last["ROT_X"]), left_arm=dict(rot_x=m["left_arm"].last["ROT_X"]), head=dict(rot_x=-15))
    pose(m, 298, right_arm=(0, 0), left_arm=(0, 0), head=dict(rot_x=0, rot_z=0))
for m in (creeper, spider, slime):
    head(m).key(297, "instant").key(298, rot_z=0)

# 298-330 the pumpkin
cut(steve, 298, **AT)
pose(steve, 297, "instant", head=dict(rot_z=0), right_arm=(0, 0), left_arm=(0, 0))
UP, HOLD = (-160, 40), (-95, 25)
pose(steve, 298, right_arm=HOLD, left_arm=HOLD, head=dict(rot_x=18, rot_z=0), body=dict(rot_x=0))
sf.pose(297, "instant").pose(298, gaze=(0, -.6), brow=8, lids=.1, mouth=(2.4, 0)).pose(304).pose(308, brow=-10, lids=0, gaze=(0, 0), mouth=(3.4, .6))
pumpkin = p.folder("Pumpkin", steve["head"]).at(0, 13, -8, visible=False, ease="instant", sca_x=.6, sca_y=.6, sca_z=.6)
p.block("jack_o_lantern", (-.5, -.5, 0), (1, 1, 1), "Carved pumpkin", pumpkin, lit=False, facing="west")
pumpkin.key(298, "easeinoutquad", visible=True).key(306).key(311, pos_y=11, pos_z=11).key(314, "easeinquad", pos_y=0, pos_z=14).key(318, pos_z=-.6)
pose(steve, 306, right_arm=HOLD, left_arm=HOLD, head=dict(rot_x=18))
pose(steve, 314, right_arm=UP, left_arm=UP, head=dict(rot_x=0))
pose(steve, 318, right_arm=(-140, 55), left_arm=(-140, 55))
pose(steve, 325, right_arm=(-20, 10), left_arm=(-20, 10))
sfx("impactWood_heavy_000", 318, .7, 1.1)

# 330-400 at last everybody stands still; Steve looks for the button
enderman["mouth"].key(338).key(346, rot_y=10).key(362).key(369, rot_y=0)
creeper.key(350).key(358, sca_x=1.05, sca_y=1.05, sca_z=1.06)
pose(steve, 371, "instant", right_arm=(-20, 10), left_arm=(-20, 10), head=dict(rot_z=0))
pose(steve, 372, right_arm=(-80, 0), left_arm=(-80, 0), head=dict(rot_z=-35))
for i, f in enumerate((377, 382, 387)):
    pose(steve, f, right_arm=dict(rot_x=(-62, -100, -70)[i], rot_z=(25, -10, 15)[i]), left_arm=dict(rot_x=(-95, -65, -88)[i], rot_z=(-10, 25, 0)[i]), head=dict(rot_z=(30, -40, 25)[i]))
pose(steve, 392, right_arm=dict(rot_x=-75, rot_z=-22), left_arm=dict(rot_x=-62, rot_z=0), head=dict(rot_z=40))
for f in (378, 383):
    sfx("cloth2", f, .5, 1.2)
sfx("impactWood_light_000", 392, .8, 1.1), sfx("tick_001", 397, .7)

# 400-436 photo 4
for f in range(401, BANG, 4):
    k = (f - 398) / 60
    creeper.key(f, "linear", mix_color="#FFFFFF", mix_percent=0).key(f + 2, "linear", mix_percent=.75, sca_x=1.05 + k, sca_y=1.05 + k)
sfx("phaserUp1", 402, .3, .5)
for i, (m, turn) in enumerate(((slime, -60), (zombie, -45), (skeleton, 35), (spider, 50))):
    head(m).key(407 + i, "easeoutquad").key(412 + i, rot_z=turn, rot_x=15)
zf.pose(411).pose(415, eyes=1.35, brow=-24, lids=0, mouth=(3, 2.4))
creeper.key(BANG - 1, "instant").key(BANG, "instant", visible=False)
for i, (x, y, z) in enumerate(((-.4, -3.9, .6),)):
    p.particles("Explosion", f"Boom {i}", size=.8).at(x * B, y * B, z * B, spawn=False, ease="instant", sca_x=1.5, sca_y=1.5, sca_z=1.5).key(BANG - 1, "instant", spawn=True).key(BANG + 7, "instant", spawn=False).key(436, "instant", clear=True)
SHOT = PHOTOS[3]
for m, there, turn in ((zombie, (1.8, -3.2, 1.6), dict(rot_x=12, rot_y=-40)), (skeleton, (-1.9, -3.3, 2.1), dict(rot_x=15, rot_y=80)),
                       (slime, (1.6, -2, .2), dict(rot_x=-20, rot_y=30)), (spider, (-2.1, -2.4, 1.1), dict(rot_x=25, rot_y=160, rot_z=0))):
    m.key(BANG, "easeoutquad").key(SHOT, "linear", **dict(zip(("pos_x", "pos_y", "pos_z"), (c * B for c in there))), **turn).key(435, "instant")
for m in (zombie, skeleton):
    pose(m, BANG, right_arm=(0, 0), left_arm=(0, 0), right_leg=(0, 0), left_leg=(0, 0))
    pose(m, SHOT, right_arm=dict(rot_x=-150, rot_y=20), left_arm=dict(rot_x=-100, rot_y=-30), right_leg=dict(rot_x=-50), left_leg=dict(rot_x=35))
zombie["head"].key(BANG, "easeoutquad").key(SHOT, rot_x=-5, rot_z=0)
skeleton["head"].key(BANG, "easeoutquad").key(SHOT, pos_x=5, pos_z=9, rot_y=40)
for i in range(18):
    kind = random.choice((("planks", {}), ("planks", {}), ("wool", {"color": "light_blue"})))
    a, d = (random.uniform(-2.5, 2.5) * B, -4 * B, random.uniform(.3, 2) * B), p.block(kind[0], (0, 0, 0), label=f"Piece {i}", **kind[1])
    size, out = random.uniform(.2, .5), (random.uniform(-4, 4) * B, random.uniform(-5, -3.6) * B, random.uniform(1.2, 4.4) * B)
    if abs(out[0]) < 1.2 * B:
        out = (out[0] + math.copysign(1.6 * B, out[0]), *out[1:])  # not in front of the enderman
    d.last.update(SCA_X=size, SCA_Y=size, SCA_Z=size)
    d.at(*a, visible=False, ease="instant").key(BANG, "easeoutquad", visible=True).key(SHOT, "linear", pos_x=out[0], pos_y=out[1], pos_z=out[2], rot_x=random.uniform(-200, 200), rot_z=random.uniform(-200, 200)).key(436, "instant", visible=False)
sfx("boom-impact-2.mp3", BANG, .9), sfx("impactPunch_heavy_000", BANG, .5, .5)

# 436-560 the result
SOOT = "#6A6462"
END = {"zombie": (6.7, -1.7), "skeleton": (7.9, -1.4), "enderman": (11.7, -1.6), "slime": (9.8, -1.7), "spider": (13, -3.4)}
for n, (x, y) in END.items():
    m = mobs[n]
    cut(m, 470, pos_x=x * B, pos_y=y * B, pos_z=0, rot_x=0, rot_y=0, rot_z=180, **({} if n == "enderman" else {"rgb_mul": SOOT}))
for m in (zombie, skeleton):
    for part in ("right_arm", "left_arm", "right_leg", "left_leg"):
        m[part].key(469, "instant").key(470, rot_x=0, rot_y=0)
for m in (zombie, skeleton, slime, spider):
    head(m).key(469, "instant").key(470, rot_x=0, rot_y=0, rot_z=0, pos_x=0, pos_z=0)
cut(steve, 470, pos_x=5.5 * B, pos_y=-1.9 * B, rot_z=170, rgb_mul=SOOT)
pose(steve, 469, "instant", right_arm=dict(rot_x=-75), left_arm=dict(rot_x=-62), head=dict(rot_z=40))
pose(steve, 470, right_arm=dict(rot_x=0, rot_z=0), left_arm=dict(rot_x=0, rot_z=0), head=dict(rot_z=0, rot_x=0))
sfx("impactPlank_medium_000", 437, .8, .8)
for i, m in enumerate((zombie, skeleton, slime)):  # is that good?
    head(m).key(476 + i * 4).key(484 + i * 4, rot_y=14 * (-1) ** i)
p.text("A+").at(8 * B, BY + 3, 3.75 * B, sca_x=7, sca_y=7, sca_z=7, rot_y=-8, mix_color="#E0201A", mix_percent=1, visible=False, ease="instant").key(494, "easeinquad", visible=True).key(498, sca_x=3.4, sca_y=3.4, sca_z=3.4)
sfx("impactWood_heavy_000", 498, .8, 1.1), sfx("jingles_NES00", 501, .5)
enderman.key(514).key(522, rot_z=15)  # and who is looking at him now?
enderman["mouth"].key(516, rot_z=0, rot_x=0)
tremble(526, 541, 1.4)
enderman["head"].key(530).key(538, pos_z=4)
vanish(542, False)

# 3. Camera, in blocks
cam = p.camera()


def shot(f0, f1, src, dst, src2=None, dst2=None, settle=None, fov=40):
    s = lambda q: [c * B for c in q]
    cam.look(f0, s(src), s(dst), cam_fov=fov)
    if settle:
        cam.look(settle, s(src2), s(dst2))
    cam.look(f1 - 1, s(src2 or src), s(dst2 or dst), "instant")


WIDE = (-3.6, 7.6, 3.2), (.8, -3, 1.9), (-3.3, 6.8, 3), (.8, -3, 1.9)
THROUGH = EYE, (EYE[0], -5, EYE[2])
shot(0, 66, (-7.6, 8.2, 5.9), (2, -4, 1.5), (5.4, 3.4, 2.5), (7.2, -5, 2.4), settle=48)
shot(66, 84, *WIDE)
shot(84, 105, *THROUGH, fov=48)
shot(105, 130, (7.6, -1.7, 2.9), (7.4, -5.5, 2.9), (7.5, -2, 2.9), (7.3, -5.5, 2.9))
shot(130, 150, *WIDE)
shot(150, 180, *THROUGH, fov=48)
shot(180, 204, (8.3, -1.7, 2.85), (8.3, -5.5, 2.85), (8.4, -2, 2.85), (8.4, -5.5, 2.85))
shot(204, 252, (-1.2, 8.4, 4.4), (-2.2, -3, 1.3), (-1.2, 7.8, 4.2), (-2, -3, 1.3))
shot(252, 274, *THROUGH, fov=48)
shot(274, 298, (9.6, -1.7, 2.9), (9.6, -5.5, 2.9), (9.8, -2, 2.9), (9.8, -5.5, 2.9))
shot(298, 330, (3.4, .1, 2.1), (.9, 3.5, 1.75), (3.1, .5, 2.05), (.9, 3.5, 1.75))
shot(330, 372, *THROUGH, fov=48)
shot(372, 400, (3.4, .1, 2.1), (.6, 3.4, 1.6), (3.1, .5, 2.05), (.6, 3.4, 1.6))
shot(400, 436, *THROUGH, fov=48)
shot(436, 470, (8.7, .3, 3.3), (8.7, -5.5, 3.3), (8.7, -.2, 3.3), (8.7, -5.5, 3.3))
shot(470, 561, (9.6, 6.2, 2.7), (9.1, -5, 2.4), (9.6, 4.6, 2.5), (9.3, -5, 2.3), settle=524)
print(p.save())
