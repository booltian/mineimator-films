"""The golden carrot: a fight on a village path. 24 s at 24 fps. usage: python golden_carrot.py [width height]; 1080 1920 makes the upright film

Hands that hold, point and shake, fight moves, hair and clothes that swing, faces with depth: needs mineimator 1.11 or later.
Its plan, with the review and what went wrong: golden_carrot.md

0-84     Steve walks home with a golden carrot; a piglin comes the other way
84-150   "mine", says the finger; Steve shakes his head
150-212  punch, he leans out of it, and one back
212-262  the piglin comes back: blocked, then he lands one
262-300  the big slam goes into the path; Steve comes up from below
300-350  kick: the piglin flies and stays there
350-440  Steve breathes, checks his carrot, and holds out his open hand
440-486  they shake; the piglin's eyes are somewhere else
486-530  Steve bites: air. Behind him somebody runs
530-572  the piglin runs at us with the carrot, Steve after him
"""
import math
import sys

from mineimator import Hands, PaintedFace, Project, Wear, act, place, run, walk
from mineimator.check import keys, value
from mineimator.config import work
from mineimator.moves import GAITS, POSES
from mineimator.world_map import fresh

import blue_village as village

w, h = map(int, sys.argv[1:3]) if len(sys.argv) > 2 else (1920, 1080)
TALL = h > w  # upright, for Shorts: the same acting, other cameras
p = Project("Golden carrot tall, example" if TALL else "Golden carrot, example", w, h, 24, "balanced")
LAND = work() / "worlds/golden-carrot/region"
if not fresh(LAND, village.__file__):  # the village with houses on both sides, and nothing in front of the lens
    land = village.village(front=True)
    for up in (1, 2):
        land.b[village.TOP + up - land.y0, 3 - land.z0:9 - land.z0] = 0
    land.save(LAND)
p.world(LAND, (-144, 66, -176), (144, 125, 32), origin=(0, 71, 0))
p.sky().key(0, bg_ground_show=False, bg_sky_time=-40, bg_sky_rotation=-28, bg_sunlight_strength=1.2, bg_ambient_color="#6A7AA8", bg_fog_distance=3200, bg_fog_size=2200)
MC = "minecraft:"
for gait in GAITS.values():  # arms lean a few degrees the other way than mineimator does it since 1.12: the acting was made before that
    gait["out"] *= -1
POSES["stand"].update(right_arm=(0, 0, 8, 3), left_arm=(0, 0, 8, -3))

steve, pig = p.char("human", "Steve").at(-92, 0, -1, rot_z=90), p.char("piglin", "Piglin").at(84, 0, -1, rot_z=-90)
sh, ph = Hands(steve, style="block"), Hands(pig, style="block")
sf, pf = PaintedFace(steve, "block", depth=True), PaintedFace(pig, "block", depth=True)
Wear(steve, "hair"), Wear(steve, "cape", wind=(8, 3)), Wear(pig, "coat", wind=(8, 3)), Wear(pig, "scarf", "#4B2A63", wind=(8, 3))
carrot = p.item("golden_carrot", "Carrot")
sh.hold("left", carrot, 10, .55)
carrot.key(0, pos_z=carrot.last["POS_Z"] + .4)  # deeper in the fist, or its dark points come through the fingers
loot = p.item("golden_carrot", "Carrot, stolen")
sh.pose(0, "relaxed", "right", over=0)
ph.pose(0, "relaxed", over=0)
sound = lambda name, f, v=1.0, pitch=1.0, **piece: p.sound(MC + name, f, v, pitch, **piece)


def arm(mob, side, f, x, bend=8, z=0, y=0, ease="easeinoutsine"):
    m = 1 if side == "right" else -1
    mob[f"{side}_arm"].key(f, ease, rot_x=x, bend_angle_x=bend, rot_z=m * z, rot_y=m * y)


# 1. on the way home
sf.pose(0, "happy", over=0).blink(30)
arm(steve, "left", 0, -40, 55, 4)
arm(steve, "left", 24, -46, 60, 4), arm(steve, "left", 48, -40, 55, 4)
t = walk(steve, 0, (-20, 0), free=("left_arm",), on="grass")
pf.pose(0, "sly", over=0)
walk(pig, 6, (17, 0), on="grass", volume=.3)

# 2. mine / no
pf.pose(80, "angry", gaze=(-.2, -.5))
sound("mob/piglin/jealous1", 92, .9)
pig["head"].key(84, rot_x=0, rot_z=0, rot_y=0).key(89, rot_x=8).key(108).key(114, rot_x=0)
arm(pig, "right", 84, 0), arm(pig, "right", 93, -86, 6, 14, ease="easeoutback"), arm(pig, "right", 98, -80, 10, 14), arm(pig, "right", 102, -88, 4, 14), arm(pig, "right", 116, -86, 6, 14), arm(pig, "right", 128, -20, 30)
ph.pose(84, "point", "right", over=6).pose(126, "fist", over=6)
sf.pose(94, "surprised").pose(112, "neutral", gaze=(1, -.7)).pose(124, "angry", over=3)
steve["head"].key(104, rot_x=0, rot_z=0, rot_y=0).key(112, rot_x=12, rot_z=-16).key(120).key(125, rot_x=0, rot_z=0)
for i, f in enumerate((129, 133, 137, 141)):
    steve["head"].key(f, "easeinoutsine", rot_z=(18, -18, 12, 0)[i])
sh.pose(134, "fist", "right", over=6)
arm(steve, "left", 104, -40, 55, 4), arm(steve, "left", 112, -36, 72, 2), arm(steve, "left", 122, -36, 72, 2), arm(steve, "left", 134, -30, 60, 0)

# 3. the fight
act(steve, 156, "guard"), act(pig, 158, "guard")
act(pig, 180, "punch", at=steve), act(steve, 180, "dodge")
act(steve, 195, "punch", at=pig), act(pig, 195, "hit")
act(pig, 224, "punch", "left", at=steve), act(steve, 224, "block")
act(pig, 238, "kick", "left", at=steve), act(steve, 238, "gut")
act(pig, 274, "slam", at=steve), act(steve, 272, "dodge")
act(steve, 292, "uppercut", at=pig), act(pig, 292, "hit")
act(steve, 312, "kick", at=pig, home="stand"), act(pig, 312, "fall")
sf.pose(172, "scared", over=3, sweat=0).pose(188, "furious", over=4, vein=0).pose(212, "angry").pose(220, "worried", over=3).pose(236, "cry", over=2, tear=0).pose(250, "angry", over=6)
sf.pose(266, "scared", over=3).pose(284, "furious", over=4, vein=0)
pf.pose(166, "furious", over=4).pose(194, "shocked", over=1).pose(208, "furious", over=5).pose(291, "shocked", over=1).pose(326, "dizzy", over=2)
for f, name, v in ((180, "weak1", .8), (195, "strong1", 1), (238, "strong3", 1), (292, "strong5", 1), (312, "knockback1", 1), (312, "crit1", .5), (191, "sweep3", .25), (309, "sweep1", .3)):
    sound(f"entity/player/attack/{name}", f, v)
sound("item/shield/block2", 224, .45, .8), sound("mob/piglin/angry1", 214, .8), sound("mob/piglin/hurt1", 196, .8), sound("damage/hit2", 238, .5), sound("mob/piglin/angry3", 258, .9)
sound("damage/fallbig", 274, .9, .8), sound("mob/piglin/hurt2", 293, .8), sound("mob/piglin/hurt3", 313, .9), sound("damage/fallbig", 325, 1, .9)
at = lambda mob, f: (value(keys(mob.d), f, "POS_X"), value(keys(mob.d), f, "POS_Y"))
for name, f, (x, y), z, n in (("Slam", 274, (at(pig, 274)[0] - 16, 0), 1, 26), ("Landing", 325, (at(pig, 400)[0] + 20, 0), 1, 40), ("Hit 1", 195, (at(pig, 194)[0] - 6, 0), 24, 12), ("Hit 2", 312, (at(pig, 311)[0] - 5, 0), 14, 16)):
    d = p.particles("Explosion", name, size=.07).at(x, y, z, spawn=False, ease="instant")
    d.key(f, "instant", spawn=True).key(f + 2, "instant", spawn=False).key(f + 7, "instant", clear=True)

# 4. a good winner
sf.pose(334, "relieved", over=6, sweat=0).pose(358, "neutral", gaze=(1, -.7)).pose(368, "happy").pose(384, "neutral", brow=-10, smile=.4)
act(steve, 336, "stand")
for i, f in enumerate((340, 347, 354)):  # out of breath
    steve["body"].key(f, "easeinoutsine", rot_x=(12, 4, 0)[i])
arm(steve, "left", 340, -10, 20), arm(steve, "left", 358, -36, 72, 2), arm(steve, "left", 374, -36, 72, 2), arm(steve, "left", 384, -6, 14)
steve["head"].key(340, rot_x=10, rot_z=0, rot_y=0).key(350, rot_x=0).key(358, rot_x=12, rot_z=-18).key(374).key(382, rot_x=14, rot_z=0)
sh.pose(350, "relaxed", "right", over=8)
feet = at(pig, 400)[0]
t = walk(steve, 386, (feet - 25, 0), on="grass")
print("Steve is there at", t, "feet", feet, "Steve", at(steve, 400))
sh.pose(t - 6, "open", "right", over=8)
arm(steve, "right", t, 0), arm(steve, "right", t + 10, -58, 6, 6, ease="easeoutback"), arm(steve, "right", 439, -56, 8, 6, ease="instant")
steve["body"].key(t, rot_x=0, rot_z=0).key(t + 10, rot_x=22).key(439, "instant")
steve["head"].key(t, rot_x=14).key(t + 10, rot_x=4).key(439, "instant")
act(pig, 420, "rise")  # begins to sit up, then the cut
pf.pose(414, "surprised", over=5, gaze=(-.3, .4))
sound("mob/piglin/admire1", 424, .7)

# 5. shaking hands: the camera sees his other hand go for the carrot only with its eyes
S, X = 440, 60
place(steve, S, (X - 8.5, 0), 90), place(pig, S, (X + 8.5, 0), -90)
for m, hands in ((steve, sh), (pig, ph)):
    m["body"].key(S, "easeinoutsine", rot_x=10)
    for i, f in enumerate((S, S + 8, S + 14, S + 20, S + 26, S + 32, S + 45)):
        arm(m, "right", f, (-70, -84, -66, -84, -68, -76, -76)[i], 10, 24)
    hands.pose(S, ((60, 40), (60, 40), (60, 40), (60, 40), (-30, 30, 10), 0), "right", over=0)
arm(steve, "left", S, -14, 20), arm(steve, "left", S + 45, -14, 20)
arm(pig, "left", S, 0), arm(pig, "left", S + 30, 0), arm(pig, "left", S + 42, -40, 30, 10)
ph.pose(S + 28, "claw", "left", over=8)
sf.pose(S, "happy", over=0).blink(S + 22)
pf.pose(S, "happy", over=0).pose(S + 20, "sly", gaze=(1, -.8), over=5)
pig["head"].key(S, rot_x=0, rot_z=0).key(S + 20).key(S + 27, rot_x=12, rot_z=-10)
steve["head"].key(S, rot_x=0, rot_z=0).key(S + 45)
sound("mob/piglin/idle2", S + 4, .6), sound("mob/piglin/admire2", S + 24, .7)

# 6. air
S = 486
place(steve, S, (X - 14, 0), 40), place(pig, S, (X + 40, -46), -90)
run(pig, S, (X - 120, -46), on="grass", free=("right_arm",), volume=.25)
carrot.key(S - 1, "instant").key(S, "instant", visible=False)
sh.pose(S, "grip", "left", over=0).pose(S, "relaxed", "right", over=0)
arm(steve, "left", S, -38, 66, 10), arm(steve, "left", S + 4, -38, 66, 10), arm(steve, "left", S + 11, -60, 58, 28), arm(steve, "left", S + 24, -60, 58, 28), arm(steve, "left", S + 33, -46, 46, 6), arm(steve, "left", S + 45, -46, 46, 6)
sf.pose(S, "happy", over=0, eyes="happy").pose(S + 6, "laugh", over=4, teeth="top").pose(S + 13, "neutral", over=2, eyes="happy").pose(S + 20, "surprised", over=3, gaze=(.6, -.6)).pose(S + 34, "shocked", over=3, gaze=(.4, -.8))
steve["head"].key(S, rot_x=-4, rot_z=0).key(S + 6, "easeinquad").key(S + 13, rot_x=10).key(S + 20).key(S + 27, rot_x=16, rot_z=14)
sh.pose(S + 30, "open", "left", over=6)
sound("random/eat1", S + 13, .5, 1.4)
ph.hold("right", loot, 10, .55)
loot.key(0, pos_z=loot.last["POS_Z"] + .4)
loot.key(0, visible=False)
loot.key(S - 1, "instant").key(S, "instant", visible=True)
for i in range(8):
    arm(pig, "right", S + 6 * i, (-150, -168)[i % 2], 20, -8)

# 7. give it back
E = 532
steve["head"].key(E - 1, "instant")
place(steve, E, (130, 6), -90), place(pig, E, (80, -4), -90)
run(steve, E, (-120, 6)), run(pig, E, (-180, -4), free=("right_arm",))
for i in range(7):
    arm(pig, "right", E + 7 * i, (-138, -156)[i % 2], 14, -10)
pf.pose(E, "laugh", over=0), sf.pose(E, "furious", over=0, vein=1)
sound("mob/piglin/celebrate1", E + 2, 1), sound("mob/piglin/celebrate3", E + 22, 1)
END = E + 47
for m in (steve, pig):
    m.moves.start(END + 1)  # the film ends while they run
for i in range(9):
    for n, f, v in ((i % 6 + 1, E + 2 + 5 * i, .4), ((i + 3) % 6 + 1, E + 4 + 5 * i, .22)):  # a step sounds for 15 frames: cut the last ones, or the film stands still until they have faded
        sound(f"step/grass{n}", f, v, length=(END - f) / 24 if f > END - 15 else None, fade=.05)

# 8. camera, last
cam = p.camera()


def shot(f0, f1, src, dst, src2=None, dst2=None, fov=40, hit=None, hard=2.5):
    cam.look(f0, src, dst, "linear" if hit else "easeinoutsine", cam_shake=False, cam_fov=fov)
    if hit:
        way = lambda f, a, b: tuple(p + (q - p) * (f - f0) / (f1 - 1 - f0) for p, q in zip(a, b or a))
        v = dict(cam_shake_strength_x=hard, cam_shake_strength_y=0, cam_shake_strength_z=hard, cam_shake_speed_x=6, cam_shake_speed_z=6)
        for f in hit if isinstance(hit, tuple) else (hit,):
            for g, on in ((f, True), (f + 6, False)):
                cam.look(g, way(g, src, src2), way(g, dst, dst2), "linear", cam_shake=on, **v)
    cam.look(f1 - 1, src2 or src, dst2 or dst, "instant")


def mid(f):  # half way between the two
    return (at(steve, f)[0] + at(pig, f)[0]) / 2


def duel(f, turn, far, up, high):
    """Upright: both in one picture, seen `turn` degrees from the side (+ from behind the piglin, - from behind Steve), so that they stand one behind the other."""
    x, a = mid(f), math.radians(turn)
    return (x + far * math.sin(a), far * math.cos(a), up), (x, 0, high)


def fight(f0, f1, a, b, *more):
    (s, d), (s2, d2) = duel(f0 + 2, *a), duel(f1 - 1, *b)
    shot(f0, f1, s, d, s2, d2, 50, *more)


if TALL:  # low enough that the quarter for the app's buttons stays free
    x = lambda f: at(steve, f)[0]
    shot(0, 46, (x(0) + 66, 32, 32), (x(0), 0, 16), (x(45) + 52, 26, 29), (x(45), 0, 17), 50)
    shot(46, 86, (x(46) - 32, 15, 40), (x(46) + 96, -6, 14), (x(85) - 30, 24, 40), (x(85) + 37, -5, 17), 50)
    shot(86, 110, (-20, 34, 28), (13, 0, 19), (-16, 30, 27), (13, 0, 20), 50)
    shot(110, 148, (12, 35, 29), (-17, 0, 20), (8, 31, 28), (-17, 0, 21), 50)
    shot(148, 188, (66, 68, 28), (0, 0, 14), (58, 64, 26), (-8, 0, 14), 50)
    fight(188, 208, (-38, 78, 26, 15), (-42, 72, 24, 15), 195)
    fight(208, 232, (-42, 78, 26, 15), (-38, 74, 25, 15), 224)
    fight(232, 250, (40, 76, 25, 14), (44, 70, 24, 14), 238)
    fight(250, 282, (-36, 96, 12, 20), (-30, 92, 11, 17), 274, 3.5)
    fight(282, 306, (-24, 92, 9, 20), (-18, 76, 9, 21), 292)
    fight(306, 319, (-34, 82, 16, 16), (-30, 84, 15, 16), 312)
    shot(319, 336, (100, 24, 26), (37, 0, 14), (98, 24, 25), (37, 0, 12), 50, 325, 3)  # he flies at us
    a = x(350)
    shot(336, 384, (a + 32, 34, 28), (a + 4, 0, 20), (a + 28, 30, 27), (a + 4, 0, 21), 50)
    shot(384, 412, (feet + 75, 22, 24), (feet + 10, 0, 12), (feet + 72, 21, 23), (feet + 12, 0, 12), 50)
    fight(412, 440, (-56, 90, 34, 12), (-52, 84, 31, 14))
    shot(440, 486, (X + 2, 70, 28), (X, 0, 16), (X - 17, 53, 27), (X, 0, 18), 50)
    shot(486, 532, (X + 22, 52, 29), (X - 22, 0, 17), (X + 17, 47, 28), (X - 22, 0, 18), 50)  # Steve to the right, so the thief is seen on the left
    shot(532, END + 1, (-50, 4, 20), (80, 1, 13), (-112, 5, 22), (-10, 1, 15), 50)
else:
    shot(0, 46, (-60, 92, 34), (-74, 0, 19), (-6, 84, 28), (-20, 0, 18))
    shot(46, 86, (-44, 30, 36), (18, -4, 18), (-42, 26, 35), (17, -4, 20), 44)
    shot(86, 110, (-6, 36, 27), (8, 0, 22), (-3, 33, 26), (8, 0, 22.5), 42)
    shot(110, 148, (8, 34, 29), (-20, 0, 24), (5, 30, 28), (-20, 0, 24.5), 38)
    a, b = mid(150), mid(200)
    shot(148, 208, (a - 4, 100, 25), (a, 0, 17), (b - 2, 90, 24), (b, 0, 17), 36, 195)
    a, b = mid(210), mid(249)
    shot(208, 250, (a - 32, 68, 30), (a, 0, 18), (b - 26, 62, 28), (b, 0, 18), 38, 238)
    a, b = mid(251), mid(281)
    shot(250, 282, (a + 26, 84, 20), (a, 0, 16), (b + 22, 78, 19), (b, 0, 15), 40, 274, 3.5)
    a, b = mid(284), mid(305)
    shot(282, 306, (a - 14, 66, 14), (a, 0, 20), (b - 14, 62, 13), (b, 0, 20), 40, 292)
    a, b = mid(306), mid(335)
    shot(306, 336, (a + 14, 92, 18), (a, 0, 15), (b + 10, 88, 17), (b + 4, 0, 11), 40, (312, 325), 3)
    a = at(steve, 350)[0]
    shot(336, 384, (a + 28, 32, 27), (a, 0, 23), (a + 24, 28, 26), (a, 0, 23.5), 40)
    shot(384, 412, (24, 78, 24), (feet - 10, 0, 12), (24, 72, 23), (feet - 6, 0, 12), 40)
    shot(412, 440, (feet + 14, 62, 27), (feet - 6, 0, 14), (feet + 9, 56, 25), (feet - 8, 0, 16), 44)
    shot(440, 486, (X, 62, 27), (X, 0, 21), (X + 3, 48, 26), (X + 3, 0, 22), 36)
    shot(486, 532, (X + 14, 48, 27), (X - 8, 0, 22), (X + 10, 40, 27), (X - 10, 0, 23), 42)
    shot(532, END + 1, (-50, 12, 18), (80, 0, 17), (-108, 16, 20), (-10, 0, 18), 44)
print(p.save(), END, *(f"{f}: {at(steve, f)[0]:.0f} {at(pig, f)[0]:.0f}" for f in (150, 180, 195, 224, 237, 274, 292, 312, 330)))
