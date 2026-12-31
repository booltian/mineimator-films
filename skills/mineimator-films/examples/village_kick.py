"""Village kick: a zombie sneaks up on the wrong chicken. Vertical, 9.5 s at 30 fps. usage: python village_kick.py [width height]

0-90    down the village street: the chicken pecks, the zombie tiptoes up behind it
90-120  the zombie's face
120-150 the chicken has noticed
150-186 pounce, kick
186-235 off into the sky, a star
235-285 something falls down next to the chicken
"""
import sys
from pathlib import Path

from mineimator import Face, Project, hop

w, h = map(int, sys.argv[1:3]) if len(sys.argv) > 2 else (1080, 1920)
p = Project("Village kick", w, h, 30, "balanced")
SOUNDS = Path(__file__).parents[1] / "sounds"  # all CC0
X, G = -168, 32  # middle of the gravel street, and the top of the ground


def sfx(name, frame, volume=1.0, pitch=1.0):
    p.sound(SOUNDS / f"{name}.ogg", frame, volume, pitch)


# The place and the look of the blue Shorts
p.scenery("Hamlet").at(0, 0, 0)
p.data["background"]["sky_clouds_mode"] = "flat"
p.sky().key(0, bg_sky_time=-39, bg_sky_rotation=-32, bg_sunlight_strength=1.25, bg_sky_color="#2A84FF", bg_ambient_color="#4A62A8",
            bg_fog_custom_color=True, bg_fog_color="#86E6FF", bg_fog_custom_object_color=True, bg_fog_object_color="#38ACF5",
            bg_fog_distance=1380, bg_fog_size=1000, bg_fog_height=1060)

# Cast
chicken = p.char("chicken", "Chicken").key(0, subsurface=.2)
zombie = p.char("zombie", "Zombie").key(0, subsurface=.2)
face = Face(zombie, "#6E9859", brow="#2C4A22")
CY = 395  # the chicken's place on the street


def peck(f):
    chicken["head"].key(f, "easeinquad", rot_x=0).key(f + 4, "easeoutquad", rot_x=70).key(f + 8, rot_x=0)
    chicken["body"].key(f, "easeinquad", rot_x=0).key(f + 4, "easeoutquad", rot_x=30).key(f + 8, rot_x=0)
    sfx("impactWood_light_000", f + 4, .25, 2)


# 0-90 sneaking
chicken.at(X, CY, G)
for f in (6, 18, 48, 60):
    peck(f)
Y0, STEP = 235, 22
zombie.at(X + 4, Y0, G)
zombie["body"].key(0, rot_x=12)
for a, x in (("right_arm", -1), ("left_arm", 1)):
    zombie[a].key(0, rot_x=-75, rot_y=8 * x, bend_angle_x=55)
face.pose(0, brow=22, lids=.3, mouth=(3, 0))
for i in range(5):
    f = 2 + 16 * i
    y = Y0 + STEP * i
    fwd, back = ("right_leg", "left_leg") if i % 2 else ("left_leg", "right_leg")
    zombie.key(f, "easeinoutsine", pos_y=y, pos_z=G).key(f + 7, "easeinoutsine", pos_y=y + STEP * .6, pos_z=G + 1.5).key(f + 14, pos_y=y + STEP, pos_z=G)
    zombie[fwd].key(f, "easeinoutsine", rot_x=20, bend_angle_x=0).key(f + 7, "easeinoutsine", rot_x=-55, bend_angle_x=70).key(f + 14, rot_x=-20, bend_angle_x=0)
    zombie[back].key(f, "easeinoutsine", rot_x=-20).key(f + 14, rot_x=20)
    zombie["head"].key(f, "easeinoutsine", rot_y=5 if i % 2 else -5)
    sfx("footstep_grass_00%d" % i, f + 14, .45, .8)
ZY = Y0 + 5 * STEP  # 345

# 90-120 its face, looking down at lunch
zombie["head"].key(90, rot_y=0, rot_x=8)
face.pose(80).pose(92, gaze=(0, -.8)).pose(98).pose(106, lids=.15, brow=30, mouth=(4.6, 2.2), eyes=1.1).pose(149)
for a in ("right_arm", "left_arm"):
    zombie[a].key(94).key(104, rot_x=-110).key(149)
sfx("doorOpen_1", 100, .35, .6)

# 120-150 the chicken stops, then looks round slowly
chicken["head"].key(119, "instant").key(120).key(128, "easeinoutsine", rot_x=0).key(138, rot_z=80).key(149)
sfx("tick_001", 128, .5)

# 150-186 pounce and kick
HIT = 168
for leg in ("right_leg", "left_leg"):
    zombie[leg].key(150)
zombie["body"].key(150).key(154, "easeoutquad", rot_x=25).key(160, rot_x=5).key(HIT)
zombie.key(150).key(154, "easeoutquad", pos_z=G - 1.5)
zombie.curve(155, HIT, hop((X + 4, ZY, G), (X, ZY + 24, G + 9), 10))
for leg, a in (("right_leg", 50), ("left_leg", 25)):
    zombie[leg].key(155).key(162, rot_x=a, bend_angle_x=40).key(HIT)
sfx("cloth1", 155, .8, .8)
chicken["head"].key(152, "easeoutquad").key(157, rot_z=0)
chicken["right_wing"].key(152).key(160, "easeoutquad", rot_y=-70).key(HIT + 12).key(HIT + 16, rot_y=0)
chicken["left_wing"].key(152).key(160, "easeoutquad", rot_y=70).key(HIT + 12).key(HIT + 16, rot_y=0)
chicken.key(154, "easeinoutsine").key(162, "easeinquad", rot_z=180, pos_z=G + 7).key(HIT, pos_z=G + 9).key(HIT + 5, "easeinquad").key(HIT + 13, pos_z=G)
chicken["body"].key(156).key(162, "easeinquad", rot_x=20).key(HIT, rot_x=-55).key(HIT + 5).key(HIT + 13, rot_x=0)
chicken["right_leg"].key(156).key(162, "easeinquad", rot_x=40).key(HIT, rot_x=-95).key(HIT + 5).key(HIT + 13, rot_x=0)
sfx("impactPunch_heavy_000", HIT, 1, .7)
sfx("impactPlank_medium_000", HIT, .5, .6)
# the blow: everything stands still for 4 frames, then it is gone
zombie.key(HIT + 1, "instant", mix_color="#FFFFFF", mix_percent=.8).key(HIT + 3, "instant", mix_percent=0)
face.pose(HIT - 1, "instant").pose(HIT, eyes=1.5, lids=0, brow=-25, lift=.6, gaze=(0, 0), mouth=(3, 3))
zombie["body"].key(HIT + 1, "easeoutquad", rot_x=45)
zombie["head"].key(HIT, "easeoutquad").key(HIT + 2, rot_x=-35)
for a in ("right_arm", "left_arm"):
    zombie[a].key(HIT, "easeoutquad").key(HIT + 2, rot_x=-95, bend_angle_x=0)
zombie.key(HIT + 4, "easeinquad").key(HIT + 14, "linear", pos_y=ZY - 190, pos_z=G + 190, rot_x=-200)
burst = p.particles("grass_explosion", size=.35, spawn_amount=110, bounding_box_ground_z=G).at(X, ZY + 12, G + 2, spawn=False, ease="instant", sca_x=.45, sca_y=.45, sca_z=.45)
burst.key(HIT + 1, "instant", spawn=True).key(HIT + 4, "instant", spawn=False).key(185, "instant", clear=True)

# 186-235 the sky
STAR = (X, -240, 430)
zombie.key(185, "instant").key(186, "linear", pos_y=300, pos_z=110, rot_x=0).key(216, "instant", pos_y=STAR[1], pos_z=STAR[2], rot_x=-1080, sca_x=.6, sca_y=.6, sca_z=.6)
zombie.key(217, "instant", visible=False)
star = p.item("nether_star", face_camera=True, thick=False).set(fog=False, shadows=False).at(*STAR, visible=False, ease="instant", emissive=.75, sca_x=.1, sca_y=.1, sca_z=.1)
star.key(216, "easeoutback", visible=True).key(222, "easeinoutsine", sca_x=5, sca_y=5, sca_z=5).key(227, "easeinquad", sca_x=3.4, sca_y=3.4, sca_z=3.4).key(233, "instant", sca_x=.1, sca_y=.1, sca_z=.1).key(234, visible=False)
sfx("lowDown", 186, .35, 1.2)
sfx("impactGlass_light_000", 217, .9, 1.4)
sfx("impactBell_heavy_000", 217, .25, 2)

# 235-285 what is left of it
chicken.key(234, "instant").key(235, "instant", rot_z=0)
chicken["head"].key(234, "instant").key(235, rot_z=0)
flesh = p.item("rotten_flesh").at(X - 11, CY + 5, G + 120, sca_x=.55, sca_y=.55, sca_z=.55, visible=False, ease="instant", rot_x=80, rot_z=30)
flesh.key(244, "easeinquad", visible=True).key(252, "easeoutquad", pos_z=G + .5).key(256, "easeinquad", pos_z=G + 7, rot_z=70).key(260, pos_z=G + .5, rot_z=100)
sfx("impactSoft_medium_000", 252, .8)
sfx("impactSoft_medium_001", 260, .4)
chicken["head"].key(253, "easeoutquad").key(258, rot_z=-40, rot_x=30).key(268).key(273, rot_z=0, rot_x=0)
peck(276)

# Light that follows each of them
for who, z in ((chicken, 40), (zombie, 60)):
    p.light(f"{who.d['name']} light", spot=True, parent=who).at(25, 70, z, rot_x=22, rot_z=180 + 20, light_color="#FFE9C8", light_strength=.6, light_range=200)

cam = p.camera()
LOOK = dict(cam_bloom=True, cam_bloom_threshold=.99, cam_bloom_radius=9.35, cam_bloom_intensity=.14, cam_color_correction=True, cam_vibrance=.4,
            cam_dof=True, cam_dof_range=60, cam_dof_fade_size=300, cam_dof_blur_size=.01)


def shot(f0, f1, src, dst, src2=None, dst2=None, focus=120, **extra):
    cam.look(f0, src, dst, cam_dof_depth=focus, **extra)
    cam.look(f1 - 1, src2 or src, dst2 or dst, "instant")


cam.last.update({k.upper(): v for k, v in LOOK.items()})
shot(0, 90, (X + 14, CY + 105, G + 12), (X, CY - 60, G + 26), (X + 8, CY + 82, G + 14), (X, CY - 50, G + 24), focus=100)
shot(90, 120, (X + 10, ZY + 62, G + 34), (X + 3, ZY, G + 27), (X + 8, ZY + 50, G + 32), (X + 3, ZY, G + 28), focus=52)
shot(120, 150, (X + 24, CY + 60, G + 17), (X, CY - 14, G + 17), (X + 21, CY + 53, G + 17), (X, CY - 14, G + 17), focus=52)
side = ((X + 85, CY + 72, G + 50), (X, CY - 14, G + 19))
cam.look(150, *side, cam_dof_depth=130)
cam.key(HIT - 1, "instant").key(HIT, "instant", cam_shake=True, cam_shake_strength_x=3, cam_shake_strength_y=0, cam_shake_strength_z=3, cam_shake_speed_x=6, cam_shake_speed_z=6)
cam.key(HIT + 8, "instant", cam_shake=False).key(185, "instant")
shot(186, 235, (X + 6, CY + 62, G + 9), (X, CY - 338, G + 112), focus=300, cam_dof=False)
shot(235, 286, (X + 14, CY + 95, G + 12), (X, CY - 60, G + 26), (X + 9, CY + 78, G + 13), (X, CY - 60, G + 25), focus=95, cam_dof=True)
print(p.save())
