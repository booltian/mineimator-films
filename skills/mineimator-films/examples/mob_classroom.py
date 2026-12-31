"""Mob classroom: Professor Steve runs a jumping lesson. 15 s at 24 fps. usage: python mob_classroom.py

0-60    Steve points at the board: TODAY: JUMPING
60-138  the zombie clears the fence
138-216 the skeleton jumps too low and falls to pieces
216-300 the creeper blows the fence up instead
300-360 Steve, covered in soot, looks at the camera; a leftover post lands beside him
"""
import random
from pathlib import Path

from mineimator import B, Project, hop

random.seed(4)
p = Project("Mob classroom", 1920, 1080, 24)
SOUNDS = Path(__file__).parents[1] / "sounds"  # all CC0
TRACK = 1.5 * B  # y of the running line


def sfx(name, frame, volume=1.0, pitch=1.0):
    p.sound(SOUNDS / f"{name}.ogg", frame, volume, pitch)


# Room: students in front of the board wall (-Y) face the camera (+Y); the track runs left to right between them
room = p.folder("Room")
p.block("planks", (-8, -7, -.98), (16, 19, 1), "Floor", room, variant="spruce")
p.block("stone_bricks", (-9, -7, 0), (18, 1, 7), "Board wall", room)
for side, x in (("left", -9), ("right", 8)):
    p.block("stone_bricks", (x, -6, 0), (1, 18, 2), f"Wall {side}", room)
    p.block("glass", (x, -6, 2), (1, 18, 2), f"Windows {side}", room)
    p.block("stone_bricks", (x, -6, 4), (1, 18, 1), f"Wall {side} top", room)
p.block("planks", (-4.5, -6.95, 2), (9, 1, 4), "Board frame", room)
p.block("concrete", (-4, -6.9, 2.5), (8, 1, 3), "Board", room, color="green")
p.text("TODAY: JUMPING", parent=room).at(0, -5.85 * B, 4.5 * B, sca_x=1.5, sca_y=1.5, sca_z=1.5)
p.text("PASS 1  FAIL 2", parent=room).at(0, -5.85 * B, 3.2 * B, sca_x=1.5, sca_y=1.5, sca_z=1.5, visible=False, ease="instant").key(300, visible=True)
for x in (-7.5, 6.5):
    p.block("bookshelf", (x, -6, 0), (1, 1, 2), "Books", room)
p.block("carpet", (-7, 0, .02), (14, 3, 1), "Track", room, color="red")
fence = p.block("fence", (-.5, 0, .02), (1, 3, 1), "Fence", room, north=True, south=True)


def run(mob, f0, f1, x0, x1, step=4, legs=(("right_leg", 1), ("left_leg", -1)), arms=(("right_arm", -1), ("left_arm", 1)), deg=40):
    """Stiff straight-limbed run along the track, one leg swing every `step` frames."""
    mob.key(f0, "linear", pos_x=x0 * B, pos_y=TRACK, pos_z=1, rot_z=90).key(f1, pos_x=x1 * B)
    s = 1
    for f in range(f0, f1, step):
        for part, side in (*legs, *arms):
            mob[part].key(f, rot_x=deg * s * side)
        s = -s
        sfx("footstep_wood_00%d" % (f // step % 5), f, .5)


def pose(mob, f, ease="easeinoutquad", **parts):
    for part, v in parts.items():
        mob[part].key(f, ease, **v)


def sit(mob, x):
    p.block("stairs", (x - .5, -5, 0), (1, 1, 1), "Chair", room, facing="east")
    mob.at(x * B, -4.4 * B, -2)
    pose(mob, 0, right_leg={"rot_x": -90}, left_leg={"rot_x": -90}, right_arm={"rot_x": -35}, left_arm={"rot_x": -35})


# Cast
steve = p.char("human", "Professor Steve").at(6 * B, -1 * B, 0, rot_z=-45)
book = p.item("written_book", "Lesson book", steve["left_arm"]).at(0, 3, -10, rot_x=90, sca_x=.6, sca_y=.6, sca_z=.6, ease="instant")
zombie, skeleton, creeper = (p.char(n, n.title()) for n in ("zombie", "skeleton", "creeper"))
sit(zombie, -3.6)
sit(skeleton, -1.6)
creeper.at(.6 * B, -4.4 * B)
slime = p.char("slime", "Slime").at(2.2 * B, -4.4 * B)
enderman = p.char("enderman", "Enderman").at(4.8 * B, -4.6 * B)
spider = p.char("spider", "Spider").at(-6.6 * B, -4 * B, 0, rot_z=20)
watchers = [enderman, spider]
HEADS = {60: 0, 76: -35, 100: 25, 150: -35, 176: 10, 232: -35, 250: -10, 271: 0}

# 0-60 the lesson: Steve points up at the board, heads turn to him
pose(steve, 0, right_arm={}, left_arm={"rot_x": -50}, head={})
pose(steve, 12, right_arm={}, head={})
pose(steve, 20, "easeinoutsine", right_arm={"rot_x": -20, "rot_y": -120}, head={"rot_z": -45, "rot_x": -10})
for i, f in enumerate((26, 32, 38, 44)):
    steve["right_arm"].key(f, rot_y=-105 if i % 2 == 0 else -120)
pose(steve, 50, head={"rot_z": 0, "rot_x": 0})
pose(steve, 58, right_arm={"rot_x": 0, "rot_y": 0})
sfx("impactWood_light_000", 20, .7)
for i, m in enumerate((zombie, skeleton, creeper, enderman, spider)):
    pose(m, 0, head={})
    pose(m, 6 + 2 * i, head={})
    pose(m, 12 + 2 * i, head={"rot_z": 45})
for f in range(0, 360, 24):  # the slime bounces all lesson long
    slime.key(f, "easeoutquad", pos_z=0, sca_x=1.15, sca_y=1.15, sca_z=.8)
    slime.key(f + 8, "easeinquad", pos_z=7, sca_x=.92, sca_y=.92, sca_z=1.12)
    slime.key(f + 16, "linear", pos_z=0, sca_x=1, sca_y=1, sca_z=1)
for m in watchers:
    for f, yaw in HEADS.items():
        m["head"].key(f, rot_z=yaw)
        m["head"].key(f + 8)

# 60-138 the zombie does it right
zombie.key(59, "instant")
pose(zombie, 59, "instant", head={}, right_leg={}, left_leg={}, right_arm={}, left_arm={})
zombie["head"].key(60, rot_z=0)
STRAIGHT = (("right_arm", 0), ("left_arm", 0))
zombie.last.update(POS_Z=1)
run(zombie, 60, 92, -6.5, -1.6, arms=())
pose(zombie, 60, right_arm={"rot_x": -90}, left_arm={"rot_x": -90})
pose(zombie, 92, right_leg={"rot_x": -50}, left_leg={"rot_x": 40}, right_arm={}, left_arm={})
zombie.curve(92, 108, hop((-1.6 * B, TRACK, 1), (1.7 * B, TRACK, 1), 26))
sfx("impactSoft_medium_000", 92, .6, 1.3)
sfx("impactPlank_medium_000", 108, .9)
pose(zombie, 104, right_leg={}, left_leg={}, right_arm={}, left_arm={})
pose(zombie, 108, right_leg={"rot_x": 0}, left_leg={"rot_x": 0})
zombie.key(111, sca_z=.8).key(115, sca_z=1)
zombie.key(118).key(124, rot_z=0).key(137, "instant")
for i, f in enumerate((116, 121, 126, 131, 137)):
    pose(zombie, f, right_arm={"rot_x": -180 + 25 * (i % 2), "rot_y": -15}, left_arm={"rot_x": -180 + 25 * (i % 2), "rot_y": 15}, ease="instant" if f == 137 else "easeinoutquad")
sfx("jingles_NES00", 114, .5)
steve["right_arm"].key(110).key(117, rot_x=-70)
pose(zombie, 137, "instant", right_leg={}, left_leg={})
zombie.key(138, "instant", pos_x=-3.6 * B, pos_y=-4.4 * B, pos_z=-2)
pose(zombie, 138, right_leg={"rot_x": -90}, left_leg={"rot_x": -90}, right_arm={"rot_x": -35, "rot_y": 0}, left_arm={"rot_x": -35, "rot_y": 0})
steve["right_arm"].key(137, "instant").key(138, rot_x=0)

# 138-216 the skeleton does not
skeleton.key(137, "instant")
pose(skeleton, 137, "instant", head={}, right_leg={}, left_leg={}, right_arm={}, left_arm={})
skeleton["head"].key(138, rot_z=0)
run(skeleton, 138, 166, -6.5, -1.4)
HIT = 172
skeleton.curve(166, HIT, hop((-1.4 * B, TRACK, 1), (-.45 * B, TRACK, 5), 5))
skeleton.key(HIT + 8, "easeoutbounce", pos_x=-1.1 * B, pos_z=1)
pose(skeleton, HIT, right_leg={"rot_x": -40}, left_leg={"rot_x": 40}, right_arm={"rot_x": -100}, left_arm={"rot_x": -100})
skeleton["body"].key(HIT, "easeoutbounce").key(HIT + 14, pos_z=-11.5, rot_x=-8)
# Local axes: +Y is the way it ran (screen right), -X is towards the camera
for part, x, y, z, up, turn in (("head", -16, 5, -11.5, 22, 360), ("right_arm", 8, -14, -9, 14, 270), ("left_arm", -10, -8, -9, 18, 270),
                                ("right_leg", 10, 6, -10, 8, 90), ("left_leg", -12, -20, -10, 10, 90)):
    r0 = skeleton[part].last.get("ROT_X", 0)
    fly = hop((0, 0, 0), (x, y, z), up)
    skeleton[part].curve(HIT, HIT + 16, lambda t, fly=fly, r0=r0, turn=turn: {**fly(t), "rot_x": r0 + (turn - r0) * t})
skeleton["head"].key(189).key(194, rot_z=-90)  # the skull turns to look at us
sfx("impactPlank_medium_001", HIT, 1)
for i, f in enumerate((4, 8, 12, 15, 17)):
    sfx(f"impactWood_light_00{i}", HIT + f, .8, 1.5)
fence.key(HIT, "easeoutelastic").key(HIT + 1, "easeoutelastic", rot_y=9).key(HIT + 20, rot_y=0)
steve["right_arm"].key(199).key(204, rot_x=-125, rot_z=35).key(215, "instant").key(216, rot_x=0, rot_z=0)  # facepalm
steve["head"].key(199, rot_x=0).key(205, rot_x=14).key(215, "instant").key(216, rot_x=0)
sfx("impactPunch_medium_000", 204, .5)

# 216-300 the creeper has its own way
skeleton.key(216, "instant", visible=False)
creeper.key(215, "instant")
creeper["head"].key(215, "instant").key(216, rot_z=0)
FEET = (("right_front_foot", 1), ("left_front_foot", -1), ("right_back_foot", -1), ("left_back_foot", 1))
run(creeper, 216, 240, -5, -1.3, legs=FEET, arms=(), deg=30)
pose(creeper, 240, **{f: {"rot_x": 0} for f, _ in FEET})
BOOM = 270
creeper["head"].key(240).key(245, rot_x=20).key(250).key(256, rot_x=0, rot_z=-90).key(BOOM - 1)  # at the fence, then at us
for f in range(258, BOOM, 4):
    creeper.key(f, "linear", mix_color="#FFFFFF", mix_percent=0)
    creeper.key(f + 2, "linear", mix_percent=.75, sca_x=1 + (f - 254) / 60, sca_y=1 + (f - 254) / 60)
sfx("phaserUp1", 257, .25, .5)
creeper.key(BOOM, "instant", visible=False)
fence.key(BOOM - 1, "instant").key(BOOM, "instant", visible=False)
for x in (-1.2, .4):
    p.particles("Explosion", f"Boom {x}").at(x * B, TRACK, 14, spawn=False, ease="instant", sca_x=1.8, sca_y=1.8, sca_z=1.8).key(BOOM, "instant", spawn=True).key(BOOM + 10, "instant", spawn=False)
for i in range(12):  # fence splinters
    a = (random.uniform(-1, 1) * B, TRACK + random.uniform(-1, 1) * B, 10)
    b = (random.uniform(-6, 5) * B, random.uniform(-2, 6) * B, 1)
    d = p.block("planks", (0, 0, 0), label="Splinter")
    d.last.update(SCA_X=.18, SCA_Y=.18, SCA_Z=random.uniform(.3, .7))
    d.at(*a, frame=0, visible=False, ease="instant").key(BOOM, "linear", visible=True)
    fly, spin = hop(a, b, random.uniform(30, 70)), random.choice((-270, 270))
    d.curve(BOOM, BOOM + random.randint(18, 26), lambda t: {**fly(t), "rot_x": spin * t}, 2)
sfx("impactPunch_heavy_000", BOOM, .75, .5)
sfx("impactPlank_medium_002", BOOM, .6, .6)
sfx("impactMetal_heavy_000", BOOM, .25, .4)
for m, x in ((zombie, -14), (enderman, -14), (spider, -10)):  # blown back, then upright
    m["body"].key(BOOM, "easeoutquad", rot_x=0).key(BOOM + 4, rot_x=x).key(BOOM + 22, rot_x=0)

# 300-360 the verdict
steve.key(BOOM, "linear").key(BOOM + 2, "instant", rgb_mul="#6A6462")
steve["body"].key(BOOM, "easeoutquad").key(BOOM + 4, rot_x=-20).key(BOOM + 20, rot_x=0)
steve["right_arm"].key(300, rot_x=0)
steve["head"].key(312, "easeinoutsine").key(324, rot_z=55)  # to the camera
steve["head"].key(343).key(347, rot_x=12).key(352, rot_x=0)
post = p.block("fence", (0, 0, 0), label="Last post").at(4.7 * B, 0, 90, visible=False, ease="instant")
post.key(330, "easeinquad", visible=True).key(338, "linear", pos_z=1)
post.key(341, "easeinquad", pos_z=6, rot_y=6).key(344, pos_z=1, rot_y=0)
sfx("impactPlank_medium_003", 338, 1)
sfx("impactWood_light_002", 344, .6)
sfx("bong_001", 326, .5)


# Camera (in blocks)
cam = p.camera()


def shot(f0, f1, src, dst, src2=None, dst2=None, **extra):
    s = lambda q: [c * B for c in q]
    cam.look(f0, s(src), s(dst), **extra)
    cam.look(f1 - 1, s(src2 or src), s(dst2 or dst), "instant")


shot(0, 60, (0, 12, 4.4), (0, -3, 2.3), (.6, 8.6, 3.6), (.6, -3, 2.3))
shot(60, 138, (-3.2, 10, 2.8), (-2.2, 0, 1.7), (1.4, 9, 2.6), (1, 0, 1.7))
shot(138, 197, (-1.8, 8.6, 2.2), (-1.8, 0, 1.3), (-.4, 7.2, 1.9), (-.6, 0, 1))
shot(197, 216, (4.2, 3.6, 2), (5.9, -1, 1.45), (4.4, 3.2, 2), (5.9, -1, 1.45))
shot(216, BOOM, (-1.6, 8.4, 2.2), (-2, 0, 1.3), (-1, 6, 1.9), (-1, 0, 1.2))
shot(BOOM, 300, (0, 12.5, 4.4), (0, -2, 2), cam_shake=True, cam_shake_strength_x=3, cam_shake_strength_y=1, cam_shake_strength_z=3)
shot(300, 361, (6.6, 7, 2.6), (4.4, -3, 2.3), (6.4, 4.6, 2.2), (4.9, -3, 2.1), cam_shake=False)
print(p.save())
