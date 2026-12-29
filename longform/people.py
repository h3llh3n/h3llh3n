"""관절 인형. 발바닥이 (x, y), 키는 약 430*s. 오른쪽을 보는 3/4 각도로 그리고 face=-1 이면 뒤집는다."""
import math
from functools import lru_cache

import numpy as np
import skia

from . import people_world as world
from .ink import INK, Pen, TAU, clamp, curve, fill, lerp, mix, oval
from .people_world import banner, basin, bonten, bow, brush, compass, cup, feather, hammer, ingot, oil_lamp, rice, spear, specs, sword, tablet, tangerine, toyheli, wing    # noqa: F401 (대본에서 이름으로 부른다)

SKIN = "#ecc6a0"
BLUE, RED, WHITE, GOLD, GREY, GREEN = "#34507e", "#b8453a", "#f1ead8", "#d8a843", "#8f8c84", "#4f7058"

# kind: 옷 모양 / hat, hair / nose: 코 길이 / fat: 배
WHO = {
    "boy": dict(kind="tail", coat="#4a6a9a", trim=RED, legs="#4a6a9a", hair="mop", hairc="#2f2622", nose=12, size=.74, head=1.2),
    "young": dict(kind="tail", coat=BLUE, trim=GOLD, legs=WHITE, boots=True, hair="long", hairc="#2f2622", nose=17, collar=RED, sash="#c9503f"),
    "napoleon": dict(kind="great", coat="#a09c92", legs=WHITE, boots=True, hair="short", hairc="#2f2622", hat="bicorne", nose=17, fat=9, size=.96, under=GREEN),
    "emperor": dict(kind="tail", coat=GREEN, trim=GOLD, legs=WHITE, boots=True, hair="short", hairc="#2f2622", nose=17, fat=10, size=.96, collar=RED, star=True),
    "crowned": dict(kind="robe", coat="#a83a3c", trim=GOLD, legs=WHITE, hair="short", hairc="#2f2622", nose=17, size=.96, fur=True, laurel=True),
    "exile": dict(kind="tail", coat="#5d6d5a", trim=GREY, legs=WHITE, hair="thin", hairc="#5a4d45", nose=17, fat=17, size=.96),
    "caulaincourt": dict(kind="tail", coat="#3d4c70", trim=GOLD, legs=WHITE, boots=True, hair="side", hairc="#6b4a34", nose=21, collar="#3d4c70", size=1.07),
    "tsar": dict(kind="tail", coat="#3f5a4a", trim=GOLD, legs=WHITE, boots=True, hair="thin", hairc="#b98a4c", nose=13, collar=RED, size=1.08, star=True),
    "french": dict(kind="tail", coat=BLUE, trim=RED, legs=WHITE, gaiter=True, hair="side", hairc="#4a3a30", hat="shako", nose=18, belts=True),
    "guard": dict(kind="great", coat="#4a5c80", legs="#e6dcc4", boots=True, hair="side", hairc="#4a3a30", hat="bear", nose=20, belts=True, stache=True),
    "ragged": dict(kind="great", coat="#7d7466", legs="#8a7f70", hair="side", hairc="#4a3a30", hat="wrap", nose=20, beard="#6b5a4c", scarf="#94604f"),
    "russian": dict(kind="tail", coat="#4c6b50", trim=RED, legs=WHITE, boots=True, hair="side", hairc="#8a6a44", hat="shako", plume="#2b2b2b", nose=14, stache=True, belts=True),
    "peasant": dict(kind="great", coat="#b08a5c", legs="#6f6152", boots=True, hair="side", hairc="#8a6a44", hat="fur", nose=15, beard="#9a7a52", rope=True),
    "pope": dict(kind="robe", coat="#f1ead8", trim=GOLD, legs=WHITE, hair="side", hairc="#3b342f", hat="skull", nose=22, stole=RED),
    "josephine": dict(kind="dress", coat="#f5eedd", trim=GOLD, legs=WHITE, hair="bun", hairc="#5a3a2a", nose=10, tiara=True, size=.92),
    "teacher": dict(kind="robe", coat="#4b4540", trim=INK, legs=INK, hair="side", hairc="#b9b2a6", nose=26, size=1.1, glasses=True),
    "citizen": dict(kind="tail", coat="#a8683f", trim=INK, legs="#e6dcc4", hair="side", hairc="#5a4232", hat="cap", nose=20),
    "citizen2": dict(kind="dress", coat="#7f8f7a", trim=INK, legs=WHITE, hair="bun", hairc="#8a5a36", nose=13, apron=True, size=.94),
    "british": dict(kind="tail", coat="#b8453a", trim=WHITE, legs="#cfc8b6", boots=True, hair="side", hairc="#9a7348", hat="shako", nose=22, belts=True),
    "sage": dict(kind="robe", coat="#cfc4a8", trim="#7a6a55", legs=INK, hair="topknot", hairc="#cdc8be", nose=14, beard="#e4e0d6", longbeard=True, size=.98),
    "modern": dict(kind="hoodie", coat="#d08a4c", trim="#b06f38", legs="#48566e", hair="mop", hairc="#3a2c26", nose=13),
    "modern2": dict(kind="hoodie", coat="#6f9a94", trim="#557d78", legs="#6b5d56", hair="bob", hairc="#4a3026", nose=11, size=.95),
}
WHO |= world.WHO
# 손 위치(어깨 기준): 가까운 팔, 먼 팔
ARMS = {
    "down": ((-6, 128), (22, 126)), "back": ((-46, 92), (-30, 92)), "coat": ((38, 62), (26, 124)),
    "point": ((-6, 126), (134, -6)), "up": ((-6, 126), (62, -118)), "both": ((92, -94), (70, -112)),
    "crown": ((58, -104), (72, -108)), "hips": ((-18, 104), (44, 100)), "cross": ((62, 46), (10, 58)),
    "hold": ((84, 52), (92, 46)), "chin": ((46, -2), (52, 60)), "shrug": ((-66, 40), (106, 34)),
    "give": ((-6, 126), (112, 40)), "read": ((58, 46), (78, 38)), "salute": ((-6, 126), (40, -62)),
    "hug": ((52, 34), (30, 52)), "table": ((96, 82), (104, 78)), "gun": ((26, 44), (40, 96)), "stick": ((-6, 128), (84, 30)),
}
# 눈썹(안쪽, 바깥쪽 높이), 입꼬리, 눈 크기
FACES = {
    "calm": (0, 0, 1, 1), "smile": (-2, -1, 8, .9), "proud": (3, -4, 5, .7), "angry": (7, -5, -6, .85),
    "sad": (-7, 4, -7, .85), "shock": (-9, -8, -1, 1.35), "tired": (-3, 4, -4, .5), "worry": (-6, 2, -3, 1.05), "laugh": (-4, -2, 13, .3),
}


def _limb(p, a, b, l1, l2, bend, w0, w1, col, lw=3.6):
    ax, ay = a
    bx, by = b
    dx, dy = bx - ax, by - ay
    d = clamp(math.hypot(dx, dy), 1, (l1 + l2) * .999)
    k = d / max(1e-6, math.hypot(dx, dy))
    bx, by = ax + dx * k, ay + dy * k
    ang = math.atan2(dy, dx) + bend * math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1))
    j = (ax + math.cos(ang) * l1, ay + math.sin(ang) * l1)
    m = curve([(ax, ay), j, (bx, by)], n=6)
    g = np.gradient(m, axis=0)
    n = np.stack([-g[:, 1], g[:, 0]], 1) / (np.hypot(*g.T)[:, None] + 1e-6)
    wd = np.linspace(w0, w1, len(m))[:, None]
    p.shape(np.vstack([m + n * wd, (m - n * wd)[::-1]]), col, lw, amp=1.1)
    return bx, by, math.atan2(by - j[1], bx - j[0])


def _hand(p, x, y, ang, skin, point=False):
    c = p.c
    c.save()
    c.translate(x, y)
    c.rotate(math.degrees(ang))
    p.shape(oval(9, 0, 12, 9, n=12), skin, 3, amp=.8, dx=2, dy=2)
    if point:
        p.shape([(16, -5), (38, -4), (39, 1), (16, 3)], skin, 2.8, amp=.6, dx=1, dy=1)
    else:
        p.line([(13, -3), (20, -2)], 2, amp=.4, double=False)
    c.restore()


def _hat(p, o, seed):
    k = o.get("hat")
    if k == "bicorne":
        p.shape([(-92, -8), (-70, -44), (-28, -76), (18, -82), (62, -56), (96, -12), (60, -20), (0, -30), (-50, -20)], "#2f2c2b", 4, smooth=True, dx=3)
        p.line([(-84, -14), (-26, -62), (20, -68), (86, -18)], 2, "#6d6660", smooth=True)
        for r, col in ((11, BLUE), (8, WHITE), (4, RED)):
            p.block(oval(38, -50, r, r, n=14), col, 0, 0)
    elif k == "shako":
        p.shape([(-40, -24), (-46, -92), (50, -92), (44, -24)], "#33302f", 4)
        p.shape([(20, -26), (62, -20), (58, -12), (14, -20)], "#33302f", 3)
        p.line([(-40, -40), (45, -40)], 4, GOLD)
        p.shape(oval(6, -62, 9, 11, n=10), GOLD, 2.4)
        p.shape([(0, -92), (-8, -132), (6, -146), (18, -130), (12, -92)], o.get("plume", RED), 3, smooth=True)
    elif k == "bear":
        p.shape([(-46, -20), (-58, -74), (-34, -122), (10, -130), (48, -112), (58, -66), (48, -22)], "#3a322d", 4, smooth=True, amp=4)
        p.shape([(-52, -90), (-70, -120), (-62, -132), (-44, -110)], RED, 3, smooth=True)
    elif k == "wrap":
        p.shape([(-52, 10), (-52, -36), (-20, -60), (26, -58), (52, -30), (50, -14), (0, -22), (-30, 0), (-40, 34)], "#8a7a68", 3.6, smooth=True)
        p.line([(-48, -20), (0, -38), (50, -24)], 2.4, smooth=True)
    elif k == "fur":
        p.shape([(-50, -14), (-56, -46), (-20, -78), (30, -74), (56, -44), (50, -14)], "#7a5f47", 4, smooth=True, amp=4)
    elif k == "skull":
        p.shape([(-40, -22), (-26, -46), (8, -52), (34, -34), (10, -34)], WHITE, 3.2, smooth=True)
    elif k == "cap":
        p.shape([(-48, -10), (-54, -44), (-30, -72), (2, -66), (22, -88), (40, -76), (46, -26), (0, -28)], RED, 3.8, smooth=True)
        for r, col in ((9, BLUE), (6, WHITE), (3, RED)):
            p.block(oval(-20, -34, r, r, n=12), col, 0, 0)
    elif k:
        world.hat(p, o)


def _hair(p, o, front):
    k, col = o["hair"], o["hairc"]
    if k == "queue":
        return world.queue_hair(p, col, front)
    if not front:
        if k == "long":
            p.shape([(-42, -34), (-56, 10), (-54, 48), (-22, 54), (-4, 30), (-10, -20)], col, 3.6, smooth=True)
        elif k == "bob":
            p.shape([(-30, -48), (-58, 0), (-50, 42), (-8, 40), (10, 0)], col, 3.6, smooth=True)
        elif k == "bun":
            p.shape(oval(-46, -30, 24, 21), col, 3.6)
        return
    if k == "mop" or k == "bob":
        p.shape([(-46, 14), (-54, -22), (-34, -56), (6, -64), (44, -44), (46, -18), (28, -30), (10, -20), (-6, -30), (-20, -8), (-26, 14)], col, 3.6, smooth=True)
    elif k == "long":
        p.shape([(-40, 36), (-54, -14), (-34, -54), (6, -60), (42, -42), (46, -8), (32, -26), (6, -34), (-16, -14), (-20, 34)], col, 3.6, smooth=True)
    elif k == "short":
        p.shape([(-42, 12), (-50, -18), (-34, -50), (4, -58), (40, -44), (30, -30), (24, -14), (12, -32), (-12, -26), (-28, 6)], col, 3.6, smooth=True)
    elif k == "thin":
        p.shape([(-42, 14), (-50, -14), (-38, -42), (-14, -52), (-22, -26), (-28, 8)], col, 3.4, smooth=True)
        p.line([(-14, -50), (10, -48), (20, -34)], 3, col, smooth=True)
    elif k == "side":
        p.shape([(-40, 22), (-50, -14), (-34, -50), (6, -56), (42, -38), (22, -36), (-10, -30), (-24, -8), (-24, 24)], col, 3.4, smooth=True)
    elif k == "bald":
        p.shape([(-40, 24), (-52, -8), (-44, -38), (-24, -46), (-26, -20), (-20, 8), (-14, 30), (-28, 34)], col, 3.4, smooth=True, amp=3)
    elif k == "bun":
        p.shape([(-40, 12), (-48, -20), (-30, -52), (8, -58), (42, -38), (40, -18), (16, -36), (-10, -26), (-24, 10)], col, 3.6, smooth=True)
    elif k == "topknot":
        p.shape([(-40, 16), (-48, -16), (-30, -48), (10, -54), (36, -38), (0, -36), (-22, -14), (-26, 14)], col, 3.2, smooth=True)
        p.shape(oval(-4, -66, 14, 15), col, 3.2)
    if o.get("laurel"):
        for i in range(7):
            a = math.pi * (1.03 + .13 * i)
            p.shape(oval(math.cos(a) * 46, math.sin(a) * 40 - 12, 11, 5, n=8, rot=a + 1.0), GOLD, 1.8, dx=1, dy=1)
    if o.get("tiara"):
        p.shape([(-14, -50), (-6, -74), (6, -60), (16, -80), (26, -60), (38, -66), (40, -42)], GOLD, 2.6)


def _head(p, o, mood, t, talk, look, seed):
    b0, b1, mc, eye = FACES[mood]
    skin, nose = o.get("skin", SKIN), o["nose"]
    _hair(p, o, False)
    p.shape([(-36, -30), (0, -52), (36, -34), (40, -4), (36, 22), (22, 44), (4, 48), (-20, 36), (-34, 8)], skin, 3.8, smooth=True)
    p.block(oval(24, 20, 11, 7, n=12), "#dd9478", 2, 2, .55)
    p.shape(oval(-30, 2, 8, 12, n=12), skin, 3, amp=.6)
    phase = (t * .31 + seed * .37) % 1
    shut = phase > .965 or mood == "laugh"
    for ex, w in ((6, 1.0), (29, .82)):
        ey = -6
        if shut:
            p.line([(ex - 7 * w, ey + 1), (ex, ey + (-4 if mood == "laugh" else 3)), (ex + 7 * w, ey + 1)], 3, amp=.4, double=False, smooth=True)
        else:
            p.shape(oval(ex, ey, 7.5 * w, 9 * eye, n=14), "#fbf7ec", 2.2, amp=.4, dx=0, dy=0)
            p.block(oval(ex + 2.6 * w + look[0] * 3, ey + 1 + look[1] * 4, 3.4, 4.2 * min(1, eye + .2), n=10), INK, 0, 0)
            if eye < .8:
                p.line([(ex - 9 * w, ey - 7 * eye), (ex + 9 * w, ey - 7 * eye)], 3.4, amp=.4, double=False)
    p.line([(1, -22 + b1), (15, -21 + b0)], 5, o["hairc"], amp=.6, double=False)
    p.line([(24, -21 + b0), (37, -22 + b1)], 4.6, o["hairc"], amp=.6, double=False)
    p.block([(17, -8), (18 + nose, 10), (17, 16)], mix(skin, "#c8805e", .3), 0, 1)
    p.line([(18, -10), (19 + nose * .8, 6), (18 + nose, 12), (14, 16)], 3.4, amp=.6, double=False, smooth=True)
    mx, my = 16, 29
    if o.get("beard"):
        ln = 62 if o.get("longbeard") else 26
        p.shape([(-22, 14), (-12, 24), (14, 20), (36, 16), (32, 42), (14, 44 + ln), (-12, 40 + ln * .4)], o["beard"], 3.2, smooth=True, amp=2.4)
    if o.get("stache"):
        p.shape([(-4, 24), (16, 18), (38, 24), (30, 28), (16, 24), (4, 29)], o["hairc"], 2.4, smooth=True)
        my = 33
    op = 0
    if talk:
        op = max(0, math.sin(t * 17) * .6 + math.sin(t * 9.7 + 1) * .6) * 9
    if mood == "laugh":
        op = 8 + 3 * math.sin(t * 13)
    if mood == "shock":
        op = max(op, 7)
    if op > 1.5:
        p.shape([(mx - 10, my - mc * .3), (mx, my - 2), (mx + 11, my - mc * .3), (mx + 6, my + op), (mx - 5, my + op)], "#6b2f2a", 2.6, smooth=True, amp=.5, dx=0, dy=0)
    else:
        p.line([(mx - 11, my - mc * .45), (mx, my + mc * .3), (mx + 12, my - mc * .45)], 3.2, amp=.5, double=False, smooth=True)
    _hair(p, o, True)
    if o.get("glasses"):
        for ex in (6, 30):
            p.line(oval(ex, -5, 12, 11, n=16), 2.4, closed=True, amp=.5, double=False)
    _hat(p, o, seed)


def _body(p, o, sway):
    k, col, tr, f = o["kind"], o["coat"], o.get("trim", INK), o.get("fat", 0)
    sh, hp = -312, -178
    if k == "tail":
        p.shape([(-30, sh + 4), (-38, -190), (-62, -84 + sway), (-34, -76 + sway), (-6, -170)], col, 3.8)
        p.shape([(-34, sh), (4, sh - 6), (34, sh + 2), (40 + f, -232), (32 + f, hp), (-32, hp), (-40, -236)], "#efe5cc" if o.get("hat") != "cap" else "#d9c39a", 3.8, smooth=True)
        p.shape([(-36, sh), (6, sh - 4), (10, -240), (-2, hp - 2), (-34, hp), (-42, -240)], col, 3.8, dx=3)
        p.shape([(28, sh), (42, sh + 26), (42 + f, -240), (36 + f, -206), (32, -250)], col, 3.4)
        for i in range(4):
            p.block(oval(2, sh + 30 + i * 22, 3.4, 3.4, n=8), tr, 0, 0)
        if o.get("sash"):
            p.shape([(-36, hp - 18), (34 + f, hp - 14), (34 + f, hp + 3), (-34, hp + 4)], o["sash"], 3)
    elif k in ("great", "robe"):
        lo = -62 if k == "great" else -8
        p.shape([(-34, sh), (6, sh - 6), (36, sh + 2), (44 + f, -220), (52 + f, lo + sway * .4), (-58 + sway, lo + 4), (-44, -216)], col, 4)
        p.line([(12, sh), (14 + f * .6, -200), (10 + sway * .5, lo)], 3)
        if k == "great":
            p.shape([(4, sh - 2), (24, sh - 2), (17, -262)], o.get("under", mix(col, INK, .35)), 2.6)
            for i in range(4):
                p.line(oval(24, -248 + i * 30, 3.5, 3.5, n=8), 2.4, closed=True, amp=.3, double=False)
        if o.get("fur"):
            p.shape([(-40, sh + 2), (0, sh - 14), (42, sh + 2), (54, -262), (20, -250), (-10, -252), (-54, -258)], "#f5efe0", 3.6, smooth=True, amp=3)
            for x, y in ((-34, -280), (-14, -270), (14, -268), (36, -282)):
                p.line([(x, y), (x + 2, y + 9)], 3.4, double=False)
        if o.get("stole"):
            p.shape([(-14, sh), (0, sh - 2), (6, -120), (-12, -120)], o["stole"], 3)
        if o.get("rope"):
            p.line([(-46, -212), (50, -206)], 6, "#8a6a44")
    elif k == "dress":
        p.shape([(-26, sh + 2), (4, sh - 2), (28, sh + 4), (30, -262), (-28, -262)], col, 3.6)
        p.shape([(-28, -264), (30, -264), (56, -6), (-64 + sway, -4)], col, 3.8)
        p.line([(-28, -262), (30, -262)], 6, tr)
        for x in (-20, 6, 28):
            p.line([(x * .4, -240), (x * 1.2, -40)], 2, a=.6, double=False)
        if o.get("apron"):
            p.shape([(-12, -258), (28, -258), (40, -60), (-14, -58)], "#efe5cc", 3)
    elif k == "hoodie":
        p.shape([(-36, sh), (6, sh - 6), (36, sh + 2), (44, -230), (38, hp + 10), (-38, hp + 10), (-44, -230)], col, 3.8, smooth=True)
        p.shape([(-30, sh + 8), (0, sh - 14), (32, sh + 8), (4, sh + 24)], tr, 3.2, smooth=True)
        p.line([(-14, -222), (30, -222), (34, -196)], 2.8)
    elif k == "plate":
        world.plate_body(p, o, sway, sh, hp)
    if o.get("studs"):
        for i in range(18):
            p.block(oval(-26 + (i % 3) * 13 + (i % 2) * 30, -286 + i // 3 * 38, 4, 4, n=8), o["studs"], 0, 0)
    if o.get("belts"):
        for a, b in (((-34, sh + 6), (32, -196)), ((32, sh + 6), (-32, -196))):
            p.line([a, b], 9, "#f1ead8", double=False)
            p.line([a, b], 2.2, double=False)
    if o.get("star"):
        p.shape([(x * (1 if i % 2 else .45) - 18, y * (1 if i % 2 else .45) - 262) for i, (x, y) in enumerate(oval(0, 0, 12, 12, n=12))], GOLD, 1.8, dx=0, dy=0)
    if o.get("collar"):
        p.shape([(-18, sh - 16), (20, sh - 16), (24, sh + 4), (-20, sh + 6)], o["collar"], 3)
    if o.get("scarf"):
        p.shape([(-24, sh - 14), (26, sh - 12), (30, sh + 10), (-24, sh + 12)], o["scarf"], 3.2, smooth=True)
        p.shape([(-20, sh + 4), (-34, -248 + sway), (-18, -244 + sway), (-6, sh + 8)], o["scarf"], 3)


def person(c, who, x, y, s=1.0, face=1, t=0.0, arms="down", legs="stand", mood="calm", talk=False, tilt=0.0,
           look=(0, 0), seed=0, speed=1.0, arms2=None, k=0.0, prop=None, boil=True, lean=0.0):
    """arms2/k: 동작 전환. k 가 0→1 이면 arms 에서 arms2 로 움직인다."""
    o = WHO[who]
    t = math.floor(t * 12) / 12                 # 두 프레임에 한 장
    s = s * o.get("size", 1)
    c.save()
    c.translate(x, y)
    c.scale(s * face, s)
    p = Pen(c, seed * 31 + (int(t * 6) % 3 if boil else 0), u=max(.55, s))
    ph = t * TAU * .85 * speed
    walk, sit = legs == "walk", legs == "sit"
    bob = abs(math.cos(ph)) * 6 if walk else 0
    breath = math.sin(t * 1.9 + seed) * 1.6
    col, boot = o["legs"], "#33302f"
    far = mix(col, INK, .22)
    if o["kind"] not in ("robe", "dress"):
        for i, (hx, u) in enumerate(((-6, .5), (8, 0))):
            up = 0
            if walk:
                q = (ph / TAU + u) % 1
                if q < .5:
                    fx, a = 48 * (1 - 4 * q), 0
                else:
                    q = (q - .5) * 2
                    e = q * q * (3 - 2 * q)
                    fx, up = 48 * (2 * e - 1), 26 * math.sin(math.pi * q)
            elif sit:
                fx = 92 + i * 14
            else:
                fx = -16 + i * 34
            hip = (hx, -176 - bob + (0 if not sit else 92))
            kc = far if i == 0 else col
            ln = (92, 86) if sit else (88, 88) if walk else (82, 82)
            bx, by, _ = _limb(p, hip, (fx, -14 - up), *ln, -1, 19, 12, kc)
            if o.get("boots") or o.get("gaiter"):
                bc = boot if o.get("boots") else "#4a4643"
                kx, ky = lerp(bx, hip[0], .42) + (7 if not sit else 22), lerp(by, hip[1], .42)
                p.shape([(bx - 12, by), (kx - 17, ky), (kx + 15, ky), (bx + 13, by)], bc, 3.4)
            p.shape([(bx - 14, by + 13), (bx - 13, by - 6), (bx + 11, by - 7), (bx + 34, by + 5), (bx + 35, by + 14)], boot, 3.2, amp=.7)
    c.save()
    c.translate(0, -bob + (92 if sit else 0))
    if lean:
        c.translate(0, -178)
        c.rotate(lean)
        c.translate(0, 178)
    sh = -298 + breath * .5
    near, off = ARMS[arms]
    side = lambda h: 1 if h[1] <= 0 or (h[0] >= 28 and h[1] <= 80) else -1      # 앞으로 뻗으면 팔꿈치가 아래로
    obend = side(off)
    if arms2:
        n2, o2 = ARMS[arms2]
        e = k * k * (3 - 2 * k)
        near = tuple(lerp(a, b, e) for a, b in zip(near, n2))
        off = tuple(lerp(a, b, e) for a, b in zip(off, o2))
        obend = lerp(obend, side(o2), e)
    cur = arms2 if arms2 and k > .5 else arms
    if walk and cur in ("down", "gun", "stick"):
        sw = math.cos(ph) * 34
        near = (near[0] - sw, near[1] - 6)
        if cur == "down":
            off = (off[0] + sw, off[1] - 6)
    wob = (math.sin(t * 2.6 + seed) * 3, math.sin(t * 3.4 + seed) * 4) if cur in ("point", "up", "both", "shrug", "give", "crown") else (0, 0)
    off = (off[0] + wob[0], off[1] + wob[1])
    slv = world.STEEL if o["kind"] == "plate" else o["coat"]
    skin = o.get("skin", SKIN)

    def arm(root, h, c0, bend, pt=False):
        bx, by, a = _limb(p, root, (root[0] + h[0], root[1] + h[1]), 68, 66, bend, 15, 11, c0)
        q = (bx + math.cos(a) * -8, by + math.sin(a) * -8)
        nx, ny = -math.sin(a) * 13, math.cos(a) * 13
        if o.get("trim") and o["kind"] != "hoodie":
            p.shape([(q[0] - nx - 8 * math.cos(a), q[1] - ny - 8 * math.sin(a)), (q[0] + nx - 8 * math.cos(a), q[1] + ny - 8 * math.sin(a)),
                     (q[0] + nx + 8 * math.cos(a), q[1] + ny + 8 * math.sin(a)), (q[0] - nx + 8 * math.cos(a), q[1] - ny + 8 * math.sin(a))], o["trim"], 2.6, amp=.6)
        _hand(p, bx, by, a, skin, pt)
        return bx, by

    behind = cur == "back"
    if behind:
        arm((-26, sh), near, mix(slv, INK, .12), 1)
    else:
        fh = arm((26, sh), off, mix(slv, INK, .16), obend, cur == "point")
        if prop:
            prop(p, *fh)
    _body(p, o, math.sin(t * 2.1 + seed) * 4 + (math.cos(ph) * 8 if walk else 0))
    if o["hair"] != "none":
        p.shape([(-13, -338), (14, -338), (16, -310), (-14, -308)], skin, 3, amp=.6)
    if o.get("collar"):
        p.shape([(-18, -330), (20, -330), (24, -308), (-20, -306)], o["collar"], 3)
    if o.get("scarf"):
        p.shape([(-26, -330), (28, -328), (30, -302), (-26, -300)], o["scarf"], 3.2, smooth=True)
    raised = not behind and near[1] < -20
    if raised:                                  # 든 팔이 얼굴을 가리지 않게 머리보다 먼저
        arm((-22, sh + 2), near, slv, 1)
    c.save()
    c.translate(2, -372 + breath)
    c.rotate(tilt + math.sin(t * .9 + seed * 2) * 1.6)
    h = o.get("head", 1.0) * 1.12
    c.scale(h, h)
    _head(p, o, mood, t, talk, look, seed)
    c.restore()
    if not behind and not raised:
        arm((-22, sh + 2), near, slv, 1)
    if o.get("epaul") or o.get("trim") == GOLD and o["kind"] == "tail":
        for ex in (-32, 34):
            p.shape(oval(ex, sh - 8, 17, 8, n=12), GOLD, 2.6)
            p.hatch(ex - 14, sh - 4, ex + 14, sh + 8, 6, 2, 0, GOLD, 1)
    c.restore()
    c.restore()


@lru_cache(512)
def _sprite(who, frame, s, face, arms, legs, mood, seed, speed, gun):
    w, h = int(330 * s) + 40, int(640 * s) + 40
    surf = skia.Surface(w, h)
    c = surf.getCanvas()
    c.clear(0)
    person(c, who, w / 2, h - 24, s, face, frame / 12, arms, legs, mood, seed=seed, speed=speed, prop=musket if gun else None)
    return surf.makeImageSnapshot(), w, h


def crowd(c, who, x, y, s, t, face=1, arms="down", legs="stand", mood="calm", seed=0, speed=1.0, gun=False):
    """여러 명을 싸게 그리기 위한 캐시 인형. 한 걸음 주기를 14장으로 돌려 쓴다."""
    n = max(1, round(12 / (.85 * speed)))
    fr = int(t * 12 + seed * 5) % n if legs == "walk" else int(t * 6) % 3 * 2 + 1
    img, w, h = _sprite(who, fr, round(s, 2), face, arms, legs, mood, seed % 3, speed, gun)
    c.drawImage(img, x - w / 2, y - h + 24)


# ---- 손에 드는 것 (p, 손 x, 손 y)
def musket(p, x, y):
    p.line([(x - 14, y + 96), (x + 2, y - 20), (x + 26, y - 190)], 9, "#7a5638", double=False)
    p.line([(x - 14, y + 96), (x + 2, y - 20), (x + 26, y - 190)], 2.4)
    p.line([(x + 26, y - 190), (x + 34, y - 250)], 4.4, "#6c7078", double=False)


def scope(p, x, y):
    p.shape([(x - 26, y - 12), (x + 56, y - 26), (x + 60, y - 6), (x - 24, y + 4)], "#b58a42", 3.4)
    p.line([(x + 14, y - 20), (x + 18, y)], 3)


def book(p, x, y):
    p.shape([(x - 34, y - 34), (x + 2, y - 24), (x + 40, y - 40), (x + 42, y + 8), (x + 2, y + 22), (x - 32, y + 12)], "#f3ead2", 3.4)
    p.line([(x + 2, y - 24), (x + 2, y + 22)], 3)
    p.block([(x - 36, y + 12), (x + 2, y + 24), (x + 44, y + 8), (x + 44, y + 15), (x + 2, y + 32), (x - 36, y + 19)], RED, 0, 0)


def paper_(p, x, y):
    p.shape([(x - 16, y - 58), (x + 40, y - 52), (x + 36, y + 14), (x - 18, y + 8)], "#f5edd8", 3)
    for i in range(4):
        p.line([(x - 6, y - 44 + i * 12), (x + 28, y - 40 + i * 12)], 2, a=.7, double=False)


def crown(p, x, y):
    p.shape([(x - 60, y - 2), (x - 64, y - 46), (x - 40, y - 26), (x - 22, y - 56), (x - 4, y - 26), (x + 20, y - 46), (x + 14, y - 2)], GOLD, 3.6)
    for q in (-48, -22, 4):
        p.block(oval(x + q, y - 12, 5, 5, n=8), RED, 0, 0)


def stick(p, x, y):
    p.line([(x - 8, y - 40), (x + 14, y + 172)], 8, "#6f5138", double=False)
    p.line([(x - 8, y - 40), (x + 14, y + 172)], 2.2)


def flagpole(p, x, y):
    p.line([(x - 6, y + 110), (x + 8, y - 230)], 7, "#7a5638")
    for i, col in enumerate((BLUE, WHITE, RED)):
        a, b = x + 8 + i * 44, x + 8 + (i + 1) * 44
        w = lambda q: math.sin(q * .03 + p.seed * 1.7) * 10
        p.shape([(a, y - 230 + w(a)), (b, y - 230 + w(b)), (b, y - 140 + w(b)), (a, y - 140 + w(a))], col, 3)


def phone(p, x, y):
    p.shape([(x - 4, y - 34), (x + 22, y - 30), (x + 18, y + 12), (x - 8, y + 8)], "#2f3440", 3)
