"""Yard fight: Steve against a zombie, 10 s at 24 fps. usage: python yard_fight.py [width height [pack.zip | world | arena]]

0-60    they close in; the zombie swings, Steve ducks
60-84   two punches
84-114  the zombie shakes it off, angry
114-144 it charges, Steve flips over it
144-176 spin kick, into the fence
176-205 the zombie sits there, one arm short
205-240 Steve celebrates until the arm comes down
"""
import math
import sys
from pathlib import Path

import arena
from mineimator import B, Face, Project, hop
from mineimator.structures import grow
from mineimator.world_map import Land, fresh

w, h = map(int, sys.argv[1:3]) if len(sys.argv) > 2 else (1920, 1080)
pack = sys.argv[3] if len(sys.argv) > 3 else None
stone = pack == "arena"  # a stone arena full of mobs, with a village behind it
world = pack in ("world", "arena")
p = Project("Yard fight" + (f" {pack}" if world else " pack" if pack else ""), w, h, 24, "balanced")
SOUNDS = Path(__file__).parents[1] / "sounds"  # all CC0


def sfx(name, frame, volume=1.0, pitch=1.0):
    p.sound(SOUNDS / f"{name}.ogg", frame, volume, pitch)


def pose(mob, f, ease="easeinoutquad", **parts):
    """right_arm=(rot_x, bend) or a dict of values."""
    for part, v in parts.items():
        mob[part].key(f, ease, **(v if isinstance(v, dict) else dict(rot_x=v[0], bend_angle_x=v[1])))


def hold(mob, f, ease="easeinoutquad", parts=("body", "head", "right_arm", "left_arm")):
    for part in parts:
        mob[part].key(f, ease)


# Set: a paved yard with a fence, a forest behind it, students watching
yard, worlds = p.folder("Yard"), Path("worlds")
coast = worlds / "coast-1.21/region"  # a real landscape of your own; without it the land is flat
if stone:
    center, turn, box = (-568, -722), -124, ((-880, 60, -768), (-512, 218, -430))
    look, right = (math.sin(math.radians(turn)), -math.cos(math.radians(turn))), (math.cos(math.radians(turn)), math.sin(math.radians(turn)))
    mx, mz = (arena.X0 + arena.X1 + 1) / 2, (arena.Z0 + arena.Z1 + 1) / 2  # the fight is not in the middle of the arena
    ox, oz = (round(c - mx * a + mz * b) for c, a, b in zip(center, right, look))
    if not fresh(worlds / "arena/region", arena.__file__):
        arena.build().save(worlds / "arena/region")
    if not fresh(worlds / "arena-land/region", arena.__file__, __file__, coast):
        land = Land(coast) if coast.is_dir() else Land.flat(-880, -768, -512, -430, 98)
        assert land.level(center, (20, 18), turn, blend=20, clear=(18, 16)) == 98
        grow(land, "village/plains/town_centers", (-609, -694), seed=0, depth=5, reach=45, step=5, keep=[(-594, -748, -542, -696)])
        for x in range(-600, -536):  # the arena brings its own floor
            for z in range(-754, -690):
                u, v = x + .5 - ox, z + .5 - oz
                if arena.ring(math.floor(u * right[0] + v * right[1]), math.floor(-u * look[0] - v * look[1])) < arena.OUTER - 1:
                    land.b[98 - land.y0:, z - land.z0, x - land.x0] = 0
        land.save(worlds / "arena-land/region")
    p.world(worlds / "arena-land/region", *box, origin=(ox, 99, oz), turn=turn)
    p.world(worlds / "arena/region", (arena.OUTSIDE[0], 60, arena.OUTSIDE[1]), (arena.OUTSIDE[2] + 4, 80, arena.OUTSIDE[3] + 1), origin=(0, 64, 0), label="Arena")
else:
    p.block("stone_bricks", (-10, -5, -.98), (20, 14, 1), "Floor", yard)
    p.block("fence", (-9, -5, .02), (18, 1, 1), "Back fence", yard, east=True, west=True)
    fence = p.block("fence", (-9, -4, .02), (1, 7, 1), "Left fence", yard, north=True, south=True)
    p.block("fence", (8, -4, .02), (1, 7, 1), "Right fence", yard, north=True, south=True)
if pack == "world":  # the yard is set into a real meadow, with a mountain behind it; world_map.Land.best() found the spot
    spot, turn = (-570, -707), -120
    if not fresh(worlds / "yard/region", coast):
        land = Land(coast) if coast.is_dir() else Land.flat(-880, -768, -512, -430, 98)
        land.level(spot, (14, 12), turn, blend=20, clear=(10, 9))
        land.save(worlds / "yard/region")
    p.world(worlds / "yard/region", (-880, 60, -768), (-512, 218, -430), origin=(spot[0], 98, spot[1]), turn=turn)
elif not world:
    p.scenery("Forest", parent=yard).at(0, -470, -16)
sky = dict(bg_ground_show=False, bg_fog_distance=5200, bg_fog_size=3500) if world else dict(bg_fog_distance=2500, bg_fog_size=1800)
p.sky().key(0, **sky, bg_sky_time=-40, bg_sky_rotation=-25, bg_sunlight_strength=1.2, bg_ambient_color="#5A6A9A")
if stone:  # block x, block z, mob; the first two are the guests of honour above the gate
    SEATS = [(2, -9, "witch"), (4, -9, "enderman"),
             (-3, -9, "creeper"), (-1, -10, "skeleton"), (-2, -11, "villager"), (-4, -11, "pig"), (0, -12, "zombie"), (-5, -10, "villager"), (-6, -9, "skeleton"),
             (7, -9, "skeleton"), (9, -10, "creeper"), (8, -11, "villager"), (11, -9, "zombie"), (10, -12, "witch"), (6, -12, "creeper"),
             (-10, -3, "villager"), (-11, -1, "creeper"), (-10, 1, "skeleton"), (-12, 2, "villager"), (-10, 4, "zombie"), (-13, -2, "enderman"),
             (15, -3, "villager"), (16, -1, "skeleton"), (15, 1, "creeper"), (17, 2, "villager"), (15, 4, "witch"),
             (-1, -12, "creeper"), (-3, -12, "skeleton"), (-5, -12, "witch"), (-7, -10, "zombie"), (-8, -8, "pig"), (-1, -9, "villager"), (-9, -6, "skeleton"),
             (9, -9, "pig"), (8, -12, "zombie"), (12, -9, "creeper"), (14, -8, "villager"), (10, -10, "villager"), (-12, 5, "creeper"), (-10, 7, "pig"),
             (0, 12, "villager"), (4, 13, "creeper"), (8, 12, "skeleton")]
    assert all(2 <= arena.ring(x, z) < arena.OUTER for x, z, _ in SEATS)
    turns = {(x, z): 90 if x < arena.X0 - 1 and z > arena.Z0 else -90 if x > arena.X1 + 1 and z > arena.Z0 else 180 if z > arena.Z1 else 0 for x, z, _ in SEATS}
    watchers = [p.char(n, f"{n.title()} {i}", yard).at(x * B + 8, z * B + 8, arena.height(x, z) * B, rot_z=turns[x, z]) for i, (x, z, n) in enumerate(SEATS)]
else:
    watchers = [p.char(n, n.title(), yard).at(x, -98, 0, rot_z=0) for n, x in (("creeper", -62), ("skeleton", -24), ("enderman", 18), ("witch", 56))]
for i, m in enumerate(watchers):
    for f in (70, 80, 156, 164, 172, 208, 218)[:7 if stone else 5]:  # jump at the hits, and cheer the winner
        d, z = i * 3 % 7, m.last["POS_Z"]
        m.key(f + d, "easeoutquad", pos_z=z).key(f + d + 3, "easeinquad", pos_z=z + 5).key(f + d + 6, pos_z=z)
    if stone:
        continue
    for f, yaw in ((0, 0), (120, 10), (136, -10), (160, -10), (170, -35 if m.last["POS_X"] > -62 else 20), (204, -35 if m.last["POS_X"] > -62 else 20), (214, 0)):
        m["head"].key(f, rot_z=-yaw)

steve, zombie = p.char("human", "Steve").key(0, subsurface=.2), p.char("zombie", "Zombie").key(0, subsurface=.2)
sf, zf = Face(steve, "#B3795E", pupil="#523D89", brow="#2B1E0D"), Face(zombie, "#6E9859", brow="#2C4A22")

# 1. Whole bodies: where they stand and when they move
steve.at(-46, 0, 0, rot_z=90).key(4).key(24, pos_x=-20).key(44, "easeoutquad").key(48, pos_z=-3.8).key(56, "easeinquad")
zombie.at(46, 0, 0, rot_z=-90).key(4).key(26, pos_x=24).key(42, "easeinquad").key(50, "easeoutquad", pos_x=6).key(60)
steve.key(63, "easeoutquad", pos_z=0, pos_x=-15).key(75, "easeinquad").key(79, "easeoutquad", pos_x=-10).key(114, "easeinoutsine")
zombie.key(65, "easeoutquad").key(68, pos_x=9).key(79, "easeoutquad").key(90, pos_x=44).key(116, "easeinquad").key(134, "easeoutquad", pos_x=-14).key(138, "easeinoutsine").key(147, rot_z=90)
steve.key(120)
FLIP0, FLIP1, ZFEET = 121, 137, 16


def flip(t):
    c, a = hop((-10, 0, 16), (40, 0, 16), 34)(t), math.radians(360 * t)
    return dict(pos_x=c["pos_x"] - ZFEET * math.sin(a), pos_z=c["pos_z"] - ZFEET * math.cos(a), rot_x=360 * t)


steve.curve(FLIP0, FLIP1, flip)
HIT = 156
steve.key(138, "easeinoutsine", rot_x=0, pos_z=0).key(144, "easeinquad", rot_z=270).key(150, "linear", pos_x=22, pos_z=4, rot_z=450).key(HIT, "linear", pos_x=10, pos_z=5, rot_z=630).key(HIT + 4, "easeinquad").key(HIT + 9, pos_z=0)
zombie.key(HIT + 3, "linear").curve(HIT + 4, HIT + 13, hop((-14, 0, 0), (-120, 0, 4), 14))
zombie.key(HIT + 14, "easeinquad", pos_x=-117).key(HIT + 19, pos_z=-10)
steve.key(204, "instant").key(205, "easeinoutquad", rot_z=720)

# 2. Bodies, arms and heads, in contact order
GUARD = dict(right_arm=(-70, 80), left_arm=(-60, 90))
pose(steve, 0, right_arm=(0, 0), left_arm=(0, 0), body=dict(rot_x=0, rot_z=0), head=dict(rot_x=0, rot_z=0))
pose(zombie, 0, right_arm=(-85, 0), left_arm=(-85, 0), body=dict(rot_x=0, rot_z=0), head=dict(rot_x=0, rot_z=0))
pose(steve, 12, body=dict(rot_x=8, rot_z=10), **GUARD)
pose(zombie, 14, body=dict(rot_x=10, rot_z=0), right_arm=(-80, 20), left_arm=(-80, 20))
for f in (20, 28, 36):  # breathing in the guard
    pose(steve, f, body=dict(rot_x=12 if f == 28 else 8))
# the hook goes over his head
pose(zombie, 34, "easeinoutsine")
hold(zombie, 34)
pose(zombie, 43, "easeinquad", body=dict(rot_z=-40, rot_x=-5), left_arm=dict(rot_x=-80, rot_y=50, bend_angle_x=60))
pose(zombie, 50, "easeoutquad", body=dict(rot_z=55, rot_x=22), left_arm=dict(rot_x=-95, rot_y=0, bend_angle_x=10))
pose(zombie, 58, body=dict(rot_z=62))
pose(steve, 44, "easeoutquad")
hold(steve, 44, "easeoutquad")
pose(steve, 48, body=dict(rot_x=48), head=dict(rot_x=-35))
hold(steve, 57, "easeinquad")
# body blow, then the face
pose(steve, 61, "easeinquad", body=dict(rot_x=25, rot_z=30), right_arm=(20, 95), head=dict(rot_x=-10))
pose(steve, 65, "easeoutquad", body=dict(rot_x=15, rot_z=-38), right_arm=(-80, 0), left_arm=(-40, 100))
hold(steve, 68)
pose(steve, 74, "easeinquad", body=dict(rot_x=5, rot_z=-55), left_arm=(-20, 110), right_arm=(-50, 90))
pose(steve, 79, "easeoutquad", body=dict(rot_x=18, rot_z=25), left_arm=(-105, 0), head=dict(rot_x=0, rot_z=-25))
hold(steve, 84)
pose(steve, 94, body=dict(rot_x=8, rot_z=10), head=dict(rot_z=0), **GUARD)
hold(zombie, 64, "easeoutquad")
pose(zombie, 67, body=dict(rot_x=50, rot_z=0), head=dict(rot_x=-20), left_arm=dict(rot_x=-110, rot_y=0, bend_angle_x=0), right_arm=(-110, 0))
hold(zombie, 78, "easeoutquad")
pose(zombie, 81, body=dict(rot_x=-28, rot_z=20), head=dict(rot_x=-30, rot_z=60), left_arm=(-30, 0), right_arm=(-40, 0))
pose(zombie, 92, body=dict(rot_x=0, rot_z=0), head=dict(rot_x=0, rot_z=0), left_arm=(0, 0), right_arm=(0, 0))
for f, yaw in ((96, 28), (99, -28), (102, 0)):
    zombie["head"].key(f, rot_z=yaw)
pose(zombie, 106, body=dict(rot_x=12), left_arm=(-20, 40), right_arm=(-20, 40), head=dict(rot_x=-6))
hold(zombie, 114, "easeoutquad")
pose(zombie, 118, body=dict(rot_x=25), left_arm=(-95, 0), right_arm=(-95, 0), head=dict(rot_x=-20))
hold(zombie, 132)
pose(zombie, 146, body=dict(rot_x=0), left_arm=(-20, 0), right_arm=(-20, 0), head=dict(rot_x=0))
# flip and spin kick
hold(steve, 114)
pose(steve, 119, "easeoutquad", body=dict(rot_x=30, rot_z=0), right_arm=(40, 20), left_arm=(40, 20))
pose(steve, 125, body=dict(rot_x=45), right_arm=(-60, 60), left_arm=(-60, 60), head=dict(rot_x=20))
pose(steve, 133)
hold(steve, 133)
pose(steve, 138, body=dict(rot_x=30), right_arm=(20, 30), left_arm=(20, 30), head=dict(rot_x=0))
pose(steve, 146, body=dict(rot_x=0), **GUARD)
pose(steve, HIT, body=dict(rot_x=-30), right_arm=(-20, 40), left_arm=(-70, 60))
hold(steve, HIT + 4)
pose(steve, HIT + 11, body=dict(rot_x=0), right_arm=(0, 0), left_arm=(0, 0))
hold(zombie, HIT - 1, "easeoutquad")
pose(zombie, HIT + 2, body=dict(rot_x=48), head=dict(rot_x=-30), left_arm=(-95, 0), right_arm=(-95, 0))
zombie["left_arm"].key(HIT + 3, "instant").key(HIT + 4, "instant", visible=False)
hold(zombie, HIT + 13, "easeoutquad", ("body", "head", "right_arm"))
pose(zombie, HIT + 15, body=dict(rot_x=-12), head=dict(rot_x=25), right_arm=(-10, 0))
# dazed: looks at the empty shoulder, then at us
pose(zombie, 180)
zombie["head"].key(180).key(187, rot_z=-85, rot_x=25).key(194).key(199, rot_z=-45, rot_x=0)
# victory, then the arm
for i, f in enumerate((205, 210, 215, 220)):
    d = 25 * (i % 2)
    pose(steve, f, right_arm=dict(rot_x=-180 + d, rot_y=-15, bend_angle_x=0), left_arm=dict(rot_x=-180 + d, rot_y=15, bend_angle_x=0))
BONK = 223
hold(steve, BONK, "easeoutquad")
pose(steve, BONK + 3, right_arm=dict(rot_x=-20, rot_y=-15), left_arm=dict(rot_x=-20, rot_y=15), head=dict(rot_x=25))
steve.key(BONK, "easeoutquad").key(BONK + 2, "easeinoutquad", sca_z=.86).key(BONK + 6, sca_z=1)
pose(steve, 234, head=dict(rot_x=0))

# 3. Legs
STAND = dict(right_leg=(0, 0), left_leg=(0, 0))
WIDE = dict(right_leg=(18, 8), left_leg=(-22, 12))
for m, f0, f1, end in ((steve, 4, 24, WIDE), (zombie, 4, 26, WIDE)):
    s = 1
    for f in range(f0, f1 - 2, 5):
        pose(m, f, "linear", right_leg=(22 * s, 0), left_leg=(-22 * s, 0))
        s = -s
    pose(m, f1, **end)
pose(steve, 44, "easeoutquad", **WIDE)
pose(steve, 48, right_leg=(-60, 90), left_leg=(-60, 90))
pose(steve, 56, "easeinquad")
hold(steve, 56, "easeinquad", ("right_leg", "left_leg"))
pose(steve, 63, **WIDE)
pose(zombie, 42, "easeinquad", **WIDE)
pose(zombie, 50, right_leg=(30, 0), left_leg=(-35, 20))
hold(zombie, 79, "linear", ("right_leg", "left_leg"))
for i, f in enumerate((82, 86, 90)):
    pose(zombie, f, "linear", right_leg=(20 * (-1) ** i, 0), left_leg=(-20 * (-1) ** i, 0))
pose(zombie, 96, **STAND)
pose(zombie, 114, "linear", **STAND)
for i, f in enumerate(range(117, 135, 3)):
    pose(zombie, f, "linear", right_leg=(40 * (-1) ** i, 0), left_leg=(-40 * (-1) ** i, 0))
pose(zombie, 140, **STAND)
hold(zombie, HIT - 1, "easeoutquad", ("right_leg", "left_leg"))
pose(zombie, HIT + 3, right_leg=(-30, 0), left_leg=(-55, 0))
hold(zombie, HIT + 13, "easeinquad", ("right_leg", "left_leg"))
pose(zombie, HIT + 19, right_leg=(-88, 0), left_leg=(-80, 0))
hold(steve, 114, parts=("right_leg", "left_leg"))
pose(steve, 119, "easeoutquad", right_leg=(-35, 60), left_leg=(-35, 60))
pose(steve, 125, right_leg=(-100, 110), left_leg=(-100, 110))
hold(steve, 133, parts=("right_leg", "left_leg"))
pose(steve, 138, **WIDE)
pose(steve, 146, "easeinquad", **WIDE)
pose(steve, HIT, right_leg=(-100, 0), left_leg=(10, 10))
hold(steve, HIT + 4, parts=("right_leg", "left_leg"))
pose(steve, HIT + 11, **STAND)

# Faces
sf.pose(0, brow=14, lids=.1).pose(43, "easeoutquad").pose(47, eyes=1.25, brow=-10, mouth=(2, 1.6)).pose(58).pose(62, eyes=1, brow=25, mouth=(3.4, 0)).pose(112)
sf.pose(120, mouth=(3, 1.4), brow=20).pose(170).pose(205, brow=-6, lift=.4, mouth=(4, 2.4), eyes=1.1).pose(BONK, "easeoutquad").pose(BONK + 2, lids=1, mouth=(2, 0), lift=0).pose(233).pose(236, lids=.45, brow=8)
zf.pose(0, brow=18).pose(42).pose(48, mouth=(4, 2)).pose(64, "easeoutquad").pose(67, eyes=1.35, brow=-22, mouth=(2.4, 2.8)).pose(90).pose(95, lids=.8, eyes=1, mouth=(3, 0)).pose(102, lids=.8)
zf.pose(106, "easeinoutquad", lids=0, brow=32, mouth=(5, 2.2), eyes=1.1).pose(134).pose(142, brow=-10, mouth=(2.4, 1), gaze=(0, 0)).pose(150, eyes=1.35, brow=-25, mouth=(3, 2.8)).pose(HIT + 14).pose(HIT + 18, lids=.5, eyes=1, mouth=(3, 0))
zf.pose(180).pose(186, lids=.1, gaze=(0, -.6)).pose(195).pose(199, eyes=1.2, lids=0, gaze=(0, 0), brow=-22, mouth=(3, 1.2))

# The loose arm: up out of the picture, down on Steve
arm = p.folder("Loose arm")
for z, hgt, color in ((0, 7, "#6E9859"), (7, 5, "#00AFAF")):
    p.shape("cube", parent=arm).key(0, pos_z=z - 6, sca_x=.25, sca_y=.25, sca_z=hgt / 16, mix_color=color, mix_percent=1)
arm.at(-8, 6, 20, visible=False, ease="instant").key(HIT + 4, "linear", visible=True)
arm.curve(HIT + 5, HIT + 20, lambda t: dict(pos_x=-8 + 18 * t, pos_y=6 * (1 - t), pos_z=20 + 190 * t, rot_y=900 * t))
arm.key(BONK - 8, "easeinquad", pos_x=10, pos_y=0, pos_z=110, rot_y=60).key(BONK, "linear", pos_z=34, rot_y=90)
arm.curve(BONK + 1, BONK + 10, lambda t: dict(pos_x=10 + 16 * t, pos_y=8 * t, pos_z=34 - 32 * t + 40 * t * (1 - t), rot_y=90 + 180 * t))

# Dust where they hit
for f, x, y, z, size, n, end in ((65, 2, 8, 16, .1, 26, 74), (79, 4, 8, 26, .1, 26, 84), (HIT, -8, 8, 18, .14, 45, HIT + 7), (HIT + 13, -128, 0, 14, .2, 60, 178)):
    d = p.particles("Explosion", f"Hit {f}", size=size).at(x, y, z, spawn=False, ease="instant")
    d.key(f, "instant", spawn=True).key(f + 2, "instant", spawn=False).key(end, "instant", clear=True)
if not stone:
    fence.key(HIT + 12, "instant").key(HIT + 13, "easeoutelastic", rot_y=-14).key(HIT + 34, rot_y=0)

# Sound
GROUND = "footstep_grass" if stone else "footstep_concrete"
for f in range(6, 26, 5):
    sfx(GROUND + "_00%d" % (f % 5), f, .4)
    sfx(GROUND + "_00%d" % ((f + 2) % 5), f + 2, .35, .8)
for f, n, v, pitch in ((46, "cloth1", .8, .8), (65, "impactPunch_medium_000", .9, .9), (79, "impactPunch_heavy_001", .9, .9), (97, "cloth2", .5, 1), (100, "cloth3", .5, 1),
                       (121, "cloth1", .7, 1.2), (138, GROUND + "_000", .9, .7), (150, "cloth4", .7, 1.3), (HIT, "impactPunch_heavy_000", 1, .7),
                       (HIT + 13, "impactWood_heavy_000", .9, .8), (HIT + 14, "impactPlank_medium_000", .6, .7), (BONK, "impactWood_medium_000", 1, 1.3), (BONK + 10, "impactSoft_medium_000", .5, 1)):
    sfx(n, f, v, pitch)
for f in range(117, 135, 3):
    sfx(GROUND + "_00%d" % (f % 5), f, .5, .8)

# 4. Camera, last
cam = p.camera()


def shot(f0, f1, src, dst, src2=None, dst2=None, hit=None, **extra):
    cam.look(f0, src, dst, cam_shake=False, **extra)
    if hit:
        v = dict(cam_shake_strength_x=3, cam_shake_strength_y=0, cam_shake_strength_z=3, cam_shake_speed_x=6, cam_shake_speed_z=6)
        cam.key(hit, "instant", cam_shake=True, **v).key(hit + 6, "instant", cam_shake=False)
    cam.look(f1 - 1, src2 or src, dst2 or dst, "instant")


if world:  # swoop down from above the meadow; the arena's outer wall is 11 blocks high
    cam.look(0, (-330, 560, 460) if stone else (-210, 400, 190), (0, 0, 10), "easeinoutsine", cam_shake=False, cam_fov=40)
    cam.look(38, (-4, 100, 26), (-2, 0, 18), "easeinoutsine")
    cam.look(59, (-4, 88, 24), (-4, 0, 17), "instant")
else:
    shot(0, 60, (-6, 128, 26), (0, 0, 18), (-4, 88, 24), (-4, 0, 17), cam_fov=40)
shot(60, 84, (30, 72, 30), (-2, 0, 19), hit=65)
shot(84, 114, (0, 46, 26), (38, 0, 23), (8, 34, 26), (40, 0, 24), cam_fov=40)
shot(114, 144, (14, 112, 22), (12, 0, 32), cam_fov=36)
shot(144, HIT + 7, (32, 84, 22), (4, 0, 18), hit=HIT, cam_fov=40)
shot(HIT + 7, 178, (-64, 100, 24), (-86, 0, 15), hit=HIT + 13)
shot(178, 205, (-72, 42, 20), (-113, 0, 12), (-78, 36, 19), (-113, 0, 12))
shot(205, 241, (-16, 82, 22), (10, 0, 22), (-14, 72, 23), (10, 0, 23))
if pack and not world:
    p.pack(pack)
print(p.save())
