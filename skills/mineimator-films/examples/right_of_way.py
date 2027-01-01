"""Right of way: a chicken steps aside for nobody. 16:9, 34 s at 24 fps. usage: python right_of_way.py [width height]; 1080 1920 makes the upright film

Everything in it is Minecraft's own: mobs, sounds, and textures out of your own game.
Its plan, with the research and the review: right_of_way.md

0-64    down into the village; the chicken struts along the path, a chick has to jump out of its way
64-150  Steve comes the other way: left, left, right, right, SQUAWK. 150-186 he waddles behind it
186-286 the creeper swells up, the chicken swells up more. 286-322 three
322-430 the enderman gets stared at until he can't take it any more. 430-466 four
466-560 the iron golem raises both arms, and gives it a poppy. 560-636 the whole line, in step
636-716 everybody runs into everybody: the chick. Left, left, right, right, peep. The chicken steps aside
716-808 the chick leads
"""
import math
import sys

from mineimator import B, Face, PaintedFace, Project, hop
from mineimator.config import work
from mineimator.world_map import fresh

import blue_village as village

w, h = map(int, sys.argv[1:3]) if len(sys.argv) > 2 else (1920, 1080)
TALL = h > w  # upright, for Shorts: the same acting, other cameras
p = Project("Right of way chicken tall" if TALL else "Right of way chicken", w, h, 24, "balanced")
PACKS = work() / "packs"
END = 808
GRASS = 1  # height 0 is the top of the path, and a path is one unit lower than grass: whoever stands beside it stands this high


def mc(name, frame, volume=1.0, pitch=1.0, **piece):
    if frame < END - 14:  # a sound that goes on after the last picture makes the film longer
        p.sound(f"minecraft:{name}", frame, volume, pitch, **piece)


# The place and the look
LAND = work() / ("worlds/blue-village-tall/region" if TALL else "worlds/blue-village/region")
if not fresh(LAND, village.__file__):
    village.village(front=TALL).save(LAND)
if not (PACKS / "flat.zip").is_file():
    village.flat_pack(PACKS / "flat.zip")
p.world(LAND, (village.X0, 66, village.Z0), (village.X1, 125, village.Z1), origin=(0, village.TOP + 1.001 - GRASS / B, 0))  # .001: the game draws its mobs that far above the ground too, else a chicken's flat feet vanish in the path
p.data["background"]["sky_clouds_mode"] = "flat"
p.sky().key(0, bg_ground_show=False, bg_sky_time=-39, bg_sky_rotation=-32, bg_sunlight_strength=1.25, bg_sky_color="#2A84FF", bg_ambient_color="#4A62A8",
            bg_fog_custom_color=True, bg_fog_color="#86E6FF", bg_fog_custom_object_color=True, bg_fog_object_color="#38ACF5",
            bg_fog_distance=1900, bg_fog_size=1300, bg_fog_height=1060)

# Cast. Everybody stands on the path (y = 0) and goes to the right (+X)
hen = p.char("chicken", "Chicken")
steve = p.char("human", "Steve").key(0, sca_x=.9375, sca_y=.9375, sca_z=.9375)
creeper = p.char("creeper", "Creeper")
ender = p.char("enderman", "Enderman")
golem = p.char("iron_golem", "Iron golem")
chick = p.char("chicken", "Chick", variant="chicken_temperate_baby")
villager = p.char("villager", "Villager").key(0, sca_x=.9375, sca_y=.9375, sca_z=.9375)
face = Face(steve, "#B3795E", pupil="#523D89", brow="#2B1E0D")
stare = PaintedFace(hen, lid="#C9C2B4", droop=.12)  # its own black beads, but with lids: it looks down on everybody
LEGS = {**dict.fromkeys((hen, steve, ender, golem, chick, villager), ("right_leg", "left_leg")), creeper: ("right_front_foot", "left_front_foot", "left_back_foot", "right_back_foot")}
SWING = {hen: 38, steve: 20, ender: 13, golem: 16, chick: 35, villager: 18, creeper: 24}
SWAY = {hen: 8, steve: 9, ender: 4, golem: 5, chick: 8, villager: 8, creeper: 8}
BEHIND = {hen: 0, steve: 1.6, creeper: 3.1, ender: 4.6, golem: 6.4, villager: 8.1}
for m in LEGS:
    m.key(0, "instant", rot_z=90, visible=m in (hen, chick, villager))
    for part in m.parts.values():
        part.key(0, rot_x=0)


def neck(m):
    """What turns the head: an enderman's hangs on his jaw."""
    return m["mouth" if m is ender else "head"]


def last(o):
    return max(map(int, o.d["keyframes"]))


def pose(mob, f, ease="easeinoutquad", **parts):
    """right_arm=(rot_x, bend) or a dict of values."""
    for part, v in parts.items():
        mob[part].key(f, ease, **(v if isinstance(v, dict) else dict(rot_x=v[0], bend_angle_x=v[1])))


def hold(f, mob, *parts):
    for part in parts:
        mob[part].key(f)


def cut(mob, f, **values):
    """Jump to a new place between two frames."""
    if values.get("visible") and not mob.last["VISIBLE"] and last(mob) < f - 2:  # only tools before 1.33.5 need this: with a texture pack, what was switched on for the first time came one frame late
        mob.key(f - 2, "instant", **values)
    if last(mob) < f:
        mob.key(f - 1, "instant")
    mob.key(f, **values)


def neutral(mob, f):
    """Everything back to rest at a cut."""
    for part in mob.parts.values():
        if last(part) < f:
            part.key(f - 1, "instant")
        part.key(f, rot_x=0, rot_y=0, rot_z=0, bend_angle_x=0, **dict.fromkeys(("pos_x", "pos_y", "pos_z"), 0), **dict.fromkeys(("sca_x", "sca_y", "sca_z"), 1))


def bird(f, ease="easeinoutquad", lean=0, duck=0, puff=1, toes=1, nod=0, turn=0, tilt=0, fwd=0, out=0):
    """The whole chicken in one line; what isn't named goes back to rest. lean: beak down. puff: the feathers. toes: longer legs. nod, turn, tilt, fwd: the head. out: the wings."""
    up = 5 * (toes - 1)  # its legs are 5 long and hang on the hips
    hen["body"].key(f, ease, rot_x=lean, pos_z=up - duck, sca_x=puff, sca_y=puff, sca_z=puff)
    hen["head"].key(f, ease, rot_x=nod, rot_z=turn, rot_y=tilt, pos_y=fwd, pos_z=0)
    for side, name in ((-1, "right"), (1, "left")):
        hen[name + "_wing"].key(f, ease, rot_y=side * out)
        hen[name + "_leg"].key(f, ease, sca_z=toes, pos_z=up, rot_z=side * 90 * (toes - 1))  # its legs are flat: from the side nobody sees long ones, so they turn out


def still(f):
    """It stays as it is until here."""
    hold(f, hen, *hen.parts)


STRUT = dict(lean=-9, nod=9)  # chest out


def walk(m, f0, f1, x0, x1, y=0, step=4, face_to=90, stop=True, waddle=True, start=True):
    """From x0 to x1, a step every `step` frames. `stop`: stands straight at f1, else it is still going at the cut."""
    if start:
        neutral(m, f0)
        cut(m, f0, visible=True, pos_x=x0 * B, pos_y=y * B, pos_z=0, rot_z=face_to)  # with his place, or he shows up in the old one for 2 frames
        if m is hen:
            bird(f0, **STRUT)
    n = (f1 - f0) / step
    for i in range(int(n) + 1):
        f, side = f0 + i * step, 1 if i % 2 else -1
        if f >= f1:
            break
        m.key(f, "linear", pos_x=(x0 + (x1 - x0) * i / n) * B, pos_y=y * B, pos_z=0, rot_z=face_to, rot_y=SWAY[m] * side if waddle else 0)
        for j, leg in enumerate(LEGS[m]):
            m[leg].key(f, "linear", rot_x=(SWING[m] if waddle else 28) * side * (-1) ** j)
        if m in (steve, ender) and waddle:  # little wings
            for arm, s in (("right_arm", -1), ("left_arm", 1)):
                m[arm].key(f, "linear", rot_y=s * (52 if side > 0 else 18) * (1 if m is steve else .7), rot_x=38 if m is steve else 24, bend_angle_x=0)
        elif m in (steve, villager) and not waddle and m is steve:
            for j, arm in enumerate(("left_arm", "right_arm")):
                m[arm].key(f, "linear", rot_x=24 * side * (-1) ** j)
        if waddle and m is not chick and (step == 8 or i % 2 == 0) and f + 3 < f1:  # the head goes forwards and comes back, once in 8 frames: that makes it a chicken, also in all the others. On every step, in one frame, it looked like a mistake
            neck(m).key(f, "easeinoutsine", pos_y=-1).key(f + 3, "easeinoutsine", pos_y=1)
        if m is hen:
            hen["body"].key(f, "easeoutquad", pos_z=0).key(f + 2, "easeinquad", pos_z=.9)
            mc(f"step/gravel{1 + i % 4}", f, .08, 1.6), mc(f"mob/chicken/step{1 + i % 2}", f, .1)
        elif m is golem:
            mc(f"mob/irongolem/walk{1 + i % 4}", f, .28, .9)
        elif m is steve and not waddle:
            mc(f"step/gravel{1 + i % 4}", f, .3)
    f = f1 if stop else f1 - 1
    m.key(f, pos_x=(x1 if stop else x0 + (x1 - x0) * (f - f0) / (f1 - f0)) * B, **(dict(rot_y=0) if stop else {}))
    if stop:
        for leg in LEGS[m]:
            m[leg].key(f, rot_x=0)
        if m in (steve, ender):
            pose(m, f, right_arm=dict(rot_x=0, rot_y=0), left_arm=dict(rot_x=0, rot_y=0))
        if waddle and m is not chick:
            neck(m).key(f, pos_y=0)
        if m is hen:
            hen["body"].key(f, pos_z=0), still(f)


def line(f0, f1, x0, x1, *who, stop=True):
    for m in who:
        walk(m, f0, f1, x0 - BEHIND[m], x1 - BEHIND[m], step=8 if m is golem else 4, stop=stop)


def watch(f0, f1, x, a, b):
    """The villager behind the fence: his head goes along with them."""
    neutral(villager, f0)
    cut(villager, f0, visible=True, pos_x=x * B, pos_y=-6.6 * B, pos_z=GRASS, rot_z=0)
    villager["head"].key(f0, "easeinoutsine", rot_z=a).key(f1 - 1, rot_z=b)


V = .09  # blocks per frame
TUNE = (7, None, 7, 9, 11, None, 7, None, 12, None, 11, 9, 7, None, 4, None, 7, None, 12)
BASS = (12, 7, 7, 14, 12, 7, 12, 12, 7, 12)  # under every second step a note of the tune's own chord: F sharp or C sharp major


def note(name, f, n, vol):
    """A note block clicked n times: 0 to 24, 12 is F sharp."""
    mc(f"note/{name}", f, vol, 2 ** ((n - 12) / 12))


def march(f0, steps, level, tiny=False):
    """Note blocks, one more instrument for each one who joins. An eighth is a step of the chicken: 4 frames."""
    for i in range(steps):
        f = f0 + 4 * i
        n = TUNE[i % len(TUNE)]
        if tiny:
            if n is not None:
                note("bell", f, n + 12, .4)
                if i >= 8:  # the others hum along
                    note("flute", f, n, .2)
            if i % 2 == 0:
                note("hat", f, 18, .2), note("bass", f, BASS[i // 2 % 10], .2)
            continue
        note("bd" if i % 2 == 0 else "snare", f, 12, .34 if i % 2 == 0 else .15)
        if i in (5, 13):  # where the tune rests
            mc("mob/chicken/say3", f, .5)
        if level > 1 and i % 2 == 0:
            note("bass", f, BASS[i // 2 % 10], .28)
        if level > 2 and n is not None:
            note("flute", f, n, .32)
        if level > 3 and n is not None:
            note("trumpet", f, n, .2)


# 0-64 the chicken, and the chick that has to get out of its way
villager.at(-8.6 * B, -6.6 * B, GRASS, rot_z=0)
stare.pose(0, "proud", over=0)
walk(hen, 0, 64, -20.4, -20.4 + 64 * V, stop=False)
CX = -15.9
chick.at(CX * B, .1 * B, 0, rot_z=-60)
for f in (4, 14, 26):
    chick.key(f, "easeinquad", rot_x=0).key(f + 3, "easeoutquad", rot_x=38).key(f + 6, rot_x=0)  # it is one piece: no head to nod with
    mc("random/click", f + 3, .12, 2)
chick.key(34, "easeoutquad").key(37, rot_x=-14)
mc("mob/chicken/baby_chicken/ambient1", 37, .7)
chick.key(39, rot_x=0).curve(40, 47, hop((CX * B, .1 * B, 0), ((CX + .5) * B, 2 * B, GRASS if TALL else 0), 11)).key(47, rot_z=-20).key(52, rot_z=20)  # where it lands, the wide village has a worn piece of path
mc("mob/chicken/say3", 30, .8, .8)
cut(chick, 64, visible=False)

# 64-150 Steve
walk(hen, 64, 82, -12 - 18 * V, -12)
bird(86, nod=-16)
stare.pose(82, "bored", gaze=(0, .6))
walk(steve, 64, 84, -7.2, -9.9, face_to=270, waddle=False, step=5)
face.pose(80).pose(86, eyes=1.15, mouth=(2.4, .8), gaze=(0, -.7))
pose(steve, 90, head=dict(rot_x=0)), pose(steve, 86, right_arm=(0, 0))
DODGE = ((94, 1), (108, -1))


def dodge(m, f0, side, high=2, wide=.9, frames=6):
    """One quick step to the side."""
    y0 = m.last["POS_Y"]
    m.key(f0 - 1)
    m.curve(f0, f0 + frames, hop((m.last["POS_X"], y0, 0), (m.last["POS_X"], side * wide * B, 0), high))


face.pose(90, gaze=(0, -.5), mouth=(2.6, 0), eyes=1)
for f, side in DODGE:
    dodge(steve, f, side, wide=.65 if TALL else .75), dodge(hen, f + 5, side, 3, wide=.65 if TALL else .75)
    mc("step/gravel2", f + 6, .35), mc("step/gravel3", f + 11, .3, 1.5)
face.pose(100).pose(104, brow=-14, gaze=(0, -.7), mouth=(1.6, 0)).pose(108).pose(112, brow=8, lids=.35, mouth=(2, 0))
pose(steve, 113, head=dict(rot_x=0, rot_y=0)), pose(steve, 118, head=dict(rot_x=10, rot_y=0))
still(116), bird(119, "easeoutquad", nod=-14, tilt=28, turn=8), still(124)  # one eye on him
mc("mob/chicken/say1", 118, .8, .75)
SQUAWK = 131
stare.pose(116, "angry")
bird(128, "easeoutquad", lean=-14, duck=2.4, nod=-6, fwd=-1, puff=1.12), still(SQUAWK - 1)  # breath in: down and back
stare.pose(SQUAWK - 1, "furious", over=0, vein=0)
bird(SQUAWK + 1, "easeoutquad", lean=-24, toes=1.5, puff=1.5, nod=-6, out=105)
hen.key(SQUAWK - 1).curve(SQUAWK, SQUAWK + 6, hop((hen.last["POS_X"], hen.last["POS_Y"], 0), (hen.last["POS_X"] + 5, hen.last["POS_Y"], 0), 5))
for f in range(SQUAWK + 3, SQUAWK + 14, 2):  # and it goes on
    s = 1 if f % 4 else -1
    bird(f, "linear", lean=-24 + 3 * s, toes=1.5, puff=1.5, nod=-6, out=105 - 14 * s)
stare.pose(SQUAWK + 13, "angry", open=0)
bird(SQUAWK + 18, lean=-14, puff=1.15, nod=-4, out=20)
for name, vol, pitch in (("mob/chicken/picky/death", .8, .55), ("mob/chicken/hurt1", .45, .5), ("mob/chicken/picky/hurt1", .35, .4)):  # three of its own at once, an octave down
    mc(name, SQUAWK, vol, pitch)
for i in range(6):  # and feathers
    p.item("feather", f"Feather {i}").key(0, "instant", visible=False).curve(SQUAWK, 149, lambda t, i=i: dict(
        visible=True, pos_x=(-12 + (.6 + .25 * (i % 3)) * (1 - (1 - t) ** 3) * math.cos(2.4 * i)) * B, pos_y=(-.8 + 1.3 * (1 - (1 - t) ** 3) * math.sin(2.4 * i)) * B,
        pos_z=16 + (38 + 5 * i) * t - 56 * t * t, rot_x=60 + 30 * math.sin(7 * t + i), rot_z=60 * i + 90 * t, sca_x=.35, sca_y=.35, sca_z=.35)).key(150, visible=False)
hold(SQUAWK - 1, steve, "body", "right_arm", "left_arm", "head", "right_leg", "left_leg")
SY = steve.last["POS_Y"]
steve.key(SQUAWK).curve(SQUAWK + 1, SQUAWK + 8, hop((-9.9 * B, SY, 0), (-8.9 * B, SY, 0), 7))
pose(steve, SQUAWK + 5, "easeoutquad", body=(-22, 0), right_arm=dict(rot_x=-20, rot_y=-105), left_arm=dict(rot_x=-20, rot_y=105), head=dict(rot_x=8), right_leg=(-20, 0), left_leg=(15, 0))
pose(steve, SQUAWK + 10, body=(-12, 0), right_leg=(0, 0), left_leg=(0, 0))
face.pose(SQUAWK - 1).pose(SQUAWK + 2, eyes=1.45, brow=-26, lids=0, mouth=(3, 2.8), gaze=(0, -.5))
mc("mob/villager/no1", SQUAWK + 9, .01), mc("step/gravel4", SQUAWK + 8, .5)

# 150-186 he goes along
stare.pose(149, "proud", over=0)
line(150, 186, -9.5, -9.5 + 36 * V, hen, steve, stop=False)
face.pose(149, "instant").pose(150, eyes=1, lids=.5, brow=-8, mouth=(2.4, 0), gaze=(0, 0)).pose(185)
watch(150, 186, -8.6, 25, -25)
march(150, 9, 1)

# 186-286 the creeper: it swells up, the chicken does it better
line(186, 204, -2.4 - 18 * V, -2.4, hen, steve)
neutral(creeper, 186)
cut(creeper, 186, visible=True, pos_x=0, pos_y=0, pos_z=0, rot_z=270)
pose(creeper, 200, head=dict(rot_x=0)), pose(creeper, 206, head=dict(rot_x=14))
mc("random/fuse", 212, .9)
creeper.key(210, "linear", mix_color="#FFFFFF", mix_percent=0)
for i, f in enumerate(range(212, 240, 4)):
    k = .012 * i
    creeper.key(f, "linear", mix_percent=.7, sca_x=1.03 + k, sca_y=1.03 + k, sca_z=1 + k / 2).key(f + 2, "linear", mix_percent=0)
creeper.key(240)
# what it can do, a hen can do too: puffed up, wings out, low, growling. In jerks, like the creeper's flashes, and further
bird(206, nod=-10), still(238)
stare.pose(238, "angry")
for f, *sizes in ((240, 1, 1.2), (244, 1.2, 1.4), (248, 1.4, 1.62)):
    for g, puff in zip((f, f + 2), sizes):  # only further, never back in between
        k = (puff - 1) / .62
        bird(g, "easeoutquad", lean=20 * k, puff=puff, duck=-3 * (puff - 1), nod=-10 - 14 * k, out=80 * k)
    mc("mob/chicken/step1", f, .5, .6)
hen.key(236).key(250, pos_x=-2.1 * B)
for f in range(252, 272, 2):  # it shakes with anger
    hen.key(f, "linear", rot_y=3 if f % 4 else -3)
hen.key(272, rot_y=0)
stare.pose(250, open=.5)
mc("mob/cat/hiss1", 247, .7, .6)
for i in range(3):  # a broody hen growls; the file is a quiet one
    mc("mob/chicken/picky/ambient7", 246 + i, 1, .45)
creeper.key(254, "linear", mix_percent=.6).key(258, "easeoutquad", mix_percent=0, rot_z=270)
creeper.key(262, "easeoutquad").key(272, sca_x=.84, sca_y=.84, sca_z=.78, pos_x=.5 * B)
hold(262, creeper, "head"), pose(creeper, 272, head=dict(rot_x=34))
mc("random/fizz", 262, .5, .8)
mc("mob/creeper/say1", 268, .5, 1.6)
still(272), bird(277, "easeoutquad", lean=-12, nod=0), stare.pose(272, "proud", over=6)  # that's that
mc("mob/chicken/say3", 278, .8, .9)

# 286-322 three of them
if TALL:  # the camera stands where he is
    steve.key(262, "instant", visible=False).key(285, "instant").key(286, visible=True)
creeper.key(285, "instant").key(286, sca_x=1, sca_y=1, sca_z=1)
line(286, 322, 2, 2 + 36 * V, hen, steve, creeper, stop=False)
watch(286, 322, 3.4, 30, -20)
march(286, 9, 2)

# 322-430 the enderman
line(322, 340, 8 - 18 * V, 8, hen, steve, creeper)
if TALL:  # the camera stands where he is
    steve.key(371, "instant").key(372, "instant", pos_x=4 * B, pos_y=3 * B, pos_z=GRASS).key(400, pos_x=(8 - BEHIND[steve]) * B, pos_y=0, pos_z=0)
neutral(ender, 322)
cut(ender, 322, visible=True, pos_x=10.3 * B, pos_y=0, pos_z=0, rot_z=270)
ender["mouth"].key(344), ender["mouth"].key(350, rot_x=34)
bird(343), bird(349, "easeoutquad", nod=-30, lean=-8)
stare.pose(344, "neutral", left=1.25, right=1.25)
for f, tilt, turn in ((355, 24, 10), (362, -30, -12), (369, 38, 14)):  # a chicken looks with one eye, then with the other: a quick turn, then nothing
    still(f), bird(f + 4, "easeinoutquad", nod=-34, lean=-8, tilt=tilt, turn=turn)
    mc("mob/chicken/step1", f + 1, .35, .8)
GONE = 402
still(GONE + 4)
mc("mob/endermen/stare", 362, .5, start=3, length=round((GONE - 362) / 24, 2), fade=.25)  # all of it is 14 s and gets louder: only as long as he holds out
for f in range(372, GONE - 1, 2):
    k, s = (f - 372) / (GONE - 372), 1 if f % 4 else -1
    if f % 4 == 0:  # his head goes at half the speed of the trembling
        turn = 9 * k * (1 if f % 8 else -1)
        ender["mouth"].key(f, "easeinoutsine", rot_z=turn, rot_x=34 - 6 * k, rot_y=turn / 3)
    ender["head"].key(f, "linear", pos_z=8 * max(0, k - .3))  # his jaw drops
    ender.key(f, "linear", pos_y=.35 * k * s * 2)
    pose(ender, f, "linear", right_arm=dict(rot_x=-6 * k * s, rot_y=-10 * k), left_arm=dict(rot_x=6 * k * s, rot_y=10 * k))


def dust(f, x, y):
    p.particles("teleport", f"Teleport {f}", size=1.3).at(x * B, y * B, 1.6 * B, spawn=False, ease="instant").key(f, "instant", spawn=True).key(f + 3, "instant", spawn=False).key(f + 26, "instant", clear=True)


ender.key(GONE - 1, "instant").key(GONE, "instant", visible=False)
dust(GONE, 10.3, 0)
mc("mob/endermen/portal", GONE, .8)
neutral(ender, GONE + 10)
ender.key(GONE + 10, visible=True, pos_x=(8 - BEHIND[ender]) * B, pos_y=0, rot_z=90)
dust(GONE + 10, 8 - BEHIND[ender], 0)
mc("mob/endermen/portal2", GONE + 10, .6, 1.1)
ender["mouth"].key(GONE + 14).key(GONE + 20, rot_x=32)
stare.pose(GONE + 3, "proud"), bird(GONE + 9, lean=-12, nod=8)
for f in range(GONE + 10, GONE + 20, 4):  # and shakes its feathers into place
    bird(f, "easeinoutsine", lean=-6, puff=1.12, out=16 if f % 8 < 4 else 2, tilt=8 if f % 8 < 4 else -8)
bird(GONE + 22, **STRUT)
mc("mob/chicken/say3", GONE + 22, .8, .9)
for m, t in ((creeper, 160), (steve, 60)):  # who is that?
    m["head"].key(GONE + 13).key(GONE + 18, rot_z=min(t, 70)).key(GONE + 27)

# 430-466 four
line(430, 466, 12, 12 + 36 * V, hen, steve, creeper, ender, stop=False)
watch(430, 466, 13.6, 35, -10)
march(430, 9, 3)

# 466-560 the iron golem
GX = 19.5
line(466, 484, GX - 18 * V, GX, hen, steve, creeper, ender)
walk(golem, 466, 498, GX + 4.6, GX + 2.2, face_to=270, step=8)
bird(488), bird(496, nod=-34, lean=-8)
stare.pose(486, "bored", gaze=(0, .8))
UP = 508
pose(golem, UP - 1, right_arm=dict(rot_x=0), left_arm=dict(rot_x=0), head=dict(rot_x=0))
pose(golem, UP + 7, "easeoutquad", right_arm=dict(rot_x=-165), left_arm=dict(rot_x=-165), head=dict(rot_x=22))
mc("mob/irongolem/throw", UP, .9, .8)
steve.key(500, "instant", visible=False).key(526, "instant", visible=True, pos_y=3 * B, pos_z=GRASS, pos_x=(GX - 4) * B).key(532, pos_y=0, pos_z=0, pos_x=(GX - 1.6) * B)  # the camera stands where he is: he waits behind it
pose(steve, UP, right_arm=(0, 0), left_arm=(0, 0), head=dict(rot_x=0), body=(0, 0))
pose(steve, UP + 8, right_arm=dict(rot_x=-114, rot_z=7, bend_angle_x=12), left_arm=dict(rot_x=-114, rot_z=-7, bend_angle_x=12), head=dict(rot_x=25), body=(18, 0))
face.pose(UP).pose(UP + 6, eyes=.9, lids=1, brow=-22, mouth=(3, 1))
creeper.key(UP + 2).key(UP + 9, sca_z=.8, sca_x=1.08, sca_y=1.08), creeper["head"].key(UP + 2).key(UP + 9, rot_x=30)
ender["mouth"].key(UP + 2).key(UP + 9, rot_z=75), pose(ender, UP + 2, right_arm=dict(rot_x=0)), pose(ender, UP + 9, right_arm=dict(rot_x=-150, rot_z=20))
still(UP + 8), bird(UP + 10, "easeoutquad", nod=-34, lean=-8, tilt=20), still(533)  # is that all?
hold(533, golem, "right_arm", "left_arm", "head")
pose(golem, 542, right_arm=dict(rot_x=-40), left_arm=dict(rot_x=0), head=dict(rot_x=26))
poppy = p.block("flower", label="Poppy", parent=golem["right_arm"], type="poppy").key(0, "instant", visible=False, pos_x=0, pos_y=0, pos_z=-21, rot_x=40, sca_x=1.3, sca_y=1.3, sca_z=1.3)
poppy.key(532, "instant", visible=True)
mc("mob/irongolem/hit1", 542, .25, 1.4)
bird(541, nod=-10), still(543), bird(545, "easeoutquad", nod=6, tilt=24, turn=24)  # one eye on the flower
TAKE = 553
still(TAKE - 5), bird(TAKE - 2, "easeinquad", lean=-14, fwd=-1), bird(TAKE, "easeoutquad", lean=24, nod=-20, fwd=1), bird(TAKE + 4, **STRUT)  # a peck
hen.key(TAKE - 2).key(TAKE, "easeoutquad", pos_x=(GX + .3) * B)
stare.pose(543, "neutral"), stare.pose(TAKE, "proud")
poppy.key(TAKE, "instant", visible=False)
beak = p.block("flower", label="Poppy in the beak", parent=hen["head"], type="poppy").key(0, "instant", visible=False, pos_x=-1, pos_y=3.3, pos_z=-.3, rot_x=70, rot_z=66, sca_x=.7, sca_y=.7, sca_z=.7).key(TAKE, "instant", visible=True)
mc("dig/grass1", TAKE, .8, 1.4)

# 560-636 everybody, in step
CR = 636
STOP = 33
creeper.key(559, "instant").key(560, sca_x=1, sca_y=1, sca_z=1)
line(560, CR, STOP - 76 * V, STOP, hen, steve, creeper, ender, golem)
face.pose(559, "instant").pose(560, lids=.3, brow=0, eyes=1, mouth=(3.4, .5), gaze=(0, 0))
watch(560, 592, 27, 30, -10)
march(560, 19, 4)

# 636-704 the pile, then the chick
for i, (m, push) in enumerate(((steve, .95), (creeper, 1.6), (ender, 2.2), (golem, 3.1))):  # each runs into the one in front
    f = CR + (6, 10, 15, 20)[i]
    walk(m, CR, f, m.last["POS_X"] / B, STOP - push, step=3, start=False)
    m.key(f, "easeoutquad").key(f + 2, rot_x=5 if m is golem else 8, pos_x=(STOP - push + .12) * B).key(f + 8, rot_x=0, pos_x=(STOP - push) * B)
    mc(("entity/player/attack/knockback1", "dig/cloth2", "entity/player/attack/knockback2", "mob/irongolem/hit2")[i], f, .5, (1.2, 1, 1, .8)[i])
hen.key(CR + 2, "easeoutquad").key(CR + 6, rot_x=14, pos_x=(STOP + .15) * B).key(CR + 12, rot_x=0)
stare.pose(CR + 2, "surprised", open=0), stare.pose(CR + 12, "bored", gaze=(0, -.6))
bird(CR + 5, "easeoutquad", out=70, nod=-10), bird(CR + 12, nod=14)
face.pose(CR).pose(CR + 4, eyes=1.35, lids=0, brow=-20, mouth=(2.6, 1.8), gaze=(0, 0)).pose(CR + 20, eyes=1, brow=-10, mouth=(2, 0))
neutral(chick, 624)
cut(chick, 624, visible=True, pos_x=(STOP + 2) * B, pos_y=0, pos_z=0, rot_z=270)
for f, side in ((660, 1), (674, -1)):  # as before, only now the chicken is the one who wants to get by
    dodge(hen, f, side, 3, .6), dodge(chick, f + 5, side, 5, .6, 5)
    mc("step/gravel2", f + 6, .3, 1.5), mc("mob/chicken/baby_chicken/step", f + 10, .5)
PEEP = 690
chick.key(PEEP - 5, "easeoutquad").key(PEEP - 1, "easeoutquad", rot_x=12, sca_z=.78, sca_x=1.12, sca_y=1.12)  # breath in
chick.key(PEEP + 1, "easeinquad", rot_x=-24, sca_z=1.2, sca_x=.94, sca_y=.94, pos_z=3).key(PEEP + 4, "easeoutquad", pos_z=.2, rot_x=-24, sca_z=1, sca_x=1, sca_y=1).key(PEEP + 7).key(PEEP + 12, rot_x=0, pos_z=0)  # .2: leaning back it stands on its heels, at 0 they are in the path
for _ in range(5):  # the file is a quiet one, and this is the punch line
    mc("mob/chicken/baby_chicken/ambient2", PEEP, 1, 1.1)
BOW = 703  # a moment to take it in
beak.key(PEEP + 1, "instant", visible=False)
fallen = p.block("flower", label="Poppy that falls", type="poppy").key(0, "instant", visible=False, rot_x=80, rot_z=165, sca_x=.75, sca_y=.75, sca_z=.75)
fallen.key(PEEP + 1, "instant", visible=True, pos_x=(STOP + .6) * B, pos_y=-.65 * B, pos_z=11).key(698, "easeinquad").key(703, pos_x=(STOP + 1.1) * B, pos_y=(-.05 if TALL else -1.1) * B, pos_z=1.8).key(715, "instant").key(716, visible=False)  # out of the open beak
stare.pose(PEEP + 1, "shocked", open=.4)
still(PEEP), bird(PEEP + 3, "easeoutquad", lean=-18, nod=6, fwd=-1, out=50), still(BOW)
hen.key(BOW).curve(BOW + 1, BOW + 6, hop((hen.last["POS_X"], hen.last["POS_Y"], 0), (hen.last["POS_X"], (.55 if TALL else .8) * B, 0), 4))  # aside. For this one
bird(BOW + 4, lean=0, out=60), bird(BOW + 8, "easeoutquad", lean=36, nod=-8, out=45)
stare.pose(BOW + 1, "sad", over=6)
mc("step/gravel3", BOW + 6, .35, 1.5), mc("mob/chicken/say1", BOW + 6, .8, 1.15)
for m, late in ((steve, 1), (creeper, 2), (ender, 3), (golem, 4)):
    neck(m).key(BOW + late).key(BOW + late + 4, rot_x=16)

# 716-808 the smallest one leads
FX = 38
line(716, END, FX, FX + (END - 716) * V, hen, steve, creeper, ender, golem, villager, stop=False)
walk(chick, 716, END, FX + 1.6, FX + 1.6 + (END - 716) * V, step=2, stop=False)
face.pose(715, "instant").pose(716, lids=.2, eyes=1, brow=0, mouth=(3.4, .5))
p.block("flower", label="Poppy on the chick", parent=chick["body"], type="poppy").key(0, "instant", visible=False, pos_x=0, pos_y=.5, pos_z=3.5, sca_x=.01, sca_y=.01, sca_z=.01).key(714, "instant", visible=True).key(716, sca_x=.75, sca_y=.75, sca_z=.75)
march(716, 19, 1, tiny=True)

# Music where nobody marches. It stops for every squawk, growl and stare: those are the jokes
def tiptoe(f0, f1, vol=.3, low="bass", mid="guitar"):
    """Somebody is in the way: the same four notes each time."""
    for i, f in enumerate(range(f0, f1, 8)):
        n = (12, 15, 19, 18)[i % 4]
        note(low, f, n, vol), note(mid, f, n, vol * .8), note("hat", f + 4, 12, vol * .25)


def run(name, f, notes, vol, step=2):
    for i, n in enumerate(notes):
        note(name, f + i * step, n, vol)


for i in range(16):  # 0-64 its tune, small
    if TUNE[i] is not None:
        note("pling", 4 * i, TUNE[i], .3)
    if i % 2 == 0:
        note("bass", 4 * i, BASS[i // 2], .22)
tiptoe(64, 118)  # Steve
tiptoe(186, 210)  # the creeper
run("trumpet", 266, (13, 12, 11, 10), .22, 4)  # it gives up
tiptoe(322, 360)  # the enderman
for i, f in enumerate(range(372, 400, 8)):  # his heart
    note("bd", f, 8, .25 + .08 * i)
run("pling", 420, (19, 24), .3, 4)
tiptoe(466, 506, .35, "bassattack")  # the golem
for i, f in enumerate(range(512, 541, 2)):  # a drum roll, louder and louder
    note("snare", f, 10, .14 + .025 * i)
note("bd", 542, 12, .4), run("pling", 542, (12, 16, 19, 24), .35)  # only a flower
note("bell", TAKE + 2, 24, .5)
tiptoe(656, 682, .5, "xylobone", "bell")  # the chick: the same notes, tiny
run("pling", 708, (12, 16, 19), .3)
for name, n, vol in (("bell", 24, .5), ("pling", 12, .3), ("pling", 16, .3), ("pling", 19, .3), ("bass", 12, .3), ("bd", 12, .3)):  # the end
    note(name, 792, n, vol)

# Camera
cam = p.camera()
cam.last.update({k.upper(): v for k, v in dict(cam_fov=50 if TALL else 40, cam_bloom=True, cam_bloom_threshold=.99, cam_bloom_radius=9.35, cam_bloom_intensity=.14, cam_color_correction=True, cam_vibrance=.4,
                                               cam_dof=False, cam_dof_range=60, cam_dof_fade_size=400, cam_dof_blur_size=.008).items()})


def shot(f0, f1, src, dst, src2=None, dst2=None, **extra):
    s = lambda q: [c * B for c in q]
    cam.look(f0, s(src), s(dst), "easeinoutsine", **extra)
    cam.look(f1 - 1, s(src2 or src), s(dst2 or dst), "instant")


def along(f0, f1, x0, middle, far):
    """The same picture each time, wider by one: from the side, going along with the chicken."""
    s = lambda q: [c * B for c in q]
    for f, ease in ((f0, "linear"), (f1 - 1, "instant")):
        x = x0 + (f - f0) * V - middle
        cam.look(f, s((x, far, 1.3)), s((x, 0, 1.45 + (far - 6.8) * .13)), ease, cam_dof=False)


def shake(f, frames, much):
    cam.key(f, "instant", cam_shake=True, cam_shake_strength_x=much, cam_shake_strength_y=0, cam_shake_strength_z=much, cam_shake_speed_x=6, cam_shake_speed_z=6).key(f + frames, "instant", cam_shake=False)


def ahead(f0, f1, x0, front, side, up, back, high=.95, to=None):
    """Upright: from in front of the chicken, going along; the more they are, the higher and further to the side, so each is seen behind the last. `to`: the same values at the end."""
    a, n = (front, side, up, back, high), max(1, (f1 - f0) // 4)
    for i in range(n + 1):
        f = min(f0 + 4 * i, f1 - 1) if i < n else f1 - 1
        k = (f - f0) / (f1 - 1 - f0)
        k = k * k * (3 - 2 * k)
        fr, si, u, ba, hi = (p + (q - p) * k for p, q in zip(a, to or a))
        x = x0 + (f - f0) * V
        cam.look(f, ((x + fr) * B, si * B, u * B), ((x - ba) * B, 0, hi * B), "instant" if f == f1 - 1 else "linear")


BACK = ((STOP + 5.8, .2, 1.2), (STOP, 0, 1.15))
if TALL:
    shot(0, 41, (-5, 13, 16), (-17, -6, 1), (-10.4, 3.4, 2), (-15.6, .8, .6))
    shot(41, 64, (-10.4, 3.4, 2), (-15.6, .8, .6), (-10, 3.2, 1.9), (-15.2, .9, .6))
    shot(64, 117, (-16.4, .5, 1.9), (-9.5, 0, 1.1), (-15.3, .3, 1.6), (-9.9, 0, 1.05))
    shot(117, 129, (-10.3, -.35, 1.3), (-12, -.63, .75), (-10.45, -.38, 1.25), (-12, -.63, .75))
    shot(129, 150, (-15.6, .5, 1.6), (-9.8, -.75, 1.05), (-15.2, .45, 1.55), (-9.8, -.75, 1.05))
    ahead(150, 186, -9.5, 3.2, 1.4, 1.5, .8)
    shot(186, 208, (4.2, 1.9, 2.2), (-1.3, 0, .8), (3.9, 1.8, 2.1), (-1.3, 0, .8))
    shot(208, 236, (-2.6, 1.5, 1.5), (0, 0, 1.0), (-2.2, 1.2, 1.4), (0, 0, 1.0))
    shot(236, 262, (.6, 3.2, 1), (-1.75, 0, .75), (.45, 3, .95), (-1.7, 0, .7))
    shot(262, 286, (-6.6, 1.2, 2.1), (-.6, -.3, .7))
    ahead(286, 322, 2, 3.8, 2, 1.9, 1.4)
    shot(322, 352, (15, 2, 2.5), (9.2, 0, 1.1), (14.7, 1.95, 2.45), (9.2, 0, 1.1))
    shot(352, 372, (10.1, .75, 2.1), (8.1, 0, 1.05), (9.7, .65, 1.9), (8.1, 0, 1.05))
    shot(372, 400, (6.5, .4, .55), (10, -.05, 2), (6.7, .38, .55), (10, -.05, 2.05))
    shot(400, 430, (15, 2.8, 3.6), (7.4, 0, .8))
    ahead(430, 466, 12, 4.4, 2.6, 2.4, 2)
    shot(466, 500, (GX + 7, 4.4, 1.4), (GX + .9, 0, 1.45))
    shot(500, 532, (GX - 2.4, .6, .5), (GX + 2.2, -.05, 2.3), (GX - 2.2, .55, .5), (GX + 2.2, -.05, 2.3))
    shot(532, 560, (GX - .4, 6, 1.5), (GX + 1.15, 0, 1.6), (GX - .3, 5.4, 1.4), (GX + 1.15, 0, 1.4))
    ahead(560, 598, STOP - 76 * V, 5.2, 3.4, 2.9, 2.6)
    ahead(598, CR - 8, STOP - 38 * V, 3.6, 1.3, .55, 1.4, 1.5)
    shot(CR - 8, 658, (STOP + 5, 3.4, 3), (STOP - 1.2, 0, .75))
    shot(658, 684, (STOP + 5.4, .5, 2.1), (STOP, 0, .75))
    shot(684, 698, (STOP + .7, .1, .5), (STOP + 2, -.6, .32))
    shot(698, 716, (STOP + 5.6, 0, 1.2), (STOP, 0, 1))
    ahead(716, END, FX, 4.7, 1, .5, .1, 1, to=(9, 4.6, 4.4, 1.6, .7))  # close to the chick, then up until everybody is in the picture
else:
    shot(0, 41, (-4, 25, 15), (-15, -7, 1.5), (-15.4, 6.4, 1.5), (-15.8, 0, .75))
    shot(41, 64, (-15.4, 6.4, 1.5), (-15.8, 0, .75), (-15.2, 6, 1.4), (-15.4, 0, .75))
    shot(64, 88, (-10.8, 7.6, 1.6), (-10.8, 0, 1.15), (-10.8, 7, 1.6))
    shot(88, 117, (-14.5, .3, 1.35), (-9.9, 0, 1.2), (-14.2, .3, 1.3), (-9.9, 0, 1.2))
    shot(117, 129, (-10.35, -.45, 1.35), (-12, -.88, .72), (-10.5, -.5, 1.25), (-12, -.88, .72))
    shot(129, 150, (-11.8, 3.9, 1.25), (-10.6, -.75, 1.15))
    along(150, 186, -9.5, .75, 6)
    shot(186, 208, (-1.2, 7.4, 1.6), (-1.2, 0, 1.1), (-1.2, 6.9, 1.6))
    shot(208, 236, (-2.6, 1.5, 1.5), (0, 0, 1.05), (-2.2, 1.2, 1.4), (0, 0, 1.05))
    shot(236, 262, (-.2, 2.9, .85), (-2.45, 0, .85), (-.4, 2.6, .8), (-2.4, 0, .8))
    shot(262, 286, (-4.6, 2, 1.7), (-.7, -.1, .75))
    along(286, 322, 2, 1.5, 7)
    shot(322, 352, (8, 8.2, 1.7), (8, 0, 1.25), (8.2, 7.6, 1.7), (8.2, 0, 1.25))
    shot(352, 372, (9.75, .55, 1.9), (8.1, 0, .72), (9.4, .45, 1.6), (8.15, 0, .7))
    shot(372, 400, (6.7, .95, .5), (10, 0, 2.05), (7, .85, .5), (10.1, 0, 2.15))
    shot(400, 430, (6.4, 9.6, 1.9), (6.4, 0, 1.2))
    along(430, 466, 12, 2.2, 8.4)
    shot(466, 500, (GX + 5.6, 3.6, .8), (GX + .6, 0, 1.5))
    shot(500, 532, (GX - 1.9, 1, .5), (GX + 2.9, 0, 2.3), (GX - 1.7, .9, .5), (GX + 2.9, 0, 2.3))
    shot(532, 560, (GX + 1, 6.6, 1.6), (GX + 1, 0, 1.35), (GX + .9, 5.6, 1.5), (GX + .9, 0, 1.25))
    shot(560, 592, (STOP - 76 * V + 5, 4.4, 1.1), (STOP - 76 * V - 2.5, 0, 1.2), (STOP - 44 * V + 5, 4.4, 1.1), (STOP - 44 * V - 2.5, 0, 1.2))
    along(592, CR - 8, STOP - 44 * V, 3, 9.8)
    shot(CR - 8, 658, (STOP - 1.4, 8.2, 1.8), (STOP - 1.4, 0, 1.2))
    shot(658, 684, *BACK)
    shot(684, 698, (STOP + .7, .1, .5), (STOP + 2, -.6, .32))
    shot(698, 716, (STOP + 5.6, -.2, 1.25), (STOP, -.05, 1.1))
    shot(716, 752, (FX + 4.1, .95, .5), (FX - .6, -.1, .95), (FX + 4.1 + 35 * V, .95, .5), (FX - .6 + 35 * V, -.1, .95))
    along(752, END, FX + 36 * V, 3.1, 9.6)
cam_keys = cam.d["keyframes"]


def between(f, **values):
    """A camera key inside a finished move."""
    ks = sorted(map(int, cam_keys))
    a = max(k for k in ks if k <= f)
    cam_keys[str(f)] = {**cam_keys[str(a)], **{k.upper(): v for k, v in values.items()}}


for f, n, much in ((SQUAWK, 6, 2.5), (474, 4, 1.5), (482, 4, 2), (490, 4, 2.5), (498, 2, 3), (CR + 20, 3, 2)):
    on = dict(cam_shake=True, cam_shake_strength_x=much, cam_shake_strength_y=0, cam_shake_strength_z=much, cam_shake_speed_x=6, cam_shake_speed_z=6)
    if min((abs(f - int(k)) for k in cam_keys)) and f in (SQUAWK, 474, 482, 490):  # only in shots that stand still
        between(f, **on), between(f + n, cam_shake=False)
cam.d["keyframes"] = dict(sorted(cam_keys.items(), key=lambda i: int(i[0])))
p.pack(PACKS / "flat.zip")
print(p.save())
