"""중동, 아시아, 북미, 유럽 편 배경. sets.py 와 같은 규칙으로 그리고 sets.SETS 에 합쳐 쓴다."""
import math
import random

import skia

from .ink import INK, TAU, Pen, box, clamp, curve, ease, fill, lerp, mix, oval, path
from .sets import B, CREAM, GOLD, L, R, RED, T, cannon, ground, house, ship, tree, wash


def floor(p, y, col, lines=True):
    p.c.drawRect(skia.Rect(L, y, R, B), fill(col))
    p.line([(L, y), (R, y)], 5)
    for i in range(14 if lines else 0):
        p.line([(i * 180 - 220, B), (i * 135 + 40, y + 2)], 2.2, a=.45, double=False)


def sea(p, y, col="#4f8a98", foam="#d6ece4", n=26):
    p.c.drawRect(skia.Rect(L, y, R, B), fill(col))
    p.line([(L, y), (R, y)], 3)
    p.dry(L, y + 10, R, B, foam, n, .3)


def arch(p, x, y, w, h, col, w0=4.5, point=.12):
    """(x, y) 가 바닥 가운데인 뾰족 아치."""
    a = w / 2
    p.shape(list(curve([(x - a, y), (x - a, y - h * .62), (x - a * .7, y - h * .86), (x, y - h * (1 + point))], n=6))
            + list(curve([(x, y - h * (1 + point)), (x + a * .7, y - h * .86), (x + a, y - h * .62), (x + a, y)], n=6)), col, w0)


def pavilion(p, x, y, w, h, col, stripe=None):
    """천막."""
    p.shape([(x - w / 2, y), (x - w * .46, y - h * .5), (x, y - h), (x + w * .46, y - h * .5), (x + w / 2, y)], col, 4)
    for k in (-.25, .25):
        p.shape([(x + w * k * .3, y - h * .92), (x + w * (k - .08), y - h * .5), (x + w * (k - .1), y), (x + w * (k + .1), y), (x + w * (k + .08), y - h * .5)], stripe or mix(col, INK, .2), 2.4, dx=0, dy=0)
    p.shape([(x - w * .1, y), (x, y - h * .45), (x + w * .1, y)], "#4a3a32", 3)
    p.line([(x, y - h), (x, y - h - 40)], 4)


def wall(p, x0, x1, y, h, col, n=None, towers=()):
    """성벽과 성가퀴."""
    p.shape(box(x0, y - h, x1, y), col, 4.5, dx=8)
    n = n or max(2, int((x1 - x0) / 46))
    for i in range(n):
        a = x0 + (x1 - x0) * i / n
        p.shape(box(a, y - h - 22, a + (x1 - x0) / n * .58, y - h), col, 3, dx=3)
    r = random.Random(int(x0) + 3)
    for _ in range(int((x1 - x0) * h / 5200)):
        a, b = r.uniform(x0 + 10, x1 - 60), r.uniform(y - h + 14, y - 14)
        p.line([(a, b), (a + r.uniform(20, 46), b)], 2, a=.5, double=False)
    for x in towers:
        wall(p, x - 52, x + 52, y + 4, h * 1.5, mix(col, INK, .06), 4)


# ---- 중동
def desert(p):
    wash(p, "#f2d08e", y1=640, streak="#fdeabf")
    p.shape(oval(430, 190, 82, 82), "#f0903c", 3.6)
    ground(p, [(L, 560), (420, 520), (700, 560), (1020, 420), (1120, 380), (1230, 430), (1360, 390), (1480, 540), (R, 520)], "#c99a62")
    p.shape(oval(1700, 610, 230, 20, n=20), "#7fb0b4", 3)
    ground(p, [(L, 690), (600, 660), (1300, 700), (R, 670)], "#d9ad68", n=26)
    ground(p, [(L, 870), (700, 840), (1400, 880), (R, 850)], "#c8924e", n=26)
    r = random.Random(4)
    for _ in range(26):
        x, y = r.uniform(0, 1920), r.uniform(720, 1040)
        p.line([(x, y), (x + r.uniform(-14, 14), y - r.uniform(16, 34))], 2.6, "#8a6a34", double=False)


def tent(p):
    wash(p, "#b5533f", y1=850, streak="#c9705a")
    for i in range(9):
        x = -60 + i * 260
        p.shape([(960 + (x - 960) * .25, T), (960 + (x + 130 - 960) * .25, T), (x + 130, 850), (x, 850)], "#d9a95a", 3.4, dx=0, dy=0)
    p.shape([(740, 850), (800, 330), (960, 250), (1120, 330), (1180, 850)], "#f0d79c", 5)
    ground(p, [(752, 700), (900, 670), (1050, 690), (1172, 680)], "#cfa05c", n=4)
    p.block(box(740, 850, 1180, B), "#8a3f3a", 0, 0)
    for x, d in ((740, -1), (1180, 1)):
        p.shape([(x, 850), (x + d * -60, 330), (x + d * 40, 300), (x + d * 120, 850)], "#a8473e", 4.5)
    floor(p, 850, "#8a3f3a", False)
    for k, col in ((1, GOLD), (.86, "#6a2f35"), (.6, "#c98a4a")):
        p.shape(oval(960, 975, 820 * k, 92 * k, n=40), col, 3.4)
    for x in (330, 1590):
        p.line([(x, T), (x, 300)], 3)
        p.shape([(x - 34, 300), (x + 34, 300), (x + 24, 370), (x, 392), (x - 24, 370)], GOLD, 3.6)
        p.c.drawCircle(x, 345, 150, fill("#ffdc8a", .28, 50))
    p.shape(box(1500, 770, 1800, 850), "#6f4a30", 4.5)
    p.shape(oval(1590, 752, 40, 20), "#b8804a", 3)
    p.shape([(1700, 770), (1690, 716), (1722, 700), (1754, 716), (1744, 770)], "#c9d0d2", 3)


def court(p, sky="#a9cfd8", stone="#e8d4a8"):
    """아치가 늘어선 안뜰: 다마스쿠스, 카이로."""
    wash(p, stone, y1=840, streak=mix(stone, "#ffffff", .4))
    p.c.drawRect(skia.Rect(L, T, R, 170), fill(sky))
    p.shape([(1360, 170), (1360, 90), (1420, 30), (1500, 0), (1580, 30), (1640, 90), (1640, 170)], "#7fa79a", 4, smooth=False)
    p.shape(box(330, T, 410, 170), stone, 4)
    for i in range(26):
        p.shape([(L + i * 85, 170), (L + 42 + i * 85, 134), (L + 85 + i * 85, 170)], stone, 2.8, dx=2)
    p.shape(box(L, 170, R, 210), "#6f9a94", 3.4)
    for i in range(34):
        p.shape([(L + i * 63, 190), (L + 16 + i * 63, 176), (L + 32 + i * 63, 190), (L + 16 + i * 63, 204)], GOLD, 1.8, dx=1, dy=1)
    for i in range(6):
        x = 60 + i * 360
        arch(p, x, 840, 260, 440, "#6d5a52" if i % 2 else "#7a6458", 5)
        for j in range(7):
            a = math.pi * (1.08 + j * .14)
            p.line([(x + math.cos(a) * 134, 540 + math.sin(a) * 190), (x + math.cos(a) * 160, 540 + math.sin(a) * 222)], 7, "#a8574a" if j % 2 else CREAM, double=False)
        p.shape(box(x + 150, 450, x + 210, 840), mix(stone, "#ffffff", .3), 4)
        p.shape(box(x + 138, 430, x + 222, 456), GOLD, 3)
    floor(p, 840, "#cdb487")
    p.shape(oval(960, 900, 210, 34, n=30), "#efe2c4", 4.4)
    p.shape(oval(960, 893, 176, 24, n=30), "#7fb0b4", 3)
    p.line([(960, 893), (956, 840), (930, 868)], 4, "#dff0f2", smooth=True, double=False)


def jerusalem(p, evening=False):
    wash(p, "#e6a878" if evening else "#cfe0d6", y1=700, streak="#f8d8a4" if evening else "#f0f0dc")
    ground(p, [(L, 600), (500, 500), (1000, 470), (1500, 500), (R, 590)], "#c2aa74")
    r = random.Random(9)
    for i in range(30):
        x = 250 + (i % 15) * 98 + r.uniform(-18, 18)
        house(p, x, 560 - (i // 15) * -44 - 30 * math.sin((x - 250) / 1450 * math.pi), r.uniform(70, 110), r.uniform(50, 110), r.choice(["#ecd9ae", "#e0c590", "#d8b984"]), None, (2, 1), i)
        if i % 5 == 1:
            p.shape(oval(x + 40, 470 - 30 * math.sin((x - 250) / 1450 * math.pi), 34, 24, a0=math.pi, a1=TAU), "#d9c79c", 3)
    p.shape(box(930, 430, 1130, 510), "#7fa0a8", 4)
    p.shape(box(965, 392, 1095, 432), "#6f9098", 3.6)
    p.shape([(962, 394), (966, 340), (1000, 300), (1030, 286), (1062, 300), (1094, 340), (1098, 394)], GOLD, 4.4, smooth=False)
    p.line([(1030, 286), (1030, 256)], 4)
    wall(p, 120, 1800, 700, 110, "#dcc290", None, (150, 640, 1290, 1770))
    arch(p, 960, 704, 110, 100, "#4a3a32")
    ground(p, [(L, 720), (600, 700), (1300, 706), (R, 730)], "#b99a5e", n=26)
    ground(p, [(L, 880), (700, 840), (1300, 870), (R, 850)], "#a08350", n=24)
    for x, h in ((90, 210), (1840, 240), (1700, 170)):
        tree(p, x, 800, h, "#7a8456", seed=int(x))


def camp(p, cols=("#d9a95a", "#efe2c4", "#b5533f"), sky="#ecc48a", land="#c8a266"):
    wash(p, sky, y1=660, streak=mix(sky, "#ffffff", .5))
    ground(p, [(L, 600), (500, 560), (1200, 590), (R, 550)], mix(land, "#7a7a5a", .3))
    for i in range(8):
        pavilion(p, 80 + i * 260, 680 + (i % 2) * 30, 230, 200, cols[i % len(cols)])
    ground(p, [(L, 730), (900, 715), (R, 735)], land, n=26)
    pavilion(p, 1600, 850, 520, 440, cols[0], cols[-1])
    ground(p, [(L, 870), (700, 850), (R, 875)], mix(land, INK, .12), n=24)


def jaffa(p):
    wash(p, "#bcd8d6", y1=560, streak="#eaf3e4")
    sea(p, 540)
    for x, y, k in ((260, 600, .7), (620, 650, .9)):
        ship(p, x, y, k)
    ground(p, [(900, 860), (1050, 660), (1240, 560), (R, 540)], "#cdb07a")
    wall(p, 1180, R, 640, 130, "#d9bf8c", None, (1200, 1560, 1860))
    ground(p, [(L, 860), (700, 840), (1200, 850), (R, 830)], "#dcc08a", n=26)


# ---- 조선
def giwa(p, x, y, w, h, col="#4f5a60"):
    """기와지붕. (x, y) 는 처마 왼쪽 끝."""
    p.shape([(x - 60, y - 10), (x + 10, y - h * .45), (x + w * .16, y - h), (x + w * .84, y - h), (x + w - 10, y - h * .45), (x + w + 60, y - 10), (x + w * .8, y + 14), (x + w * .2, y + 14)], col, 4.6, smooth=False)
    n = int(w / 34)
    for i in range(1, n):
        k = i / n
        p.line([(x + w * (.16 + .68 * k), y - h + 8), (x + w * k, y + 6)], 2.4, a=.7, double=False)
    p.line([(x + w * .14, y - h - 4), (x + w * .86, y - h - 4)], 12, mix(col, INK, .4), double=False)


def lattice(p, x, y, w, h, light="#f6e8c4"):
    p.shape(box(x, y, x + w, y + h), light, 5, dx=6)
    for i in range(1, 6):
        p.line([(x + w * i / 6, y), (x + w * i / 6, y + h * .7)], 2.4, "#6f4e38", double=False)
    for i in range(1, 9):
        p.line([(x, y + h * .7 * i / 8), (x + w, y + h * .7 * i / 8)], 2.4, "#6f4e38", double=False)
    p.shape(box(x + 4, y + h * .72, x + w - 4, y + h - 4), "#a9835c", 3)


def hanok(p, night=True):
    wash(p, "#6d5a48" if night else "#d9c49a", y1=850, streak="#8a745c" if night else "#eedcb8")
    for x in (120, 420, 1240, 1540):
        lattice(p, x, 190, 270, 560, "#46536d" if night else "#f8efd6")
    p.shape(box(750, 170, 1190, 750), "#efe2c4", 5, dx=8)       # 병풍
    for i in range(1, 4):
        p.line([(750 + i * 110, 170), (750 + i * 110, 750)], 3)
    p.line(curve([(760, 640), (860, 480), (930, 560), (1020, 380), (1110, 520), (1180, 460)]), 4, "#6d7a74")
    p.line(curve([(760, 700), (900, 620), (1040, 660), (1180, 600)]), 3, "#8f9a90")
    p.shape(box(L, 110, R, 165), "#6f4a34", 4.5)
    for x in (80, 715, 1215, 1835):
        p.shape(box(x - 20, 110, x + 20, 850), "#6f4a34", 4.5)
    floor(p, 850, "#c9a468", False)
    p.shape(box(330, 850, 1590, B), "#d9bc80", 3)
    if night:
        p.c.drawCircle(1210, 700, 460, fill("#f0b45c", .26, 100))


def low_table(p):
    p.shape([(700, 868), (1220, 868), (1260, 905), (660, 905)], "#8a5a3a", 4.6)
    for x in (690, 1210):
        p.shape([(x, 905), (x + 24, 905), (x + 34, 960), (x + 6, 960)], "#6f4530", 3.6)
    p.shape([(850, 896), (870, 872), (1050, 872), (1070, 896)], "#f6eed8", 3)
    for i in range(4):
        p.line([(895 + i * 42, 877), (890 + i * 44, 892)], 2.4, double=False)
    p.shape([(1140, 872), (1146, 800), (1162, 800), (1168, 872)], "#f3ead2", 3)
    p.shape(oval(1154, 782, 8, 18, n=10), "#f2a53c", 2.4)


def yard(p):
    """기와 건물이 있는 관아 마당."""
    wash(p, "#b9d2ce", y1=700, streak="#e9f0dc")
    ground(p, [(L, 520), (300, 380), (620, 470), (980, 330), (1400, 460), (1700, 360), (R, 450)], "#8aa08c")
    p.shape(box(430, 480, 1490, 730), "#ecdcb6", 4.5)
    for i in range(8):
        x = 430 + i * 151
        p.shape(box(x - 13, 470, x + 13, 740), "#a8473e", 3.8)
        if i < 7 and i != 3:
            lattice(p, x + 24, 520, 103, 200)
    p.block(box(905, 500, 1012, 735), "#4a3a32", 0, 0)
    giwa(p, 380, 480, 1160, 190)
    p.shape(box(380, 735, 1540, 775), "#b5ab98", 4)
    for x0, x1 in ((L, 320), (1600, R)):
        p.shape(box(x0, 640, x1, 780), "#d9c8a4", 4)
        p.shape(box(x0 - 14, 612, x1 + 14, 646), "#4f5a60", 4)
    ground(p, [(L, 780), (900, 772), (R, 782)], "#d2b987", n=26)
    tree(p, 170, 830, 420, "#6f8f5e", seed=6)


def panokseon(p, x, y, k=1.0, enemy=False):
    q = lambda pts: [(x + a * k, y + b * k) for a, b in pts]
    hull = "#4a4044" if enemy else "#7a563a"
    p.shape(q([(-190, -50), (200, -60), (160, 14), (-150, 14)]), hull, 3.8)
    p.line(q([(-176, -20), (180, -26)]), 3)
    if enemy:
        p.shape(q([(-110, -50), (-104, -100), (90, -104), (100, -54)]), "#8a7a66", 3.2)
        p.shape(q([(-20, -104), (-20, -260), (70, -260), (70, -110)]), "#e9e0cc", 3.4)
        p.block(oval(x + 25 * k, y - 190 * k, 20 * k, 20 * k), "#2f2c2b", 0, 0)
    else:
        p.shape(q([(-170, -52), (-176, -112), (186, -120), (182, -60)]), "#96704a", 3.4)
        for i in range(8):
            p.shape(q(box(-150 + i * 42, -106, -126 + i * 42, -76)), "#a8473e" if i % 2 else "#3f5f7a", 2, dx=1, dy=1)
        p.shape(q(box(-60, -178, 60, -118)), "#d9c49a", 3)
        p.shape(q([(-86, -176), (-50, -210), (50, -210), (86, -176)]), "#4f5a60", 3.2)
        p.line(q([(120, -118), (120, -290)]), 4)
        p.shape(q([(124, -285), (190, -276), (186, -226), (124, -232)]), GOLD, 3)
    for i in range(6):
        p.line(q([(-130 + i * 52, 0), (-150 + i * 52, 46)]), 4, "#6f5138", double=False)


def strait(p, night=False, fleet=True):
    wash(p, "#4a5a78" if night else "#cbd8cc", y1=470, streak="#6d7f9c" if night else "#eef0dc")
    a, b = ("#2f3f4a", "#3a4a52") if night else ("#7f9a84", "#8fa88a")
    ground(p, [(L, 330), (240, 250), (520, 380), (760, 470)], a)
    ground(p, [(1130, 470), (1400, 330), (1680, 230), (R, 300)], b)
    sea(p, 460, "#2f4a62" if night else "#4f8793", "#8fb0c4" if night else "#dcefe6", 34)
    if fleet:
        for i in range(11):
            panokseon(p, 760 + (i % 6) * 95, 500 + (i // 6) * 40, .28, True)
        for x, y, k in ((1130, 610, .5), (850, 625, .55), (1400, 650, .6)):
            panokseon(p, x, y, k, True)
    panokseon(p, 480, 820, 1.25)


def deck(p):
    """판옥선 갑판."""
    wash(p, "#c3d2c8", y1=480, streak="#e9eedc")
    ground(p, [(L, 400), (300, 300), (700, 460), (1250, 465), (1600, 320), (R, 380)], "#86a088")
    sea(p, 470)
    for i, x in enumerate((640, 820, 1010, 1190, 1350)):
        panokseon(p, x, 545 + (i % 2) * 34, .42, True)
    for i in range(9):
        x = L + i * 240
        p.shape(box(x, 640, x + 222, 850), "#96704a", 4.4)
        p.shape([(x + 111, 672), (x + 176, 740), (x + 111, 812), (x + 46, 740)], ("#a8473e", "#3f5f7a", GOLD)[i % 3], 3.4)
    p.shape(box(L, 620, R, 650), "#7a563a", 4.4)
    floor(p, 850, "#b08a5c")
    p.line([(1700, 850), (1700, T)], 16, "#7a563a")
    p.shape([(1712, 40), (1990, 60), (1980, 260), (1712, 240)], GOLD, 4)
    p.shape(oval(210, 770, 100, 100), "#a8473e", 5)
    p.shape(oval(210, 770, 78, 78), "#efe2c4", 3.6)


def shore(p):
    """초가집이 있는 바닷가 마을."""
    wash(p, "#d8dcc6", y1=560, streak="#f3f0dc")
    ground(p, [(1000, 540), (1300, 420), (1650, 350), (R, 420)], "#8fa58c")
    sea(p, 530)
    ground(p, [(L, 640), (500, 650), (900, 720), (1300, 860), (1500, B)], "#cdb68a", n=22)
    for x, y, w in ((40, 720, 330), (430, 770, 300)):
        p.shape(box(x, y - 130, x + w, y), "#dcc59a", 4)
        p.shape(box(x + w * .4, y - 105, x + w * .6, y), "#5a4636", 3.4)
        p.shape([(x - 44, y - 118), (x + w * .14, y - 210), (x + w * .5, y - 240), (x + w * .86, y - 210), (x + w + 44, y - 118)], "#b99a5c", 4.6, smooth=False)
        p.hatch(x, y - 200, x + w, y - 126, 12, 2.2, .1)
    ground(p, [(L, 860), (800, 850), (R, 880)], "#bfa574", n=20)
    p.shape([(1340, 800), (1700, 790), (1640, 850), (1390, 850)], "#7a563a", 4.4)


def cell(p):
    wash(p, "#5d5a5c", streak="#75717a")
    for j in range(9):
        p.line([(L, 30 + j * 100), (R, 26 + j * 100)], 2.6, a=.6, double=False)
        for i in range(10):
            p.line([(i * 220 + (j % 2) * 110 - 80, 30 + j * 100), (i * 220 + (j % 2) * 110 - 80, 128 + j * 100)], 2.4, a=.5, double=False)
    p.shape(box(1230, 150, 1470, 370), "#c9d8d8", 6)
    for i in range(1, 4):
        p.line([(1230 + i * 60, 150), (1230 + i * 60, 370)], 8, double=False)
    p.c.drawPath(path([(1230, 370), (1470, 370), (1180, B), (560, B)]), fill("#f3e6bc", .20, 14))
    floor(p, 850, "#4a4548", False)
    p.shape([(1420, 850), (1430, 790), (1860, 780), (1880, 850)], "#b99a5c", 4)


# ---- 북미
def hall(p, wallc="#cdbb94", wood="#7a5a42", stage=True):
    """나무 집회장."""
    wash(p, wallc, y1=840, streak=mix(wallc, "#ffffff", .4))
    for i in range(5):
        x = 60 + i * 430
        p.shape(box(x, 200, x + 210, 610), "#dbe8e6", 5, dx=8)
        for k in (1, 2):
            p.line([(x + 70 * k, 200), (x + 70 * k, 610)], 3)
        for k in (1, 2, 3):
            p.line([(x, 200 + k * 102), (x + 210, 200 + k * 102)], 3)
    p.shape(box(L, 100, R, 140), wood, 4.4)
    p.shape(box(L, 660, R, 840), mix(wood, wallc, .3), 4)
    for i in range(12):
        p.line([(i * 190 - 80, 662), (i * 190 - 80, 838)], 2.4, a=.6)
    floor(p, 840, mix(wood, "#d9b98a", .3))
    if stage:
        p.shape([(1180, 840), (1200, 650), (1400, 650), (1420, 840)], wood, 4.6)
        p.shape([(1170, 652), (1190, 612), (1410, 612), (1430, 652)], mix(wood, INK, .2), 4)


def delaware(p):
    wash(p, "#46536d", y1=480, streak="#6d7a94")
    p.shape(oval(1560, 170, 56, 56), "#efe6c8", 3)
    ground(p, [(L, 430), (500, 400), (1100, 420), (R, 390)], "#8a97a4")
    for i in range(18):
        tree(p, L + i * 125, 440 + (i * 31) % 22, 130 + (i * 47) % 60, bare=True, seed=i)
    p.c.drawRect(skia.Rect(L, 450, R, B), fill("#3a5066"))
    p.dry(L, 460, R, 860, "#8fa6b8", 26, .3)
    r = random.Random(12)
    for i in range(20):
        x, y = r.uniform(0, 1920), r.uniform(490, 840)
        w = 40 + (y - 460) * .28
        p.shape([(x - w, y), (x - w * .5, y - w * .22), (x + w * .6, y - w * .2), (x + w, y + 3), (x + w * .3, y + w * .16), (x - w * .6, y + w * .14)], "#dfe8ec", 3)
    ground(p, [(L, 880), (700, 860), (1400, 885), (R, 865)], "#e6e9e6", n=16)


def boat_front(p):
    """배 앞면. 인물이 타고 있는 것처럼 앞에 그린다."""
    p.shape([(330, 720), (460, 764), (1370, 764), (1530, 700), (1430, 880), (480, 880)], "#6f4e38", 5.5, dx=8)
    p.line([(420, 800), (1450, 796)], 3.4)
    p.line([(450, 840), (1430, 836)], 3.4)
    for x in (560, 820, 1080, 1320):
        p.line([(x, 770), (x - 110, 930)], 9, "#8a6444", double=False)


def cabins(p):
    wash(p, "#a9b6c0", y1=620, streak="#d3dbe0")
    ground(p, [(L, 580), (500, 520), (1100, 560), (1600, 500), (R, 540)], "#c9d2d6")
    for i in range(12):
        tree(p, L + i * 185, 600, 200 + (i * 53) % 90, bare=True, seed=i + 3)
    ground(p, [(L, 650), (900, 630), (R, 655)], "#dfe5e6")
    for x, y, w in ((90, 760, 330), (560, 720, 270), (1080, 720, 270), (1480, 780, 340)):
        h = w * .42
        p.shape(box(x, y - h, x + w, y), "#8a6a4e", 4.4)
        for k in range(1, 5):
            p.line([(x - 8, y - h * k / 5), (x + w + 8, y - h * k / 5)], 3.4)
        p.shape(box(x + w * .4, y - h * .72, x + w * .6, y), "#4a3a32", 3.4)
        p.shape([(x - 26, y - h), (x + w * .5, y - h - w * .32), (x + w + 26, y - h)], "#eef2f2", 4.4)
        p.shape(box(x + w * .74, y - h - w * .34, x + w * .86, y - h - w * .1), "#9a8a80", 3.4)
    ground(p, [(L, 850), (700, 830), (1400, 860), (R, 840)], "#eef1f0", n=18)


def vernon(p):
    wash(p, "#bcd8dc", y1=600, streak="#eef4e6")
    ground(p, [(L, 560), (600, 530), (1300, 560), (R, 520)], "#8fa87f")
    p.shape(oval(300, 640, 420, 34, n=20), "#7fb0b8", 3)
    ground(p, [(L, 700), (700, 660), (1300, 670), (R, 690)], "#8aa86a", n=26)
    x, y, w, h = 760, 700, 900, 270
    p.shape(box(x, y - h, x + w, y), "#f3ecd9", 5, dx=8)
    p.shape([(x - 30, y - h), (x + 120, y - h - 130), (x + w - 120, y - h - 130), (x + w + 30, y - h)], "#a8574a", 5)
    p.shape([(x + w / 2 - 50, y - h - 130), (x + w / 2 - 42, y - h - 190), (x + w / 2, y - h - 230), (x + w / 2 + 42, y - h - 190), (x + w / 2 + 50, y - h - 130)], "#f3ecd9", 4)
    for i in range(7):
        for j in range(2):
            a = x + 60 + i * 124
            p.shape(box(a, y - h + 40 + j * 125, a + 46, y - h + 105 + j * 125), "#5a6f78", 3, dx=3)
            p.shape(box(a - 16, y - h + 38 + j * 125, a - 2, y - h + 107 + j * 125), "#4f7058", 2, dx=1)
    for i in range(8):
        a = x + 20 + i * 123
        p.shape(box(a - 9, y - h + 4, a + 9, y + 14), "#fbf7ec", 3.4, dx=3)
    ground(p, [(L, 850), (800, 820), (R, 850)], "#7a9a5c", n=24)
    tree(p, 200, 830, 420, "#5f8a55", seed=2)
    tree(p, 1810, 840, 380, "#6f955e", seed=8)


def farmland(p):
    wash(p, "#cfe0d0", y1=600, streak="#f3f4e0")
    ground(p, [(L, 500), (400, 400), (800, 470), (1200, 380), (1600, 470), (R, 420)], "#7f9f92")
    ground(p, [(L, 620), (700, 590), (1300, 625), (R, 600)], "#92ab72")
    house(p, 1380, 650, 220, 120, "#d9c6a0", "#8a5a42", (3, 1), 4)
    for i in range(10):
        p.line(curve([(120 + i * 180, B), (500 + i * 100, 780), (720 + i * 55, 660)]), 4, "#6f8a4e", double=False)
    for x, h in ((110, 330), (1760, 370)):
        tree(p, x, 800, h, "#5f8a55", seed=int(h))


def harbor(p):
    wash(p, "#c9d6d8", y1=540, streak="#eef0e6")
    ground(p, [(1200, 540), (1500, 490), (R, 470)], "#8fa28a")
    sea(p, 520, "#5a8a9a")
    for i in range(12):
        ship(p, 240 + (i % 6) * 300 + (i // 6) * 120, 575 + (i // 6) * 95, .5 + (i // 6) * .28)
    ground(p, [(L, 840), (600, 820), (1200, 850), (R, 830)], "#b7a06e", n=24)
    cannon(p, 1500, 880, 1.1)


# ---- 중세 유럽
def domremy(p):
    wash(p, "#c6ddd6", y1=600, streak="#f0f4e2")
    ground(p, [(L, 520), (400, 440), (900, 510), (1500, 420), (R, 480)], "#8aa67c")
    ground(p, [(L, 640), (700, 600), (1300, 640), (R, 610)], "#a3b87c", n=24)
    p.shape(box(1060, 330, 1160, 660), "#d9ccb0", 4.6)
    p.shape([(1046, 330), (1110, 170), (1174, 330)], "#6d6a74", 4.6)
    p.line([(1110, 170), (1110, 120)], 4)
    p.line([(1092, 138), (1128, 138)], 4)
    p.shape(box(1160, 480, 1400, 660), "#e2d5b8", 4.6)
    p.shape([(1148, 480), (1200, 400), (1370, 400), (1412, 480)], "#6d6a74", 4.6)
    for x, y, w, s in ((90, 740, 300, 1), (480, 700, 260, 2), (1500, 730, 320, 3)):
        house(p, x, y, w, 150, "#e0cba0", "#b08a4c", (3, 1), s, pitch=.5)
    ground(p, [(L, 800), (700, 780), (1400, 805), (R, 790)], "#93aa66", n=26)
    tree(p, 820, 830, 330, "#5f8a55", seed=9)


def keep(p, wallc="#8f8a86", cloth="#3f5a94"):
    """성 안의 큰 방."""
    wash(p, wallc, y1=850, streak=mix(wallc, "#ffffff", .25))
    for j in range(8):
        p.line([(L, 60 + j * 100), (R, 58 + j * 100)], 2, a=.35, double=False)
    for i in range(4):
        x = 230 + i * 490
        arch(p, x, 640, 190, 360, "#d9e4e0", 5)
        p.line([(x, 250), (x, 640)], 4)
    for x in (475, 965, 1455):
        p.line([(x - 90, 150), (x + 90, 150)], 7, "#6f4e38")
        p.shape([(x - 76, 152), (x + 76, 152), (x + 76, 560), (x, 620), (x - 76, 560)], cloth, 4.4, dx=8)
        for a, b in ((0, 260), (-34, 360), (34, 360), (0, 460)):
            for dx, r in ((-10, 7), (0, 10), (10, 7)):
                p.block(oval(x + a + dx, b, r * .6, r * 1.7, n=10), GOLD, 0, 0)
    floor(p, 850, "#7a6a5e")
    p.shape([(660, 852), (1260, 852), (1480, B), (440, B)], "#a8473e", 4)


def orleans(p):
    wash(p, "#c9d8d8", y1=560, streak="#f0f2e2")
    ground(p, [(L, 480), (600, 460), (R, 480)], "#8fa680")
    wall(p, 60, 960, 570, 130, "#cfc0a0", None, (90, 380, 680, 930))
    for x, h in ((230, 250), (520, 330), (800, 230)):
        p.shape([(x - 40, 440), (x, 440 - h * .8), (x + 40, 440)], "#6d6a80", 4)
    sea(p, 570, "#6a9aa4")
    for i in range(6):
        x = 960 + i * 130
        arch(p, x + 62, 690, 86, 80, "#4a6a74", 4)
        p.shape([(x, 690), (x, 600), (x + 126, 600), (x + 126, 690), (x + 106, 690), (x + 104, 640), (x + 62, 612), (x + 20, 640), (x + 18, 690)], "#c2b290", 4, dx=2)
    p.shape(box(940, 584, 1760, 606), "#d3c4a2", 4)
    wall(p, 1560, 1840, 640, 190, "#b9a888", None, (1590, 1810))
    ground(p, [(L, 830), (600, 800), (1300, 760), (R, 700)], "#9aa869", n=28)


def square(p):
    """중세 도시의 광장."""
    wash(p, "#b9bcc0", y1=700, streak="#dcdcd6")
    r = random.Random(21)
    for i in range(9):
        x, w, h = L + i * 238, 226, r.uniform(330, 460)
        house(p, x, 760, w, h, r.choice(["#e4d3ac", "#d9c096", "#ead9bc"]), r.choice(["#8a5a4a", "#6d6a74"]), (3, 3), i, pitch=.55)
        for k in (.33, .66):
            p.line([(x, 760 - h * k), (x + w, 760 - h * k)], 7, "#6b4a34", double=False)
        for k in (0, .5):
            p.line([(x + w * k, 760 - h * .33), (x + w * (k + .5), 760 - h * .66)], 6, "#6b4a34", double=False)
    ground(p, [(L, 760), (900, 750), (R, 762)], "#a59c8c", n=16)
    for i in range(70):
        x, y = r.uniform(L, R), r.uniform(790, B)
        p.line(oval(x, y, 34, 9, n=10), 2, closed=True, a=.35, double=False)


SETS = {f.__name__: f for f in (desert, tent, court, jerusalem, camp, jaffa, hanok, yard, strait, deck, shore, cell, hall, delaware,
                                cabins, vernon, farmland, harbor, domremy, keep, orleans, square)}
SETS |= {
    "jerusalem_dusk": lambda p: jerusalem(p, True), "court_dusk": lambda p: court(p, "#e0a27c", "#d8bd92"),
    "camp_green": lambda p: camp(p, ("#efe6d0", "#d9cdb0", "#5c7ba6"), "#cfdcd4", "#9aa86c"),
    "hanok_day": lambda p: hanok(p, False), "hanok_desk": hanok, "strait_empty": lambda p: strait(p, False, False), "strait_night": lambda p: strait(p, True),
    "senate": lambda p: hall(p, "#b9c9c4", "#efe6d2", False), "keep_dark": lambda p: keep(p, "#6d686a", "#7a2f45"),
}
FRONT = {"hanok_desk": low_table, "delaware": boat_front}


# ---- 이븐 알하이삼 편
def palm(p, x, y, h, lean=.1):
    p.line([(x, y), (x + h * lean * .4, y - h * .5), (x + h * lean, y - h)], 13, "#8a6a48", smooth=True)
    for i in range(8):
        a = math.pi * (1.02 + i * .137)
        d = h * .42
        p.shape(curve([(x + h * lean, y - h), (x + h * lean + math.cos(a) * d * .6, y - h + math.sin(a) * d * .5 - 16), (x + h * lean + math.cos(a) * d, y - h + math.sin(a) * d * .25 + 34),
                       (x + h * lean + math.cos(a) * d * .55, y - h + math.sin(a) * d * .3)], True), "#6f8f55", 3)


def dhow(p, x, y, k=1.0):
    q = lambda pts: [(x + a * k, y + b * k) for a, b in pts]
    p.line(q([(0, -10), (6, -210)]), 5, "#7a5638")
    p.shape(q([(-60, -40), (70, -240), (96, -40)]), "#f0e4c6", 3.6)
    p.shape(q([(-120, -26), (130, -34), (92, 14), (-86, 14)]), "#8a5f3e", 3.8)


def river(p, night=False):
    """나일강."""
    wash(p, "#33415f" if night else "#f2dcae", y1=560, streak="#4a5a7c" if night else "#fdf0cf")
    if night:
        r = random.Random(23)
        for _ in range(60):
            p.block(oval(r.uniform(0, 1920), r.uniform(0, 400), 3.4, 3.4, n=8), "#fbf3d0", 0, 0)
        p.shape(oval(1480, 170, 54, 54), "#f3e8c0", 3)
    ground(p, [(L, 480), (500, 430), (1000, 470), (1500, 410), (R, 460)], "#d9b57c")
    ground(p, [(L, 540), (900, 528), (R, 540)], "#8fa66a")
    sea(p, 560, "#3f6378" if night else "#5f98a0", "#d8eee4", 30)
    for x, h in ((130, 250), (260, 200), (1660, 270), (1810, 220)):
        palm(p, x, 560, h, .12)
    dhow(p, 620, 660, .9)
    dhow(p, 1180, 620, .62)
    ground(p, [(L, 830), (600, 800), (1200, 838), (R, 810)], "#b9965a", n=26)


def cataract(p):
    """아스완 남쪽의 바위 많은 급류."""
    wash(p, "#f0cf96", y1=540, streak="#fbe8c2")
    ground(p, [(L, 420), (300, 320), (640, 420), (1000, 350), (1400, 300), (1700, 390), (R, 340)], "#c79a66")
    for i in range(6):
        p.shape(box(1210 + i * 62, 250, 1240 + i * 62, 380), "#e0bd84", 3.4)
    p.shape(box(1190, 222, 1570, 254), "#e0bd84", 4)
    sea(p, 520, "#5a929c", "#e6f4ee", 46)
    r = random.Random(8)
    for i in range(22):
        x, y = r.uniform(0, 1900), r.uniform(560, 800)
        w = 50 + (y - 520) * .3
        p.shape([(x - w, y), (x - w * .6, y - w * .7), (x, y - w * .9), (x + w * .7, y - w * .5), (x + w, y)], r.choice(["#8a6a58", "#a07a60", "#77605a"]), 4, dx=6)
        p.line([(x - w * 1.3, y + 5), (x, y + 10), (x + w * 1.4, y + 4)], 5, "#eef6f0", smooth=True, double=False)
    ground(p, [(L, 860), (700, 838), (1300, 862), (R, 840)], "#b98a58", n=24)


def cairo(p, evening=False):
    wash(p, "#e8a878" if evening else "#f0dcae", y1=760, streak="#f8d6a4" if evening else "#fdf2d0")
    r = random.Random(12)
    for i in range(12):
        house(p, L + i * 176, 720, 172, r.uniform(180, 330), r.choice(["#e6cf9e", "#d9bc86", "#eedcb2"]), None, (2, 3), i)
    p.shape(box(840, 480, 1200, 740), "#ead6a6", 4.6)
    p.shape(oval(1020, 480, 130, 130, a0=math.pi, a1=TAU), "#8fb0a8", 4.4)
    for x in (780, 1260):
        p.shape(box(x - 30, 250, x + 30, 740), "#ead6a6", 4.4)
        p.shape(box(x - 44, 330, x + 44, 350), "#c9a86a", 3.4)
        p.shape(oval(x, 250, 30, 44, a0=math.pi, a1=TAU), "#8fb0a8", 3.6)
    for x in (900, 1020, 1140):
        arch(p, x, 740, 84, 170, "#6d5a52", 4)
    ground(p, [(L, 745), (900, 738), (R, 746)], "#cfae74", n=24)
    palm(p, 170, 800, 330, .08)


def arab_room(p, night=False):
    """책이 있는 카이로의 방."""
    wc = "#6a5f6a" if night else "#dcc79c"
    wash(p, wc, y1=840, streak=mix(wc, "#ffffff", .3))
    arch(p, 330, 640, 250, 430, "#2f3c58" if night else "#cfe2dc", 5.5)
    if night:
        p.shape(oval(360, 330, 34, 34), "#f1e6bc", 3)
    for i in range(4):
        p.line([(240 + i * 60, 260), (240 + i * 60, 640)], 3, "#7a5638", double=False)
    p.shape(box(1330, 200, 1790, 790), "#7a5638", 5, dx=8)
    r = random.Random(3)
    for j in range(4):
        x = 1348
        while x < 1750:
            w, h = r.uniform(24, 46), r.uniform(70, 112)
            p.shape(box(x, 330 + j * 146 - h, x + w, 330 + j * 146), r.choice(["#8a4a3a", "#4f6f72", "#b98a4a", "#5f6a4a", "#d9c49a"]), 2.4, dx=2)
            x += w + 3
        p.line([(1330, 332 + j * 146), (1790, 332 + j * 146)], 6)
    floor(p, 840, "#a8764a", False)
    p.shape([(420, 880), (1500, 880), (1720, B), (200, B)], "#8a3f3a", 4)
    p.shape([(500, 900), (1420, 900), (1570, 1090), (350, 1090)], None, 4, line=GOLD)
    if night:
        p.c.drawCircle(980, 700, 430, fill("#f0b45c", .26, 100))


def _dark(p, spots, moon=False):
    wash(p, "#3a3640", streak="#4a4654")
    p.shape(box(L, T, 210, B), "#2a2730", 5)
    p.shape(oval(210, 420, 12, 22), "#fff2c4", 3)
    p.shape(box(1420, 120, 1800, 760), "#8f8a86", 5, dx=8)
    floor(p, 860, "#2f2b34", False)
    for y in spots:
        p.c.drawPath(path([(212, 412), (212, 428), (1610, y + 34), (1610, y - 34)]), fill("#ffe9a4", .22, 6))
        if moon:
            p.shape(oval(1610, y, 74, 74), "#ffe9a4", 3)
            p.block(oval(1648, y - 22, 72, 72), "#8f8a86", 0, 0)
        else:
            p.c.drawCircle(1610, y, 62, fill("#ffe9a4", .5, 20))
            p.shape(oval(1610, y, 36, 36), "#ffedb4", 3)


# ---- 이노 다다타카 편
def shoji_room(p, night=False):
    """에도의 다다미방. 창밖과 관측 도구."""
    wash(p, "#5a5866" if night else "#e6d6b0", y1=840, streak="#747284" if night else "#f3e8cc")
    for i in range(4):
        x = 60 + i * 250
        p.shape(box(x, 170, x + 236, 800), "#8f94a8" if night else "#fbf5e2", 5, dx=6)
        for k in range(1, 4):
            p.line([(x + 59 * k, 170), (x + 59 * k, 660)], 2.6, "#6f4e38", double=False)
        for k in range(1, 6):
            p.line([(x, 170 + 82 * k), (x + 236, 170 + 82 * k)], 2.6, "#6f4e38", double=False)
        p.shape(box(x + 3, 664, x + 233, 797), "#a9835c", 3)
    p.shape(box(1160, 170, 1850, 800), "#cdb88a" if not night else "#6d6460", 5)
    p.shape(box(1230, 230, 1420, 620), "#f3ead2", 4)
    p.line(curve([(1260, 560), (1300, 420), (1330, 480), (1370, 340), (1400, 540)]), 5, "#5f6a70")
    p.shape(oval(1330, 290, 26, 26), "#c8604a", 2.6)
    p.shape(box(1480, 700, 1800, 800), "#7a5638", 4.4)
    p.shape(oval(1640, 580, 96, 96), None, 5, line="#a87a3a")
    p.shape(oval(1640, 580, 96, 32, rot=.4), None, 4, line="#a87a3a")
    p.shape(oval(1640, 580, 30, 96, rot=.4), None, 4, line="#a87a3a")
    p.line([(1640, 676), (1640, 700)], 8, "#a87a3a")
    p.shape(box(L, 120, R, 170), "#6f4e38", 4.4)
    floor(p, 840, "#b9b47c", False)
    for x0, x1 in ((L, L), (620, 480), (1300, 1440), (R, R)):
        p.line([(x0, 840), (x1, B)], 7, "#5a6a4a", double=False)
    if night:
        p.c.drawCircle(1000, 700, 420, fill("#f0b45c", .24, 100))


def sawara(p, flood=False):
    """물길을 따라 창고가 선 상업 마을."""
    wash(p, "#aab6ba" if flood else "#c9dfe0", y1=640, streak="#d3dbdc" if flood else "#eef5ec")
    for i, x in enumerate((-60, 270, 1010, 1330, 1640)):
        w, h = 290, 210 + (i * 41) % 60
        p.shape(box(x, 640 - h, x + w, 640), "#f3ecd9" if i % 2 else "#7a6250", 4.6)
        p.shape(box(x, 560, x + w, 640), "#4a4648" if i % 2 else "#5a4638", 3)
        for k in (.25, .6):
            p.shape(box(x + w * k, 640 - h + 40, x + w * k + 44, 640 - h + 90), "#3a3634", 3)
        giwa(p, x + 10, 640 - h, w - 20, 90, "#5a6268")
    sea(p, 640, "#8a8a72" if flood else "#6f9ea4", "#e6efe2", 24)
    if not flood:
        for x in (560, 640, 720, 800, 880):
            p.line([(x, 640), (x, 720)], 8, "#6f4e38", double=False)
        p.shape(curve([(520, 640), (720, 575), (930, 640), (930, 660), (720, 598), (520, 660)], True), "#a8764a", 4)
    for x, y in ((430, 760), (1330, 740)):
        p.shape([(x - 150, y - 30), (x + 160, y - 36), (x + 120, y + 16), (x - 110, y + 16)], "#8a6444", 4)
        for i in range(3):
            p.shape(oval(x - 60 + i * 60, y - 48, 32, 24), "#d9bc80", 3)
    ground(p, [(L, 850), (800, 838), (R, 852)], "#c2a878", n=22)
    tree(p, 960, 640, 260, "#8aa86a", seed=4)


def coast_jp(p, cold=False):
    """소나무 해안. cold 는 북쪽 바위 해안."""
    wash(p, "#b9c8d0" if cold else "#cfe4e2", y1=540, streak="#dfe6e8" if cold else "#f3f6e6")
    ground(p, [(900, 520), (1160, 400), (1300, 330), (1440, 410), (1700, 500), (R, 510)], "#8f9fa8" if cold else "#9fb4b0")
    if not cold:
        p.block([(1240, 366), (1300, 330), (1362, 366), (1330, 382), (1300, 368), (1270, 384)], "#f6f2e8", 0, 0)
    sea(p, 520, "#4f7a8c" if cold else "#5f9aa8", "#e6f2ee", 34)
    if cold:
        for x, y, w in ((200, 640, 150), (420, 600, 110), (1560, 640, 170), (1780, 700, 150)):
            p.shape([(x - w, y), (x - w * .7, y - w * 1.3), (x - w * .1, y - w * 1.7), (x + w * .6, y - w), (x + w, y)], "#6d6a6c", 4.6, dx=8)
    land = "#9a9a7c" if cold else "#dcc79a"
    ground(p, [(L, 720), (400, 700), (800, 760), (1300, 830), (R, 860)], land, n=26)
    if cold:
        for i, x in enumerate((60, 180, 330, 470)):
            for k in range(4):
                p.shape([(x - 60 + k * 10, 700 - k * 52), (x, 590 - k * 56), (x + 60 - k * 10, 700 - k * 52)], "#4f6a58", 3)
    else:
        for x, y in ((120, 730), (340, 725)):
            p.line([(x, y), (x + 30, y - 150), (x - 10, y - 300)], 20, "#5f4a3a", smooth=True)
            for a, b, w in ((-70, -250, 110), (40, -310, 130), (-20, -370, 100)):
                p.shape(oval(x + a, y + b, w, 36, n=12), "#5f7f5a", 3.6, smooth=True, amp=4)
    ground(p, [(L, 880), (900, 868), (R, 900)], mix(land, INK, .1), n=22)


def big_map(p):
    """성 안 큰 방에 펼친 지도."""
    wash(p, "#d9b45a", y1=700, streak="#ecd08a")
    for i in range(7):
        x = L + i * 330
        p.shape(box(x, T, x + 316, 660), "#e3c06a", 4.6, dx=4)
        p.shape(curve([(x + 40, 620), (x + 90, 420), (x + 180, 470), (x + 270, 330), (x + 290, 620)], True), "#7f9a6a", 3)
    p.shape(box(L, 660, R, 710), "#6f4e38", 4)
    floor(p, 710, "#b9b47c", False)
    p.shape([(420, 760), (1500, 760), (1800, B), (120, B)], "#f6eed8", 5, dx=10)
    for i in range(1, 6):
        p.line([(420 + i * 180, 762), (120 + i * 280, B)], 2.4, a=.45, double=False)
    for y in (820, 900):
        p.line([(L, y), (R, y)], 0.1, a=0)
    p.shape(curve([(560, 960), (700, 900), (860, 890), (980, 850), (1090, 800), (1180, 790), (1160, 830), (1080, 860), (1010, 920), (860, 950), (700, 990)], True), "#a8b47a", 4)
    p.shape(curve([(1220, 770), (1330, 766), (1360, 800), (1270, 812)], True), "#a8b47a", 3.6)
    p.shape(curve([(480, 980), (560, 985), (560, 1060), (460, 1070)], True), "#a8b47a", 3.6)


def night_hill(p):
    """별 보는 언덕과 혼천의."""
    wash(p, "#2f3c5c", y1=760, streak="#44547a")
    r = random.Random(17)
    for _ in range(70):
        p.block(oval(r.uniform(0, 1920), r.uniform(0, 600), 3.4, 3.4, n=8), "#fbf3d0", 0, 0)
    p.shape(oval(1500, 200, 60, 60), "#f3e8c0", 3)
    for i in range(12):
        x = L + i * 180
        p.shape(box(x, 640, x + 150, 740), "#3a3f52", 3)
        p.shape([(x - 14, 640), (x + 30, 590), (x + 120, 590), (x + 164, 640)], "#2a2e40", 3)
    ground(p, [(L, 740), (500, 720), (1000, 700), (1500, 730), (R, 720)], "#46553f", n=24)
    p.shape(box(1180, 690, 1420, 800), "#7a7468", 4.4)
    for a, b, q in ((130, 130, 0), (130, 42, .4), (42, 130, .4)):
        p.shape(oval(1300, 540, a, b, rot=q), None, 6, line="#c9984a")
    p.line([(1300, 670), (1300, 690)], 10, "#c9984a")
    ground(p, [(L, 860), (900, 845), (R, 865)], "#3a4836", n=20)


# ---- 세쿼이아 편
def cabin(p, x, y, w):
    h = w * .46
    p.shape(box(x, y - h, x + w, y), "#9a7450", 4.4)
    for k in range(1, 6):
        p.line([(x - 8, y - h * k / 6), (x + w + 8, y - h * k / 6)], 3.4)
    p.shape(box(x + w * .4, y - h * .74, x + w * .6, y), "#4a3a32", 3.4)
    p.shape([(x - 26, y - h), (x + w * .5, y - h - w * .34), (x + w + 26, y - h)], "#7a6a58", 4.4)
    p.shape(box(x + w * .76, y - h - w * .36, x + w * .88, y - h - w * .08), "#9a8f84", 3.4)


def cherokee_town(p, dusk=False):
    wash(p, "#e8b88a" if dusk else "#cbe0d8", y1=620, streak="#f6d8ae" if dusk else "#f0f5e4")
    ground(p, [(L, 480), (300, 360), (700, 450), (1100, 330), (1500, 430), (R, 360)], "#7f9f94")
    ground(p, [(L, 560), (500, 500), (1000, 560), (1500, 500), (R, 540)], "#7f9f6c")
    for i in range(9):
        tree(p, 40 + i * 235, 620, 210 + (i * 53) % 80, "#5f8a55" if i % 3 else "#8a9a4e", seed=i + 2)
    ground(p, [(L, 640), (900, 620), (R, 645)], "#a3b06c", n=22)
    for x, y, w in ((120, 770, 340), (640, 720, 270), (1080, 725, 280), (1500, 780, 340)):
        cabin(p, x, y, w)
    ground(p, [(L, 850), (700, 830), (1400, 858), (R, 840)], "#b89a62", n=22)


def log_room(p, night=False):
    """통나무집 안."""
    c = "#6a5444" if night else "#a9835c"
    wash(p, c, y1=840, streak=mix(c, "#ffffff", .2))
    for j in range(9):
        p.line([(L, 40 + j * 98), (R, 36 + j * 98)], 4.4, a=.7)
    p.shape(box(180, 230, 440, 500), "#2f3c58" if night else "#cfe3da", 6, dx=8)
    p.line([(310, 230), (310, 500)], 4)
    p.line([(180, 365), (440, 365)], 4)
    p.shape(box(1330, 330, 1790, 840), "#8f8880", 5, dx=8)
    r = random.Random(4)
    for _ in range(26):
        p.line(oval(r.uniform(1360, 1760), r.uniform(360, 560), 30, 16, n=10), 2.4, closed=True, a=.6, double=False)
    p.shape(curve([(1430, 840), (1430, 660), (1560, 590), (1690, 660), (1690, 840)]), "#2f2828", 4.4)
    p.shape([(1480, 836), (1510, 740), (1540, 790), (1565, 700), (1600, 790), (1630, 750), (1645, 836)], "#ee8434", 3)
    p.shape([(1520, 836), (1560, 770), (1605, 836)], "#f8cf62", 2)
    floor(p, 840, "#7a5a42")
    p.c.drawCircle(1560, 760, 420, fill("#f0a45c", .26, 100))


def council(p):
    """회의소 안. 의자와 창."""
    hall(p, "#c9ae84", "#7a5a42", False)


def smithy(p):
    wash(p, "#8f7a66", y1=840, streak="#a8927c")
    for i in range(10):
        p.line([(i * 210 - 90, T), (i * 210 - 90, 840)], 3, a=.5)
    p.shape(box(1300, 260, 1780, 840), "#7a706a", 5, dx=8)
    p.shape(box(1400, 520, 1680, 700), "#2f2828", 4)
    p.shape([(1430, 696), (1470, 590), (1510, 650), (1550, 560), (1600, 640), (1650, 696)], "#ee8434", 3)
    p.shape([(1300, 260), (1450, T), (1640, T), (1780, 260)], "#6d645e", 4.4)
    for i, x in enumerate((200, 290, 380, 470)):
        p.line([(x, 280), (x, 420)], 7, "#5a4a3c", double=False)
        p.shape(box(x - 26, 400, x + 26, 440), "#9aa0a2", 3)
    p.line([(140, 280), (540, 280)], 8, "#5a4232")
    floor(p, 840, "#6d5a4a", False)
    p.shape([(880, 740), (1130, 740), (1090, 790), (1040, 800), (1060, 890), (930, 890), (950, 800)], "#6a6f74", 4.6)
    p.c.drawCircle(1540, 640, 380, fill("#f0a45c", .3, 90))


def printshop(p):
    hall(p, "#d6c6a0", "#7a5a42", False)
    p.shape(box(1160, 380, 1200, 860), "#6f4e38", 4.4)
    p.shape(box(1480, 380, 1520, 860), "#6f4e38", 4.4)
    p.shape(box(1130, 340, 1550, 400), "#6f4e38", 4.4)
    p.line([(1340, 400), (1340, 580)], 26, "#5f6468")
    p.shape(box(1240, 580, 1440, 630), "#5f6468", 4)
    p.shape(box(1120, 700, 1580, 750), "#8a6444", 4.4)
    p.shape(box(1230, 676, 1450, 702), "#f6eed8", 3)
    p.line([(1340, 470), (1520, 440)], 10, "#6f4e38")
    for i in range(4):
        x = 160 + i * 190
        p.line([(x, 340), (x + 190, 340)], 3)
        p.shape(box(x + 20, 340, x + 150, 500), "#f6eed8", 3)
        for k in range(5):
            p.line([(x + 34, 368 + k * 26), (x + 136, 366 + k * 26)], 2.2, a=.7, double=False)


def winter_road(p):
    """겨울 숲길."""
    wash(p, "#aab4bc", y1=620, streak="#d3d9dc")
    ground(p, [(L, 520), (500, 450), (1000, 510), (1500, 440), (R, 490)], "#b9c2c6")
    for i in range(16):
        tree(p, L + i * 135, 610 + (i * 29) % 30, 240 + (i * 53) % 110, bare=True, seed=i + 8)
    ground(p, [(L, 640), (900, 620), (R, 642)], "#dbe0e0", n=20)
    p.shape(curve([(560, B), (760, 860), (1060, 740), (1330, 650), (1370, 652), (1180, 760), (1080, 900), (1160, B)]), "#b8a890", 3.4)
    ground(p, [(L, 900), (500, 880), (900, B)], "#e6e9e6", n=10)


def war_camp(p):
    """숲속 병영. 삼각 천막과 모닥불."""
    wash(p, "#c9c4b0", y1=620, streak="#e2dcc8")
    ground(p, [(L, 520), (600, 450), (1200, 510), (R, 460)], "#9fa58c")
    for i in range(12):
        tree(p, 20 + i * 175, 620, 260 + (i * 47) % 90, "#a07a48", bare=i % 3 == 0, seed=i + 5)
    ground(p, [(L, 630), (900, 615), (R, 636)], "#a89a6c", n=22)
    for x, k in ((230, 1.0), (520, .8), (1330, .85), (1650, 1.05)):
        p.shape([(x - 150 * k, 760), (x, 760 - 190 * k), (x + 150 * k, 760)], "#eee4cc", 4.4, dx=6)
        p.shape([(x - 34 * k, 760), (x, 760 - 130 * k), (x + 34 * k, 760)], "#5f5548", 3)
    ground(p, [(L, 860), (800, 842), (R, 862)], "#8f7f58", n=20)


SETS |= {f.__name__: f for f in (war_camp, river, cataract, cairo, arab_room, shoji_room, sawara, coast_jp, big_map, night_hill, cherokee_town, log_room, council, smithy, printshop, winter_road)}
SETS |= {
    "river_night": lambda p: river(p, True), "cairo_dusk": lambda p: cairo(p, True), "arab_night": lambda p: arab_room(p, True),
    "darkroom": lambda p: _dark(p, (260, 420, 580)), "darkroom_two": lambda p: _dark(p, (260, 580)), "darkroom_eclipse": lambda p: _dark(p, (420,), True), "darkroom_shut": lambda p: _dark(p, ()),
    "shoji_night": lambda p: shoji_room(p, True), "sawara_flood": lambda p: sawara(p, True), "coast_cold": lambda p: coast_jp(p, True),
    "cherokee_dusk": lambda p: cherokee_town(p, True), "log_night": lambda p: log_room(p, True),
}


# ---- 제멜바이스 편
def vienna(p, dusk=False):
    wash(p, "#a9a3b4" if dusk else "#cfdcd8", y1=760, streak="#cfc6cc" if dusk else "#f0f2e2")
    p.shape([(900, 520), (960, 90), (1020, 520)], "#8f938f", 4.4)          # 멀리 보이는 첨탑
    p.shape(box(860, 420, 1060, 745), "#a7a79c", 4.4)
    r = random.Random(31)
    for i, x in enumerate((-90, 180, 450, 1110, 1390, 1660)):
        house(p, x, 740, 268, r.uniform(330, 440), ("#e3cfa4", "#d3b7a0", "#c9cdb4")[i % 3], "#8a5a4a", (3, 4), i, pitch=.24)
    ground(p, [(L, 745), (900, 740), (R, 746)], "#b9ab90", n=20)
    for y, n in ((820, 12), (900, 10), (1000, 8)):
        for i in range(n):
            x = L + i * 2140 / n + (y % 7) * 14
            p.line([(x, y), (x + 60, y - 3)], 2.6, a=.5, double=False)
    for x in (640, 1290):
        p.line([(x, 850), (x, 560)], 9, "#3f3a38")
        p.shape([(x - 26, 560), (x - 18, 500), (x + 18, 500), (x + 26, 560)], "#f6dc8e" if dusk else "#efe8cc", 3.4)


def ward(p, night=False):
    """병원의 긴 방. 침대가 줄지어 있다."""
    c = "#6f7480" if night else "#d3dacc"
    wash(p, c, y1=800, streak=mix(c, "#ffffff", .35))
    for i in range(5):
        x = 60 + i * 390
        p.shape(box(x, 130, x + 170, 460), "#2f3c58" if night else "#eef4ec", 5, dx=7)
        p.line([(x + 85, 130), (x + 85, 460)], 3.4)
        p.line([(x, 290), (x + 170, 290)], 3.4)
    p.shape(box(L, 600, R, 800), mix(c, INK, .12), 3.4)
    floor(p, 800, "#a88a64")
    for x in (30, 420, 1180, 1570):
        p.shape(box(x, 560, x + 14, 860), "#5a5650", 3)
        p.shape(box(x + 290, 640, x + 304, 860), "#5a5650", 3)
        p.shape(box(x + 6, 710, x + 298, 800), "#f3eee0", 4)
        p.shape(curve([(x + 14, 712), (x + 20, 672), (x + 80, 670), (x + 90, 712)]), "#ffffff", 3)
        p.shape(curve([(x + 96, 712), (x + 160, 690), (x + 296, 700), (x + 300, 800), (x + 96, 800)], True), "#9fb2b8", 3.6)


def washroom(p):
    """대야와 물병이 있는 손 씻는 방."""
    wash(p, "#cfd8cc", y1=820, streak="#e9eee0")
    for i in range(9):
        p.line([(L, 100 + i * 90), (R, 97 + i * 90)], 2, a=.3, double=False)
    for i in range(18):
        p.line([(L + i * 125, T), (L + i * 125, 820)], 2, a=.3, double=False)
    p.shape(box(180, 170, 440, 520), "#eef4ec", 5, dx=7)
    p.line([(310, 170), (310, 520)], 3.4)
    floor(p, 820, "#a88a64")
    p.shape(box(980, 690, 1760, 730), "#8a6444", 4.6)
    for x in (1010, 1720):
        p.shape(box(x, 730, x + 24, 930), "#8a6444", 4)
    for x in (1140, 1560):
        p.shape([(x - 110, 630), (x + 110, 630), (x + 76, 690), (x - 76, 690)], "#f4f3ea", 4.4)
        p.shape(oval(x, 630, 110, 18), "#bcd2cc", 3.4)
    p.shape(curve([(1310, 690), (1300, 600), (1330, 560), (1326, 520), (1384, 520), (1380, 560), (1412, 600), (1400, 690)]), "#e3e8dc", 4)
    p.shape(box(1290, 300, 1690, 420), "#f6eed8", 4.4)
    for i in range(3):
        p.line([(1320, 330 + i * 28), (1660 - i * 40, 330 + i * 28)], 3.4, a=.8, double=False)


def lecture(p):
    """의사들이 모인 계단식 강의실."""
    wash(p, "#8f8070", y1=560, streak="#a89a86")
    for j in range(4):
        y = 420 + j * 100
        p.shape(box(L, y, R, y + 100), mix("#7a5a42", "#a8805a", j / 4), 4)
    p.shape(box(700, 60, 1220, 340), "#3f5049", 6, dx=8)
    p.line([(760, 290), (820, 150), (900, 210), (1000, 250), (1160, 262)], 5, "#dfe6d8")
    p.line([(760, 110), (760, 300), (1170, 300)], 3.4, "#dfe6d8")
    floor(p, 820, "#a8805a")
    p.shape(box(1330, 640, 1660, 680), "#6f4e38", 4.6)
    p.shape(box(1360, 680, 1630, 880), "#7a5a42", 4.6)


# ---- 에아나시르 편
def ur_street(p, night=False):
    """진흙 벽돌 집과 멀리 지구라트."""
    wash(p, "#3a4666" if night else "#f0cf96", y1=820, streak="#55618a" if night else "#fbe8c2")
    if night:
        p.shape(oval(380, 190, 52, 52), "#f3e8c0", 3)
    z = "#6f5f66" if night else "#c9935c"
    for w, y0, y1 in ((420, 560, 690), (320, 450, 560), (210, 360, 450)):
        p.shape([(960 - w, y1), (960 - w + 30, y0), (960 + w - 30, y0), (960 + w, y1)], z, 4.6)
    p.shape([(900, 690), (930, 360), (990, 360), (1020, 690)], mix(z, "#ffffff", .15), 3.6)
    h = "#7a6a66" if night else "#dcb27a"
    for i, (x, w, t) in enumerate(((-100, 330, 380), (240, 240, 470), (1440, 260, 450), (1700, 330, 370))):
        p.shape(box(x, t, x + w, 800), h if i % 2 else mix(h, INK, .1), 4.8, dx=8)
        p.shape(box(x - 10, t - 20, x + w + 10, t + 6), mix(h, INK, .18), 3.6)
        p.shape(box(x + w * .4, 620, x + w * .72, 800), "#5a4036", 4)
        for k in (.15, .8):
            p.shape(box(x + w * k - 16, t + 70, x + w * k + 16, t + 110), "#5a4036", 3)
        for q in range(5):
            p.line([(x + 20 + (q * 53) % (w - 60), t + 150 + q * 50), (x + 56 + (q * 53) % (w - 60), t + 150 + q * 50)], 2.4, a=.5, double=False)
    ground(p, [(L, 800), (900, 770), (R, 800)], "#5f5358" if night else "#cfa468", n=26)


def ur_house(p, night=False):
    """점토판 선반과 구리 덩이가 있는 상인의 집."""
    c = "#6d5548" if night else "#d9b07c"
    wash(p, c, y1=830, streak=mix(c, "#ffffff", .25))
    p.shape(box(150, 260, 400, 830), "#33405e" if night else "#f3dfae", 5.5, dx=8)
    p.shape(box(1230, 230, 1800, 250), "#7a5638", 4)
    for j in range(3):
        y = 330 + j * 130
        p.shape(box(1230, y, 1800, y + 16), "#7a5638", 4)
        for i in range(8):
            x = 1262 + i * 66 + (j * 17) % 23
            if (i + j) % 5 != 3:
                p.shape(box(x, y - 64 - (i % 3) * 8, x + 46, y), "#c79a66", 3, dx=3)
                for k in range(3):
                    p.line([(x + 8, y - 50 + k * 14), (x + 36, y - 50 + k * 14)], 2, "#6f4a30", double=False)
    floor(p, 830, mix(c, INK, .18), False)
    for x, y in ((1330, 850), (1450, 862), (1390, 815), (1580, 856), (1520, 818)):
        p.shape(curve([(x - 60, y), (x - 24, y - 40), (x + 34, y - 42), (x + 62, y - 6), (x + 24, y + 16), (x - 36, y + 16)], True), "#b8693c", 3.6)
    if night:
        p.c.drawCircle(900, 700, 440, fill("#f0b45c", .28, 100))


def gulf_dock(p):
    """걸프 바다의 갈대배와 부두."""
    wash(p, "#f3d9a6", y1=560, streak="#fdeecb")
    sea(p, 540, "#4f929a", "#dcf0e6", 34)
    p.shape(curve([(1180, 556), (1340, 524), (1560, 500), (R, 496), (R, 560)]) + [(1180, 556)], "#d9b57c", 4)
    for x in (1560, 1650, 1760):
        palm(p, x, 520, 130, .1)
    for x, y, k in ((620, 700, 1.25), (1180, 640, .8)):
        q = lambda pts: [(x + a * k, y + b * k) for a, b in pts]
        p.line(q([(0, -20), (4, -260)]), 7, "#7a5638")
        p.shape(q([(-90, -250), (96, -256), (110, -80), (-100, -76)]), "#efe0ba", 4)
        for i in range(1, 4):
            p.line(q([(-94 + 4 * i, -250 + 44 * i), (100, -254 + 44 * i)]), 2.4, a=.5, double=False)
        p.shape(curve(q([(-210, -80), (-150, -20), (0, -6), (150, -22), (216, -90), (170, 30), (0, 46), (-160, 32)]), True), "#b08a4c", 4.4)
        for i in range(7):
            p.line(q([(-150 + i * 50, -14), (-146 + i * 50, 36)]), 3, "#7a5638", double=False)
    p.shape([(L, 800), (560, 800), (760, 880), (700, B), (L, B)], "#c79a66", 4.6)
    for x in (430, 530, 480):
        p.shape(curve([(x - 56, 850), (x - 20, 812), (x + 36, 812), (x + 58, 846), (x + 20, 866), (x - 34, 866)], True), "#b8693c", 3.4)


def dig(p):
    """발굴 현장."""
    wash(p, "#f2d49c", y1=520, streak="#fcecc6")
    for w, y0, y1 in ((300, 420, 510), (200, 350, 420)):
        p.shape([(1450 - w, y1), (1450 - w + 40, y0 + 10), (1450 + w - 60, y0), (1450 + w, y1)], "#c9935c", 4)
    ground(p, [(L, 520), (900, 505), (R, 515)], "#dcb27a", n=20)
    for j, (y, c) in enumerate(((620, "#c99a62"), (720, "#b8875a"), (830, "#a8774e"))):
        p.shape([(L, y), (520 + j * 60, y + 8), (580 + j * 60, y + 100), (1340 - j * 40, y + 100), (1400 - j * 40, y + 4), (R, y), (R, B), (L, B)], c, 4.4)
    for x in (700, 860, 1020, 1180):
        p.shape(box(x, 830, x + 130, 890), "#dcb27a", 3.6)
        p.line([(x + 65, 830), (x + 65, 890)], 2.6)
    ground(p, [(L, 940), (900, 930), (R, 940)], "#b8875a", n=20)


def museum(p):
    wash(p, "#c9c4b4", y1=820, streak="#e3dfd0")
    for x in (120, 520, 1400, 1800):
        p.shape(box(x - 44, 90, x + 44, 820), "#e3dcc8", 4.6, dx=8)
        p.shape(box(x - 62, 60, x + 62, 100), "#d3c9b0", 4)
    floor(p, 820, "#a89a84", False)
    p.shape(box(1010, 640, 1290, 900), "#6f5a48", 4.6)
    p.shape(box(1020, 400, 1280, 640), "#dfeae6", 4.6, dx=4)
    p.shape(curve([(1100, 470), (1150, 455), (1202, 470), (1206, 560), (1190, 610), (1150, 616), (1106, 604), (1096, 540)], True), "#c79a66", 4)
    for i in range(8):
        for j in range(6):
            x, y = 1112 + j * 15, 482 + i * 15
            p.line([(x, y), (x + 8, y + (4 if (i + j) % 2 else -2))], 2.4, "#6f4a30", double=False)


# ---- 김만덕 편
def jeju(p, storm=False):
    """돌담과 초가, 멀리 한라산."""
    wash(p, "#7f8a94" if storm else "#cfe2de", y1=560, streak="#a9b2b8" if storm else "#f4f6e6")
    ground(p, [(L, 520), (300, 450), (700, 330), (960, 250), (1230, 330), (1650, 450), (R, 500)], "#6f8580" if storm else "#8fae9a")
    if not storm:
        p.block([(890, 280), (960, 250), (1040, 282), (1000, 296), (950, 284), (920, 298)], "#f3f3ea", 0, 0)
    ground(p, [(L, 560), (700, 540), (1300, 560), (R, 545)], "#7f8f62" if storm else "#a9bd76", n=20)
    for x, y, w in ((90, 740, 380), (1330, 730, 420)):
        p.shape(box(x, y - 130, x + w, y), "#8a8078", 4)
        for i in range(22):
            p.line(oval(x + 24 + (i * 57) % (w - 50), y - 112 + (i * 29) % 100, 20, 12, n=9), 2, closed=True, a=.6, double=False)
        p.shape(box(x + w * .42, y - 110, x + w * .58, y), "#4a3a30", 3.4)
        p.shape(curve([(x - 40, y - 112), (x + w * .1, y - 190), (x + w * .5, y - 226), (x + w * .9, y - 190), (x + w + 40, y - 112)]), "#c2a45e", 4.6)
        for i in range(1, 7):
            p.line([(x + w * i / 7, y - 212 + abs(i - 3.5) * 10), (x + w * i / 7, y - 114)], 2.4, a=.6, double=False)
    r = random.Random(5)
    for x in range(-90, 2030, 58):
        for j in range(2):
            p.shape(oval(x + r.uniform(-8, 8) + j * 26, 800 - j * 34, 34, 22, n=9), r.choice(["#6d6a68", "#7d7874", "#5f5c5c"]), 3)
    if not storm:
        for x in (610, 760):
            p.line([(x, 770), (x, 680)], 9, "#5f4a3a")
            p.shape(oval(x, 640, 76, 66, n=12), "#5f8a55", 4, smooth=True, amp=4)
            for i in range(6):
                p.shape(oval(x - 40 + (i * 37) % 86, 612 + (i * 23) % 60, 11, 11), "#e8913a", 2)
    ground(p, [(L, 830), (800, 818), (R, 832)], "#8a7a5a" if storm else "#c2a674", n=24)


def jeju_port(p):
    """제주 포구와 짐배."""
    wash(p, "#d3e2dc", y1=560, streak="#f3f3e2")
    sea(p, 520, "#4f8a98", "#dcefe6", 34)
    for x, y, k in ((760, 660, 1.2), (1300, 600, .8), (1620, 640, .9)):
        q = lambda pts: [(x + a * k, y + b * k) for a, b in pts]
        p.line(q([(-10, -20), (-6, -270)]), 7, "#6f4e38")
        p.shape(q([(-84, -258), (78, -266), (86, -70), (-90, -66)]), "#e6d3a2", 4)
        for i in range(1, 5):
            p.line(q([(-86, -258 + 38 * i), (82, -264 + 38 * i)]), 3, "#8a6a48", double=False)
        p.shape(q([(-170, -50), (176, -60), (140, 26), (-136, 26)]), "#8a6444", 4.6)
        p.line(q([(-160, -22), (166, -30)]), 3)
    r = random.Random(9)
    for i in range(26):
        p.shape(oval(L + i * 44 + r.uniform(-8, 8), 780 + r.uniform(-10, 26), 40, 26, n=9), r.choice(["#5f5c5c", "#6d6a68", "#7d7874"]), 3)
    ground(p, [(L, 820), (700, 806), (1150, 860), (1300, B)], "#c2a674", n=22)
    for x, y in ((210, 830), (290, 836), (250, 790)):
        p.shape(curve([(x - 46, y + 24), (x - 46, y - 26), (x, y - 44), (x + 46, y - 26), (x + 46, y + 24)], True), "#e6d3a2", 3.6)


def storehouse(p):
    """객주의 창고. 말총, 미역, 귤, 옷감."""
    wash(p, "#c9a878", y1=830, streak="#dcc296")
    for i in range(11):
        p.line([(i * 200 - 80, T), (i * 200 - 80, 830)], 3, a=.45)
    for j in range(3):
        y = 330 + j * 160
        p.shape(box(1050, y, 1800, y + 18), "#6f4e38", 4)
        for i in range(6):
            x = 1080 + i * 118
            if j == 0:
                p.shape(box(x, y - 60, x + 92, y), ("#a8574a", "#5f7a94", "#d9b45a", "#7a8f6a")[i % 4], 3.4)
                p.line([(x, y - 30), (x + 92, y - 30)], 2.4)
            elif j == 1:
                p.shape([(x, y - 54), (x + 96, y - 54), (x + 80, y), (x + 14, y)], "#b08a4c", 3.4)
                for k in range(4):
                    p.shape(oval(x + 20 + k * 19, y - 62, 13, 13), "#e8913a", 2.2)
            else:
                p.shape(oval(x + 46, y - 40, 44, 38, n=12), "#3f5a4a" if i % 2 else "#2f2a28", 3.4)
    floor(p, 830, "#a8845a", False)
    for x, y in ((130, 860), (250, 868), (190, 806)):
        p.shape(curve([(x - 66, y + 30), (x - 66, y - 34), (x, y - 58), (x + 66, y - 34), (x + 66, y + 30)], True), "#e6d3a2", 4)


def storm_sea(p):
    wash(p, "#4a5664", y1=560, streak="#6d7a88")
    for i, (y, c) in enumerate(((470, "#4f6a7a"), (590, "#456072"), (720, "#3a5468"))):
        pts = [(L, y)]
        for k in range(9):
            pts += [(L + k * 250 + i * 60, y), (L + k * 250 + 110 + i * 60, y - 110), (L + k * 250 + 190 + i * 60, y - 40)]
        p.shape(curve(pts + [(R + 200, y), (R + 200, B), (L, B)], True), c, 4.4)
        for k in range(8):
            p.line(curve([(L + k * 250 + 60 + i * 60, y - 80), (L + k * 250 + 112 + i * 60, y - 108), (L + k * 250 + 176 + i * 60, y - 52)]), 6, "#dfe8e6", double=False)
    for x, y, a in ((620, 560, -.3), (1320, 500, .35)):
        q = lambda pts: [(x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)) for u, v in pts]
        p.line(q([(0, -20), (4, -230)]), 7, "#5a4232")
        p.shape(q([(-60, -220), (60, -226), (50, -120), (-20, -80)]), "#cfc09a", 4)
        p.shape(q([(-160, -46), (166, -56), (130, 26), (-128, 26)]), "#6f5038", 4.6)


def geumgang(p):
    """금강산 일만이천봉."""
    wash(p, "#d3e0dc", y1=850, streak="#f6f6ea")
    r = random.Random(41)
    for j, (y, c) in enumerate(((560, "#c4cdca"), (680, "#aab8b2"), (800, "#8fa39a"))):
        x = L
        while x < R:
            w, h = r.uniform(60, 110), r.uniform(200, 430) - j * 60
            p.shape([(x, y), (x + w * .2, y - h * .7), (x + w * .45, y - h), (x + w * .62, y - h * .82), (x + w, y - h * .2), (x + w * 1.1, y)], c, 3.8, dx=5)
            p.line([(x + w * .5, y - h * .9), (x + w * .55, y - h * .3)], 2.2, a=.5, double=False)
            x += w * .82
        p.dry(L, y - 50, R, y + 20, "#f3f3ea", 12, .55)
    for i in range(10):
        x = L + i * 215
        p.shape(oval(x, 800 - (i * 31) % 40, 90, 44, n=12), "#d98a7a" if i % 3 == 0 else "#6f8f62", 3.6, smooth=True, amp=5)
    ground(p, [(L, 830), (700, 812), (1300, 834), (R, 820)], "#a9b07c", n=22)


def throne(p):
    """조선 궁궐의 어좌."""
    wash(p, "#7a4a3c", y1=800, streak="#94604c")
    p.shape(box(560, 130, 1360, 700), "#33506a", 5.5, dx=8)
    p.shape(oval(740, 250, 52, 52), "#c8503c", 3.4)
    p.shape(oval(1180, 250, 52, 52), "#f3ead2", 3.4)
    p.shape([(580, 700), (700, 470), (800, 560), (960, 370), (1110, 560), (1220, 460), (1340, 700)], "#4f7f6a", 4.4)
    p.shape(box(800, 600, 1120, 800), "#a8332f", 4.6)
    p.shape(box(780, 580, 1140, 616), GOLD, 3.6)
    for x in (130, 460, 1460, 1790):
        p.shape(box(x - 34, T, x + 34, 800), "#a8332f", 4.6, dx=6)
    p.shape(box(L, 60, R, 110), "#4f7058", 4.4)
    floor(p, 800, "#a8784f", False)
    p.shape(box(500, 800, 1420, 850), "#8a5a3e", 4.4)


# ---- 라이트 형제 편
def bikeshop(p, night=False):
    c = "#6a5a4a" if night else "#d3bd92"
    wash(p, c, y1=830, streak=mix(c, "#ffffff", .3))
    p.shape(box(140, 200, 520, 560), "#2f3c58" if night else "#dcebe6", 6, dx=8)
    p.line([(330, 200), (330, 560)], 4)
    p.line([(140, 380), (520, 380)], 4)
    for x in (1240, 1600):                                     # 벽에 걸린 자전거 바퀴
        p.shape(oval(x, 330, 120, 120), None, 7, line="#3a3634")
        for i in range(8):
            a = math.pi * i / 8
            p.line([(x - math.cos(a) * 118, 330 - math.sin(a) * 118), (x + math.cos(a) * 118, 330 + math.sin(a) * 118)], 1.8, "#5f6468", double=False)
    p.line([(700, 200), (700, 330)], 6, "#5a4232")
    for i in range(6):
        p.line([(640 + i * 60, 240), (640 + i * 60, 330 + (i % 3) * 20)], 7, "#6f6a64", double=False)
    p.line([(610, 236), (980, 236)], 8, "#5a4232")
    floor(p, 830, "#8a6a4a" if not night else "#4f4238")
    p.shape(box(1060, 640, 1780, 680), "#8a6444", 4.6)
    for x in (1090, 1730):
        p.shape(box(x, 680, x + 26, 900), "#7a5638", 4)
    p.shape(box(1240, 560, 1560, 640), "#c9a070", 4.4)
    p.shape(box(1260, 580, 1330, 624), "#5a4a3c", 3)
    if night:
        p.c.drawCircle(980, 660, 460, fill("#f0b45c", .28, 100))


def parlor(p):
    """벽지와 난로가 있는 19세기 거실."""
    wash(p, "#c9b48c", y1=820, streak="#ddcaa2")
    for i in range(24):
        p.line([(L + i * 92, 60), (L + i * 92, 640)], 2.4, "#a8895c", a=.5, double=False)
    p.shape(box(L, 640, R, 820), "#8a6444", 4)
    p.shape(box(170, 170, 450, 560), "#dcebe6", 6, dx=8)
    p.line([(310, 170), (310, 560)], 4)
    p.line([(170, 360), (450, 360)], 4)
    for x in (140, 440):
        p.shape([(x, 150), (x + 50, 150), (x + 36, 590), (x + 8, 590)], "#7a8f6a", 4)
    p.shape(box(1330, 520, 1750, 820), "#a85a44", 5)
    p.shape(box(1430, 610, 1650, 820), "#2f2622", 4)
    p.shape(box(1290, 490, 1790, 526), "#6f4e38", 4.6)
    p.shape(oval(1540, 330, 88, 110), "#e6dcc0", 6)
    p.line(curve([(1480, 370), (1530, 320), (1600, 360)]), 4, "#7a8f6a")
    p.shape(box(1370, 440, 1410, 490), "#c9a45c", 3.4)
    floor(p, 820, "#a07a54")
    p.shape(oval(900, 960, 620, 70), "#a8574a", 4)


def dunes(p, shed=True, cold=False):
    """키티호크 모래 언덕."""
    wash(p, "#c3ced2" if cold else "#d3e4e4", y1=600, streak="#e3e8e6" if cold else "#f6f6e6")
    sea(p, 560, "#5f8f9c", "#e6f2ee", 20)
    ground(p, [(L, 600), (300, 560), (700, 640), (1100, 610), (1500, 470), (1760, 430), (R, 470)], "#e3cf9e", n=16)
    if shed:
        p.shape(box(180, 520, 470, 690), "#a88a62", 4.6)
        p.shape([(160, 526), (325, 430), (490, 526)], "#7a6248", 4.6)
        p.shape(box(230, 560, 420, 690), "#4f4238", 4)
        for i in range(1, 5):
            p.line([(180 + i * 58, 524), (180 + i * 58, 690)], 2.2, a=.5, double=False)
    ground(p, [(L, 720), (600, 690), (1200, 740), (R, 700)], "#d9c08a", n=22)
    for x in (90, 620, 1410, 1730):
        for k in range(5):
            p.line([(x + k * 9, 760), (x - 14 + k * 16, 712)], 3, "#8a9a5e", double=False)
    ground(p, [(L, 880), (900, 862), (R, 880)], "#cdb27a", n=20)


def potomac(p):
    """강 위의 배와 발사대."""
    wash(p, "#b9c4c8", y1=560, streak="#d9e0e0")
    ground(p, [(L, 520), (500, 470), (1100, 510), (1600, 460), (R, 490)], "#8f9f8c")
    sea(p, 530, "#5f8088", "#dce8e4", 30)
    p.shape([(900, 700), (1600, 700), (1560, 800), (940, 800)], "#6f4e38", 4.6)
    p.shape(box(960, 520, 1540, 700), "#cdb890", 4.6)
    for x in (1010, 1150, 1290, 1430):
        p.shape(box(x, 570, x + 70, 650), "#4a4a50", 3.4)
    p.shape(box(930, 490, 1570, 522), "#7a6248", 4)
    for x in (980, 1500):
        p.line([(x, 490), (x, 400)], 7, "#5a4232")
    p.line([(700, 402), (1580, 396)], 9, "#5a4232")
    ground(p, [(L, 860), (700, 845), (R, 865)], "#a89a72", n=20)


def pasture(p, crowd=False):
    """소 풀밭, 또는 프랑스 경마장."""
    wash(p, "#cfe2e2", y1=640, streak="#f4f6e6")
    ground(p, [(L, 560), (700, 530), (1300, 560), (R, 535)], "#8fab7a")
    for i in range(12):
        tree(p, 20 + i * 178, 600, 120 + (i * 37) % 60, "#6f9560", seed=i)
    ground(p, [(L, 620), (900, 606), (R, 622)], "#a9bd76", n=24)
    if crowd:
        p.shape(box(1180, 470, 1860, 690), "#d9c09a", 4.6)
        p.shape([(1150, 474), (1210, 400), (1860, 400), (1900, 474)], "#a8574a", 4.6)
        r = random.Random(6)
        for j in range(3):
            for i in range(15):
                x, y = 1210 + i * 44 + j * 12, 540 + j * 50
                p.shape(oval(x, y, 14, 17), "#ecc6a0", 2.4)
                p.shape(oval(x, y + 32, 20, 20), r.choice(["#5f6a7a", "#7a5a4a", "#4f6a5a", "#8a6a7a"]), 2.4)
                p.shape(box(x - 14, y - 26, x + 14, y - 12), r.choice(["#2f2a28", "#5a4632"]), 2)
    else:
        for x, y, k in ((1340, 700, 1.0), (1620, 680, .8)):
            q = lambda pts: [(x + a * k, y + b * k) for a, b in pts]
            for a in (-60, -30, 40, 66):
                p.line(q([(a, -10), (a, 50)]), 9 * k, "#6d4f3a", double=False)
            p.shape(curve(q([(-84, -60), (0, -72), (80, -62), (86, 0), (0, 14), (-80, 2)]), True), "#f1e6d0", 4)
            p.block(curve(q([(-30, -66), (20, -68), (24, -20), (-20, -16)]), True), "#6d4f3a", 0, 0)
            p.shape(curve(q([(80, -66), (126, -84), (140, -54), (100, -34)]), True), "#6d4f3a", 3.6)
    ground(p, [(L, 860), (800, 846), (R, 862)], "#93a862", n=20)


def plane(c, t, dur, kind="flyer", tail=True, pilot=True, x0=700, x1=1300, y0=560, y1=420, k=1.0, t0=0.0, tilt=0.0, prop=True):
    """날아가는 글라이더나 비행기. t0 부터 끝까지 x0→x1, y0→y1."""
    q = clamp((t - t0) / max(.1, dur - t0), 0, 1)
    x, y = lerp(x0, x1, q), lerp(y0, y1, ease(q)) + math.sin(t * 2.3) * 7
    c.save()
    c.translate(x, y)
    c.rotate(tilt + math.sin(t * 1.7) * 2)
    c.scale(k, k)
    p = Pen(c, 5)
    for dy in (0, -86):
        p.shape([(-230, dy - 4), (-190, dy - 22), (230, dy - 24), (212, dy - 2)], "#f3ead2", 4, dx=3)
        for i in range(1, 8):
            p.line([(-220 + i * 54, dy - 3), (-196 + i * 54, dy - 22)], 2, a=.6, double=False)
    for i in (-190, -100, -30, 40, 110, 196):
        p.line([(i, -4), (i + 8, -92)], 4, "#8a6444", double=False)
    p.line([(-190, -4), (-92, -92)], 1.6, double=False)
    p.line([(196, -4), (118, -92)], 1.6, double=False)
    p.line([(120, -20), (300, -44)], 4, "#8a6444", double=False)      # 앞 승강타
    p.line([(120, -2), (300, -30)], 4, "#8a6444", double=False)
    p.shape([(280, -50), (360, -58), (372, -44), (292, -34)], "#f3ead2", 3.4)
    if tail:                                                          # 뒤 방향타
        p.line([(-120, -20), (-290, -34)], 4, "#8a6444", double=False)
        p.shape([(-330, -84), (-284, -88), (-282, -6), (-326, -4)], "#f3ead2", 3.4)
    if pilot:
        p.shape(curve([(-60, -14), (-20, -34), (40, -34), (62, -18), (20, -8), (-40, -6)], True), "#4a4a50", 3)   # 엎드린 사람
        p.shape(oval(74, -28, 14, 14), "#ecc6a0", 3)
    if kind == "flyer":
        p.shape(box(-26, -58, 26, -36), "#6f6a64", 3)
        if prop:
            a = t * 38
            for px in (-150, 156):
                p.shape(oval(px, -48, 8, 58 * abs(math.cos(a)) + 6), "#c9a070", 2.6)
        p.line([(-140, 20), (150, 14)], 5, "#8a6444", double=False)
    c.restore()


SETS |= {f.__name__: f for f in (vienna, ward, washroom, lecture, ur_street, ur_house, gulf_dock, dig, museum, jeju, jeju_port, storehouse, storm_sea, geumgang, throne, bikeshop, parlor, dunes, potomac, pasture)}
SETS |= {
    "vienna_dusk": lambda p: vienna(p, True), "ward_night": lambda p: ward(p, True), "ur_night": lambda p: ur_street(p, True), "ur_house_night": lambda p: ur_house(p, True),
    "jeju_storm": lambda p: jeju(p, True), "bikeshop_night": lambda p: bikeshop(p, True), "dunes_cold": lambda p: dunes(p, True, True), "dunes_bare": lambda p: dunes(p, False), "lemans": lambda p: pasture(p, True),
}
