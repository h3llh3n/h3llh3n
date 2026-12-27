"""중동, 아시아, 북미, 유럽 편에 나오는 인물, 모자, 갑옷, 소품. people.py 가 불러 쓴다."""
import math

from .ink import INK, mix, oval

BLUE, RED, WHITE, GOLD, GREY = "#34507e", "#b8453a", "#f1ead8", "#d8a843", "#8f8c84"
STEEL, BUFF, HANJI = "#a9b0b4", "#e0c48e", "#f3ecd9"

WHO = {
    # 중동
    "saladin": dict(kind="robe", coat="#c79a3f", trim="#7a4a2a", legs=WHITE, hair="side", hairc="#3a2d26", hat="turban", hatc=WHITE, nose=18, beard="#3a2d26", stole="#8a4a3a"),
    "saladin_old": dict(kind="robe", coat="#8a7a5a", trim="#5a4632", legs=WHITE, hair="side", hairc="#8b857b", hat="turban", hatc=WHITE, nose=18, beard="#a8a298"),
    "yusuf": dict(kind="robe", coat="#6f9a94", trim="#466a66", legs=WHITE, hair="short", hairc="#2f2622", hat="turban", hatc="#e6d3a2", nose=14, size=.9),
    "emir": dict(kind="robe", coat="#4f7a70", trim=GOLD, legs=WHITE, hair="side", hairc="#2f2622", hat="turban", hatc="#d9b45a", nose=21, beard="#2f2622"),
    "ayyubid": dict(kind="great", coat="#d0a24a", under="#6d6a64", trim="#7a4a2a", legs="#7a5a42", boots=True, hair="side", hairc="#2f2622", hat="spike", nose=17, beard="#2f2622", rope=True),
    "guy": dict(kind="plate", coat="#efe6d0", cross=GOLD, trim=GREY, legs=GREY, boots=True, hair="long", hairc="#a87a44", hat="crown", nose=15),
    "raynald": dict(kind="plate", coat="#8a3f3a", trim=GREY, legs=GREY, boots=True, hair="side", hairc="#8b857b", nose=23, beard="#8b857b"),
    "crusader": dict(kind="plate", coat=WHITE, cross=RED, trim=GREY, legs=GREY, boots=True, hair="side", hairc="#8a6a44", hat="nasal", nose=17),
    "balian": dict(kind="plate", coat="#5c7ba6", cross=WHITE, trim=GREY, legs=GREY, boots=True, hair="side", hairc="#5a4232", nose=19, beard="#5a4232"),
    "richard": dict(kind="plate", coat="#b8453a", cross=GOLD, trim=GREY, legs=GREY, boots=True, hair="long", hairc="#b5683a", hat="crown", nose=16, beard="#b5683a", size=1.06),
    "towns": dict(kind="dress", coat="#9a7f9a", trim=INK, legs=WHITE, hair="side", hairc="#5a4232", hat="veil", hatc="#e9dcc0", nose=13, size=.93),
    "townm": dict(kind="great", coat="#8f7a55", legs="#6f6152", boots=True, hair="side", hairc="#8b857b", nose=20, beard="#a8a298", rope=True, size=.96),
    # 조선
    "yi": dict(kind="great", coat="#9c3b35", under="#d8a843", trim=GOLD, legs="#4a4643", boots=True, studs=GOLD, hair="side", hairc="#2f2622", hat="yihelm", nose=13, beard="#3a302b", scarf="#3f5f7a"),
    "yi_plain": dict(kind="robe", coat=HANJI, trim="#8a8478", legs=WHITE, hair="topknot", hairc="#4a423d", nose=13, beard="#5a514b", sash="#6d6a64"),
    "yi_young": dict(kind="great", coat="#4f6f8a", under=HANJI, trim=HANJI, legs=WHITE, boots=True, hair="topknot", hairc="#2f2622", nose=13, rope=True),
    "captain": dict(kind="great", coat="#3f5f7a", under="#d8a843", trim=GOLD, legs="#4a4643", boots=True, studs="#d9d2c0", hair="side", hairc="#2f2622", hat="yihelm", nose=16, beard="#2f2622"),
    "sailor": dict(kind="great", coat="#e6dcc4", under="#3f5f7a", trim="#3f5f7a", legs=WHITE, hair="side", hairc="#2f2622", hat="jeonrip", nose=15, rope=True),
    "seonjo": dict(kind="robe", coat="#a8332f", trim=GOLD, legs=WHITE, hair="side", hairc="#2f2622", hat="ikseon", nose=13, beard="#2f2622", star=True),
    "official": dict(kind="robe", coat="#4a6a5a", trim="#2f2c2b", legs=WHITE, hair="side", hairc="#2f2622", hat="samo", nose=17, beard="#4a423d", star=True),
    "mother": dict(kind="dress", coat="#d9cfb8", trim="#7a8f94", legs=WHITE, hair="bun", hairc="#c9c4ba", nose=11, size=.88),
    "folk": dict(kind="great", coat=HANJI, under="#cfc4a8", trim="#cfc4a8", legs=WHITE, hair="topknot", hairc="#2f2622", nose=15, rope=True),
    "folkw": dict(kind="dress", coat="#8fa27a", trim=HANJI, legs=WHITE, hair="bun", hairc="#2f2622", nose=11, apron=True, size=.92),
    "wako": dict(kind="great", coat="#4a4a5c", under="#8a3f3a", trim="#8a3f3a", legs="#3a3a44", hair="side", hairc="#2f2622", hat="jingasa", nose=15),
    # 북미
    "washington": dict(kind="tail", coat="#34507e", trim=BUFF, legs=BUFF, boots=True, hair="side", hairc="#cfc8b8", hat="tricorne", nose=20, collar=BUFF, epaul=True, size=1.1),
    "washington_bare": dict(kind="tail", coat="#34507e", trim=BUFF, legs=BUFF, boots=True, hair="queue", hairc="#d9d3c6", nose=20, collar=BUFF, epaul=True, size=1.1),
    "washington_specs": dict(kind="tail", coat="#34507e", trim=BUFF, legs=BUFF, boots=True, hair="queue", hairc="#d9d3c6", nose=20, collar=BUFF, epaul=True, glasses=True, size=1.1),
    "washington_civil": dict(kind="tail", coat="#6b5a48", trim="#4a3d32", legs="#e6dcc4", boots=True, hair="queue", hairc="#e4e0d6", nose=20, size=1.1),
    "george": dict(kind="tail", coat="#8a6a44", trim=INK, legs="#e6dcc4", boots=True, hair="queue", hairc="#8a5a36", nose=17, size=1.02),
    "continental": dict(kind="tail", coat="#4a6490", trim=RED, legs="#e6dcc4", gaiter=True, hair="side", hairc="#5a4232", hat="tricorne", nose=17, belts=True),
    "barefoot": dict(kind="great", coat="#85796a", legs="#8a7f70", hair="side", hairc="#5a4232", hat="tricorne", nose=17, scarf="#94604f", beard="#6b5a4c"),
    "officer": dict(kind="tail", coat="#3d4c70", trim=GOLD, legs=WHITE, boots=True, hair="queue", hairc="#8a7a66", nose=18, epaul=True),
    "redcoat": dict(kind="tail", coat="#b8453a", trim=WHITE, legs=WHITE, gaiter=True, hair="side", hairc="#e4e0d6", hat="tricorne", nose=21, belts=True),
    "delegate": dict(kind="tail", coat="#7a5a4a", trim=INK, legs="#cfc8b6", hair="queue", hairc="#d9d3c6", nose=22, fat=9),
    "delegate2": dict(kind="tail", coat="#5f7a6a", trim=INK, legs="#cfc8b6", hair="queue", hairc="#8a6a44", nose=16),
    "martha": dict(kind="dress", coat="#b9a0a8", trim=WHITE, legs=WHITE, hair="bun", hairc="#d9d3c6", hat="veil", hatc=WHITE, nose=12, size=.88),
    "worker": dict(kind="great", coat="#a89878", under="#6d6455", legs="#6f6152", hair="short", hairc="#2a2320", skin="#8a5f45", nose=13),
    "workerw": dict(kind="dress", coat="#7f8a94", trim=INK, legs=WHITE, hair="bun", hairc="#2a2320", hat="veil", hatc="#d9b98a", skin="#8a5f45", nose=11, apron=True, size=.93),
    "george3": dict(kind="robe", coat="#8a3f4a", trim=GOLD, legs=WHITE, hair="queue", hairc="#efeae0", nose=16, fat=14, fur=True, star=True),
    # 유럽(중세)
    "joan_girl": dict(kind="dress", coat="#a8574a", trim="#5a3a2a", legs=WHITE, hair="long", hairc="#3a2a22", nose=11, apron=True, size=.9),
    "joan": dict(kind="plate", coat=None, trim=GREY, legs=STEEL, boots=False, hair="bob", hairc="#3a2a22", nose=11, size=.93),
    "joan_travel": dict(kind="tail", coat="#5a5f58", trim="#3a3a38", legs="#4a4643", boots=True, hair="bob", hairc="#3a2a22", nose=11, size=.93, hat="hood", hatc="#5a5f58"),
    "joan_prison": dict(kind="great", coat="#8f8878", under="#5a5348", legs="#6b6459", boots=True, hair="bob", hairc="#3a2a22", nose=11, size=.92),
    "dauphin": dict(kind="robe", coat="#3f5a94", trim=GOLD, legs=WHITE, hair="side", hairc="#6b4a34", hat="chaperon", hatc="#8a3f3a", nose=24, size=.98),
    "charles7": dict(kind="robe", coat="#3f5a94", trim=GOLD, legs=WHITE, hair="side", hairc="#6b4a34", hat="crown", nose=24, fur=True, size=.98),
    "courtier": dict(kind="robe", coat="#7a5a7a", trim=GOLD, legs=WHITE, hair="side", hairc="#8a5a36", hat="chaperon", hatc="#4f7058", nose=19),
    "courtier2": dict(kind="robe", coat="#c08a4a", trim="#5a3a2a", legs=WHITE, hair="side", hairc="#3a2d26", hat="chaperon", hatc="#34507e", nose=22, fat=10),
    "knight": dict(kind="plate", coat="#3f5a94", trim=GREY, legs=STEEL, hair="side", hairc="#5a4232", nose=18, stache=True),
    "manatarms": dict(kind="plate", coat="#6f7f9a", trim=GREY, legs=GREY, boots=True, hair="side", hairc="#5a4232", hat="kettle", nose=18),
    "english": dict(kind="plate", coat=WHITE, cross=RED, trim=GREY, legs=GREY, boots=True, hair="side", hairc="#a87a44", hat="kettle", nose=20),
    "bishop": dict(kind="robe", coat="#7a2f45", trim=GOLD, legs=WHITE, hair="side", hairc="#8b857b", hat="mitre", nose=24, stole=GOLD),
    "judge": dict(kind="robe", coat="#3a3638", trim=INK, legs=INK, hair="side", hairc="#8b857b", hat="skull", nose=23),
    "clerk": dict(kind="robe", coat="#6a5a48", trim=INK, legs=INK, hair="side", hairc="#5a4232", nose=17),
    "villager": dict(kind="great", coat="#8a7a55", legs="#6f6152", boots=True, hair="side", hairc="#5a4232", hat="hood", hatc="#5f6f55", nose=20, rope=True),
    "villagew": dict(kind="dress", coat="#6f8294", trim=INK, legs=WHITE, hair="side", hairc="#5a4232", hat="veil", hatc=WHITE, nose=13, apron=True, size=.93),
}


def hat(p, o):
    k, col = o["hat"], o.get("hatc", WHITE)
    if k == "turban":
        p.shape([(-52, -4), (-58, -34), (-34, -66), (4, -76), (42, -62), (56, -32), (48, -10), (6, -26)], col, 3.8, smooth=True)
        for a, b, d in ((-50, -16, 46), (-44, -36, 50), (-26, -56, 44)):
            p.line([(a, b), (a + d * .8, b - 20), (a + d * 1.9, b - 4)], 2.4, smooth=True, double=False)
        p.shape(oval(8, -76, 10, 8), RED, 2.4)
    elif k == "spike":
        p.shape([(-46, -14), (-42, -50), (-16, -78), (4, -112), (20, -78), (44, -50), (46, -14), (0, -26)], STEEL, 3.8, dx=3)
        p.line([(-46, -20), (0, -32), (46, -20)], 5, GOLD, smooth=True)
        p.shape([(-46, -14), (-54, 34), (-28, 40), (-26, -6)], "#8b9094", 3)
    elif k == "nasal":
        p.shape([(-46, -10), (-42, -52), (2, -84), (42, -52), (46, -10), (0, -24)], STEEL, 3.8, dx=3)
        p.shape([(18, -28), (28, -28), (30, 8), (22, 10)], STEEL, 2.8, dx=1)
        p.shape([(-46, -10), (-52, 40), (-24, 46), (-26, -4)], "#8b9094", 3)
    elif k == "kettle":
        p.shape([(-40, -26), (-34, -58), (2, -76), (38, -56), (42, -26)], STEEL, 3.6)
        p.shape([(-66, -14), (-40, -34), (42, -34), (72, -12), (30, -22), (-30, -22)], mix(STEEL, INK, .15), 3.4)
    elif k == "crown":
        p.shape([(-42, -26), (-48, -64), (-26, -46), (-12, -74), (4, -48), (22, -74), (32, -46), (50, -62), (44, -24), (0, -34)], GOLD, 3.4)
    elif k == "tricorne":
        p.shape([(-36, -34), (-30, -70), (6, -80), (38, -66), (42, -34)], "#33302f", 3.6, smooth=True)
        p.shape([(-78, -34), (-44, -56), (-12, -36), (30, -30), (62, -52), (82, -26), (30, -14), (-36, -14)], "#2b2827", 3.8, smooth=True)
        p.line([(-74, -34), (-42, -50), (-10, -31), (30, -25), (60, -45)], 2.2, "#d9c9a0", smooth=True, double=False)
        p.block(oval(-30, -44, 8, 8, n=12), "#2f2c2b", 0, 0)
    elif k == "jeonrip":
        p.shape([(-34, -34), (-28, -78), (4, -90), (34, -76), (38, -34)], "#3a3432", 3.6, smooth=True)
        p.shape(oval(2, -30, 84, 15), "#2f2a29", 3.6)
        p.shape([(4, -90), (-14, -112), (-36, -100), (-14, -96)], RED, 2.6, smooth=True)
    elif k == "yihelm":
        p.shape([(-46, -12), (-44, -52), (-14, -86), (16, -86), (44, -52), (46, -14), (0, -26)], "#4a4648", 3.8, smooth=True)
        p.line([(0, -26), (2, -86)], 5, GOLD, double=False)
        p.shape([(-50, -14), (0, -30), (62, -14), (50, -6), (0, -20), (-46, -4)], GOLD, 3)
        p.line([(1, -86), (2, -124)], 5, GOLD, double=False)
        p.shape([(2, -124), (-16, -100), (-20, -78), (0, -92), (22, -78), (20, -102)], RED, 3, smooth=True, amp=3)
        p.shape([(-48, -6), (-60, 42), (-30, 48), (-28, 0)], "#7a2f2b", 3.2)
        for i in range(3):
            p.block(oval(-44, 8 + i * 13, 3, 3, n=8), GOLD, 0, 0)
    elif k == "ikseon":
        p.shape([(-42, -16), (-46, -50), (-10, -64), (40, -50), (44, -20), (0, -30)], "#2f2a2c", 3.6, smooth=True)
        p.shape([(-40, -40), (-38, -92), (-12, -96), (6, -56)], "#3a3437", 3.4, smooth=True)
        p.shape([(-44, -58), (-64, -104), (-46, -108), (-30, -66)], "#2f2a2c", 3, smooth=True)
    elif k == "samo":
        p.shape([(-42, -16), (-46, -52), (-8, -64), (40, -48), (44, -20), (0, -30)], "#2b2829", 3.6, smooth=True)
        p.shape([(-40, -46), (-34, -86), (0, -88), (12, -54)], "#33302f", 3.4, smooth=True)
        for s in (-1, 1):
            p.shape(oval(-20 + s * 62, -30, 34, 9, rot=s * .12), "#2b2829", 2.8)
    elif k == "jingasa":
        p.shape([(-78, -14), (0, -78), (80, -12), (0, -24)], "#4a4038", 3.8)
        p.line([(-40, -40), (4, -26), (44, -40)], 2.2, double=False)
        p.block(oval(6, -46, 9, 9, n=12), GOLD, 0, 0)
    elif k == "mitre":
        p.shape([(-40, -24), (-48, -70), (2, -138), (50, -70), (42, -24), (0, -34)], WHITE, 3.8)
        p.line([(2, -134), (2, -36)], 7, GOLD, double=False)
        p.line([(-42, -46), (0, -56), (44, -46)], 7, GOLD, double=False)
    elif k == "veil":
        p.shape([(-30, 40), (-60, 44), (-58, -20), (-34, -60), (8, -66), (44, -40), (42, -24), (0, -42), (-26, -16)], col, 3.6, smooth=True)
    elif k == "hood":
        p.shape([(-34, 44), (-60, 36), (-62, -14), (-44, -56), (4, -70), (46, -44), (46, -22), (4, -44), (-24, -18), (-26, 24)], col, 3.8, smooth=True)
    elif k == "chaperon":
        p.shape([(-56, -14), (-60, -44), (-20, -60), (34, -56), (56, -32), (48, -14), (0, -26)], col, 3.8, smooth=True)
        p.shape([(-30, -54), (-20, -92), (16, -88), (44, -62), (10, -56)], mix(col, INK, .18), 3.4, smooth=True)
        p.shape([(-50, -26), (-76, 20), (-60, 66), (-46, 30)], mix(col, INK, .18), 3.2, smooth=True)


def queue_hair(p, col, front):
    """18세기식으로 뒤로 묶은 머리."""
    if not front:
        p.shape([(-40, -10), (-64, 16), (-60, 60), (-46, 62), (-38, 18)], col, 3.4, smooth=True)
        p.shape([(-62, 18), (-44, 14), (-42, 26), (-62, 30)], INK, 2.4)
        return
    p.shape([(-40, 14), (-50, -14), (-36, -50), (4, -58), (38, -42), (18, -40), (-12, -34), (-26, -10)], col, 3.4, smooth=True)
    for y in (4, 18):
        p.shape(oval(-34, y, 13, 8), col, 2.8)


def plate_body(p, o, sway, sh, hp):
    """사슬 갑옷이나 판금 갑옷 위에 겉옷."""
    col = o["coat"]
    p.shape([(-34, sh), (6, sh - 6), (36, sh + 2), (42, -240), (44, hp + 22), (-44, hp + 22), (-42, -240)], STEEL, 4)
    if col:
        p.shape([(-26, sh + 2), (6, sh - 2), (28, sh + 4), (34, -200), (46 + sway * .3, -92), (-50 + sway, -90), (-36, -200)], col, 3.8)
        p.line([(-38, -196), (38, -192)], 7, "#6b4a34", double=False)
        if o.get("cross"):
            p.block([(-5, -290), (9, -290), (9, -216), (-5, -216)], o["cross"], 0, 0)
            p.block([(-22, -268), (26, -268), (26, -254), (-22, -254)], o["cross"], 0, 0)
    else:
        p.line([(4, sh), (8, -236)], 2.6)
        for y in (-244, -222, -202):
            p.line([(-40, y), (4, y + 9), (42, y)], 2.6, smooth=True)
        p.shape([(-44, hp + 16), (0, hp + 4), (46, hp + 16), (40, hp + 62), (6, hp + 40), (-40, hp + 62)], STEEL, 3.4)
        p.line([(-28, sh + 24), (-30, -246)], 5, "#dfe5e6", double=False)
    for x in (-34, 36):
        p.shape(oval(x, sh + 6, 20, 17), STEEL, 3.2)


# ---- 손에 드는 것
def sword(p, x, y):
    p.shape([(x + 2, y - 14), (x + 40, y - 168), (x + 52, y - 188), (x + 50, y - 160), (x + 14, y - 10)], "#c9d0d2", 3)
    p.line([(x - 14, y - 20), (x + 28, y - 8)], 6, GOLD, double=False)


def cup(p, x, y):
    p.shape([(x - 4, y - 50), (x + 40, y - 50), (x + 32, y - 14), (x + 4, y - 14)], GOLD, 3)
    p.line([(x + 18, y - 14), (x + 18, y + 4)], 5, GOLD, double=False)
    p.shape(oval(x + 18, y - 50, 22, 6), "#dff0f2", 2.4)


def spear(p, x, y):
    p.line([(x - 6, y + 130), (x + 10, y - 250)], 7, "#7a5638", double=False)
    p.shape([(x + 10, y - 300), (x + 22, y - 256), (x + 10, y - 240), (x - 2, y - 256)], "#c9d0d2", 2.8)


def banner(p, x, y):
    """잔 다르크의 흰 깃발."""
    p.line([(x - 6, y + 150), (x + 8, y - 260)], 7, "#7a5638")
    w = lambda q: math.sin(q * .03 + p.seed * 1.7) * 9
    a, b = x + 8, x + 200
    p.shape([(a, y - 260), (a + 90, y - 258 + w(90)), (b, y - 236 + w(190)), (b - 40, y - 200 + w(160)), (b, y - 160 + w(190)), (a + 90, y - 142 + w(90)), (a, y - 140)], HANJI, 3.6)
    for i in range(3):
        for dx, r in ((-9, 6), (0, 9), (9, 6)):
            p.block(oval(a + 34 + i * 44 + dx, y - 200 + w(40 + i * 44), r * .6, r * 1.5, n=10), GOLD, 0, 0)


def brush(p, x, y):
    p.line([(x + 6, y + 34), (x + 20, y - 54)], 6, "#7a5638", double=False)
    p.line([(x + 5, y + 34), (x + 2, y + 50)], 6, INK, double=False)


def specs(p, x, y):
    for dx in (4, 34):
        p.line(oval(x + dx, y - 20, 13, 12, n=16), 3, closed=True, double=False)
    p.line([(x + 17, y - 22), (x + 21, y - 22)], 3, double=False)


def bow(p, x, y):
    p.line([(x - 10, y - 110), (x + 26, y - 50), (x + 14, y), (x + 26, y + 50), (x - 10, y + 110)], 7, "#7a5638", smooth=True)
    p.line([(x - 10, y - 110), (x - 10, y + 110)], 2, double=False)
