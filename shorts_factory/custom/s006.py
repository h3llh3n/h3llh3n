"""제자리인 줄 알았는데 자라고 있다는 신호 4가지"""
from ..props import *


def roots_below(c, t, d):
    """땅속 단면. 위에는 새싹 하나뿐인데 아래에서는 뿌리가 넓게 뻗는다."""
    k = step(t, .3, d * .85)
    day = .5 + .5 * sin(t * 1.5)
    sky(c, mix("#152048", "#5aa9c9", day), mix("#3b4a86", "#bfe6dc", day), "#e9d9a8")
    glow(c, 200 + 680 * ((t * .24) % 1), 900 - 90 * sin(pi * ((t * .24) % 1)), 260, "#fff0b0", .8)
    grad(c, 0, 1060, W, H, "#6b4a35", "#4a3028", "#241620")
    for i in range(5):
        c.drawPath(curve([(x, 1190 + i * 150 + 18 * sin(x * .008 + i * 2)) for x in range(-20, W + 60, 60)]), stroke("#2e1c1c", 5, .35))
    r = random.Random(3)
    for _ in range(46):
        x, y, s = r.uniform(0, W), r.uniform(1120, 1880), r.uniform(8, 28)
        oval(c, x, y, s, s * .7, r.choice(("#8a6a52", "#7a5a48", "#9a7a60")), .8)
    grass(c, t, lambda x: 1066, "#5b9a5c", n=120, seed=4, h=34)
    rect(c, 0, 1056, W, 1078, "#4f8a52")

    def root(x, y, ang, ln, dep, st):
        p = clamp((k - st) / .3)
        if p <= 0:
            return
        x2, y2 = x + cos(ang) * ln * p, y + sin(ang) * ln * p
        c.drawPath(curve([(x, y), ((x + x2) / 2 + sin(ang * 5 + dep) * 14, (y + y2) / 2), (x2, y2)]), stroke("#f3dcae", 3.4 * dep))
        if p < 1:
            glow(c, x2, y2, 46, "#fff0b0", .9)
        elif dep > 1:
            q = random.Random(int(x * 7 + y))
            for a in (-.55, .5):
                root(x2, y2, ang + a + q.uniform(-.2, .2), ln * q.uniform(.72, .9), dep - 1, st + .16)
    for a in (-.62, 0, .6):
        root(540, 1080, pi / 2 + a, 165, 5, .02)
    s = .55 + .25 * k                                              # 위의 새싹은 그대로인 듯 작다
    line(c, [(540, 1070), (540 + sin(t) * 5, 1070 - 100 * s)], "#5bb07a", 12)
    for e in (-1, 1):
        c.save()
        c.translate(540 + sin(t) * 5, 1070 - 96 * s)
        c.rotate(e * (38 + 5 * sin(t * 1.4)))
        oval(c, 0, -44 * s, 24 * s, 50 * s, "#7ccf8a")
        c.restore()


def laugh_it_off(c, t, d):
    """분식집 식탁. 말풍선 속 불꽃이 사그라들어 꽃이 된다."""
    k = step(t, d * .38, d * .3)
    room(c, "#e2a95f", "#f3cf8a", "#8a4f3a", 1500)
    for i in range(8):
        for j in range(4):
            rect(c, i * 140 - 20 + (j % 2) * 70, 1130 + j * 92, i * 140 + 112 + (j % 2) * 70, 1214 + j * 92, "#fff2d0", 6, .35)
    for i, s in enumerate(("김밥", "국수", "만두")):
        c.save()
        c.translate(180 + i * 180, 900)
        c.rotate(sin(t * 1.2 + i) * 3)
        rect(c, -64, -50, 64, 54, "#fffaf0", 6)
        text(c, s, 0, 2, 50, "#8a3a2f")
        c.restore()
    line(c, [(780, 0), (780, 830)], "#5a3a30", 6, .35)
    glow(c, 780, 890, 420, "#fff0b0", .6)
    shape(c, [(720, 830), (840, 830), (890, 900), (670, 900)], "#c0503f")
    bob = abs(sin(t * 9)) * 9 * k
    rect(c, 250, 1640, 400, 1672, "#b5653f", 10)
    for x in (270, 366):
        rect(c, x, 1672, x + 16, 1770, "#8a4a30")
    person(c, 330, 1620 - bob, t, 1.75, "sit", wind=.1, coat="#3f6f7a", rim="#fff0c0")
    rect(c, 480, 1520, 1010, 1552, "#b5653f", 8)
    rect(c, 720, 1552, 770, 1800, "#8a4a30")
    oval(c, 690, 1500, 96, 30, "#fffaf0")
    oval(c, 690, 1486, 84, 20, "#e2574c")
    for i in range(5):
        oval(c, 640 + i * 25, 1480 + (i % 2) * 8, 17, 11, "#fff0dc")
    for i in range(3):
        c.drawPath(curve([(660 + i * 32 + sin(t * 2 + i + j) * 10, 1460 - j * 28) for j in range(5)]), stroke("#ffffff", 9, .35))
    bubble(c, 690, 1130, 220, 170, (440, 1240), "#fffaf0", 1, thought=True)
    if k < 1:
        for i in range(5):
            f = (1 - k) * (1 + .15 * sin(t * 11 + i * 2))
            x, h = 610 + i * 40, (130 - abs(i - 2) * 26) * f
            p = curve([(x - 28 * f, 1200), (x - 34 * f, 1200 - h * .5), (x + sin(t * 8 + i) * 8, 1200 - h * 1.35), (x + 34 * f, 1200 - h * .5), (x + 28 * f, 1200)])
            c.drawPath(p, fill(("#f08a3c", "#e2574c")[i % 2]))
    if k > .5:
        q = out_back((k - .5) * 2)
        line(c, [(690, 1230), (690, 1140)], "#5b9a6a", 10 * q)
        for i in range(7):
            a = TAU * i / 7 + t * .3
            oval(c, 690 + cos(a) * 44 * q, 1120 + sin(a) * 44 * q, 27 * q, 27 * q, "#ff9ab0")
        oval(c, 690, 1120, 25 * q, 25 * q, "#ffd84d")
        for i in range(8):
            z = (t * .35 + i / 8) % 1
            oval(c, 520 + i * 60 + sin(t + i) * 20, 1000 + z * 420, 9, 6, "#ffb0c0", .8 * sin(pi * z) * q)


def lantern_widens(c, t, d):
    """등불이 밝아질수록 어둠 속에서 더 많은 물음표가 드러난다."""
    k = step(t, .4, d * .8)
    grad(c, 0, 0, W, H, "#05070f", "#0b1020", "#05070f")
    R = lerp(210, 830, k)
    cx, cy = 430, 1440
    glow(c, cx, cy, R * 1.25, "#ffcf7d", .75)
    r = random.Random(21)
    pts = []
    while len(pts) < 34:
        x, y = r.uniform(60, 1020), r.uniform(880, 1800)
        if all(math.hypot(x - a, (y - b)) > 105 for a, b, *_ in pts) and math.hypot(x - cx, y - cy) > 170:
            pts.append((x, y, r.uniform(48, 92), r.uniform(0, 6)))
    for x, y, s, ph in pts:
        m = math.hypot(x - cx, y - cy)
        a = clamp((R - m) / 110)
        if a:
            yy = y + sin(t * 1.4 + ph) * 9
            glow(c, x, yy, s * 1.1, "#9fd0ff", .35 * a)
            text(c, "?", x, yy, int(s), mix("#ffe9b0", "#bfe0ff", clamp(m / 700)), a)
    oval(c, cx, 1628, 280 + 130 * k, 44, "#3a2f33", .9)
    for i in range(16):
        q = TAU * i / 16 + t * .05
        oval(c, cx + cos(q) * R * .98, cy + sin(q) * R * .98, 4, 4, "#ffe0a0", .6)
    person(c, cx, 1625, t, 1.7, "stand", hold="lantern", wind=.4, coat="#54406a", rim="#ffd27a")


def tumbler_toy(c, t, d):
    """오뚝이가 톡 맞고 쓰러졌다가, 매번 더 빨리 일어난다."""
    room(c, "#6fa8b8", "#bfe0dc", "#c98f5a", 1540)
    for i in range(16):
        x, y = (i * 271) % W, 880 + (i * 137) % 560
        oval(c, x, y, 13, 13, "#ffffff", .4)
    rect(c, 110, 1000, 420, 1024, "#a06a42", 5)
    for i, col in enumerate(("#e2574c", "#f0b040", "#5a9a72", "#4f86a8")):
        rect(c, 130 + i * 68, 1000 - 92 + (i % 2) * 14, 186 + i * 68, 1000, col, 6)
    oval(c, 540, 1690, 420, 74, "#e0705c", .55)
    oval(c, 540, 1690, 340, 56, "#fff0d0", .5)
    hits = (d * .08, d * .46, d * .74)
    spans = (d * .36, d * .22, d * .12)
    ang = 0
    for h, s in zip(hits, spans):
        q = (t - h) / s
        if 0 < q < 1:
            ang = 74 * sin(pi * min(1, q * 1.12) ** .7) * (1 - q * .25) if q < .89 else 9 * sin((q - .89) * 40)
        elif q >= 1:
            ang = 7 * sin((t - h - s) * 11) * math.exp(-(t - h - s) * 4)
        z = (t - h + .28) / .55                                    # 날아오는 공
        if 0 < z < 1:
            oval(c, 160 + 270 * min(z, .5) * 2 - max(0, z - .5) * 380, 1420 + max(0, z - .5) ** 2 * 900, 34, 34, "#ffd84d")
    shade(c, 540 + ang * 1.2, 1700, 170, 24)
    c.save()
    c.translate(540 + ang * 1.6, 1700 - 150)
    c.rotate(ang)
    oval(c, 0, 0, 158, 150, "#d9483c")
    oval(c, 0, -190, 108, 104, "#d9483c")
    oval(c, 6, -184, 78, 76, "#ffe6cc")
    for e in (-1, 1):
        oval(c, 6 + e * 30, -196, 9, 12 if t % 2.6 > .14 else 2, INK)
        oval(c, 6 + e * 48, -166, 13, 9, "#ff9a8a", .7)
    c.drawPath(curve([(-14, -160), (6, -142), (28, -160)]), stroke(INK, 6))
    rect(c, -120, -98, 120, -66, "#ffd84d", 14)
    text(c, "복", 0, 22, 120, "#ffe9b0")
    c.restore()
    n = sum(t > h + s for h, s in zip(hits, spans))
    for i in range(3):
        oval(c, 440 + i * 100, 1060, 26, 26, "#ffffff", .5)
        if i < n:
            check_mark(c, 440 + i * 100, 1062, .8, clamp((t - hits[i] - spans[i]) / .3), "#d9483c")


def clap_for_you(c, t, d):
    """시상대에 오른 친구에게 객석에서 가장 크게 박수를 보낸다."""
    grad(c, 0, 0, W, H, "#2a1640", "#6a2f5a", "#3a1c3c")
    for e, x in ((-1, 120), (1, 960), (1, 560)):
        p = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen, Color4f=rgb("#ffe0a0", .16))
        sw = sin(t * .9 + x) * 60
        c.drawPath(poly([(x, 700), (x + 20, 700), (700 + sw, 1500), (400 + sw, 1500)], True), p)
    for i in range(10):                                            # 막
        for e in (0, 1):
            x = i * 26 if e == 0 else W - i * 26
            c.drawPath(curve([(x, 800), (x + sin(t + i) * 5, 1150), (x, 1500)]), stroke(mix("#a83244", "#5a1630", i % 2 * .6), 30))
    rect(c, 0, 1490, W, 1540, "#8a5a3c")
    for x, h, s in ((360, 110, "2"), (560, 190, "1"), (760, 70, "3")):
        rect(c, x - 98, 1490 - h, x + 98, 1490, "#ffe2a8" if s == "1" else "#d9b48a", 6)
        text(c, s, x, 1490 - h / 2, 70, "#8a5030")
    person(c, 560, 1302 - abs(sin(t * 5)) * 14, t, 1.15, "stand", hold="up", wind=.8, coat="#e0a030", scarf="#ffffff", rim="#fff3c0")
    gx, gy = 607, 1130 - abs(sin(t * 5)) * 14
    glow(c, gx, gy - 16, 130, "#ffe27a", .9)
    shape(c, [(gx - 30, gy - 50), (gx + 30, gy - 50), (gx + 14, gy - 4), (gx - 14, gy - 4)], "#ffd84d")
    rect(c, gx - 22, gy + 4, gx + 22, gy + 16, "#d99a2c", 3)
    confetti(c, t, 70, 800, 1600, 4)
    r = random.Random(9)
    for i in range(7):                                             # 객석
        x = 40 + i * 170
        if i == 2:
            continue
        b = sin(t * 3 + i) * 5
        oval(c, x, 1710 + b, 46, 50, r.choice(("#1c1024", "#241430")))
        rect(c, x - 84, 1752 + b, x + 84, H, "#1c1024", 50)
    x, q = 380, abs(sin(t * 10))                                   # 박수 치는 나 (뒷모습)
    rect(c, x - 118, 1700, x + 118, H, COAT, 60)
    rect(c, x - 62, 1676, x + 62, 1722, SCARF, 22)
    oval(c, x, 1626, 66, 70, INK)
    for e in (-1, 1):
        line(c, [(x + e * 100, 1750), (x + e * 136, 1640), (x + e * (14 + 46 * q), 1520)], mix(COAT, "#ffffff", .1), 38)
        oval(c, x + e * (12 + 46 * q), 1500, 22, 34, SKIN)
    if q < .35:
        for i in range(6):
            a = -pi * (i + .5) / 6
            line(c, [(x + cos(a) * 60, 1490 + sin(a) * 60), (x + cos(a) * 92, 1490 + sin(a) * 92)], "#ffe27a", 8)


def stepping_stones(c, t, d):
    """넓은 강 위로 징검돌이 하나씩 놓이고, 한 걸음씩 건너간다."""
    sky(c, "#27406b", "#7f8fb8", "#f3c9a0", "#ffe6b8")
    glow(c, 800, 1010, 520, "#fff0c0", .85)
    for i, (b, col) in enumerate(((1040, "#8fa0c0"), (1090, "#6f86ad"), (1130, "#54709a"))):
        shape(c, [(0, H)] + [(x, b - 90 * abs(sin(x * .0052 + i * 1.7)) - 34 * abs(sin(x * .013 + i))) for x in range(0, W + 20, 20)] + [(W, H)], col)
    grad(c, 0, 1130, W, H, "#e0b8a0", "#5f8fb0", "#2a4f78")
    for i in range(34):
        y = 1140 + (i / 34) ** 1.5 * 760
        x = (i * 317 + t * (20 + i * 3)) % (W + 300) - 150
        line(c, [(x, y), (x + 40 + i * 4, y)], "#ffffff", 2 + i * .13, .35)
    n = 9
    m = clamp((t - .2) / (d * .9)) * n
    P = lambda i: (300 + 210 * sin(i * .75 + .3) + i * 34, 1780 - 640 * (1 - (1 - i / n) ** 1.55), 1 - .82 * i / n)
    for i in range(n, -1, -1):
        x, y, s = P(i)
        q = clamp(m + 1.6 - i)
        if q <= 0:
            continue
        for w in range(2):
            z = clamp((m + 1.6 - i - .8) * .7 - w * .3)
            if 0 < z < 1:
                oval(c, x, y + 12 * s, (90 + 120 * z) * s, (24 + 34 * z) * s, "#ffffff", .5 * (1 - z), w=4)
        yy = y - (1 - ease(q)) * 130 * s
        oval(c, x, yy + 18 * s, 100 * s, 32 * s, "#3f4a5c", ease(q))
        oval(c, x, yy, 100 * s, 32 * s, "#b9b0a4", ease(q))
        oval(c, x - 22 * s, yy - 7 * s, 46 * s, 10 * s, "#d9d0c0", .8 * ease(q))
    i = min(n - 1, int(m))
    q = ease(clamp((m - i) * 1.5)) if m < n else 1
    (x0, y0, s0), (x1, y1, s1) = P(max(0, i - 1)) if i else P(0), P(i)
    x, y, s = lerp(x0, x1, q), lerp(y0, y1, q), lerp(s0, s1, q)
    person(c, x, y - 60 * s * sin(pi * q), t, 1.35 * s, "walk" if 0 < q < 1 else "stand", face=1 if x1 >= x0 else -1, wind=.8, rim="#ffe6b8")


def stone_tower(c, t, d):
    """산마루의 돌탑에 작은 돌 하나를 더 올린다."""
    sky(c, "#3a3f7a", "#c0708a", "#ffb27d", "#ffe9b0")
    glow(c, 330, 1240, 700, "#fff0b8", .9)
    oval(c, 330, 1240 - 70 * t / d, 92, 92, "#fffbe0")
    for i, (b, col) in enumerate(((1330, "#c98a92"), (1420, "#9a6a86"))):
        shape(c, [(0, H)] + [(x, b - 100 * abs(sin(x * .004 + i * 2)) - 26 * sin(x * .017)) for x in range(0, W + 20, 20)] + [(W, H)], col)
    for i in range(5):
        cloud(c, (i * 290 + t * 18) % (W + 500) - 250, 1430 + (i % 2) * 46, 1.5, "#ffe9d6", .55)
    shape(c, [(0, 1700), (300, 1650), (700, 1628), (1080, 1690), (W, H), (0, H)], "#4a3350")
    grass(c, t, lambda x: 1660, "#5f4464", n=60, seed=8, h=30)
    r = random.Random(12)
    y, x = 1650, 700
    rows = [(150, 60), (132, 54), (118, 52), (98, 46), (82, 42), (64, 36), (50, 30)]
    for i, (w, h) in enumerate(rows):
        y -= h * 1.35
        ox = r.uniform(-14, 14)
        col = ("#a59aa0", "#8f8590", "#b8aaa6", "#7f7888")[i % 4]
        oval(c, x + ox, y + 8, w, h * .86, mix(col, INK, .4))
        oval(c, x + ox, y, w, h * .8, col)
        oval(c, x + ox - w * .3, y - h * .28, w * .42, h * .24, "#ffe6c0", .5)
    top = y - 34
    k = step(t, d * .25, d * .3)
    land = clamp((t - d * .55) / .5)
    sx, sy = lerp(470, x, k), lerp(1330, top, k) - 90 * sin(pi * k)
    if land > 0:
        glow(c, x, top, 260 * out_back(land), "#ffe9a0", .85 * (1 - .5 * land))
        for i in range(8):
            a = TAU * i / 8
            line(c, [(x + cos(a) * (50 + 60 * land), top + sin(a) * (50 + 60 * land)), (x + cos(a) * (66 + 80 * land), top + sin(a) * (66 + 80 * land))], "#fff3c0", 6, 1 - land)
    oval(c, sx, sy, 34, 23, "#ffd9a0")
    person(c, 410, 1650, t, 1.6, "stand", hold="up", wind=1.0, rim="#ffe6b0", coat="#46406e")


SCENES = [roots_below, laugh_it_off, lantern_widens, tumbler_toy, clap_for_you, stepping_stones, stone_tower]
