"""쉽게 상처받지 않는 사람의 비밀"""
from ..props import *


def glass_and_spring(c, t, d):
    """같은 말풍선이 떨어진다. 왼쪽 유리는 금이 가고, 오른쪽 트램펄린은 가볍게 튕겨 낸다."""
    grad(c, 0, 0, 540, H, "#2c3a5c", "#4f5f80")
    grad(c, 540, 0, W, H, "#c9774f", "#f2b56a")
    rect(c, 0, 1640, 540, H, "#2a3450")
    rect(c, 540, 1640, W, H, "#a85f42")
    per = 2.6
    q = (t % per) / per
    n = int(t / per)
    y = lerp(860, 1330, (min(q, .4) / .4) ** 2)
    hit = q > .4
    a = 1 if q < .85 else (1 - q) / .15
    # 왼쪽
    crack = 1 if n or hit else 0
    rect(c, 110, 1350, 430, 1376, "#cfe6f2", 4, .85)
    for x in (130, 410):
        line(c, [(x, 1376), (x, 1650)], "#7f93b0", 11)
    if crack:
        for i in range(8):
            g = i * TAU / 8 + .3
            line(c, [(270, 1362), (270 + cos(g) * 90, 1362 + sin(g) * 40), (270 + cos(g + .2) * 170, 1362 + sin(g + .2) * 66)], "#ffffff", 5, .85)
        for i in range(6):
            z = clamp((q - .4) * 2)
            shape(c, [(150 + i * 46, 1390 + 240 * z), (176 + i * 46, 1400 + 240 * z), (158 + i * 46, 1424 + 240 * z)], "#cfe6f2", .9 * (1 - z * .4))
    person(c, 270, 1800, t * .4, 1.5, "sit", wind=.1, coat="#56628a")
    # 오른쪽
    b = sin(clamp((q - .4) * 5) * pi) * 54 if hit else 0
    c.drawPath(curve([(640, 1400), (760, 1400 + b), (860, 1400 + b), (980, 1400)]), stroke("#4a3a58", 19))
    for x in (640, 980):
        line(c, [(x, 1400), (x + (x < 800) * -26 + (x > 800) * 26, 1650)], "#6a4a5a", 14)
    person(c, 810, 1840, t, 1.45, "stand", rim="#fff0c0", face=-1)
    line(c, [(800, 1610), (730, 1530 + 20 * sin(t * 5))], COAT, 22)
    up = clamp((q - .4) / .5)
    for x, yy, dx in ((270, 1290, 0), (810, 1350 - 700 * up + 300 * up * up, 330 * up)):
        yy = y if not hit else yy
        if x == 270 and hit and q > .6:
            continue
        c.save()
        c.translate(x + dx, yy)
        c.rotate(dx * .5)
        shape(c, [(-20, 34), (26, 34), (-6, 76)], "#fffaf0", a)
        rect(c, -96, -52, 96, 46, "#fffaf0", 34, a)
        for i in range(3):
            rect(c, -62, -32 + i * 23, 62 - i * 26, -21 + i * 23, "#7a6a78", 5, a * .8)
        c.restore()


def storm_in_teacup(c, t, d):
    """탁자 위 찻잔 속에서만 폭풍이 분다. 방은 고요하고, 이내 찻잔도 잔잔해진다."""
    room(c, "#5a7a7c", "#a8bfae", "#a87a56", 1660)
    window(c, 90, 900, 240, 330, ("#bfe0e6", "#f6ecc8"))
    plant(c, 960, 1668, 1.1, t)
    k = 1 - step(t, d * .55, d * .3)
    rect(c, 60, 1700, 1020, 1750, "#c98f5f", 14)
    oval(c, 540, 1690, 360, 44, "#f0e6d6")
    oval(c, 850, 1480, 84, 92, "#f6efe2", w=34)
    c.drawPath(curve([(230, 1340), (250, 1560), (400, 1690), (680, 1690), (830, 1560), (850, 1340)]), fill("#f6efe2"))
    shape(c, [(230, 1340), (850, 1340), (800, 1540), (280, 1540)], "#f6efe2")
    for i in range(5):
        oval(c, 330 + i * 105, 1520 + 22 * sin(i * 2), 22, 22, "#7fa9c9")
    c.save()
    p = skia.Path()
    p.addOval(skia.Rect(236, 1282, 844, 1398))
    p.addRect(skia.Rect(236, 800, 844, 1340))
    p.setFillType(skia.PathFillType.kWinding)
    c.clipPath(p, True)
    oval(c, 540, 1340, 304, 58, "#6a3f28")
    for j in range(3):
        pts = [(230 + i * 8, 1326 + j * 24 + (8 + 34 * k) * sin(i * .2 + t * (3 + j) + j)) for i in range(80)]
        shape(c, pts + [(860, 1420), (220, 1420)], mix("#a0683f", ("#4a7a9a", "#5f94b4", "#7fb0c9")[j], min(1, k * 1.4)))
        line(c, pts, "#f0e0c0", 5, .4 + .5 * k)
    bx, by, a = 540 + 80 * k * sin(t * 2), 1322 + 40 * k * sin(t * 4), 22 * k * sin(t * 4 + 1)
    c.save()
    c.translate(bx, by)
    c.rotate(a)
    shape(c, [(-74, -16), (74, -16), (46, 26), (-46, 26)], "#c9503f")
    line(c, [(0, -16), (0, -140)], "#4a3328", 7)
    shape(c, [(6, -134), (6, -34), (74, -40)], "#fff8e6")
    c.restore()
    c.restore()
    for i in range(5):
        oval(c, 370 + i * 85, 1060 + 22 * sin(i * 2 + t), 100, 58, mix("#c9d3d6", "#4a5264", k), .25 + .7 * k)
    if k > .3:
        for i in range(26):
            z = (t * 1.8 + i * .37) % 1
            line(c, [(330 + i * 17 - 24 * z, 1100 + 200 * z), (322 + i * 17 - 24 * z, 1130 + 200 * z)], "#dfeef6", 5, .7 * k)
        if (t * 1.1) % 1 < .16:
            line(c, [(600, 1080), (560, 1170), (610, 1180), (566, 1290)], "#fff2a0", 13)


def bus_stop_rain(c, t, d):
    """같은 비. 정류장의 어른은 한숨을 쉬는데, 노란 비옷의 아이는 웅덩이에서 뛴다."""
    sky(c, "#2f3d58", "#5a6f8a", "#8fa3ae")
    for i in range(7):
        rect(c, i * 165 - 20, 1060 + (i * 53) % 150, i * 165 + 128, 1560, mix("#44546e", "#2a3550", (i % 3) * .3))
    grad(c, 0, 1540, W, H, "#55637a", "#2c3850")
    rect(c, 80, 1150, 100, 1690, "#c9d3dc")
    rect(c, 470, 1150, 490, 1690, "#c9d3dc")
    rect(c, 100, 1190, 470, 1600, "#a9c4d6", 0, .3)
    rect(c, 50, 1120, 530, 1160, "#e2765a", 10)
    rect(c, 130, 1570, 440, 1594, "#8a6a52", 6)
    person(c, 270, 1570, t * .5, 1.55, "sit", wind=.15)
    k = step(t, .4, .6) * (1 - step(t, d * .55, .5))
    bubble(c, 360, 1010, 170, 92, (320, 1240), "#8a90a4", k, thought=True)
    if k > .1:
        scribble(c, 360, 1010, 74, t, 3, "#3a3a50", 9, k)
    h = abs(sin(t * 3.4))
    kx, ky = 780, 1740 - 130 * h
    oval(c, 780, 1756, 210, 40, "#8fb4d0")
    for i in range(2):
        z = (t * 1.08 + i * .5) % 1
        oval(c, 780, 1756, 60 + 170 * z, 12 + 30 * z, "#ffffff", .6 * (1 - z), w=5)
    if h < .5:
        for i in range(-4, 5):
            line(c, [(780 + i * 26, 1740), (780 + i * 46, 1690 - 60 * (1 - h * 2) + abs(i) * 9)], "#dff2ff", 9, .9)
    c.save()
    c.translate(kx, ky)
    for q in (-20, 20):
        line(c, [(q, -70), (q * 1.4, -12)], "#e2574c", 26)
    shape(c, [(-44, -190), (44, -190), (74, -56), (-74, -56)], "#ffcf3a")
    for q in (-1, 1):
        line(c, [(q * 34, -170), (q * 92, -210 - 30 * h)], "#ffcf3a", 24)
    oval(c, 0, -222, 52, 54, "#ffcf3a")
    oval(c, 6, -216, 36, 38, SKIN)
    line(c, [(-6, -206), (8, -198), (22, -206)], INK, 5)
    c.restore()
    r = random.Random(3)
    for i in range(110):
        x, z = r.uniform(-40, W + 160), (r.random() + t * r.uniform(1.0, 1.5)) % 1
        yy = 820 + z * 1060
        if 50 < x < 530 and yy > 1130:
            continue
        line(c, [(x - 60 * z, yy), (x - 60 * z - 7, yy + 46)], "#cfe0ee", 4, .55)


def fact_or_thought(c, t, d):
    """상자 두 개. 마음에 떠오른 쪽지를 하나씩 '사실'과 '내 생각'으로 나눠 담는다."""
    grad(c, 0, 0, W, H, "#4f4a78", "#8a6a8f")
    grad(c, 0, 1560, W, H, "#c99a72", "#8a6048")
    notes = (("비가 온다", 0), ("난 끝났다", 1), ("답장이 늦다", 0), ("날 싫어한다", 1))
    for i, (x, name, col) in enumerate(((285, "사실", "#4f8f94"), (795, "내 생각", "#d9805a"))):
        rect(c, x - 205, 1450, x + 205, 1500, mix(col, INK, .55))
    seg = d * .92 / 4
    for i, (s, box) in enumerate(notes):                           # 담긴 쪽지가 상자 위로 보인다
        if t > (i + 1) * seg - .05:
            c.save()
            c.translate((285 if box == 0 else 795) + (-80 if i < 2 else 80), 1462)
            c.rotate((-9 if i < 2 else 8) + 2 * sin(t * 2 + i))
            rect(c, -84, -72, 84, 72, "#fff6da" if i % 2 else "#ffeebc", 8)
            c.restore()
    for i, (s, box) in enumerate(notes):
        k = clamp((t - i * seg) / (seg * .95))
        if 0 < k < 1:
            z = ease(clamp((k - .35) / .65))
            tx = 285 if box == 0 else 795
            x, y = lerp(540, tx, z), lerp(1090, 1540, z) - 170 * sin(pi * z)
            c.save()
            c.translate(x, y)
            q = out_back(clamp(k / .25))
            c.scale(q, q)
            c.rotate(sin(t * 3) * 4 + (12 if box else -12) * z)
            rect(c, -165, -72, 165, 72, "#fff6da", 8)
            text(c, s, 0, 0, 58, "#3a2f48")
            c.restore()
    for i, (x, name, col) in enumerate(((285, "사실", "#4f8f94"), (795, "내 생각", "#d9805a"))):
        shape(c, [(x - 215, 1490), (x + 215, 1490), (x + 190, 1780), (x - 190, 1780)], col)
        rect(c, x - 228, 1474, x + 228, 1518, mix(col, "#ffffff", .2), 8)
        rect(c, x - 130, 1580, x + 130, 1690, "#fff6e0", 10)
        text(c, name, x, 1634, 72, "#3a2f48")


def open_cage(c, t, d):
    """새장 문이 한 뼘 열리고, 그 틈으로 새가 날아올라 하늘을 가른다."""
    sky(c, "#3f78b0", "#9accdc", "#fff0c4")
    for i in range(5):
        cloud(c, (i * 300 + t * 26) % 1500 - 200, 980 + (i * 137) % 360, .9 + (i % 3) * .3, "#ffffff", .8)
    hill(c, 1690, 50, .004, 1, "#7ab086")
    hill(c, 1780, 40, .006, 2, "#5a9472")
    x, y = 330, 1400
    k = step(t, d * .12, d * .25)
    line(c, [(x, 860), (x, 1090)], "#8a6a4a", 9)
    p = skia.Path()
    p.addArc(skia.Rect(x - 190, 1090, x + 190, 1470), 180, 180)
    c.drawPath(p, stroke("#d9a84a", 15))
    z = clamp((t - d * .3) / (d * .6))
    if z <= 0:
        bird_x, bird_y, f = x, 1560 - 6 * abs(sin(t * 5)), .15
    else:
        e = z * z * (3 - 2 * z)
        bird_x, bird_y, f = lerp(x, 900, e), lerp(1560, 1020, e) - 110 * sin(e * pi), sin(t * 17)
    for i in range(-3, 4):
        if not (i > 0 and k > .05):
            line(c, [(x + i * 60, 1282 - 0), (x + i * 60, 1650)], "#d9a84a", 9)
        c.drawPath(curve([(x, 1092), (x + i * 48, 1130), (x + i * 60, 1282)]), stroke("#d9a84a", 9))
    c.save()                                                       # 열리는 문
    c.translate(x + 190, 0)
    c.scale(1 - 1.7 * k, 1)
    for i in range(3):
        line(c, [(-10 - i * 60, 1282), (-10 - i * 60, 1650)], "#f0c566", 9)
    rect(c, -140, 1274, 0, 1290, "#f0c566")
    rect(c, -140, 1642, 0, 1658, "#f0c566")
    c.restore()
    rect(c, x - 210, 1646, x + 210, 1700, "#b8803a", 12)
    if k > 0:
        glow(c, x + 130, 1470, 330, "#fff6c0", .7 * k)
    c.save()
    c.translate(bird_x, bird_y)
    c.scale(1.5, 1.5)
    c.rotate(-20 * (z > 0) * (1 - z))
    shape(c, [(-40, 0), (-92, -14), (-88, 18)], "#3f7ac0")
    oval(c, 0, 0, 50, 32, "#4f94d9")
    oval(c, 40, -20, 25, 24, "#4f94d9")
    shape(c, [(62, -24), (88, -16), (62, -8)], "#ffb84a")
    oval(c, 48, -25, 5, 5, INK)
    oval(c, 10, 10, 30, 18, "#ffe0b8")
    shape(c, [(18, -8), (-26, -8), (-40, -8 - 82 * f), (-4, -8 - 60 * f)], "#2f6aa8")
    c.restore()
    for i in range(5):
        q = clamp(z * 1.4 - i * .12)
        if 0 < q < 1:
            oval(c, lerp(x + 60, 700, i / 5) + 30 * sin(t + i), 1500 - i * 90 + 90 * q, 15, 6, "#8fc0ea", 1 - q)


SCENES = [glass_and_spring, storm_in_teacup, bus_stop_rain, fact_or_thought, open_cage]
