"""중동, 아시아, 북미, 유럽 편 배경. sets.py 와 같은 규칙으로 그리고 sets.SETS 에 합쳐 쓴다."""
import math
import random

import skia

from .ink import INK, TAU, box, curve, fill, mix, oval, path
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
