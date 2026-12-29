"""기초가 지루한 당신이 놓치고 있는 것"""
from ..props import *


def piano_scales(c, t, d):
    """메트로놈 옆 피아노. 손가락이 도레미파솔을 끝없이 오르내린다."""
    room(c, "#2a2f4a", "#4f4a68", "#4a3438", 1300, False)
    window(c, 640, 880, 300, 330, ("#1f2f5a", "#4a5a90"))
    rect(c, 0, 1290, W, 1420, "#2a1c22")
    rect(c, 0, 1400, W, 1424, "#a8464a")
    line(c, [(120, 1290), (200, 1040), (280, 1040), (360, 1290)], "#a86a42", 9)
    shape(c, [(120, 1290), (200, 1030), (280, 1030), (360, 1290)], "#a86a42")
    a = sin(t * pi * 2) * .42
    line(c, [(240, 1260), (240 + sin(a) * 260, 1260 - cos(a) * 260)], "#f0dcb0", 10)
    oval(c, 240 + sin(a) * 180, 1260 - cos(a) * 180, 22, 18, "#e2b04a")
    seq = [0, 1, 2, 3, 4, 3, 2, 1]
    beat = t * 3
    cur = seq[int(beat) % 8]
    f = beat % 1
    dn = sin(pi * min(1, f * 1.3))
    for i in range(9):
        x = i * 122 - 10
        pr = 16 * dn if i == cur + 2 else 0
        grad(c, x, 1424, x + 116, 1790 + pr, "#efe6d6", "#fffaf0" if not pr else "#ffe2a0", r=8)
    for i in (0, 1, 3, 4, 5, 7, 8):
        rect(c, i * 122 + 76, 1424, i * 122 + 142, 1630, "#1c1420", 7)
    rect(c, 0, 1806, W, H, "#3a2630")
    nx = seq[(int(beat) + 1) % 8]
    hx = lerp((cur + 2) * 122 + 48, (nx + 2) * 122 + 48, ease((f - .6) / .4))
    hand(c, hx, 1690 + 20 * dn - 20, 66, 1.05)
    for i in range(5):
        z = (t * .45 + i / 5) % 1
        x, y = 480 + i * 100 + 30 * sin(t + i), 1300 - 330 * z
        al = sin(pi * z) * .8
        oval(c, x, y, 19, 14, "#ffe0a0", al)
        line(c, [(x + 16, y), (x + 16, y - 62)], "#ffe0a0", 6, al)


def lighthouse_steps(c, t, d):
    """등대를 반으로 잘라 본 모습. 맨 아래 계단에서 한 칸씩 올라, 꼭대기 불빛에 가까워진다."""
    sky(c, "#1f2a52", "#4a5a8f", "#d08f7a")
    stars(c, t, 60, 1200, seed=15)
    grad(c, 0, 1700, W, H, "#2f5a7a", "#1a3450")
    for i in range(9):
        x = (i * 150 + t * 20) % 1300 - 100
        line(c, [(x, 1740 + (i * 37) % 130), (x + 90, 1740 + (i * 37) % 130)], "#8fb8d0", 6, .6)
    shape(c, [(160, 1800), (260, 1680), (820, 1680), (930, 1800)], "#4a4454")
    c.save()
    c.translate(540, 1800)
    c.scale(.84, .84)
    c.translate(-540, -1800)
    a = t * .8
    for s in (0, pi):
        q = cos(a + s)
        shape(c, [(540, 950), (540 + 900 * q, 860), (540 + 900 * q, 1080)], "#fff0b0", .2 + .12 * abs(q))
    shape(c, [(400, 1040), (680, 1040), (770, 1700), (310, 1700)], "#f0e6da")
    shape(c, [(424, 1060), (656, 1060), (738, 1690), (342, 1690)], "#6a4f62")
    rect(c, 370, 1010, 710, 1050, "#c9503f", 6)
    rect(c, 440, 880, 640, 1012, "#ffe9a0", 6)
    glow(c, 540, 950, 330, "#fff2b8", .85 + .1 * sin(t * 3))
    for x in (440, 540, 640):
        line(c, [(x, 880), (x, 1012)], "#4a3a48", 9)
    shape(c, [(410, 884), (670, 884), (540, 800)], "#c9503f")
    n = 20
    pt = lambda i: (540 + (1 if (i // 5) % 2 == 0 else -1) * lerp(-1, 1, (i % 5) / 4) * lerp(150, 78, i / n), 1686 - i * 29)
    for i in range(n):
        x, y = pt(i)
        rect(c, x - 40, y, x + 40, y + 14, "#d9a870" if i <= t / d * 14 else "#a87f6a", 3)
    k = t / d * 13.5
    i = int(k)
    e = ease((k - i) / .8)
    x0, y0 = pt(i)
    x1, y1 = pt(i + 1)
    f = 1 if x1 >= x0 else -1
    x, y = lerp(x0, x1, e), lerp(y0, y1, e) - 14 * sin(pi * e)
    glow(c, x, y - 60, 130, "#ffd79a", .7)
    person(c, x, y, t, .66, "walk", face=f, rim="#ffe9b8")
    c.restore()


def hyacinth_glass(c, t, d):
    """창가의 유리병. 알뿌리에서 하얀 뿌리가 먼저 물속을 채우고, 그다음에야 싹이 고개를 든다."""
    room(c, "#8a9fae", "#c9d3c9", "#b89a7a", 1700)
    window(c, 150, 860, 780, 700, ("#7fb4d6", "#e6f0dc"), frame="#e6dccb",
           inner=lambda: [cloud(c, (i * 330 + t * 22) % 1100, 1000 + i * 120, .9, "#ffffff", .7) for i in range(3)])
    k = ease(t / (d * .62))
    g = step(t, d * .55, d * .4)
    shade(c, 560, 1716, 230, 26, .25)
    p = curve([(430, 1300), (420, 1360), (340, 1440), (340, 1600), (400, 1706), (540, 1712), (680, 1706), (740, 1600), (740, 1440), (660, 1360), (650, 1300)])
    c.drawPath(p, fill("#dff2f6", .55))
    c.save()
    c.clipPath(p, True)
    rect(c, 300, 1400 + 4 * sin(t * 2), 780, 1720, "#7fbcd0", 0, .65)
    r = random.Random(4)
    for i in range(17):
        a, ln, s = (i - 8) * .15, r.uniform(210, 330), r.uniform(0, 6)
        pts = [(540 + (i - 8) * 9 + sin(a) * ln * q + 10 * sin(q * 6 + s + t * .8) * q, 1370 + cos(a) * ln * q) for q in [j / 10 * k for j in range(11)]]
        c.drawPath(curve(pts), stroke("#fffdf2", 8, .95))
    c.restore()
    c.drawPath(p, stroke("#ffffff", 9, .8))
    line(c, [(376, 1470), (372, 1580)], "#ffffff", 14, .8)
    for i in (-1, 1, 0):                                           # 싹
        if g > 0:
            h = (150 if i else 210) * g
            x = 540 + i * 34
            c.drawPath(curve([(x - 26, 1270), (x + i * 30 - 20, 1270 - h * .6), (x + i * 46, 1270 - h), (x + i * 30 + 24, 1270 - h * .5), (x + 26, 1270)]), fill("#6fae62" if i else "#8fc474"))
    shape(c, [(540, 1190), (610, 1240), (640, 1310), (600, 1372), (480, 1372), (440, 1310), (470, 1240)], "#a86a94")
    for i in (-1, 0, 1):
        c.drawPath(curve([(540 + i * 14, 1200), (540 + i * 62, 1290), (540 + i * 30, 1368)]), stroke("#7f4a70", 5, .7))


def two_walls_wind(c, t, d):
    """바람이 분다. 급히 쌓은 왼쪽 담은 기우뚱하다 무너지고, 차곡차곡 쌓은 오른쪽 담은 그대로다."""
    sky(c, "#5a6f94", "#a3b4c4", "#e6d8bc")
    for i in range(4):
        cloud(c, (i * 380 + t * 190) % 1700 - 300, 950 + i * 70, 1.0, "#ffffff", .6)
    grad(c, 0, 1690, W, H, "#9aa86a", "#6a7a4a")
    fall = clamp((t - d * .5) / 1.0)
    r = random.Random(7)
    for j in range(9):
        for i in range(3):
            bx, by = 170 + i * 108 + r.uniform(-24, 24), 1690 - j * 62
            sway = sin(t * 5) * j * j * .55 * (1 + t / d)
            rot = r.uniform(-7, 7)
            if fall > 0 and j > 1:
                e = clamp(fall * 1.5 - (8 - j) * .04)
                tx, ty = bx + 120 + j * 26 + r.uniform(-30, 60), 1690 - r.uniform(0, 90)
                bx, by, rot = lerp(bx + sway, min(tx, 560), e), lerp(by, ty, e * e), rot + e * r.uniform(60, 200)
            else:
                bx += sway
                r.uniform(0, 1), r.uniform(0, 1), r.uniform(0, 1)
            c.save()
            c.translate(bx, by - 30)
            c.rotate(rot)
            rect(c, -54, -30, 54, 30, ("#c9805a", "#b86f4f", "#d99470")[(i + j) % 3], 7)
            c.restore()
    for j in range(8):
        for i in range(4):
            x = 640 + i * 100 - (j % 2) * 48
            rect(c, max(x, 640), 1690 - (j + 1) * 66, min(x + 94, 1030), 1690 - j * 66 - 6, ("#8f94a4", "#a3a8b6", "#7f8494")[(i * 2 + j) % 3], 7)
    c.save()
    c.translate(850, 1160)
    oval(c, 0, 0, 46, 28, "#f0e0c0")
    oval(c, 42, -24, 22, 21, "#f0e0c0")
    shape(c, [(-38, 0), (-84 + 8 * sin(t * 9), -30), (-46, 16)], "#c9a478")
    oval(c, 48, -28, 5, 5, INK)
    shape(c, [(62, -28), (84, -20), (62, -14)], "#ffb03a")
    c.restore()
    for i in range(9):
        z = (t * .9 + i * .31) % 1
        x, y = -200 + 1500 * z, 1030 + (i * 83) % 560
        c.drawPath(curve([(x, y), (x + 90, y - 22), (x + 180, y + 6), (x + 250, y - 16)]), stroke("#ffffff", 7, .6 * sin(pi * z)))
        oval(c, x + 120, y + 40 + 30 * sin(t * 4 + i), 17, 9, "#c9a04a", sin(pi * z))


def single_stroke(c, t, d):
    """넓은 한지 위. 굵은 붓이 가장 쉬운 가로획 하나를 천천히, 온 마음으로 긋는다."""
    grad(c, 0, 0, W, H, "#5f4638", "#3a2a24")
    for i in range(16):
        line(c, [(0, 40 + i * 125), (W, 70 + i * 125)], "#4a352b", 5, .7)
    shape(c, [(110, 910), (980, 890), (1000, 1720), (90, 1740)], "#f6efdc")
    r = random.Random(2)
    for i in range(60):
        x, y = r.uniform(130, 960), r.uniform(930, 1700)
        line(c, [(x, y), (x + r.uniform(-30, 30), y + r.uniform(-12, 12))], "#d9cba8", 3, .6)
    for j, a in ((0, .3), (1, .45)):
        line(c, [(300, 1040 + j * 140), (780, 1034 + j * 140)], "#3a3440", 30 + j * 8, a)
    k = ease(clamp((t - d * .12) / (d * .62)))
    x0, x1, y = 230, 840, 1420
    x = lerp(x0, x1, k)
    if t > d * .1:
        for i in range(int(90 * k) + 1):
            q = i / 90
            w = 44 + 16 * (1 - q) ** 4 + 14 * max(0, q - .85) * 6 - 10 * sin(pi * q)
            oval(c, lerp(x0, x1, q), y - 16 * q + 3 * sin(q * 9), w * .6, w, "#1c1822")
        for i in range(5):
            line(c, [(lerp(x0, x, .3), y - 20 + i * 11), (lerp(x0, x, .75), y - 30 + i * 11)], "#4a4454", 3, .5)
    lift = 90 * (1 - step(t, 0, d * .12)) + 170 * step(t, d * .78, d * .1)
    c.save()
    c.translate(x, y - 14 * k - lift)
    c.rotate(14)
    shape(c, [(-38, -100), (38, -100), (30, -30), (0, 26), (-30, -30)], "#1c1822")
    rect(c, -42, -150, 42, -96, "#c9a45c", 8)
    rect(c, -27, -560, 27, -146, "#a8623f", 14)
    line(c, [(-10, -530), (-10, -170)], "#d99468", 7)
    c.restore()
    hand(c, x + 80, y - 330 - lift, 8, 1.15, sleeve="#5f7a8a")
    rect(c, 90, 1770, 330, 1880, "#26222c", 16)
    oval(c, 210, 1818, 84, 27, "#0f0d14")
    oval(c, 180, 1810, 22, 5, "#8a90a8", .7)


def broad_tower(c, t, d):
    """구름 위. 가느다란 탑들은 휘청이다 가라앉고, 바닥이 넓은 돌탑 위의 사람은 해돋이를 맞는다."""
    sky(c, "#2f4a8a", "#d98f86", "#ffe0a0")
    k = step(t, d * .2, d * .6)
    glow(c, 790, 1420 - 170 * k, 640, "#ffe9a8", .9)
    oval(c, 790, 1420 - 170 * k, 86, 86, "#fff6d0")
    for i, (x, h, w) in enumerate(((130, 560, 44), (970, 480, 40), (300, 340, 34))):
        z = step(t, d * (.2 + i * .15), 1.6)
        c.save()
        c.translate(x, 1820 + 520 * z)
        c.rotate(sin(t * 3 + i) * (3 + 3 * t / d) + (24 if i == 1 else -24) * z)
        for j in range(int(h / 44)):
            rect(c, -w, -(j + 1) * 44, w, -j * 44 - 4, mix("#8a7a94", "#c9a4a8", (j % 2) * .5), 5)
        c.restore()
    for j in range(7):
        w = 330 - j * 42
        y = 1840 - j * 78
        n = 7 - j
        for i in range(n):
            x0 = 560 - w + i * 2 * w / n
            rect(c, x0 + 3, y - 74, x0 + 2 * w / n - 3, y - 2, mix("#7a5f74", "#f0b48f", clamp(.12 + .08 * j + .1 * ((i + j) % 3))), 9)
    y = 1840 - 7 * 78
    person(c, 555, y + 2, t, 1.25, "stand", rim="#fff0b0", wind=1.5)
    for i in range(9):
        cloud(c, (i * 190 + t * 30) % 1500 - 200, 1780 + (i % 3) * 56, 1.2, "#fff0e6", .85)
    rect(c, 0, 1860, W, H, "#fff0e6")
    birds(c, t, 200 + t * 40, 1090, "#4a3a5c")


SCENES = [piano_scales, lighthouse_steps, hyacinth_glass, two_walls_wind, single_stroke, broad_tower]
