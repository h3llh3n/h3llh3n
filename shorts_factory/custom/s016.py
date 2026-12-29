"""눈앞이 꽉 막혔을 때 기억할 말"""
from ..props import *


def maze_dead_end(c, t, d):
    """위에서 내려다본 생울타리 미로. 등불 하나가 모퉁이를 돌다 막다른 곳에 부딪힌다."""
    grad(c, 0, 0, W, H, "#1c2f3a", "#2f4a48")
    grad(c, 60, 880, 1020, 1840, "#c9b48a", "#a8946f", r=12)
    g = ["###########", "#...#.....#", "#.#.#.###.#", "#.#...#...#", "#.#####.###", "#.....#...#", "###.#.###.#", "#...#...#.#", "#.#####.#.#", "#.....#...#", "###########"]
    z = 960 / 11
    for j, row in enumerate(g):
        for i, ch in enumerate(row):
            if ch == "#":
                x, y = 60 + i * z, 880 + j * z
                rect(c, x + 6, y + 14, x + z + 10, y + z + 14, "#1c2a24", 10, .35)
    for j, row in enumerate(g):
        for i, ch in enumerate(row):
            if ch == "#":
                x, y = 60 + i * z, 880 + j * z
                rect(c, x, y, x + z + 1, y + z + 1, "#3f7a55", 8)
                for q in range(4):
                    oval(c, x + 20 + (q % 2) * 44, y + 22 + (q // 2) * 42, 19, 17, ("#58986a", "#4a8860")[(i + j + q) % 2])
    way = [(1, 9), (1, 7), (3, 7), (3, 5), (1, 5), (1, 1), (3, 1), (3, 3), (5, 3), (5, 1), (9, 1), (9, 3), (7, 3), (7, 5), (9, 5), (9, 9), (7, 9), (7, 7), (5, 7)]
    seg = [abs(a[0] - b[0]) + abs(a[1] - b[1]) for a, b in zip(way, way[1:])]
    s = min(1, t / (d * .85)) * sum(seg)
    trail = [way[0]]
    for a, b, n in zip(way, way[1:], seg):
        if s <= n:
            q = s / n
            trail.append((lerp(a[0], b[0], q), lerp(a[1], b[1], q)))
            break
        trail.append(b)
        s -= n
    pt = [(60 + (a + .5) * z, 880 + (b + .5) * z) for a, b in trail]
    if len(pt) > 1:
        line(c, pt, "#f2795a", 11, .75)
    x, y = pt[-1]
    glow(c, x, y, 210, "#ffe6a0", .95)
    oval(c, x, y, 25, 25, "#fff4cf")
    oval(c, x, y, 15, 15, "#f2795a")
    k = step(t, d * .82, .4)
    if k > 0:
        text(c, "!", x + 6 * sin(t * 20) * (1 - k), y - 70 * k, 90, "#fff4cf", k)


def river_mill(c, t, d):
    """바위가 물길을 막는다. 고인 물이 높아져 옆으로 넘치고, 그 물이 물레방아를 돌린다."""
    sky(c, "#3f6f94", "#a3cbd0", "#f6ecc4")
    hill(c, 1230, 60, .005, 1, "#8fb89a")
    hill(c, 1310, 40, .007, 3, "#6fa67f")
    rect(c, 0, 1330, W, H, "#5f9a6a")
    k = step(t, d * .1, d * .3)
    sp = step(t, d * .38, d * .15)
    y = lerp(1590, 1440, k)
    shape(c, [(0, 1420), (560, 1400), (640, 1480), (640, 1700), (1080, 1760), (1080, H), (0, H)], "#8a6a4f")
    shape(c, [(0, y)] + [(i * 32, y + 6 * sin(t * 3 + i)) for i in range(16)] + [(500, 1700), (0, 1740)], "#4f9ac9")
    for i in range(6):
        x = (i * 110 + t * 60) % 520 - 40
        line(c, [(x, y + 40 + (i % 3) * 56), (x + 60, y + 40 + (i % 3) * 56)], "#a9d9ee", 7, .7)
    oval(c, 520, 1560, 132, 150, "#6f7484")
    oval(c, 490, 1510, 82, 74, "#8f94a4")
    line(c, [(560, 1500), (590, 1560), (570, 1620)], "#555a6a", 7)
    rot = max(0, t - d * .45) * 95
    if sp > 0:
        pts = [(440, 1432), (560, 1396), (680, 1392), (760, 1420), (800, 1500)]
        n = 1 + sp * 3.99
        q = pts[:int(n) + 1]
        if len(q) > 1:
            c.drawPath(curve(q), stroke("#4f9ac9", 50))
            c.drawPath(curve(q), stroke("#bfe6f6", 12, .8))
        if sp > .95:
            for i in range(8):
                z = (t * 1.5 + i / 8) % 1
                oval(c, 880 + 30 * sin(i * 3), 1500 + 270 * z, 11, 17, "#bfe6f6", 1 - z * .6)
            rect(c, 640, 1790 + 5 * sin(t * 4), W, H, "#4f9ac9")
    rect(c, 890, 1180, 1080, 1700, "#a8745a")
    shape(c, [(860, 1190), (1080, 1040), (1080, 1190)], "#7f4438")
    rect(c, 960, 1290, 1040, 1390, "#ffe6a8" if t > d * .55 else "#5a4a5a", 6)
    c.save()
    c.translate(810, 1610)
    c.rotate(rot)
    oval(c, 0, 0, 170, 170, "#6a4430", w=26)
    oval(c, 0, 0, 100, 100, "#8a5a3c", w=13)
    for i in range(8):
        a = i * TAU / 8
        line(c, [(0, 0), (cos(a) * 170, sin(a) * 170)], "#8a5a3c", 15)
        line(c, [(cos(a) * 160 - sin(a) * 34, sin(a) * 160 + cos(a) * 34), (cos(a) * 200 + sin(a) * 20, sin(a) * 200 - cos(a) * 20)], "#a87448", 19)
    oval(c, 0, 0, 30, 30, "#4a3028")
    c.restore()
    tree(c, 120, 1430, .9, t, "#4f9a72", seed=4)


def signpost_letters(c, t, d):
    """'거절' 편지가 날아와 배낭 속 도구가 되고, '실패' 표지판은 빙그르르 돌아 다른 길을 가리킨다."""
    sky(c, "#4a5f94", "#c9a4a8", "#ffe0b0")
    hill(c, 1330, 60, .005, 2, "#8a7f9a")
    hill(c, 1450, 40, .006, 4, "#7f9a78")
    rect(c, 0, 1500, W, H, "#8fae78")
    shape(c, [(430, H), (640, H), (640, 1660), (1080, 1520), (1080, 1470), (560, 1610)], "#e6cf9f")
    shape(c, [(430, H), (640, H), (560, 1640), (170, 1500), (120, 1500), (450, 1660)], "#e6cf9f")
    k = step(t, d * .5, d * .28)
    line(c, [(600, 1720), (600, 1130)], "#6a4a38", 30)
    c.save()
    c.translate(600, 1215)
    w = cos(pi * k)
    c.scale(w if abs(w) > .06 else .06, 1)
    shape(c, [(230, -66), (-170, -66), (-250, 0), (-170, 66), (230, 66)], mix("#a85a50", "#4f9a7a", k))
    c.restore()
    if abs(w) > .5:
        text(c, "실패" if k < .5 else "이쪽", 600, 1215, 76, "#fff6e0")
    if k > .9:
        glow(c, 960, 1450, 300, "#fff2b0", .7 * step(t, d * .76, .5))
    person(c, 250, 1760, t, 1.8, "stand", rim="#ffe6b8")
    rect(c, 128, 1500, 218, 1640, "#c97f4a", 24)
    rect(c, 140, 1560, 206, 1620, "#a8643a", 12)
    q = clamp(t / (d * .4))
    for i in range(2):
        z = clamp(q * 1.5 - i * .5)
        if 0 < z < 1:
            x, y = lerp(860, 172, ease(z) ** .6), lerp(920, 1490, ease(z) ** 3)
            c.save()
            c.translate(x, y)
            c.rotate(-24 * (1 - z) + 6 * sin(t * 6))
            m = lerp(1, .5, z)
            c.scale(m, m)
            rect(c, -150, -92, 150, 92, "#fff6e6", 8)
            line(c, [(-146, -88), (0, 20), (146, -88)], "#c9a890", 7)
            text(c, "거절", 0, 44, 62, "#b8483f")
            c.restore()
    for i, col in enumerate(("#8fc3d8", "#ffd86a")):
        z = out_back(clamp((q * 1.5 - i * .5 - 1) * 4))
        if z > 0:
            line(c, [(150 + i * 40, 1510), (144 + i * 46, 1510 - 74 * z)], "#6a4a38", 11)
            rect(c, 122 + i * 46, 1420 + 50 * (1 - z), 170 + i * 46, 1450 + 50 * (1 - z), col, 6)


def climbing_wall_past(c, t, d):
    """실내 암벽. 예전엔 바닥에서 올려다보기만 하던 벽을, 지금은 꼭대기 가까이 오르고 있다."""
    grad(c, 0, 0, W, H, "#3a4a6a", "#7a86a0")
    shape(c, [(180, 860), (1080, 860), (1080, 1760), (90, 1760)], "#d9cbb8")
    for x, y in ((330, 1180), (560, 1420), (800, 1100), (930, 1500)):
        shape(c, [(x - 140, y + 150), (x + 150, y + 110), (x + 60, y - 150)], "#c9b8a2")
    r = random.Random(6)
    for i in range(40):
        x, y = r.uniform(230, 1050), r.uniform(890, 1720)
        oval(c, x, y, r.uniform(17, 30), r.uniform(13, 22), r.choice(("#e2765a", "#4f9ac9", "#f2c14e", "#6fae78", "#a87fc0")))
    grad(c, 0, 1750, W, H, "#4f7a94", "#2f4a64")
    c.saveLayerAlpha(None, 120)
    person(c, 190, 1790, t * .4, 1.25, "stand", coat="#8a94a8", scarf="#c9ccd8", wind=.1)
    c.restore()
    for i in range(9):
        oval(c, 260 + i * 34, 1700 - i * 24 - i * i * 1.4, 7, 7, "#ffffff", .3 + .5 * (i < t / d * 11))
    k = t / d * 6
    n = int(k)
    e = ease((k - n) / .7)
    y = 1500 - 62 * (n + e)
    x = 620 + 26 * sin((n + e) * pi)
    line(c, [(700, 860), (x, y)], "#f2f2f2", 6)
    side = 1 if n % 2 else -1
    glow(c, x, y - 60, 240, "#fff0c0", .5)
    for s in (-1, 1):
        up = e if s == side else 1 - e
        line(c, [(x + s * 20, y - 60), (x + s * 74, y - 70), (x + s * 62, y - 130 - 46 * up)], COAT, 25)
        oval(c, x + s * 62, y - 138 - 46 * up, 15, 15, SKIN)
        line(c, [(x + s * 14, y + 60), (x + s * 66, y + 70 - 30 * up), (x + s * 50, y + 150 - 46 * up)], INK, 27)
    shape(c, [(x - 40, y - 80), (x + 40, y - 80), (x + 34, y + 76), (x - 34, y + 76)], COAT)
    line(c, [(x - 32, y + 50), (x + 32, y + 50)], "#e2765a", 13)
    oval(c, x, y - 128, 41, 45, INK)
    line(c, [(x - 26, y - 84), (x + 26, y - 84)], SCARF, 21)


def sticky_note_wall(c, t, d):
    """빨간 X 가 적힌 쪽지를 뒤집자 빈 줄 하나. 연필이 한 줄을 적어 내려간다."""
    grad(c, 0, 0, W, H, "#6a5a4a", "#4a3a34")
    for i in range(9):
        rect(c, i * 124, 0, i * 124 + 118, H, mix("#7a6652", "#4a3a34", .3 + .1 * (i % 3)))
    for x, y, col, a in ((180, 1000, "#8fc3d8", -7), (900, 990, "#f2a6a0", 6), (170, 1730, "#a9d0a0", 5), (920, 1740, "#c9b0e0", -6)):
        c.save()
        c.translate(x, y)
        c.rotate(a + sin(t + x) * .8)
        rect(c, -120, -110, 120, 110, col, 4)
        for i in range(3):
            line(c, [(-80, -50 + i * 46), (60 - i * 22, -50 + i * 46)], "#4a3a48", 7, .4)
        c.restore()
    k = step(t, d * .2, d * .16)
    w = cos(pi * k)
    c.save()
    c.translate(540, 1360)
    c.rotate(-2)
    rect(c, -300 * abs(w) + 14, -270, 300 * abs(w) + 20, 300, "#1c1218", 8, .3)
    c.scale(max(.03, abs(w)), 1)
    rect(c, -310, -290, 310, 290, "#ffe48a" if w > 0 else "#fff6d6", 6)
    if w > 0:
        line(c, [(-130, -130), (130, 130)], "#d9483f", 40)
        line(c, [(130, -130), (-130, 130)], "#d9483f", 40)
    else:
        text(c, "배운 점", 0, -160, 74, "#4f8f7a")
        line(c, [(-250, 70), (250, 70)], "#d9c48f", 6)
    c.restore()
    q = clamp((t - d * .42) / (d * .45))
    pts = [(310 + i * 9.4, 1406 + 24 * sin(i * 1.15) * (.6 + .4 * sin(i * .37))) for i in range(int(1 + 48 * q))]
    if q > 0:
        if len(pts) > 1:
            line(c, pts, "#3a3a58", 9)
        hand(c, pts[-1][0], pts[-1][1], 52, 1.0, sleeve="#5f7a5a", tool="pen")
    rect(c, 500, 1050, 580, 1090, "#d9483f", 18)


def wall_becomes_stairs(c, t, d):
    """정면으로 보던 높은 벽이 옆으로 돌아서자 계단이 된다. 한 걸음씩 올라간다."""
    sky(c, "#2f4470", "#8f86a8", "#ffd2a0")
    k = step(t, d * .22, d * .3)
    glow(c, 860, 1080, 560, "#fff0b8", .85 * k)
    grad(c, 0, 1760, W, H, "#7f6a7a", "#4a3c54")
    n = 7
    for i in range(n):
        x0 = lerp(330, 330 + i * 100, k)
        x1 = lerp(1010, 1080, k)
        y1 = 1760 - i * 98
        rect(c, x0, y1 - 98, x1, y1, mix("#a8887f", "#f0c9a0", .1 + .1 * i * k))
        rect(c, x0, y1 - 98, x1, y1 - 84, "#ffe9c4", 0, .15 + .75 * k)
        for j in range(8):
            xx = x0 + 60 + (i % 2) * 45 + j * 96
            if xx < x1:
                line(c, [(xx, y1 - 80), (xx, y1)], "#7a5f64", 5, .7 * (1 - k))
        line(c, [(x0, y1), (x1, y1)], "#7a5f64", 5, .5)
    s = max(0, (t - d * .52) / (d * .46)) * 5.4
    if s <= 0:
        x, y, pose = 210, 1766, "stand"
    else:
        i = int(s)
        e = ease((s - i) / .85)
        pos = lambda q: (210, 1766) if q == 0 else (380 + (q - 1) * 100, 1766 - q * 98)
        a, b = pos(i), pos(i + 1)
        x, y, pose = lerp(a[0], b[0], e), lerp(a[1], b[1], e) - 26 * sin(pi * e), "walk"
    person(c, x, y, t, 1.45, pose, rim="#fff0c0")


SCENES = [maze_dead_end, river_mill, signpost_letters, climbing_wall_past, sticky_note_wall, wall_becomes_stairs]
