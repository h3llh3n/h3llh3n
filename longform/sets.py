"""배경 그림. 한 장을 그려 두고 카메라와 인물, 연기, 눈만 움직인다."""
import math
import random

import numpy as np
import skia

from .ink import H, INK, Pen, TAU, W, box, clamp, curve, ease, fill, lerp, mix, oval, path, stroke

L, R, T, B = -110, W + 110, -70, H + 70
BLUE, RED, CREAM, GOLD = "#34507e", "#b8453a", "#efe4c8", "#d8a843"


def wash(p, col, y0=T, y1=B, streak=None, n=22, a=.22):
    p.c.drawRect(skia.Rect(L, y0, R, y1), fill(col))
    p.dry(L, y0, R, y1, streak or mix(col, "#ffffff", .35), n, a, 40)


def ground(p, pts, col, line=True, dark=.15, n=14):
    q = [(pts[0][0], B)] + list(curve(pts) if len(pts) > 2 else pts) + [(pts[-1][0], B)]
    p.block(q, col, 0, 0)
    y = min(y for _, y in pts)
    p.c.save()
    p.c.clipPath(path(q), True)
    p.dry(L, y, R, B, mix(col, INK, dark), n, .25)
    p.c.restore()
    if line:
        p.line(pts, 4.5, smooth=len(pts) > 2)


def house(p, x, y, w, h, col, roof, wins=(2, 3), seed=0, broken=False, pitch=.35):
    r = random.Random(seed)
    p.shape(box(x, y - h, x + w, y), col, 4, dx=8, dy=5)
    if roof:
        p.shape([(x - 12, y - h), (x + w * .5, y - h - w * pitch), (x + w + 12, y - h)], roof, 4, dx=7)
    nx, ny = wins
    for i in range(nx):
        for j in range(ny):
            wx, wy = x + w * (i + .5) / nx, y - h + h * (j + .55) / (ny + .3)
            ww, wh = w / nx * .2, h / ny * .24
            p.shape(box(wx - ww, wy - wh, wx + ww, wy + wh), "#3c3b41" if not broken or r.random() < .7 else "#d8743c", 2.8, dx=3)
            p.line([(wx, wy - wh), (wx, wy + wh)], 1.8, double=False)


def tree(p, x, y, h, col="#6f8a5e", bare=False, seed=0):
    r = random.Random(seed)
    p.line([(x, y), (x + r.uniform(-8, 8), y - h * .55), (x + r.uniform(-14, 14), y - h)], 9 if bare else 7, "#4b3d33", smooth=True)
    if bare:
        for i in range(8):
            k, d = r.uniform(.35, .95), r.choice((-1, 1))
            q = (x + d * h * r.uniform(.15, .32), y - h * k - h * r.uniform(.1, .25))
            p.line([(x, y - h * k), q], 3.6, "#4b3d33", double=False)
    else:
        p.shape(oval(x, y - h * .8, h * .3, h * .38, n=9), col, 3.4, smooth=True, dx=8, amp=3)
        p.hatch(x - h * .15, y - h * .95, x + h * .1, y - h * .65, 4, 2)


def dome(p, x, y, w, h, col, tower="#e9dcc0"):
    """양파 돔 탑."""
    p.shape(box(x - w * .32, y - h * .55, x + w * .32, y), tower, 3.6, dx=6)
    p.shape(box(x - w * .1, y - h * .4, x + w * .1, y - h * .2), "#4a4348", 2.4)
    p.shape([(x - w * .3, y - h * .55), (x - w * .5, y - h * .7), (x - w * .22, y - h * .84), (x, y - h),
             (x + w * .22, y - h * .84), (x + w * .5, y - h * .7), (x + w * .3, y - h * .55)], col, 3.8, smooth=True, dx=6)
    p.line([(x - w * .3, y - h * .62), (x - w * .1, y - h * .84)], 2.2, double=False)
    p.line([(x, y - h), (x, y - h - w * .42)], 3.4, double=False)
    p.line([(x - w * .13, y - h - w * .27), (x + w * .13, y - h - w * .27)], 3, double=False)


def moscow_line(p, y, k=1.0, night=False, seed=4):
    r = random.Random(seed)
    cols = ["#c9604a", "#6f9a86", GOLD, "#5c7ba6", "#b98a4a"]
    if night:
        cols = [mix(c, "#4a1f24", .55) for c in cols]
    wall = "#8a4a44" if night else "#e7d8ba"
    for i in range(20):
        x = L + i * 115 + r.uniform(-20, 20)
        house(p, x, y, r.uniform(80, 130) * k, r.uniform(50, 105) * k, mix(wall, r.choice(cols), .22), r.choice(cols), (2, 1), i)
    for i in range(9):
        dome(p, 90 + i * 225 + r.uniform(-40, 40), y + 4, r.uniform(70, 110) * k, r.uniform(200, 350) * k, r.choice(cols), wall)


def hill_moscow(p):
    wash(p, "#e9cfa2", y1=700, streak="#f6e6c4")
    p.dry(L, 80, R, 420, "#d99a72", 14, .3)
    moscow_line(p, 640, .85)
    ground(p, [(L, 640), (500, 628), (1200, 645), (R, 630)], "#c9b27a")
    ground(p, [(L, 800), (420, 770), (980, 800), (1500, 850), (R, 830)], "#93905c", n=22)
    tree(p, 1750, 860, 330, "#7f8a56", seed=3)


def moscow_fire(p):
    wash(p, "#5a2226", y1=760, streak="#c9502e", a=.4)
    p.dry(L, 250, R, 720, "#e8873a", 34, .4, 60)
    moscow_line(p, 760, 1.15, True)
    ground(p, [(L, 760), (900, 750), (R, 765)], "#33191c")


def ajaccio(p):
    wash(p, "#a9cfd0", y1=560)
    p.c.drawRect(skia.Rect(L, 540, R, B), fill("#4f93a3"))
    p.dry(L, 550, R, 790, "#cfe6e0", 26, .4)
    ground(p, [(860, 870), (1060, 640), (1250, 400), (1480, 300), (1700, 390), (R, 330)], "#93a283")
    r = random.Random(8)
    for i in range(13):
        house(p, 1080 + (i % 7) * 125, 660 + i // 7 * 130, 110, r.uniform(130, 220), r.choice(["#e9cf9c", "#e2a77c", "#f0e2c2", "#d98d6c"]), "#b8634a", (2, 3), i, pitch=.22)
    for x in (260, 560):
        p.shape([(x - 90, 690), (x + 100, 690), (x + 70, 735), (x - 60, 735)], "#8a5a3c", 4)
        p.line([(x, 690), (x, 480)], 5)
        p.shape([(x + 6, 490), (x + 95, 660), (x + 6, 665)], CREAM, 3.6)
    ground(p, [(L, 860), (700, 850), (1300, 862), (R, 850)], "#d9bd8c")
    for i in range(16):
        p.line([(i * 135 - 90, 865), (i * 135 - 110, 930)], 3, a=.6)


def classroom(p):
    wash(p, "#b7ab8a", y1=830, streak="#cfc3a0")
    p.c.drawRect(skia.Rect(L, 830, R, B), fill("#8a6a4a"))
    p.line([(L, 830), (R, 830)], 5)
    for i in range(12):
        p.line([(i * 190 - 100, B), (i * 150 + 130, 832)], 2.4, a=.6, double=False)
    for x in (170, 1510):
        p.shape([(x, 640), (x, 260), (x + 110, 170), (x + 220, 260), (x + 220, 640)], "#dfe9e2", 5, dx=9)
        p.line([(x + 110, 170), (x + 110, 640)], 3.4)
        for y in (330, 440, 550):
            p.line([(x, y), (x + 220, y)], 3)
    p.shape(box(620, 210, 1300, 560), "#3f5049", 6, dx=10, dy=8)
    p.shape(curve([(760, 300), (860, 270), (930, 340), (900, 430), (800, 450), (740, 380)], True), None, 3, line="#dfe6d8")
    p.line([(1000, 320), (1220, 320)], 3, "#dfe6d8")
    p.line([(1000, 370), (1180, 370)], 3, "#dfe6d8")
    p.line([(1000, 420), (1200, 420)], 3, "#dfe6d8")


def dorm(p):
    wash(p, "#2f3a4f", streak="#46536d")
    p.shape(box(1250, 170, 1560, 560), "#1d2740", 6)
    p.shape(oval(1450, 290, 46, 46), "#f2e7c4", 3)
    p.line([(1405, 170), (1405, 560)], 5)
    p.line([(1250, 365), (1560, 365)], 5)
    p.c.drawCircle(760, 640, 420, fill("#f0b45c", .30, 90))
    ground(p, [(L, 850), (R, 850)], "#54483f")
    for i in range(3):
        for x in range(11):
            r = random.Random(i * 20 + x)
            p.shape(box(130 + x * 30, 330 + i * 130 - r.uniform(70, 105), 156 + x * 30, 330 + i * 130), r.choice(["#8a4a42", "#4f6f72", "#b08a4c", "#6a5670"]), 2.6, dx=2)
        p.shape(box(110, 330 + i * 130, 480, 346 + i * 130), "#6b4c38", 3.4)


def paris(p):
    wash(p, "#c3cdb9", y1=860, streak="#e4e6cf")
    r = random.Random(12)
    for i in range(6):
        x = L + i * 210 if i < 3 else 1190 + (i - 3) * 270
        house(p, x, 830, 205 if i < 3 else 262, r.uniform(520, 640), r.choice(["#d9c6a0", "#c9b2a0", "#b9bda4", "#d8b088"]), "#5d6470", (3, 5), i, pitch=.25)
    p.shape([(620, 830), (620, 420), (690, 420), (690, 370), (760, 370), (760, 420), (980, 420), (980, 370), (1050, 370), (1050, 420), (1110, 420), (1110, 830)], "#8f8f86", 5)
    for i in range(10):
        p.line([(640 + i * 46, 470 + i % 3 * 90), (680 + i * 46, 472 + i % 3 * 90)], 2.4)
    ground(p, [(L, 830), (900, 822), (R, 832)], "#b09c7c", n=26)
    for i, x in enumerate((1240, 1330, 1430, 1290, 1390)):
        p.shape(oval(x, 860 - i // 3 * 95, 52, 58), "#8f633e", 4)
        p.line([(x - 50, 850 - i // 3 * 95), (x + 50, 850 - i // 3 * 95)], 4)


def cannon(p, x, y, k=1.0, col="#6f7a72"):
    q = lambda pts: [(x + a * k, y + b * k) for a, b in pts]
    p.shape(q([(-120, -60), (-150, -14), (-10, -64), (0, -92)]), "#8a6444", 3.8)
    p.shape(q([(-60, -112), (150, -170), (158, -138), (-46, -70), (-74, -84)]), col, 4)
    p.shape([(x + a, y + b) for a, b in oval(0, -52 * k, 54 * k, 54 * k)], "#a97c50", 5)
    p.shape([(x + a, y + b) for a, b in oval(0, -52 * k, 38 * k, 38 * k)], "#5a4a40", 3)
    for i in range(6):
        a = i * TAU / 12
        p.line(q([(math.cos(a) * 50, -52 + math.sin(a) * 50), (-math.cos(a) * 50, -52 - math.sin(a) * 50)]), 5, "#a97c50", double=False)


def ship(p, x, y, k=1.0, sail=CREAM):
    q = lambda pts: [(x + a * k, y + b * k) for a, b in pts]
    p.shape(q([(-120, -36), (130, -44), (100, 14), (-96, 14)]), "#6f4e38", 3.6)
    p.line(q([(-104, -14), (112, -18)]), 5, "#e6c884")
    for mx, h in ((-62, 170), (10, 210), (74, 160)):
        p.line(q([(mx, -38), (mx, -38 - h)]), 4)
        for j in range(2):
            y0 = -50 - h * (.08 + j * .44)
            p.shape(q([(mx - 34, y0), (mx + 36, y0), (mx + 28, y0 - h * .36), (mx - 26, y0 - h * .36)]), sail, 3)


def toulon(p):
    wash(p, "#dcc8a0", y1=560)
    ground(p, [(1050, 560), (1200, 500), (1420, 420), (1750, 390), (R, 430)], "#a59a74")
    p.c.drawRect(skia.Rect(L, 545, R, B), fill("#5d8c96"))
    p.line([(L, 545), (R, 545)], 3)
    p.dry(L, 555, R, 780, "#d6e6dc", 24, .4)
    for x, y, k in ((820, 600, .7), (1120, 650, .85), (1480, 700, 1.0)):
        ship(p, x, y, k)
    ground(p, [(L, 760), (400, 750), (800, 800), (1300, 860), (R, 850)], "#b7985f", n=24)
    for i in range(9):
        p.shape(oval(620 + i * 62, 838 + (i % 2) * 8, 42, 26, n=14), "#cdb284", 3.4)
    cannon(p, 860, 850, 1.1)
    cannon(p, 1240, 890, 1.1)


def alps(p):
    wash(p, "#b3cbd2", y1=700, streak="#e6efe9")
    for pts, col in (([(L, 520), (200, 220), (420, 460), (680, 140), (980, 480), (1240, 200), (1500, 430), (1760, 160), (R, 420)], "#8fa3ad"),
                     ([(L, 640), (320, 420), (620, 620), (940, 400), (1300, 640), (1650, 430), (R, 620)], "#c9d3d0")):
        p.shape([(L, B)] + pts + [(R, B)], col, 4.5)
        for x, y in pts[1::2]:
            p.shape([(x, y), (x - 70, y + 90), (x - 20, y + 70), (x + 10, y + 105), (x + 66, y + 84)], "#f6f3e6", 3, dx=2)
            p.hatch(x + 10, y + 100, x + 90, y + 210, 5, 2.4, .6)
    ground(p, [(L, 860), (600, 800), (1200, 820), (R, 770)], "#eee8d6", n=20)


def egypt(p):
    wash(p, "#f0d79c", y1=760, streak="#fbeec6")
    p.shape(oval(1560, 210, 78, 78), "#e8854a", 3.6)
    for x, y, k in ((1120, 740, 1.0), (1540, 750, .72), (760, 740, .5)):
        p.shape([(x - 330 * k, y), (x, y - 430 * k), (x + 330 * k, y)], "#dcae66", 4.6)
        p.shape([(x, y - 430 * k), (x + 330 * k, y), (x + 90 * k, y)], "#b98548", 3, dx=2)
        for i in range(1, 7):
            yy = y - 430 * k * i / 7
            ww = 330 * k * (1 - i / 7)
            p.line([(x - ww, yy), (x + 90 * k * (1 - i / 7), yy)], 1.8, a=.5, double=False)
    ground(p, [(L, 760), (700, 735), (1300, 750), (R, 740)], "#e2bd78", n=30)
    ground(p, [(L, 900), (500, 870), (1200, 905), (R, 880)], "#cf9f58", n=20)


def notredame(p):
    wash(p, "#8d8494", y1=860, streak="#a79db0")
    for i in range(6):
        x = i * 380 - 60
        p.shape(box(x, 150, x + 70, 860), "#c9bda6", 4.5, dx=8)
        p.line([(x + 24, 160), (x + 24, 850)], 2.4, a=.6)
        p.shape([(x + 70, 400), (x + 120, 230), (x + 225, 130), (x + 330, 230), (x + 380, 400)], None, 6)
        if i in (0, 1, 3, 4):
            p.shape([(x + 130, 640), (x + 130, 400), (x + 225, 280), (x + 320, 400), (x + 320, 640)], "#4a5a86", 4)
            for j, col in enumerate(("#c9604a", GOLD, "#6f9a86", "#c9604a", "#5c7ba6", GOLD)):
                p.shape(oval(x + 180 + (j % 2) * 90, 400 + j // 2 * 85, 30, 34, n=12), col, 3)
    p.shape(oval(995, 330, 120, 120), "#4a5a86", 5)
    for i in range(10):
        a = i * TAU / 10
        p.shape(oval(995 + math.cos(a) * 78, 330 + math.sin(a) * 78, 21, 21, n=12), ("#c9604a", GOLD, "#8fb3a2")[i % 3], 2.8)
    for x in (560, 1380):
        p.shape([(x - 70, 150), (x + 70, 150), (x + 58, 560), (x, 520), (x - 58, 560)], RED, 4, dx=8)
        for y in (230, 330, 430):
            p.shape(oval(x, y, 15, 18, n=10), GOLD, 2.4)
    p.c.drawRect(skia.Rect(L, 860, R, B), fill("#6d5a5a"))
    p.line([(L, 860), (R, 860)], 5)
    p.shape([(700, 862), (1290, 862), (1500, B), (500, B)], "#a83a3c", 4.5)


def study(p, night=False):
    wall = "#4a5a5c" if night else "#7f9a8c"
    wash(p, wall, y1=850, streak=mix(wall, "#ffffff", .2))
    for i in range(12):
        p.line([(i * 180 - 60, T), (i * 180 - 60, 850)], 2, a=.35, double=False)
    p.shape(box(150, 140, 480, 640), "#22304a" if night else "#d8e6d6", 6, dx=8)
    p.line([(315, 140), (315, 640)], 4)
    p.line([(150, 390), (480, 390)], 4)
    for x0, d in ((118, 1), (512, -1)):
        p.shape([(x0, 110), (x0 + d * 100, 110), (x0 + d * 60, 420), (x0 + d * 10, 680), (x0 - d * 26, 680)], "#a8473e", 4.5, smooth=False, dx=8)
        p.hatch(min(x0, x0 + d * 50), 130, max(x0, x0 + d * 50), 640, 4, 2.4, 0)
    p.shape(box(790, 130, 1230, 440), GOLD, 5, dx=8)
    p.shape(box(812, 152, 1208, 418), "#cdb98a", 4)
    p.shape(curve([(850, 380), (900, 260), (990, 230), (1080, 280), (1170, 250), (1180, 370), (1040, 390)], True), "#8f9f74", 3)
    p.shape(box(1420, 210, 1780, 830), "#6f4e38", 5, dx=8)
    r = random.Random(5)
    for j in range(5):
        for i in range(10):
            hh = r.uniform(70, 98)
            p.shape(box(1436 + i * 33, 325 + j * 120 - hh, 1464 + i * 33, 325 + j * 120), r.choice(["#a8473e", "#4f6f72", "#c99a4c", "#6a5670", "#7f8a56"]), 2.4, dx=2)
        p.line([(1420, 327 + j * 120), (1780, 327 + j * 120)], 5)
    p.c.drawRect(skia.Rect(L, 850, R, B), fill("#7a5a42"))
    p.line([(L, 850), (R, 850)], 5)
    p.shape(oval(960, 960, 760, 90), "#9a4f42", 4)
    if night:
        p.c.drawCircle(960, 640, 480, fill("#f0b45c", .24, 100))


def table_front(p):
    p.shape([(620, 800), (1300, 800), (1350, 850), (570, 850)], "#8a5f3e", 5, dx=8)
    p.shape(box(600, 850, 1320, 880), "#6f4a30", 4)
    for x in (640, 1250):
        p.shape([(x, 880), (x + 36, 880), (x + 28, B), (x + 8, B)], "#6f4a30", 4)
    p.shape([(720, 838), (760, 806), (1120, 806), (1150, 838)], "#efe2bd", 3.4)
    p.line([(790, 828), (870, 815), (940, 830), (1080, 814)], 2.6, RED)
    p.shape([(1190, 806), (1196, 740), (1214, 740), (1220, 806)], "#f3ead2", 3)
    p.shape(oval(1205, 722, 8, 17, n=10), "#f2a53c", 2.4)


def austerlitz(p):
    wash(p, "#e8c48c", y1=700, streak="#f8e6bc")
    p.shape(oval(1330, 330, 105, 105), "#e2763c", 4)
    p.dry(1050, 180, 1650, 520, "#f6cf86", 18, .45)
    ground(p, [(L, 640), (500, 560), (1000, 610), (1500, 540), (R, 600)], "#a7a27a")
    ground(p, [(L, 850), (700, 800), (1300, 850), (R, 810)], "#7d8258", n=20)


def neman(p):
    wash(p, "#cfd7c0", y1=560, streak="#eef0dc")
    ground(p, [(L, 520), (600, 490), (1300, 520), (R, 480)], "#7f9468")
    for i in range(22):
        tree(p, L + i * 105, 535 + (i * 37) % 26, 150 + (i * 53) % 70, "#5f7a55", seed=i)
    p.c.drawRect(skia.Rect(L, 560, R, B), fill("#6f9aa0"))
    p.dry(L, 566, R, 795, "#d9e8df", 26, .4)
    p.line([(L, 560), (R, 560)], 4)
    for i in range(10):
        x = L + 70 + i * 215
        p.shape([(x - 60, 720), (x + 60, 720), (x + 44, 762), (x - 44, 762)], "#7a5638", 3.6)
    p.shape(box(L, 694, R, 724), "#b08a5c", 4)
    for i in range(46):
        p.line([(L + i * 47, 694), (L + i * 47, 724)], 2.2, double=False)
    ground(p, [(L, 860), (700, 830), (1400, 850), (R, 835)], "#93925f", n=20)


def village(p):
    wash(p, "#e6b878", y1=720, streak="#f6dca4")
    p.shape(oval(420, 200, 92, 92), "#dd6a36", 4)
    p.dry(200, 60, 760, 380, "#f2c46a", 14, .4)
    ground(p, [(L, 690), (800, 670), (R, 695)], "#b8995c", n=24)
    for i, (x, w) in enumerate(((900, 230), (1230, 270), (1600, 250))):
        y = 760
        p.shape([(x, y), (x, y - 150), (x + w * .2, y - 210), (x + w * .35, y - 130), (x + w * .55, y - 190), (x + w * .7, y - 110), (x + w, y - 170), (x + w, y)], "#4a3e38", 4.5)
        p.shape([(x + w * .5, y - 100), (x + w * .5, y - 330), (x + w * .68, y - 330), (x + w * .68, y - 100)], "#9a6a52", 4)
        for k in range(4):
            p.line([(x + k * w * .27, y - 150), (x + k * w * .27 + 40, y - 250)], 7, "#33292a")
    ground(p, [(L, 850), (600, 830), (1300, 855), (R, 840)], "#a3834c", n=26)
    p.shape(oval(640, 860, 80, 24), "#3a322d", 4)          # 말라버린 우물
    p.shape([(560, 860), (566, 940), (714, 940), (720, 860)], "#a59a88", 4.5)
    p.line([(566, 870), (566, 690)], 7, "#6f5138")
    p.line([(714, 870), (714, 690)], 7, "#6f5138")
    p.shape([(530, 700), (640, 630), (750, 700)], "#7a5a42", 4)


def manor(p):
    wash(p, "#a98a62", y1=850, streak="#c4a67c")
    for i in range(9):
        p.line([(L, 60 + i * 95), (R, 56 + i * 95)], 3, a=.55)
    p.shape(box(1330, 180, 1640, 560), "#bcd2c6", 6, dx=8)
    p.line([(1485, 180), (1485, 560)], 5)
    p.line([(1330, 370), (1640, 370)], 5)
    p.shape(box(260, 170, 640, 470), "#efe2bd", 4)
    p.line(curve([(300, 420), (380, 330), (460, 360), (540, 260), (600, 230)]), 4, RED)
    p.line(curve([(300, 230), (380, 260), (440, 220), (560, 340), (610, 420)]), 2.6)
    p.c.drawRect(skia.Rect(L, 850, R, B), fill("#6f5440"))
    p.line([(L, 850), (R, 850)], 5)


def borodino(p):
    wash(p, "#b9ae98", y1=700, streak="#d8cfb8")
    p.dry(L, 200, R, 620, "#6d655e", 26, .35, 70)
    ground(p, [(L, 640), (500, 600), (1000, 560), (1450, 600), (R, 640)], "#8d8661")
    p.shape([(880, 575), (930, 505), (1180, 495), (1250, 575)], "#8a6f4c", 4.5)
    for i in range(6):
        p.line([(920 + i * 56, 560), (930 + i * 56, 500)], 4)
    ground(p, [(L, 840), (600, 800), (1200, 830), (R, 800)], "#73704e", n=26)
    cannon(p, 420, 860, 1.15)
    cannon(p, 760, 880, 1.15)


def kremlin(p, sky="#c9502e", glow=True):
    wash(p, "#5d4a4c", y1=850, streak="#75605f")
    p.shape([(560, 700), (560, 270), (960, 110), (1360, 270), (1360, 700)], sky, 8, dx=0, dy=0)
    p.c.save()
    p.c.clipPath(path([(560, 700), (560, 270), (960, 110), (1360, 270), (1360, 700)]), True)
    p.dry(560, 120, 1360, 700, mix(sky, "#ffe0a0", .5), 20, .4)
    for x, h, col in ((660, 250, GOLD), (820, 330, "#6f9a86"), (1010, 290, "#c9604a"), (1190, 350, GOLD), (1310, 230, "#5c7ba6")):
        dome(p, x, 705, 95, h, mix(col, "#4a1f24", .45) if glow else mix(col, "#dfe6ee", .35), "#8a4a44" if glow else "#d9d6d2")
    p.c.restore()
    for x in (760, 960, 1160):
        p.line([(x, 120 if x == 960 else 190), (x, 700)], 6)
    p.line([(560, 440), (1360, 440)], 6)
    p.shape(box(530, 700, 1390, 735), "#a08a72", 5)
    for x in (300, 1560):
        p.shape(box(x - 40, T, x + 40, 850), "#8a6f5c", 5, dx=8)
        p.shape(box(x - 60, 800, x + 60, 850), "#a08a72", 4)
    p.c.drawRect(skia.Rect(L, 850, R, B), fill("#43343a"))
    p.line([(L, 850), (R, 850)], 5)


def palace(p):
    wash(p, "#a9c0c4", y1=850, streak="#c9dadb")
    for i in range(5):
        x = 90 + i * 430
        p.shape(box(x - 34, 120, x + 34, 850), "#f1e8d2", 4.5, dx=8)
        p.shape(box(x - 54, 100, x + 54, 135), GOLD, 4)
        p.shape(box(x - 54, 815, x + 54, 850), GOLD, 4)
        if i < 4:
            p.shape([(x + 110, 640), (x + 110, 290), (x + 215, 210), (x + 320, 290), (x + 320, 640)], "#e8eef0", 4.5)
            p.line([(x + 215, 210), (x + 215, 640)], 3)
            p.line([(x + 110, 430), (x + 320, 430)], 3)
    p.c.drawRect(skia.Rect(L, 850, R, B), fill("#c9b894"))
    p.line([(L, 850), (R, 850)], 5)
    for i in range(16):
        p.line([(i * 160 - 200, B), (i * 120 + 60, 852)], 2.4, a=.5, double=False)


def snowroad(p):
    wash(p, "#9fb0bd", y1=640, streak="#c9d5da")
    ground(p, [(L, 610), (600, 580), (1200, 615), (R, 580)], "#c4ced2")
    for i in range(15):
        tree(p, L + 40 + i * 145, 640 + (i * 41) % 40, 210 + (i * 67) % 130, bare=True, seed=i + 2)
    ground(p, [(L, 760), (700, 740), (1400, 765), (R, 745)], "#e6eaea", n=20)
    p.shape([(1420, 850), (1500, 760), (1680, 750), (1740, 840)], "#7a5a42", 4)          # 버려진 수레
    p.shape(oval(1500, 850, 58, 58), None, 6)
    p.shape([(1390, 880), (1500, 838), (1640, 850), (1760, 838), (1800, 890)], "#eef0ee", 3.4, smooth=True)
    ground(p, [(L, 900), (900, 880), (R, 905)], "#f3f3ee", n=14)


def berezina(p):
    wash(p, "#8fa0ad", y1=520, streak="#b9c6cc")
    ground(p, [(L, 480), (700, 455), (1300, 480), (R, 450)], "#c9d2d4")
    for i in range(12):
        tree(p, L + 60 + i * 180, 500, 160 + (i * 61) % 90, bare=True, seed=i + 40)
    p.c.drawRect(skia.Rect(L, 520, R, B), fill("#46606e"))
    p.dry(L, 530, R, 790, "#8fa9b2", 24, .4)
    r = random.Random(9)
    for i in range(26):
        x, y, w = r.uniform(L, R), r.uniform(545, 790), r.uniform(40, 120)
        p.shape([(x, y), (x + w * .5, y - 15), (x + w, y - 2), (x + w * .8, y + 14), (x + w * .2, y + 15)], "#e6eef0", 3)
    for i in range(13):
        x = L + i * 170
        p.line([(x, 690), (x - 16, 780)], 8, "#5a4232")
        p.line([(x + 40, 690), (x + 56, 780)], 8, "#5a4232")
    p.shape(box(L, 664, R, 694), "#a5835c", 4.4)
    for i in range(50):
        p.line([(L + i * 44, 664), (L + i * 44, 694)], 2.2, double=False)
    ground(p, [(L, 850), (700, 830), (1400, 855), (R, 840)], "#eceeea", n=16)


def elba(p):
    wash(p, "#b9d6d2", y1=560, streak="#e4f0e4")
    p.c.drawRect(skia.Rect(L, 520, R, B), fill("#4f9aa6"))
    p.dry(L, 530, R, 775, "#d6ece4", 26, .4)
    ship(p, 1430, 610, .7)
    ground(p, [(L, 520), (200, 400), (480, 440), (700, 560), (860, 830)], "#8fa27a")
    ground(p, [(L, 800), (600, 780), (1200, 830), (R, 860)], "#d9bf8a", n=22)
    house(p, 90, 800, 250, 230, "#efdcb0", "#b8634a", (3, 2), 3)
    tree(p, 440, 805, 300, "#6f8a5e", seed=5)


def waterloo(p):
    wash(p, "#7d8288", y1=620, streak="#a0a4a4")
    p.dry(L, T, R, 360, "#4d5158", 30, .4, 70)
    ground(p, [(L, 600), (600, 560), (1200, 590), (R, 550)], "#7f8560")
    house(p, 1480, 600, 190, 130, "#d9c6a0", "#a0523e", (3, 2), 6)
    house(p, 1680, 610, 130, 90, "#cdb890", "#a0523e", (2, 1), 7)
    ground(p, [(L, 800), (700, 770), (1300, 805), (R, 780)], "#77704e", n=30)
    r = random.Random(3)
    for i in range(12):
        x, y = r.uniform(0, W), r.uniform(840, 1040)
        p.shape(oval(x, y, r.uniform(60, 130), r.uniform(9, 17), n=16), "#9aa3a4", 3)


def helena(p):
    wash(p, "#c98f72", y1=640, streak="#ecc490")
    p.shape(oval(1400, 560, 90, 90), "#f0c26a", 4)
    p.c.drawRect(skia.Rect(L, 600, R, B), fill("#4d6d80"))
    p.dry(L, 610, R, 1000, "#e8b98c", 30, .35)
    p.line([(L, 600), (R, 600)], 4)
    p.shape([(L, B), (L, 700), (180, 740), (430, 800), (760, 830), (900, 860), (860, 960), (930, B)], "#5a4a48", 5.5)
    p.hatch(560, 860, 860, 1020, 12, 3, -.3)
    p.hatch(40, 800, 440, 1000, 12, 3, -.2)


def inkhills(p):
    wash(p, "#ece3cc", streak="#f8f2e0")
    r = random.Random(14)
    for j, (y, col) in enumerate(((560, "#c9c8b8"), (680, "#a3aa9c"), (800, "#7d8a80"))):
        pts = [(L, y)]
        x = L
        while x < R:
            x += r.uniform(90, 170)
            pts += [(x, y - r.uniform(90, 300 - j * 50)), (x + 90, y - r.uniform(0, 40))]
        pts.append((R + 200, y))
        p.shape([(L, B)] + pts + [(R + 200, B)], col, 3.4, smooth=False, dx=0)
        p.dry(L, y - 30, R, y + 90, "#f3ecd8", 14, .5)
    ground(p, [(L, 880), (700, 850), (1300, 885), (R, 870)], "#c9bd98", n=18)
    p.line(curve([(1560, 880), (1530, 720), (1600, 600), (1570, 480)]), 20, "#4b3d33")
    for x, y, w in ((1480, 520, 130), (1640, 470, 150), (1560, 400, 130), (1700, 580, 110)):
        p.shape(oval(x, y, w, 40, n=12), "#5f7a5e", 3.6, smooth=True, amp=4)


def room(p):
    wash(p, "#c9a98a", y1=830, streak="#e0c4a4")
    p.shape(box(1240, 130, 1700, 580), "#3a4a6c", 6, dx=8)
    r = random.Random(2)
    for i in range(7):
        h = r.uniform(110, 300)
        p.shape(box(1256 + i * 62, 575 - h, 1306 + i * 62, 575), "#56668a", 2.8, dx=2)
        for k in range(int(h / 40)):
            if r.random() < .6:
                p.block(box(1268 + i * 62, 590 - h + k * 38, 1284 + i * 62, 606 - h + k * 38), "#f0c26a", 0, 0)
    p.line([(1470, 130), (1470, 580)], 5)
    p.shape(box(180, 210, 470, 500), "#efe2c4", 4)
    p.shape([(210, 470), (290, 330), (350, 410), (400, 350), (445, 470)], "#8fa27a", 3)
    p.c.drawRect(skia.Rect(L, 830, R, B), fill("#8a6a52"))
    p.line([(L, 830), (R, 830)], 5)
    p.line([(900, T), (900, 150)], 4)
    p.shape([(820, 215), (860, 150), (940, 150), (980, 215)], "#d8743c", 4.4)
    p.c.drawCircle(900, 420, 330, fill("#ffdf9a", .30, 80))


def crossroads(p):
    wash(p, "#e8c79a", y1=660, streak="#f8e4bc")
    p.dry(L, 120, R, 480, "#d98d6c", 18, .3)
    ground(p, [(L, 640), (500, 590), (1100, 640), (1600, 580), (R, 620)], "#a3a276")
    ground(p, [(L, 760), (900, 700), (R, 750)], "#8a9262", n=24)
    p.shape([(820, B), (900, 860), (420, 690), (470, 676), (980, 800), (1450, 668), (1500, 684), (1060, 860), (1180, B)], "#dcc08c", 4.4)
    p.shape([(944, 860), (944, 420), (976, 420), (976, 860)], "#8a6444", 4.4)
    p.shape([(700, 470), (944, 455), (944, 540), (700, 545), (655, 508)], "#efe2bd", 4)
    p.shape([(976, 560), (1220, 570), (1266, 612), (1220, 650), (976, 640)], "#efe2bd", 4)


SETS = {f.__name__: f for f in (hill_moscow, moscow_fire, ajaccio, classroom, dorm, paris, toulon, alps, egypt, notredame, study,
                                austerlitz, neman, village, manor, borodino, kremlin, palace, snowroad, berezina, elba, waterloo,
                                helena, inkhills, room, crossroads)}
SETS["study_night"] = lambda p: study(p, True)
SETS["kremlin_snow"] = lambda p: kremlin(p, "#b9c6d4", False)
FRONT = {"study": table_front, "study_night": table_front, "manor": table_front}


# ---- 움직이는 효과: f(c, t, dur, **옵션)
def snow(c, t, dur, n=170, wind=120, a=.9):
    r = random.Random(6)
    for _ in range(n):
        d = r.random()
        x = (r.uniform(0, W + 200) - t * wind * (.5 + d)) % (W + 200) - 100
        y = (r.uniform(0, H) + t * (110 + 190 * d)) % (H + 40) - 20
        c.drawCircle(x + math.sin(t * 1.4 + y * .01) * 12, y, 2 + 5 * d, fill("#fdfcf6", a * (.4 + .6 * d)))


def rain(c, t, dur, n=150):
    r = random.Random(7)
    p = stroke("#dfe6e6", 2.4, .5)
    for _ in range(n):
        x, y = r.uniform(0, W + 300), (r.uniform(0, H) + t * r.uniform(1300, 1700)) % (H + 80) - 40
        c.drawLine(x - y * .16, y, x - y * .16 - 8, y + 46, p)


def smoke(c, t, dur, at=((400, 700),), col="#4a4240", k=1.0, a=.5):
    for j, (x, y) in enumerate(at):
        for i in range(9):
            q = (t * .13 + i / 9 + j * .21) % 1
            c.drawCircle(x + math.sin(i * 2.1 + t * .5) * 30 * k + q * 150 * k, y - q * 430 * k, (26 + 95 * q) * k,
                         fill(mix(col, "#cfc4b0", q * .5), a * math.sin(math.pi * min(1, q * 1.1)) ** .7, 7))


def fire(c, t, dur, at=((400, 740),), k=1.0):
    t = math.floor(t * 12) / 12
    for j, (x, y) in enumerate(at):
        for i, (col, s) in enumerate((("#c9402a", 1.0), ("#ee8434", .68), ("#f8cf62", .38))):
            r = random.Random(int(t * 12) * 31 + j * 7 + i)
            pts = [(x - 80 * s * k, y)]
            for m in range(5):
                q = (m + .5) / 5
                pts += [(x + (-80 + 160 * q) * s * k + r.uniform(-8, 8), y - (150 + 110 * math.sin(math.pi * q)) * s * k * r.uniform(.65, 1.15)),
                        (x + (-80 + 160 * (m + 1) / 5) * s * k, y - 55 * s * k)]
            pts[-1] = (x + 80 * s * k, y)
            c.drawPath(path(curve(pts, True, 5)), fill(col, .95))
            if i == 0:
                c.drawPath(path(curve(pts, False, 5), False), stroke(INK, 3.4, .8))


def blast(c, t, dur, at=((1020, 700),), every=2.6):
    for j, (x, y) in enumerate(at):
        q = (t + j * 1.1) % every
        if q < 1.6:
            for i in range(7):
                a = i * TAU / 7
                d = 70 * ease(q / .5)
                c.drawCircle(x + math.cos(a) * d + q * 30, y + math.sin(a) * d * .7 - q * 26, 34 + q * 34, fill("#efe8d8", .85 * (1 - q / 1.6), 4))
            if q < .16:
                pts = [(x + math.cos(i * TAU / 16) * (96 if i % 2 else 40), y + math.sin(i * TAU / 16) * (96 if i % 2 else 40)) for i in range(16)]
                c.drawPath(path(pts), fill("#f6b13c"))
                c.drawPath(path(pts), stroke(INK, 4))


def waves(c, t, dur, y0=560, y1=780, n=26, col="#eef4ea", x0=0, x1=W):
    r = random.Random(11)
    for _ in range(n):
        k = r.random()
        x = x0 + 60 + (r.uniform(0, x1 - x0) + t * 16 * (1 + k)) % max(1, x1 - x0 - 120)
        y = lerp(y0, y1, k) + math.sin(t * 1.3 + x) * 3
        w = 20 + 60 * k
        c.drawPath(path(curve([(x - w, y), (x - w / 3, y - 5), (x + w / 3, y + 3), (x + w, y - 1)]), False), stroke(col, 2 + 2 * k, .7))


def flicker(c, t, dur, x=1205, y=730, r=360):
    c.drawCircle(x, y, r * (1 + .04 * math.sin(t * 9) + .03 * math.sin(t * 23)), fill("#f6b85c", .20, 80))


def fog(c, t, dur, y=700, clear=.75):
    a = 1 - ease(t / (dur * clear))
    for i in range(12):
        x = (i * 230 + t * 26) % (W + 500) - 250
        c.drawOval(skia.Rect(x - 260, y - 70 + (i % 3) * 60, x + 260, y + 60 + (i % 3) * 60), fill("#f3ead2", .75 * a, 32))


def birds(c, t, dur, x=300, y=240, n=6, v=46):
    for i in range(n):
        bx, by = x + t * v + i * 46 - (i % 2) * 20, y + (i % 3) * 30 + math.sin(t + i) * 8
        f = math.sin(t * 8 + i) * 11
        c.drawPath(path(curve([(bx - 20, by - f), (bx - 7, by - 6), (bx, by), (bx + 7, by - 6), (bx + 20, by - f)]), False), stroke(INK, 3.4))


FX = {f.__name__: f for f in (snow, rain, smoke, fire, blast, waves, flicker, fog, birds)}


from . import sets_world  # noqa: E402  (위의 도구를 쓰므로 마지막에 불러온다)

SETS |= sets_world.SETS
FRONT |= sets_world.FRONT
FX["plane"] = sets_world.plane
