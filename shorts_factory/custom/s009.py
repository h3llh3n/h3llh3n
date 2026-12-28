"""안다고 착각할 때 벌어지는 일"""
from ..props import *


def nodding_meeting(c, t, d):
    """회의실. 다 같이 끄덕이지만 한 사람의 머리 위에는 물음표가 가득하다."""
    room(c, "#3a5a78", "#7fa6b8", "#4a4a5c", 1560, boards=False)
    rect(c, 170, 880, 910, 1250, "#dfe6ee", 10)
    rect(c, 184, 894, 896, 1236, "#ffffff", 6)
    pts = [(230, 1180), (330, 1120), (430, 1150), (530, 1040), (640, 1076), (740, 960), (850, 930)]
    q = clamp(t / (d * .7)) * 6
    i = int(q)
    show = pts[:i + 1] + ([(lerp(pts[i][0], pts[i + 1][0], q % 1), lerp(pts[i][1], pts[i + 1][1], q % 1))] if i < 6 else [])
    if len(show) > 1:
        line(c, show, "#e2574c", 10)
    for j in range(6):
        rect(c, 232 + j * 112, 1214 - (j * 37 % 90 + 30), 286 + j * 112, 1214, "#9ac0d6", 4, .8)
    text(c, "K = (a + b) / 7w", 400, 938, 38, "#5a6a7a")
    cols = ("#8c4a4a", "#e0a23c", "#4f6a8c", "#5a8a6a")
    for j, x in enumerate((130, 400, 680, 950)):                   # 맞은편 사람들
        nod = 10 * abs(sin(t * 3.1 + (j == 2) * .5))
        me = j == 2
        rect(c, x - 82, 1450, x + 82, 1660, cols[j], 46)
        oval(c, x, 1376 + nod, 58, 62, ("#f0c6a4", "#e0b08c", "#f0c6a4", "#d9a27c")[j])
        c.drawPath(curve([(x - 62, 1384 + nod), (x - 64, 1310 + nod), (x, 1296 + nod), (x + 64, 1310 + nod), (x + 62, 1384 + nod), (x + 40, 1338 + nod), (x - 40, 1338 + nod), (x - 62, 1384 + nod)]), fill(("#231c2e", "#5a3a2c", "#231c2e", "#3a2a2a")[j]))
        for e in (-1, 1):
            oval(c, x + e * 21, 1382 + nod, 6, 8 if (t + j) % 3 > .14 else 1, INK)
        if me:
            line(c, [(x - 13, 1414 + nod), (x + 13, 1411 + nod)], "#8a4a40", 5)
            oval(c, x + 52, 1340 + nod + 34 * ((t * .6) % 1), 8, 12, "#bfe6ff", 1 - (t * .6) % 1)
        else:
            c.drawPath(curve([(x - 16, 1406 + nod), (x, 1418 + nod), (x + 16, 1406 + nod)]), stroke("#8a4a40", 5))
    for j in range(6):
        a = clamp((t - .5 - j * .3) / .3)
        ang = -pi * (j + .5) / 6
        text(c, "?", 680 + cos(ang) * 150, 1340 + sin(ang) * 120 + sin(t * 2 + j) * 7, 74, "#ffd84d", a)
    shape(c, [(0, 1600), (W, 1600), (W, 1720), (0, 1720)], "#c98f5a")
    rect(c, 0, 1700, W, H, "#7a4f3a")
    for x in (180, 460, 860):
        rect(c, x, 1618, x + 130, 1690, "#fffaf0", 4)
        for j in range(3):
            line(c, [(x + 16, 1636 + j * 18), (x + 108, 1636 + j * 18)], "#b9b0a4", 4)
    mug(c, 680, 1690, t, .8, "#e9e0d0")


def scholar_room(c, t, d):
    """옛 서재. 창호지에 대나무 그림자가 흔들리고, 책장을 넘기며 읽는다."""
    grad(c, 0, 0, W, 1520, "#4a3428", "#8a5f42")
    c.save()
    c.clipRect(skia.Rect(150, 850, 930, 1380))
    grad(c, 150, 850, 930, 1380, "#f7e2b0", "#fff3d0")
    glow(c, 700, 1000, 460, "#ffffff", .7)
    for i in range(5):                                             # 대나무 그림자
        x = 210 + i * 170
        s = sin(t * .9 + i) * 16
        c.drawPath(curve([(x, 1400), (x + s * .5, 1120), (x + s * 1.6, 830)]), stroke("#6a7a5c", 13, .42))
        for j in range(5):
            yy, e = 900 + j * 96, 1 if (i + j) % 2 else -1
            xx = x + s * (1.5 - j * .25)
            p = skia.Path()
            p.moveTo(xx, yy)
            p.quadTo(xx + e * 50, yy - 26, xx + e * 104, yy + 26 + s * .5)
            p.quadTo(xx + e * 44, yy + 20, xx, yy)
            c.drawPath(p, fill("#6a7a5c", .42))
    c.restore()
    for i in range(7):
        rect(c, 150 + i * 130 - 5, 850, 150 + i * 130 + 5, 1380, "#6a452e")
    for j in range(5):
        rect(c, 150, 850 + j * 132 - 5, 930, 850 + j * 132 + 5, "#6a452e")
    rect(c, 538, 850, 552, 1380, "#4a2f20")
    rect(c, 132, 832, 948, 1398, "#4a2f20", 4, w=24)
    grad(c, 0, 1500, W, H, "#c9995f", "#8a6038")
    for j in range(5):
        line(c, [(0, 1560 + j * 76), (W, 1560 + j * 76)], "#a87c4c", 4, .6)
    person(c, 250, 1700, t, 1.75, "sit", wind=.02, coat="#f3ecdc", scarf=None, rim="#ffffff")
    hx, hy = 250 + 9 * 1.75, 1700 - 132 * 1.75                       # 갓
    oval(c, hx, hy - 30, 142, 17, "#1c1820", .92)
    shape(c, [(hx - 47, hy - 32), (hx - 38, hy - 94), (hx + 38, hy - 94), (hx + 47, hy - 32)], "#1c1820", .88)
    line(c, [(hx - 48, hy - 38), (hx + 48, hy - 38)], "#4a4250", 6)
    c.drawPath(curve([(hx + 34, hy - 24), (hx + 30, hy + 30), (hx + 8, hy + 58)]), stroke("#1c1820", 4))
    rect(c, 420, 1622, 1020, 1654, "#7a4530", 6)                   # 서안
    for x in (448, 960):
        rect(c, x, 1654, x + 34, 1770, "#5a3022", 4)
    book(c, 690, 1580, 190, t, flips=[d * .22, d * .48, d * .74], cover="#3f5f7a", seed=4, lines=7)
    rect(c, 930, 1560, 1000, 1622, "#4f7a86", 8)
    for i in range(3):
        line(c, [(948 + i * 17, 1562), (938 + i * 24, 1470)], "#a87c4c", 8)
        oval(c, 937 + i * 24, 1462, 8, 20, "#2a2024")
    motes(c, t, 18, "#fff3c8", y0=1000, y1=1650, rise=16)


def unfinished_bicycle(c, t, d):
    """칠판에 늘 보던 자전거를 그려 보는데, 막상 이어지는 곳이 떠오르지 않는다."""
    room(c, "#c9b48a", "#efe0b8", "#a8744c", 1620)
    rect(c, 60, 860, 1020, 1480, "#8a5a3c", 12)
    rect(c, 86, 886, 994, 1454, "#2f5a4a", 6)
    for i in range(6):
        oval(c, 180 + i * 150, 1000 + (i * 97) % 380, 120, 34, "#ffffff", .035, blur=14)
    CH = "#f7f5e6"
    k = clamp((t - .2) / (d * .52))

    def ring(x, y, r, q):
        if q > 0:
            c.drawPath(curve([(x + cos(-pi / 2 + TAU * q * i / 30) * r, y + sin(-pi / 2 + TAU * q * i / 30) * r) for i in range(31)]), stroke(CH, 9, .92))
    ring(320, 1290, 118, clamp(k * 4))
    ring(760, 1290, 118, clamp(k * 4 - 1))
    q = clamp(k * 4 - 2)
    if q > 0:
        line(c, [(410, 1090), (lerp(410, 690, q), 1090)], CH, 9, .92)
        line(c, [(410, 1090), (410 - 20 * q, 1090 - 50 * q)], CH, 9, .92)
        rect(c, 356, 1026, 356 + 84 * q, 1042, CH, 8)
    q = clamp(k * 4 - 3)
    if q > 0:
        line(c, [(690, 1090), (lerp(690, 672, q), lerp(1090, 1020, q)), (lerp(690, 734, q), lerp(1090, 1010, q))], CH, 9, .92)
    p = .5 + .5 * sin(t * 5)
    a = step(t, d * .5, .5)
    for i, (x0, y0, x1, y1) in enumerate(((410, 1090, 540, 1290), (690, 1090, 540, 1290), (690, 1090, 760, 1290), (540, 1290, 320, 1290))):
        for j in range(8):                                         # 어디로 이어지더라
            line(c, [(lerp(x0, x1, j / 8), lerp(y0, y1, j / 8)), (lerp(x0, x1, j / 8 + .06), lerp(y0, y1, j / 8 + .06))], "#ffd84d", 7, a * (.3 + .5 * p))
    text(c, "?", 540, 1190, int(130 + 12 * p), "#ffd84d", a)
    rect(c, 86, 1454, 994, 1480, "#b57a52")
    for i, col in enumerate(("#ffffff", "#ff9ab0", "#ffe27a")):
        rect(c, 760 + i * 66, 1442, 810 + i * 66, 1456, col, 5)
    for i in range(12):
        z = (t * .5 + i / 12) % 1
        oval(c, 300 + (i * 131) % 480, 1460 + z * 170, 4, 4, "#ffffff", .5 * (1 - z))
    person(c, 190, 1800, t, 1.6, "stand", hold="up", wind=.05, coat="#4f6a8c", rim="#fff6d8")


def door_of_learning(c, t, d):
    """거대한 문의 손잡이가 빛나고, 문틈이 벌어지며 별과 책의 세계가 열린다."""
    k = step(t, d * .34, d * .5)
    grad(c, 0, 0, W, H, "#1c1430", "#3a2850", "#1a1228")
    x0, x1, y0, y1 = 210, 870, 850, 1650
    c.save()
    c.clipPath(poly([(x0, y1), (x0, y0 + 150), (540, y0 - 30), (x1, y0 + 150), (x1, y1)], True), True)
    grad(c, x0, y0 - 40, x1, y1, "#16205c", "#4f4fa8", "#e09ac0")
    stars(c, t * 1.6, 160, 1900, a=1.3)
    glow(c, 540, 1400, 480, "#ffe9b0", .9)
    r = random.Random(3)
    for i in range(12):                                            # 떠다니는 책
        z = (t * .11 + i / 12) % 1
        x, y, s = 250 + (i * 173) % 580, 1640 - z * 760, r.uniform(26, 50)
        f = .35 + .3 * abs(sin(t * 4 + i))
        c.save()
        c.translate(x, y)
        c.rotate(sin(t + i) * 16)
        for e in (-1, 1):
            shape(c, [(0, 0), (e * s, -s * f), (e * s, -s * f + s * .8), (0, s * .8)], "#fff6dc" if e > 0 else "#e6d3a8")
        line(c, [(0, 0), (0, s * .8)], BOOKS[i % 7], 6)
        c.restore()
    c.restore()
    p = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen, Color4f=rgb("#ffe0a8", .5 * k))
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 16))
    g = 330 * k
    c.drawPath(poly([(540 - g, y1), (540 + g, y1), (540 + g * 1.7, H), (540 - g * 1.7, H)], True), p)
    for e in (-1, 1):                                              # 두 문짝
        w = lerp(330, 60, k)
        ex = x0 if e < 0 else x1
        ix = ex - e * w
        top = lambda x: y0 - 30 + 180 * abs(x - 540) / 330
        shape(c, [(ex, y1), (ex, y0 + 150), (ix, top(ex - e * w * 1.0) if k < .02 else lerp(top(ix), y0 + 60, k)), (ix, y1 + 40 * k)], "#6a4030")
        for j in range(3):
            shape(c, [(ex - e * w * .16, 1090 + j * 180), (ix + e * w * .16, 1090 + j * 180), (ix + e * w * .16, 1230 + j * 180), (ex - e * w * .16, 1230 + j * 180)], "#53301f")
        hx = ix + e * (18 + 24 * (1 - k))
        gl = step(t, .3, d * .28)
        glow(c, hx, 1360, 190, "#ffd98a", gl * (.7 + .3 * sin(t * 4)))
        oval(c, hx, 1360, 21, 21, mix("#8a7040", "#ffe27a", gl))
        c.drawPath(curve([(hx - 16, 1378), (hx - 24, 1420), (hx, 1440), (hx + 24, 1420), (hx + 16, 1378)]), stroke(mix("#8a7040", "#ffe27a", gl), 9))
    c.drawPath(poly([(x0, y1), (x0, y0 + 150), (540, y0 - 30), (x1, y0 + 150), (x1, y1)]), stroke("#9a7a5c", 34))
    for i in range(3):
        rect(c, 150 - i * 50, 1650 + i * 46, 930 + i * 50, 1700 + i * 46, mix("#7a6480", "#1c1430", .2 + i * .15), 4)
    person(c, 400, 1745, t, 1.3, "stand", hold="up", wind=.5, rim="#ffe0b0")


def explain_simply(c, t, d):
    """툇마루의 할머니와 아이. 복잡한 톱니바퀴 말이 사과 반쪽 그림으로 바뀐다."""
    k = step(t, d * .42, .7)
    sky(c, "#5fa6c0", "#bfe0d0", "#fff0c8")
    glow(c, 880, 900, 380, "#fff6c8", .8)
    hill(c, 1330, 40, .005, 1, "#8fc08a", "#5f9a6c")
    tree(c, 960, 1530, 1.35, t, "#e2944c", seed=9)
    for i in range(7):                                             # 감
        oval(c, 860 + (i * 71) % 220, 1090 + (i * 53) % 170, 16, 15, "#e2572c")
    rect(c, 0, 830, 470, 880, "#4a3a44")                           # 처마
    for i in range(9):
        oval(c, i * 56, 884, 29, 21, "#5a4854")
    rect(c, 70, 880, 116, 1560, "#8a5a3c")
    rect(c, 116, 930, 400, 1490, "#f7ecd0")
    for i in range(4):
        rect(c, 116 + i * 94, 930, 124 + i * 94, 1490, "#a87850")
    for j in range(5):
        rect(c, 116, 930 + j * 138, 400, 938 + j * 138, "#a87850")
    grad(c, 0, 1560, 860, 1640, "#c98f5a", "#a06a42")
    for i in range(8):
        line(c, [(i * 112, 1562), (i * 112 - 20, 1638)], "#7a4f34", 4)
    for x in (90, 760):
        rect(c, x, 1640, x + 40, 1800, "#6a4630")
    rect(c, 0, 1790, W, H, "#8a7a54")
    person(c, 270, 1540, t, 1.6, "sit", wind=.02, coat="#b86a7a", scarf="#fff0d0", hair="#d9d4dc", rim="#fff6d8")
    oval(c, 270 - 24, 1540 - 1.6 * 140, 27, 24, "#d9d4dc")
    person(c, 700, 1545, t, 1.15, "sit", face=-1, wind=.05, coat="#4f8ab0", scarf="#ffd84d", rim="#fff6d8")
    if k > .9:
        for i in range(3):
            line(c, [(640 + i * 30, 1330 - abs(i - 1) * -8), (630 + i * 40, 1290 + abs(i - 1) * 10)], "#ffd84d", 7, .5 + .5 * sin(t * 8))
    bubble(c, 610, 1070, 210, 160, (400, 1270), "#fffaf0")
    if k < 1:
        for x, y, r, dr, n in ((550, 1050, 62, 1, 10), (652, 1096, 46, -1, 8), (690, 1000, 32, 1, 7)):
            c.save()
            c.translate(x, y)
            c.rotate(dr * t * 60 * 46 / r)
            for i in range(n):
                q = TAU * i / n
                line(c, [(cos(q) * r * .8, sin(q) * r * .8), (cos(q) * r * 1.16, sin(q) * r * 1.16)], "#6a6a80", 13, 1 - k)
            oval(c, 0, 0, r * .8, r * .8, "#6a6a80", 1 - k, w=16)
            c.restore()
    if k > 0:
        s = out_back(k)
        c.save()
        c.translate(610, 1084)
        c.scale(s, s)
        c.rotate(sin(t * 2) * 4)
        for e in (-1, 1):
            oval(c, e * 34, 0, 58, 72, "#e2574c")
        oval(c, -48, -24, 13, 22, "#ffffff", .55)
        line(c, [(0, -56), (8, -104)], "#7a4f34", 9)
        c.rotate(-24)
        oval(c, 62, -72, 38, 17, "#5fae6c")
        c.restore()


def missing_piece(c, t, d):
    """거의 다 맞춘 그림 조각. 비어 있던 바로 그 자리가 빛나며 채워진다."""
    k = step(t, d * .42, d * .3)
    grad(c, 0, 0, W, H, "#3f2f5a", "#7a5a8a", "#4a3560")
    glow(c, 540, 1330, 760, "#ffd9b0", .35)
    s, x0, y0 = 150, 165, 940
    hole = (3, 2)

    def piece(i, j):
        """사방에 볼록과 오목이 있는 조각의 윤곽."""
        x, y = 0, 0
        p = skia.Path()
        p.moveTo(x, y)
        tab = lambda a, b: 1 if (a * 7 + b * 13) % 3 else -1
        sides = (((0, 0), (s, 0), (0, -1), 0 if j == 0 else tab(i, j)), ((s, 0), (s, s), (1, 0), 0 if i == 4 else -tab(i + 50, j)),
                 ((s, s), (0, s), (0, 1), 0 if j == 4 else -tab(i, j + 1)), ((0, s), (0, 0), (-1, 0), 0 if i == 0 else tab(i + 49, j)))
        for (ax, ay), (bx, by), (nx, ny), h in sides:
            if h:
                m, u = lambda q: (lerp(ax, bx, q), lerp(ay, by, q)), 30 * h
                a, b, e = m(.38), m(.62), m(.5)
                p.lineTo(*a)
                p.cubicTo(a[0] + nx * u * 1.5 - (bx - ax) * .1, a[1] + ny * u * 1.5 - (by - ay) * .1,
                          b[0] + nx * u * 1.5 + (bx - ax) * .1, b[1] + ny * u * 1.5 + (by - ay) * .1, *b)
            p.lineTo(bx, by)
        p.close()
        return p

    def picture():
        grad(c, x0 - 60, y0 - 60, x0 + 5 * s + 60, y0 + 5 * s + 60, "#ffb27d", "#ffe6b0", "#8fc3a0")
        oval(c, x0 + 3.5 * s, y0 + 2.45 * s, 116, 116, "#fff6d0")
        shape(c, [(x0 - 60, y0 + 4 * s), (x0 + 1.6 * s, y0 + 2.2 * s), (x0 + 3 * s, y0 + 4 * s)], "#6a7ab0")
        shape(c, [(x0 + 1.4 * s, y0 + 4 * s), (x0 + 3.2 * s, y0 + 2.8 * s), (x0 + 5.6 * s, y0 + 4 * s)], "#8a7ac0")
        rect(c, x0 - 60, y0 + 3.9 * s, x0 + 6 * s, y0 + 6 * s, "#5fae7c")
        tree(c, x0 + .9 * s, y0 + 4.6 * s, .85, 0, "#3f8f68", seed=2)
    rect(c, x0 - 34, y0 - 34, x0 + 5 * s + 34, y0 + 5 * s + 34, "#2a1c3c", 16, .8)

    def put(i, j, x, y, rot=0, sc=1):
        c.save()
        c.translate(x + s / 2, y + s / 2)
        c.rotate(rot)
        c.scale(sc, sc)
        c.translate(-s / 2, -s / 2)
        p = piece(i, j)
        c.save()
        c.clipPath(p, True)
        c.translate(-x0 - i * s, -y0 - j * s)
        picture()
        c.restore()
        c.drawPath(p, stroke("#5a4060", 4, .55))
        c.restore()
    for i in range(5):
        for j in range(5):
            if (i, j) != hole:
                put(i, j, x0 + i * s, y0 + j * s)
    hx, hy = x0 + hole[0] * s, y0 + hole[1] * s
    glow(c, hx + s / 2, hy + s / 2, 270, "#ffe27a", (.5 + .4 * sin(t * 4)) * (1 - k) + .5 * k * math.exp(-max(0, t - d * .72) * 1.2))
    q = sin(pi * k)
    put(*hole, lerp(820, hx, k), lerp(1690, hy, k) - 60 * q, 24 * (1 - k), 1 + .12 * q)
    e = step(t, d * .76, .6)
    hand(c, lerp(820, hx, k) + s * .72 + 330 * e, lerp(1690, hy, k) + s * .8 - 60 * q + 420 * e, 46, .85, sleeve="#4f6a8c")


SCENES = [nodding_meeting, scholar_room, unfinished_bicycle, door_of_learning, explain_simply, missing_piece]
