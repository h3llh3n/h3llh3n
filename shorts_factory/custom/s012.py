"""누구에게서든 배우는 사람의 습관 4가지"""
from ..props import *


def market_teachers(c, t, d):
    """시장 골목. 빵집, 꽃집, 구두 수선집을 지날 때마다 작은 불빛을 하나씩 얻는다."""
    sky(c, "#3d5a86", "#7f9fb8", "#f2cf9c")
    v = t * 150
    kinds = ("#e2765a", "#6fa978", "#5f86b8")
    for i in range(6):
        x = (i * 520 - v + 260) % 3120 - 560
        col = kinds[i % 3]
        rect(c, x, 1060, x + 460, 1620, mix(col, "#2a2233", .45), 10)
        rect(c, x + 34, 1230, x + 426, 1470, "#ffe2a8", 8)
        for j in range(6):
            shape(c, [(x - 20 + j * 83, 1090), (x + 63 + j * 83, 1090), (x + 63 + j * 83, 1190), (x + 22 + j * 83, 1222), (x - 20 + j * 83, 1190)], col if j % 2 else "#fff4dc")
        px, k = x + 230, abs(sin(t * 3 + i))
        oval(c, px, 1322, 40, 44, SKIN)
        rect(c, px - 58, 1366, px + 58, 1480, mix(col, "#ffffff", .3), 26)
        if i % 3 == 0:
            oval(c, px, 1284, 52, 30, "#ffffff")
            oval(c, px + 20 * k, 1452, 74 + 20 * k, 24, "#f0d2a0")
        elif i % 3 == 1:
            for j in range(5):
                line(c, [(px - 80 + j * 40, 1476), (px - 80 + j * 40, 1430)], "#4f8a5e", 6)
                oval(c, px - 80 + j * 40, 1424 + 5 * sin(t * 2 + j), 17, 17, ("#ff8f8f", "#ffd86a", "#ffffff")[j % 3])
        else:
            shape(c, [(px - 70, 1470), (px - 70, 1420), (px - 20, 1420), (px + 60, 1450), (px + 70, 1470)], "#7a4a36")
            line(c, [(px + 30, 1420 - 60 * k), (px + 74, 1400 - 60 * k)], "#4a3a34", 14)
        rect(c, x + 10, 1480, x + 450, 1530, "#9a6a48", 6)
    grad(c, 0, 1620, W, H, "#c9a887", "#6f5648")
    for i in range(12):
        x = (i * 130 - v) % 1560 - 200
        line(c, [(x, 1660), (x - 90, H)], "#a88868", 4, .6)
    person(c, 430, 1790, t, 1.75, "walk", speed=1.1, rim="#ffe2b0")
    n = min(3, int(t / d * 3.6))
    for i in range(3):
        k = step(t, d * (.12 + i * .26), .5)
        if k > 0:
            a = t * 1.3 + i * TAU / 3
            x, y = 445 + cos(a) * 110, 1330 + sin(a) * 34
            glow(c, x, y, 90, "#ffe9a0", .8 * k)
            oval(c, x, y, 17 * k, 17 * k, "#fff6cf")


def skateboard_lesson(c, t, d):
    """공원. 어른이 꼬마에게 스케이트보드를 배우며 비틀거리다 중심을 잡는다."""
    sky(c, "#2f7a8c", "#8cc7c0", "#fdeebc")
    for i in range(7):
        tree(c, 40 + i * 170, 1420, .95, t, ("#3f8f6a", "#58a878", "#79b868")[i % 3], seed=i + 3)
    grad(c, 0, 1410, W, 1560, "#8fc07a", "#6fa866")
    grad(c, 0, 1550, W, H, "#c9ccd6", "#8a8c9c")
    shape(c, [(760, 1560), (W, 1330), (W, 1560)], "#aeb2c2")
    k = step(t, d * .45, d * .35)
    for x, s, col, w in ((330 + 60 * sin(t * .9), 1.75, COAT, (1 - k) * 15), (760 + 150 * sin(t * 1.5), 1.12, "#f2a63c", 3)):
        c.save()
        c.translate(x, 1770)
        for q in (-62, 62):
            oval(c, q * s / 1.4, 14, 14, 14, "#3a3a48")
        rect(c, -100 * s / 1.4, -16, 100 * s / 1.4, 2, "#e2574c", 9)
        c.rotate(sin(t * 6) * w)
        person(c, 0, -14, t, s, "stand", coat=col, scarf=SCARF if s > 1.5 else None, rim="#fff3c0", face=1 if s > 1.5 else -1)
        for q in (-1, 1):
            line(c, [(0, -150 * s), (q * 62 * s, -150 * s - (20 + w * 2) * sin(t * 6) * q)], col, 15 * s)
        c.restore()
    a = step(t, .5, .5) * (1 - step(t, d - .5, .4))
    bubble(c, 330, 1180, 120, 74, (350, 1310), a=a)
    text(c, "?", 330, 1180, 110, "#3a3a58", a)


def puddle_mirror(c, t, d):
    """누군가 깡통을 버리고 간다. 물웅덩이에 비친 내 손에도 깡통이 있다. 휴지통에 넣는다."""
    sky(c, "#39455f", "#73839a", "#c9b8a8")
    for i in range(5):
        rect(c, i * 230 - 20, 1010 + (i * 67) % 120, i * 230 + 190, 1560, mix("#55617a", "#2a2f42", (i % 3) * .2), 4)
        for j in range(8):
            rect(c, i * 230 + 14 + (j % 2) * 84, 1180 + (j // 2) * 84, i * 230 + 60 + (j % 2) * 84, 1226 + (j // 2) * 84, "#ffe2a0", 3, .7 if (i + j) % 3 else .15)
    grad(c, 0, 1540, W, H, "#7a7f90", "#454a5c")
    x = lerp(620, 1260, step(t, 0, d * .55))
    person(c, x, 1660, t, 1.5, "walk", coat="#8a4a4a", scarf=None, speed=1.2)
    z = clamp((t - .5) / .6)
    if t > .5:
        cx, cy = 700, 1510 + 150 * z * z
        c.save()
        c.translate(cx, cy)
        c.rotate(90 * z + 200 * (1 - z))
        rect(c, -17, -30, 17, 30, "#d8dce4", 6)
        rect(c, -17, -12, 17, 12, "#e2574c")
        c.restore()
    rect(c, 890, 1480, 1040, 1720, "#4f8a72", 14)
    rect(c, 874, 1456, 1056, 1492, "#3d6e5a", 10)
    c.save()
    p = skia.Path()
    p.addOval(skia.Rect(90, 1746, 720, 1890))
    c.clipPath(p, True)
    grad(c, 60, 1740, 760, 1900, "#8fb0c9", "#c9d9e0")
    c.save()
    c.translate(330, 1752)
    c.scale(1, -.6)
    person(c, 0, 0, t, 1.7, "stand", scarf=SCARF)
    c.restore()
    for i in range(3):
        q = (t * .4 + i / 3) % 1
        oval(c, 400, 1820, 60 + 300 * q, 14 + 60 * q, "#ffffff", .4 * (1 - q), w=4)
    c.restore()
    person(c, 330, 1752, t, 1.7, "stand", rim="#ffe9c0")
    k = step(t, d * .6, d * .25)
    hx, hy = lerp(410, 965, k), 1560 - 260 * sin(pi * k) + (-60 if k >= 1 else 0) * 0
    line(c, [(338, 1500), (400, 1560)], COAT, 26)
    if k < 1:
        c.save()
        c.translate(hx, hy - 20 * k)
        c.rotate(360 * k)
        rect(c, -17, -30, 17, 30, "#d8dce4", 6)
        rect(c, -17, -12, 17, 12, "#5f86b8")
        c.restore()
    else:
        glow(c, 965, 1470, 170, "#fff0b0", .7)


def magnifier_star(c, t, d):
    """삐뚤빼뚤한 아이 그림 위를 돋보기가 지나가다, 숨어 있던 별을 찾아낸다."""
    grad(c, 0, 0, W, H, "#4a5f7f", "#33425f")
    for i in range(20):
        line(c, [(0, i * 100), (W, i * 100 + 30)], "#3d5072", 3, .6)
    c.save()
    c.translate(540, 1340)
    c.rotate(-3)
    rect(c, -400, -400, 420, 420, "#1c2438", 8, .4)
    rect(c, -410, -410, 410, 410, "#fff8e6", 6)
    rect(c, -470, -440, -330, -390, "#ffe08a", 0, .85)
    rect(c, 330, -440, 470, -390, "#ffe08a", 0, .85)
    line(c, [(-340, 250), (-120, 262), (90, 240), (340, 256)], "#6fae62", 26)
    line(c, [(-280, 250), (-290, 60), (-90, 40), (-80, 250)], "#d9705a", 16)
    line(c, [(-320, 70), (-180, -90), (-50, 50)], "#d9705a", 16)
    oval(c, 230, -250, 74, 66, "#ffc94a", w=14)
    for i in range(8):
        a = i * TAU / 8
        line(c, [(230 + cos(a) * 100, -250 + sin(a) * 96), (230 + cos(a) * 134, -250 + sin(a) * 124)], "#ffc94a", 11)
    for x, h, col in ((60, 150, "#5f86c9"), (170, 110, "#a86fb8")):
        oval(c, x, 236 - h, 34, 36, col, w=10)
        line(c, [(x, 272 - h), (x + 6, 220), (x - 24, 256)], col, 11)
        line(c, [(x + 6, 220), (x + 30, 256)], col, 11)
        line(c, [(x - 40, 180 + (150 - h) * .4), (x + 44, 170)], col, 11)
    scribble(c, -190, -260, 80, 0, 5, "#8fb8d8", 9)
    k = step(t, d * .15, d * .45)
    mx, my = lerp(-250, 115, k), lerp(-200, 60, k) + 60 * sin(k * pi)
    f = step(t, d * .6, .5)
    glow(c, mx, my, 330, "#ffe38a", .75 * f)
    oval(c, mx, my, 150, 150, "#e8f6ff", .35)
    if f > 0:
        r0 = 92 * out_back(f)
        shape(c, [(mx + cos(-pi / 2 + i * pi / 5) * (r0 if i % 2 == 0 else r0 * .44), my + sin(-pi / 2 + i * pi / 5) * (r0 if i % 2 == 0 else r0 * .44)) for i in range(10)], "#ffc23a")
    line(c, [(mx + 108, my + 108), (mx + 330, my + 330)], "#6f4a34", 46)
    oval(c, mx, my, 150, 150, "#c9a45c", w=24)
    line(c, [(mx - 96, my - 60), (mx - 46, my - 104)], "#ffffff", 13, .8)
    c.restore()


def balcony_copy(c, t, d):
    """아침에 본 이웃의 초록 베란다. 저녁이 되자 내 베란다에도 화분과 물뿌리개가 생긴다."""
    k = step(t, d * .4, d * .2)
    grad(c, 0, 0, W, H, mix("#6fa9cc", "#5a4a86", k), mix("#d8e6dc", "#f2a67c", k))
    rect(c, 60, 860, 1020, H, mix("#e6d3b4", "#a88894", k))
    for j, y in enumerate((1290, 1750)):
        rect(c, 150, y - 340, 930, y, mix("#7a8aa0", "#4a3f5c", k), 6)
        rect(c, 170, y - 320, 910, y, mix("#c9dce4", "#ffd79a", k if j else k * .6), 4)
        on = 1 if j == 0 else step(t, d * .55, .8)
        for i in range(4):
            if on > 0:
                plant(c, 250 + i * 118, y - 8, .85, t + i, ("#4f9a62", "#6fb46a", "#3f8a72")[i % 3], k=on)
                if i % 2:
                    oval(c, 250 + i * 118 + sin(t + i) * 5, y - 180 * on, 17 * on, 17 * on, "#ffd86a")
        x = 790 if j == 0 else lerp(1040, 790, step(t, d * .42, d * .16))
        if j == 0 or t > d * .4:
            person(c, x, y - 6, t, 1.18, "stand", face=-1, coat="#7a8f5c" if j == 0 else COAT, scarf=None if j == 0 else SCARF)
            line(c, [(x - 8, y - 176), (x - 70, y - 160)], "#7a8f5c" if j == 0 else COAT, 19)
            shape(c, [(x - 70, y - 200), (x - 116, y - 200), (x - 110, y - 140), (x - 74, y - 140)], "#e2765a")
            line(c, [(x - 112, y - 160), (x - 166, y - 200)], "#e2765a", 11)
            for i in range(8):
                q = (t * 1.6 + i / 8) % 1
                oval(c, x - 170 - 26 * q - (i % 3) * 10, y - 196 + 110 * q * q, 5, 8, "#bfe6ff", 1 - q * .5)
        for i in range(17):
            line(c, [(120 + i * 52, y - 96), (120 + i * 52, y + 20)], "#3f4a5c", 8)
        line(c, [(100, y - 98), (980, y - 98)], "#3f4a5c", 17)
        rect(c, 90, y + 12, 990, y + 54, mix("#b89a7c", "#6a5468", k))


def rice_field_trio(c, t, d):
    """황금빛 논길을 세 사람이 걷는다. 등불이 앞사람에게서 뒷사람에게로 번갈아 밝아진다."""
    sky(c, "#4a4a86", "#c97f7a", "#ffcf7a")
    glow(c, 760, 1180, 520, "#ffe09a", .8)
    oval(c, 760, 1180, 88, 88, "#fff0c0")
    hill(c, 1300, 70, .004, 1, "#6f5a78", scroll=t * 14)
    hill(c, 1370, 46, .006, 3, "#5a4a62", scroll=t * 30)
    for j, (y, col) in enumerate(((1440, "#d9a040"), (1500, "#e6b452"))):
        rect(c, 0, y, W, H, col)
        for i in range(74):
            x = (i * 17 - t * (70 + 40 * j)) % 1240 - 60
            line(c, [(x, y + 40), (x + 12 + 9 * sin(t * 2 + i * .4), y - 30 - (i * 7) % 24)], mix(col, "#fff2b0", .35), 6)
    grad(c, 0, 1590, W, 1800, "#a87a52", "#7f5a42")
    for i in range(3):
        g = .5 + .5 * sin(t * 1.9 - i * TAU / 3)
        x = 820 - i * 285
        glow(c, x + 66, 1590, 190, "#fff0a8", g)
        person(c, x, 1762, t + i * .21, 1.5, "walk", coat=("#4f7a6a", COAT, "#9a5a6a")[i], scarf=("#ffd86a", SCARF, "#8fc3d8")[i], rim="#ffe0a0")
        line(c, [(x + 8, 1530), (x + 66, 1545), (x + 66, 1566)], "#3a2f3c", 9)
        oval(c, x + 66, 1592, 23, 28, mix("#d98a4a", "#fff6c9", g))
    rect(c, 0, 1800, W, H, "#c9913a")
    for i in range(60):
        x = (i * 21 - t * 190) % 1260 - 80
        line(c, [(x, H), (x + 24 + 14 * sin(t * 2 + i * .5), 1800 - (i * 13) % 50)], "#f0c566" if i % 2 else "#b87f32", 10)


def planet_desk(c, t, d):
    """작은 행성 위의 책상 하나. 잎, 물고기, 음표, 별이 둘레를 돌며 수업을 한다."""
    sky(c, "#141a3c", "#2f3f78", "#5f6aa8")
    stars(c, t, 160, 1900, seed=12)
    cx, cy, r = 540, 1720, 400
    glow(c, cx, cy, 760, "#8fc9e8", .45)
    c.save()
    p = skia.Path()
    p.addCircle(cx, cy, r)
    c.clipPath(p, True)
    grad(c, 140, 1320, 940, 2120, "#7fc4d8", "#3f7aa8")
    for i in range(5):
        x = (i * 330 - t * 60) % 1650 - 260
        for q in range(4):
            oval(c, x + q * 62, 1560 + (i * 83) % 260 + 30 * sin(q * 2 + i), 92, 58, ("#8fc27a", "#79b06c")[q % 2])
    c.restore()
    oval(c, cx, cy, r, r, "#d8f0f6", .5, w=8)
    y = cy - r
    person(c, 420, y - 62, t, 1.35, "sit", rim="#ffffff")
    rect(c, 380, y - 58, 468, y - 40, "#c98a5a", 5)
    for x in (392, 456):
        line(c, [(x, y - 42), (x, y + 22)], "#8a5a3c", 10)
    rect(c, 520, y - 128, 720, y - 106, "#e0a870", 6)
    for x in (540, 700):
        line(c, [(x, y - 108), (x, y + 24)], "#a87850", 12)
    book(c, 620, y - 140, 74, t, flips=[.8 + i * 1.1 for i in range(8)], lines=4)
    for i in range(6):
        a = -pi + (t * .42 + i / 6) % 1 * pi
        x, yy = cx + cos(a) * 470, cy + sin(a) * 610 - 80
        if yy > 1650:
            continue
        glow(c, x, yy, 100, "#fff2b8", .5)
        c.save()
        c.translate(x, yy)
        c.rotate(12 * sin(t * 2 + i))
        if i % 3 == 0:
            c.drawPath(curve([(-46, 20), (-20, -40), (52, -30), (20, 34), (-46, 20)]), fill("#7fd08a"))
            line(c, [(-52, 28), (30, -18)], "#3f8a5a", 6)
        elif i % 3 == 1:
            oval(c, 0, 0, 48, 28, "#ff9f6a")
            shape(c, [(-38, 0), (-78, -28), (-78, 28)], "#ff9f6a")
            oval(c, 24, -7, 6, 6, INK)
        else:
            line(c, [(-16, 26), (-16, -44), (34, -56), (34, 14)], "#ffe08a", 9)
            oval(c, -28, 28, 19, 14, "#ffe08a")
            oval(c, 22, 16, 19, 14, "#ffe08a")
        c.restore()


SCENES = [market_teachers, skateboard_lesson, puddle_mirror, magnifier_star, balcony_copy, rice_field_trio, planet_desk]
