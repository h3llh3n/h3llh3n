"""나이 들수록 깊어지는 사람의 특징 5가지"""
from ..props import *


def tree_rings(c, t, d):
    """나무의 나이테가 한 해에 한 겹씩, 안에서 밖으로 새겨진다."""
    grad(c, 0, 0, W, H, "#2f4438", "#5a7a54", "#2c3a2c")
    r = random.Random(4)
    for i in range(26):
        x, y = r.uniform(0, W), r.uniform(880, 1880)
        c.save()
        c.translate(x + sin(t * .8 + i) * 8, y)
        c.rotate(r.uniform(0, 360))
        oval(c, 0, 0, 58, 23, mix("#6a8f5c", "#2f4a34", r.random()), .8)
        c.restore()
    cx, cy = 540, 1340
    wob = lambda a, R: R * (1 + .035 * sin(a * 3 + 1) + .02 * sin(a * 7) + .012 * sin(a * 13 + R * .01))
    ring = lambda R: [(cx + cos(TAU * i / 72) * wob(TAU * i / 72, R), cy + sin(TAU * i / 72) * wob(TAU * i / 72, R) * .96) for i in range(72)]
    shape(c, [(x + 10, y + 26) for x, y in ring(424)], "#12180f", .45, blur=12)
    shape(c, ring(420), "#5a3a28")
    shape(c, ring(388), "#e9c48f")
    n = 17
    m = clamp(t / (d * .88)) * n
    for i in range(n):
        q = clamp(m - i)
        if q <= 0:
            continue
        pts = ring(22 + i * 21.5)
        k = max(2, int(q * 72))
        line(c, pts[:k + 1] + ([pts[0]] if q == 1 else []), mix("#b5763f", "#8a5030", (i % 4) / 4), 5 if i % 4 else 9, .9)
        if q < 1:
            glow(c, *pts[min(71, k)], 90, "#ffe9a0", 1)
    line(c, [(cx + 40, cy + 30), (cx + 200, cy + 150), (cx + 330, cy + 230)], "#8a5030", 6, .7)
    oval(c, cx, cy, 11, 11, "#7a4528")
    motes(c, t, 26, "#fff0b8", y0=900, y1=1850, rise=30)


def bench_listener(c, t, d):
    """단풍 든 공원 벤치. 친구의 긴 이야기를 끝까지 듣는다."""
    sky(c, "#6a86b8", "#e0a98a", "#ffd9a0")
    glow(c, 250, 1040, 460, "#fff0c0", .8)
    hill(c, 1300, 30, .005, 2, "#d98a5c", "#a85f44")
    for i, (x, s, col) in enumerate(((110, 1.35, "#e2783c"), (980, 1.5, "#d9543c"), (760, .85, "#f0b040"))):
        tree(c, x, 1500, s, t, col, seed=i + 4)
    grad(c, 0, 1490, W, H, "#c97f4c", "#6a3f34")
    r = random.Random(7)
    for i in range(60):
        oval(c, r.uniform(0, W), r.uniform(1520, 1880), 15, 7, r.choice(("#e2783c", "#f0b040", "#d9543c", "#a85f44")), .85)
    for i in range(3):
        rect(c, 210, 1440 + i * 38, 870, 1468 + i * 38, "#8a5a3c", 6)
    rect(c, 190, 1590, 890, 1620, "#a06a44", 6)
    for x in (240, 800):
        rect(c, x, 1620, x + 26, 1740, "#4a3540")
    nod = 7 * abs(sin(t * 2.2))
    c.save()
    c.translate(0, nod * .4)
    person(c, 340, 1592, t, 1.6, "sit", wind=.25, coat="#5a7a6a", hair="#8a8492", rim="#ffe9c0")
    c.restore()
    person(c, 740, 1592, t * 1.3, 1.6, "sit", face=-1, wind=.25, coat="#a84a5a", scarf="#ffe0a0", rim="#ffe9c0")
    k = clamp((t - .1) / (d * .85))
    bubble(c, 610, 1070, 270, 140, (700, 1290), "#fffaf0")
    for i in range(4):                                             # 길게 이어지는 이야기
        q = clamp(k * 4 - i)
        if q > 0:
            y = 1000 + i * 47
            pts = [(394 + (430 - (i == 3) * 170) * q * j / 24, y + 7 * sin(j * 1.3 + i)) for j in range(25)]
            c.drawPath(curve(pts), stroke("#a84a5a", 9, .75))
    for i in range(12):
        z = (t * .16 + i * .083) % 1
        c.save()
        c.translate((i * 173 + 60 * sin(t + i)) % W, 850 + z * 800)
        c.rotate(t * 70 + i * 40)
        oval(c, 0, 0, 15, 7, ("#f0b040", "#e2572c")[i % 2])
        c.restore()


def raises_hand(c, t, d):
    """젊은 학생들 사이에서 머리 희끗한 사람이 먼저 손을 든다."""
    k = out_back((t - d * .28) / .5)
    room(c, "#7f9fc0", "#dfe6d8", "#b5825a", 1560)
    window(c, 60, 880, 300, 400, ("#8fd0f0", "#eaf6e0"), "#ffffff", lambda: cloud(c, 60 + (t * 26) % 420, 1020, .8, "#ffffff", .9))
    rect(c, 430, 890, 1030, 1220, "#f5f7f5", 10)
    rect(c, 430, 890, 1030, 1220, "#a9b4b8", 10, w=12)
    c.drawPath(curve([(500, 1130), (580, 960), (660, 1100), (760, 950), (900, 1010)]), stroke("#4f86a8", 9))
    line(c, [(500, 1160), (960, 1160)], "#5a5a6a", 6)
    text(c, "질문 있나요?", 840, 1110, 42, "#c0503f")
    for x in (150, 930):                                           # 앞줄
        rect(c, x - 74, 1440, x + 74, 1620, "#8fa6b8" if x < 500 else "#c9a48a", 40)
        oval(c, x, 1382, 52, 56, "#3a2a2c" if x < 500 else "#6a4030")
    for x in (150, 930):
        rect(c, x - 130, 1540, x + 130, 1566, "#e0b27c", 5)
    x = 540
    glow(c, x, 1330, 420, "#fff0b0", .7 * clamp(k))
    if k > 0:
        line(c, [(x + 92, 1640), (x + 128, 1640 - 150 * k), (x + 110, 1640 - 330 * k)], "#6a7f5a", 52)
        oval(c, x + 108, 1640 - 366 * k, 29, 36, SKIN)
        for i in range(4):
            line(c, [(x + 90 + i * 12, 1640 - 388 * k), (x + 84 + i * 16, 1640 - 424 * k)], SKIN, 13)
    rect(c, x - 122, 1560, x + 122, 1800, "#6a7f5a", 62)
    rect(c, x - 60, 1540, x + 60, 1590, "#fff0d0", 20)
    oval(c, x, 1474, 80, 86, SKIN)
    c.drawPath(curve([(x - 84, 1490), (x - 90, 1392), (x, 1366), (x + 90, 1392), (x + 84, 1490), (x + 58, 1424), (x - 52, 1424), (x - 84, 1490)]), fill("#c9c6d0"))
    bl = .1 if t % 2.8 < .13 else 1
    for e in (-1, 1):
        oval(c, x + e * 30, 1480, 8, 11 * bl, INK)
        oval(c, x + e * 30, 1480, 25, 25, "#5a4a4a", w=5)
        oval(c, x + e * 52, 1512, 13, 8, "#ff9a8a", .55)
    line(c, [(x - 6, 1478), (x + 6, 1478)], "#5a4a4a", 5)
    c.drawPath(curve([(x - 22, 1522), (x, 1538), (x + 22, 1522)]), stroke("#8a4a40", 6))
    rect(c, 240, 1700, 840, 1736, "#e0b27c", 6)
    rect(c, 260, 1736, 820, H, "#b5825a")
    rect(c, 440, 1676, 620, 1702, "#fffaf0", 4)
    for i in range(3):
        z = clamp((t - d * .28 - .2 - i * .12) / .5)
        if 0 < z:
            oval(c, x + 108, 1274, 50 + i * 34 + 14 * z, 50 + i * 34 + 14 * z, "#ffd84d", .6 * (1 - .28 * i) * (.5 + .5 * sin(t * 5 - i)), w=6)


def greets_first(c, t, d):
    """아침 골목. 나이 든 이웃이 등굣길 학생에게 먼저 고개 숙여 인사한다."""
    sky(c, "#7fc0e0", "#ffe0c0", "#fff0d0")
    glow(c, 540, 1180, 520, "#fff6d0", .9)
    for i, (x, w, h, col) in enumerate(((-30, 330, 640, "#e0a08a"), (810, 330, 700, "#a9c0a0"))):   # 양옆 집
        rect(c, x, 1560 - h, x + w, 1600, col)
        shape(c, [(x - 34, 1560 - h), (x + w + 34, 1560 - h), (x + w * .5, 1560 - h - 130)], "#b5503f" if i == 0 else "#4f6a7a")
        for j in range(2):
            window(c, x + 74 + (i * -20), 1560 - h + 76 + j * 236, 160, 140, ("#cfe9f4", "#fff6dc"), "#ffffff", sill=True)
            for q in range(4):
                oval(c, x + 84 + i * -20 + q * 46, 1560 - h + 226 + j * 236, 23, 19, ("#ff8a9a", "#ffd84d", "#ffffff")[q % 3])
    shape(c, [(300, 1560), (810, 1560), (W + 60, H), (-60, H)], "#d9c4a8")
    for i in range(6):
        y = 1580 + i * i * 13
        line(c, [(280 - i * 60, y), (830 + i * 50, y)], "#b9a083", 4, .6)
    for i in range(2):                                             # 빨랫줄
        c.drawPath(curve([(300, 1060 + i * 90), (555, 1110 + i * 90), (810, 1050 + i * 90)]), stroke("#6a5a5a", 4))
    for i in range(5):
        x = 360 + i * 92
        rect(c, x, 1092 - abs(i - 2) * 8, x + 58, 1170 + 6 * sin(t * 2 + i), ("#ffffff", "#8fc3d8", "#ffd84d", "#ff9ab0", "#ffffff")[i], 5)
    walk_in = step(t, 0, d * .28)
    bow = sin(pi * clamp((t - d * .3) / (d * .36)))
    bow2 = sin(pi * clamp((t - d * .56) / (d * .36)))
    x = lerp(150, 350, walk_in)
    c.save()                                                       # 먼저 인사하는 이웃
    c.translate(x, 1740)
    if walk_in >= 1:
        for q in (-10, 12):
            line(c, [(q * .8, -120), (q, -8)], INK, 29)
            line(c, [(q, -7), (q + 20, -7)], INK, 21)
        c.translate(0, -125)
        c.rotate(40 * bow)
        c.translate(0, 125)
        c.clipRect(skia.Rect(-260, -500, 260, -96))
        person(c, 0, 0, t, 1.55, "stand", wind=.05, coat="#8a6a4c", hair="#d9d4dc", scarf="#4f86a8", rim="#fff6d8")
    else:
        person(c, 0, 0, t, 1.55, "walk", wind=.2, coat="#8a6a4c", hair="#d9d4dc", scarf="#4f86a8", rim="#fff6d8", speed=.8)
    c.restore()
    x2 = lerp(960, 740, walk_in)
    c.save()
    c.translate(x2, 1740)
    c.rotate(-16 * bow2)
    rect(c, 14, -205, 86, -92, "#e2574c", 20)                      # 책가방
    person(c, 0, 0, t, 1.22, "walk" if walk_in < 1 else "stand", face=-1, wind=.05, coat="#3f5f9a", scarf=None, rim="#fff6d8", hold="up" if bow2 > .25 else None)
    c.restore()
    birds(c, t, 420 + t * 26, 940, "#5a6a7a")


def quiet_gift(c, t, d):
    """눈 덮인 밤, 이웃집 문 앞에 국 냄비를 두고 말없이 돌아선다. 문 앞 불이 켜진다."""
    k = step(t, d * .52, d * .4)
    on = step(t, d * .62, .4)
    sky(c, "#0d1534", "#26305c", "#4a4f7a")
    stars(c, t, 90, 1200)
    for i, (x, h) in enumerate(((60, 300), (930, 380))):
        shape(c, [(x - 190, 1590), (x - 190, 1590 - h), (x, 1450 - h), (x + 190, 1590 - h), (x + 190, 1590)], "#1c2348")
    x0, x1 = 400, 1040
    rect(c, x0, 1130, x1, 1630, "#6a4a54")
    for i in range(6):
        line(c, [(x0, 1200 + i * 76), (x1, 1200 + i * 76)], "#573a48", 4)
    shape(c, [(x0 - 70, 1150), (x1 + 70, 1150), (x1 - 40, 930), (x0 + 40, 930)], "#e9f0fa")
    shape(c, [(x0 - 70, 1150), (x1 + 70, 1150), (x1 + 50, 1176), (x0 - 50, 1176)], "#b9c6de")
    window(c, 830, 1270, 150, 170, (mix("#2a2f54", "#ffd98a", on), mix("#2a2f54", "#ffb85c", on)), "#4a3040")
    rect(c, 560, 1250, 740, 1630, "#a8503f", 8)
    rect(c, 584, 1280, 716, 1420, mix("#3a2838", "#ffdc90", on), 6)
    oval(c, 718, 1470, 10, 10, "#ffd84d")
    oval(c, 780, 1290, 21, 25, mix("#4a4a5c", "#fff0b0", on))
    glow(c, 780, 1290, 420, "#ffd27a", .95 * on)
    glow(c, 650, 1350, 330, "#ffd27a", .5 * on)
    grad(c, 0, 1620, W, H, "#dfe8f8", "#8fa0c8")
    if on:
        c.drawPath(poly([(560, 1630), (740, 1630), (860, 1830), (470, 1830)], True), fill("#ffe0a0", .45 * on, blur=16))
    c.save()                                                       # 냄비
    c.translate(650, 1684)
    shade(c, 0, 6, 78, 13, .25)
    rect(c, -60, -62, 60, 2, "#e0b040", 15)
    rect(c, -66, -76, 66, -58, "#f0ca60", 8)
    oval(c, 0, -82, 13, 9, "#8a5a2c")
    for e in (-1, 1):
        oval(c, e * 70, -36, 15, 11, "#e0b040", w=8)
    for i in (-1, 0, 1):
        c.drawPath(curve([(i * 26 + sin(t * 1.8 + i + j * .7) * 11, -98 - j * 27) for j in range(6)]), stroke("#ffffff", 9, .34))
    c.restore()
    px = lerp(480, 120, k)
    for i in range(6):                                             # 돌아가는 발자국
        x = 440 - i * 62
        if x > px + 40:
            oval(c, x, 1762 + (i % 2) * 14, 15, 7, "#8a9ac0")
    person(c, px, 1760, t, 1.5, "walk" if 0 < k < 1 else "stand", face=1 if k == 0 else -1, wind=.5, coat="#4a5a7a", rim=mix("#9fb0e0", "#ffd98a", on), speed=.9)
    r = random.Random(3)
    for i in range(70):
        x, y, s = r.uniform(0, W), r.uniform(0, H), r.uniform(2, 6)
        oval(c, (x + sin(t + i) * 26) % W, (y + t * (60 + s * 14)) % H, s, s, "#ffffff", .85)


def lake_fishing(c, t, d):
    """새벽 호수의 나무 부두에 혼자 앉아 낚싯대를 드리운다."""
    sky(c, "#4a6a9a", "#a9b8d0", "#ffd9b8")
    glow(c, 780, 1130, 460, "#fff0d0", .9)
    for i, (b, col) in enumerate(((1190, "#8a9cc0"), (1240, "#6a80a8"))):
        shape(c, [(0, H)] + [(x, b - 130 * abs(sin(x * .0044 + i * 1.3 + .6)) - 14 * sin(x * .03)) for x in range(0, W + 20, 20)] + [(W, H)], col)
    for i in range(26):
        x = i * 44
        h = 46 + (i * 37 % 40)
        shape(c, [(x - 19, 1262), (x, 1262 - h), (x + 19, 1262)], "#4a6480")
    grad(c, 0, 1260, W, H, "#ffd9bc", "#8fb0c9", "#3a5f88")
    for i in range(26):
        y = 1276 + (i / 26) ** 1.4 * 600
        x = (i * 283 + t * (9 + i)) % (W + 260) - 130
        line(c, [(x, y), (x + 60 + i * 3, y)], "#ffffff", 3, .34)
    for i in range(3):
        cloud(c, (i * 420 + t * 14) % (W + 600) - 300, 1262, 1.35, "#ffffff", .38)
    shape(c, [(0, 1560), (560, 1560), (520, 1640), (0, 1690)], "#9a7050")
    for i in range(7):
        line(c, [(i * 86, 1562), (i * 80 - 12, 1684 - i * 7)], "#6a4a38", 4)
    for x in (90, 300, 500):
        rect(c, x, 1630, x + 28, 1840, "#6a4a38", 4)
    person(c, 400, 1560, t, 1.7, "sit", wind=.35, coat="#4f7a6a", scarf="#e0b04c", rim="#fff0d0")
    bite = max(0, sin((t - d * .55) * 9)) * (d * .55 < t < d * .75)
    tip = (800, 1230 + 16 * bite)
    c.drawPath(curve([(468, 1512), (640, 1330), tip]), stroke("#5a3a2c", 8))
    fx, fy = 850, 1610 + 12 * bite + 4 * sin(t * 1.8)
    c.drawPath(curve([tip, (836, 1400), (fx, fy - 26)]), stroke("#ffffff", 2.5, .8))
    for i in range(3):
        z = (t * .4 + i / 3) % 1
        oval(c, fx, 1622, 20 + z * 130, 6 + z * 32, "#ffffff", .65 * (1 - z), w=4)
    oval(c, fx, fy, 13, 17, "#e2574c")
    oval(c, fx, fy - 12, 11, 9, "#ffffff")
    rect(c, 110, 1492, 200, 1562, "#4f86a8", 10)                   # 보온병과 양동이
    rect(c, 236, 1470, 272, 1560, "#c0503f", 10)
    j = clamp((t - d * .3) / .9)                                   # 뛰어오르는 물고기
    if 0 < j < 1:
        c.save()
        c.translate(600 + 130 * j, 1500 - 150 * sin(pi * j))
        c.rotate(lerp(-50, 60, j))
        oval(c, 0, 0, 36, 15, "#dfe9f4")
        shape(c, [(-30, 0), (-56, -17), (-56, 17)], "#b9cce0")
        c.restore()


def lit_windows(c, t, d):
    """저녁 아파트. 창마다 불이 켜지고 저마다의 사정이 보인다."""
    grad(c, 0, 0, W, H, "#1a1c40", "#5a3f70", "#c0708a")
    stars(c, t, 50, 900)
    rect(c, 90, 940, 990, H, "#4a3f5c")
    rect(c, 70, 926, 1010, 962, "#5f5274", 4)
    n = 0
    for j in range(4):
        for i in range(3):
            x, y = 136 + i * 284, 990 + j * 226
            order = (i * 5 + j * 7 + i * j) % 12
            k = step(t, .15 + order * d * .062, .4)
            c.save()
            c.clipRect(skia.Rect(x, y, x + 240, y + 178))
            grad(c, x, y, x + 240, y + 178, mix("#2a2744", ("#ffd98a", "#ffc58f", "#f5e0a0")[n % 3], k), mix("#2a2744", "#e8a060", k))
            if k > .3:
                c.saveLayerAlpha(None, int(255 * k))
                b = y + 178
                m = n % 6
                if m == 0:                                         # 아기를 재우는 사람
                    person(c, x + 110, b + 6, t, .66, "stand", wind=0, coat="#8c4a6a", scarf=None)
                    oval(c, x + 134 + 4 * sin(t * 2), b - 92, 24, 16, "#ffffff")
                    oval(c, x + 148 + 4 * sin(t * 2), b - 98, 10, 10, SKIN)
                elif m == 1:                                       # 밤늦게 공부
                    rect(c, x + 100, b - 60, x + 230, b - 50, "#6a4030")
                    person(c, x + 70, b - 34, t, .62, "sit", wind=0, coat="#4f6a8c", scarf=None)
                    rect(c, x + 150, b - 100, x + 200, b - 60, "#dff0ff", 4)
                elif m == 2:                                       # 요리
                    rect(c, x + 120, b - 70, x + 240, b, "#8a5a44")
                    rect(c, x + 150, b - 96, x + 204, b - 70, "#5a5a6a", 5)
                    for q in range(2):
                        c.drawPath(curve([(x + 164 + q * 24 + 7 * sin(t * 3 + z), b - 104 - z * 15) for z in range(4)]), stroke("#ffffff", 6, .6))
                    person(c, x + 80, b + 4, t, .64, "stand", wind=0, coat="#e0e6d0", scarf=None)
                elif m == 3:                                       # 창가에서 우는 사람
                    person(c, x + 120, b - 26, t, .7, "sit", wind=0, coat="#5a5a7a", scarf=None)
                    z = (t * .7) % 1
                    oval(c, x + 150, b - 128 + 60 * z, 4, 7, "#8fd0ff", 1 - z)
                elif m == 4:                                       # 고양이와 춤
                    person(c, x + 90 + 14 * sin(t * 4), b + 4, t * 1.5, .64, "stand", hold="up", wind=.3, coat="#c0503f", scarf=None)
                    oval(c, x + 190, b - 18, 22, 18, "#3a2c3c")
                    oval(c, x + 190, b - 42, 14, 13, "#3a2c3c")
                else:                                              # 노부부
                    person(c, x + 60, b - 26, t, .6, "sit", wind=0, coat="#6a8a6a", hair="#d9d4dc", scarf=None)
                    person(c, x + 190, b - 26, t, .6, "sit", face=-1, wind=0, coat="#a86a7a", hair="#d9d4dc", scarf=None)
                c.restore()
            c.restore()
            rect(c, x, y, x + 240, y + 178, "#2f2844", 4, w=11)
            if k:
                glow(c, x + 120, y + 90, 190, "#ffcf8a", .22 * k)
            n += 1


def campfire_circle(c, t, d):
    """모닥불 곁에 앉은 한 사람. 사람들이 하나둘 다가와 둘러앉는다."""
    sky(c, "#0f1a3a", "#2a3a60", "#4a4a68")
    stars(c, t, 170, 1250, a=1.2)
    for i in range(17):
        x = i * 72 - 30
        h = 230 + (i * 71 % 150)
        for j in range(3):
            shape(c, [(x - 78 + j * 16, 1500 - j * h * .26), (x, 1500 - h * (.52 + j * .24)), (x + 78 - j * 16, 1500 - j * h * .26)], "#16243c")
    grad(c, 0, 1480, W, H, "#2f3a3c", "#161c24")
    fx, fy = 540, 1700
    fl = 1 + .1 * sin(t * 9)
    glow(c, fx, fy - 60, 640, "#ff9a4c", .85 * fl)
    oval(c, fx, fy + 12, 250, 44, "#ffb05c", .22)
    spots = ((250, 1650, 1, "#46406e", SCARF, INK), (830, 1650, -1, "#5a7a5c", "#ffe0a0", "#5a3a2c"), (400, 1572, 1, "#8c4a6a", "#8fc3d8", INK),
             (690, 1572, -1, "#c98a3c", "#ffffff", "#d9d4dc"), (100, 1720, 1, "#4f6a8c", "#ffd84d", "#6a4030"))
    for i, (x, y, f, coat, sc, hr) in sorted(enumerate(spots), key=lambda q: q[1][1]):
        k = 1 if i == 0 else step(t, d * (.06 + .17 * i), d * .2)
        if k <= 0:
            continue
        xx = x if i == 0 else lerp(-140 if x < 540 else W + 140, x, k)
        if k < 1:
            person(c, xx, y + 66, t, 1.35, "walk", face=f, wind=.3, coat=coat, scarf=sc, hair=hr, rim="#ffb86c")
        else:
            rect(c, x - 62, y, x + 58, y + 34, "#5a3f34", 16)
            person(c, x, y, t + i, 1.35, "sit", face=f, wind=.12, coat=coat, scarf=sc, hair=hr, rim="#ffb86c")
    for a in (-1, 1):
        line(c, [(fx - 92 * a, fy + 20), (fx + 74 * a, fy - 20)], "#6a4030", 27)
    for i in range(7):
        h = (190 - abs(i - 3) * 38) * (1 + .18 * sin(t * 10 + i * 1.9))
        x = fx - 66 + i * 22
        c.drawPath(curve([(x - 28, fy), (x - 32, fy - h * .45), (x + sin(t * 7 + i) * 10, fy - h), (x + 32, fy - h * .45), (x + 28, fy)]), fill(("#ff6a3c", "#ff9a3c", "#ffd05c")[i % 3], .92))
    for i in range(18):
        z = (t * .3 + i / 18) % 1
        oval(c, fx + sin(t * 1.4 + i * 2) * 70 * z + (i % 5 - 2) * 18, fy - 100 - z * 560, 4, 4, "#ffd98a", 1 - z)


SCENES = [tree_rings, bench_listener, raises_hand, greets_first, quiet_gift, lake_fishing, lit_windows, campfire_circle]
