"""남과 비교하느라 지친 당신에게"""
from ..props import *


def endless_feed(c, t, d):
    """어두운 방, 커다란 휴대폰 속에서 남들의 반짝이는 하루가 끝없이 올라간다."""
    grad(c, 0, 0, W, H, "#0d0f22", "#1a1c3a", "#0d0f22")
    glow(c, 540, 1320, 760, "#8fb0ff", .5)
    rect(c, 282, 880, 798, 1830, "#07080f", 60)
    rect(c, 300, 900, 780, 1812, "#f2f4fb", 46)
    c.save()
    c.clipRRect(skia.RRect.MakeRectXY(skia.Rect(300, 900, 780, 1812), 46, 46), True)
    off = (t * 150 + 90 * sin(t * 1.4)) * .9
    n0 = int(off // 440)
    for i in range(n0 - 1, n0 + 4):
        y = 910 + i * 440 - off
        rect(c, 316, y, 764, y + 420, "#ffffff", 22)
        oval(c, 356, y + 40, 24, 24, ("#ff9aa8", "#8fc3d8", "#ffd84d", "#9ad0a0")[i % 4])
        line(c, [(396, y + 40), (520 + i % 3 * 30, y + 40)], "#c9cede", 12)
        x0, y0, x1, y1 = 332, y + 78, 748, y + 340
        c.save()
        c.clipRect(skia.Rect(x0, y0, x1, y1))
        m = i % 4
        if m == 0:                                                 # 바닷가 여행
            grad(c, x0, y0, x1, y1, "#7fd0ee", "#fff0c0")
            rect(c, x0, y0 + 150, x1, y0 + 215, "#2f9ab8")
            rect(c, x0, y0 + 205, x1, y1, "#f3dcae")
            oval(c, 680, y0 + 60, 30, 30, "#fff6c0")
            line(c, [(420, y1), (440, y0 + 90)], "#7a5a3c", 12)
            for q in range(5):
                a = pi + q * pi / 4
                c.drawPath(curve([(440, y0 + 90), (440 + cos(a) * 60, y0 + 66 + sin(a) * 26), (440 + cos(a) * 96, y0 + 112 + sin(a) * 20)]), stroke("#4f9a6a", 13))
        elif m == 1:                                               # 새 차
            grad(c, x0, y0, x1, y1, "#ffb27d", "#ffe6c0")
            rect(c, x0, y0 + 205, x1, y1, "#6a6478")
            rect(c, 390, y0 + 130, 690, y0 + 205, "#d9483c", 26)
            rect(c, 450, y0 + 80, 630, y0 + 150, "#d9483c", 30)
            rect(c, 470, y0 + 94, 536, y0 + 136, "#cfe6f0", 10)
            rect(c, 546, y0 + 94, 612, y0 + 136, "#cfe6f0", 10)
            for q in (446, 636):
                oval(c, q, y0 + 206, 31, 31, INK)
                oval(c, q, y0 + 206, 13, 13, "#cfd6dc")
        elif m == 2:                                               # 상장
            grad(c, x0, y0, x1, y1, "#c9a4e0", "#f3dcf0")
            rect(c, 420, y0 + 36, 660, y0 + 220, "#fffaf0", 8)
            rect(c, 432, y0 + 48, 648, y0 + 208, "#e0b040", 4, w=5)
            text(c, "1등", 540, y0 + 112, 70, "#8a5030")
            oval(c, 540, y0 + 182, 17, 17, "#e2574c")
        else:                                                      # 파티
            grad(c, x0, y0, x1, y1, "#3a2a5c", "#8a4a7a")
            for q in range(3):
                x = 430 + q * 110
                line(c, [(x, y1), (x + 8, y0 + 110)], "#ffffff", 3, .6)
                oval(c, x + 8, y0 + 82 + 8 * sin(t * 2 + q), 36, 44, ("#ffd84d", "#ff7a59", "#8fc3d8")[q])
        c.restore()
        b = 1 + .25 * abs(sin(t * 5 + i))
        for e in (-1, 1):
            oval(c, 352 + e * 8 * b, y + 370, 10 * b, 10 * b, "#e2574c")
        shape(c, [(352 - 18 * b, y + 374), (352 + 18 * b, y + 374), (352, y + 394 * 1 + 2)], "#e2574c")
        text(c, f"{(i * 37 % 90 + 10) * 100 + int(t * 9) % 100:,}", 450, y + 378, 32, "#5a5a70")
    c.restore()
    for i in range(6):                                             # 떠오르는 하트
        z = (t * .4 + i / 6) % 1
        x, y, s = 830 + sin(t * 2 + i) * 36, 1700 - z * 700, 15
        for e in (-1, 1):
            oval(c, x + e * s * .6, y, s * .75, s * .75, "#ff7a8a", sin(pi * z))
        shape(c, [(x - s * 1.25, y + 4), (x + s * 1.25, y + 4), (x, y + s * 1.9)], "#ff7a8a", sin(pi * z))
    th = 1660 - 90 * abs(sin(t * 1.4))
    line(c, [(980, 2000), (900, 1790), (720, th)], SKIN, 92)
    oval(c, 712, th - 6, 26, 34, "#ffdcc0")


def ink_mountain(c, t, d):
    """먹으로 그린 산수화. 제 마음 같은 안개를 이기고 봉우리에 선 한 사람."""
    grad(c, 0, 0, W, H, "#5a5a5c", "#cfc4ae", "#e6dcc4")
    oval(c, 800, 1010, 84, 84, "#b8423a", .85)
    r = random.Random(5)
    for i, (b, a) in enumerate(((1180, .22), (1300, .38), (1440, .6))):
        pts = [(x, b - 210 * abs(sin(x * .0062 + i * 1.9)) ** 1.6 - 30 * sin(x * .021 + i)) for x in range(-20, W + 30, 15)]
        shape(c, [(-20, H)] + pts + [(W + 20, H)], "#2b2f33", a * .55, blur=5)
        c.drawPath(curve(pts), stroke("#1c1f22", 9 - i, a * .7))
        z = (t * .05 + i * .3) % 1
        for j in range(4):                                         # 흐르는 안개
            x = (j * 380 + t * (22 + 8 * i)) % (W + 700) - 350
            oval(c, x, b + 50, 280, 36, "#efe6d0", .55, blur=20)
    p = [(200, H), (250, 1720), (330, 1640), (370, 1500), (452, 1452), (480, 1392), (570, 1380), (612, 1440), (650, 1560), (760, 1640), (800, 1760), (900, H)]
    shape(c, p, "#23272a", .96)
    for i in range(16):                                            # 붓결
        x, y = r.uniform(330, 700), r.uniform(1520, 1860)
        c.drawPath(curve([(x, y), (x + r.uniform(-20, 20), y + 36), (x + r.uniform(-40, 40), y + 90)]), stroke("#6a6c6a", r.uniform(3, 9), .4))
    bx = 640                                                       # 소나무
    c.drawPath(curve([(bx, 1560), (bx + 70, 1500), (bx + 60, 1420), (bx + 140, 1370)]), stroke("#1c1f22", 20))
    for x, y in ((bx + 60, 1410), (bx + 150, 1360), (bx + 96, 1480)):
        for j in range(17):
            a = pi + pi * j / 16
            line(c, [(x, y), (x + cos(a) * 74 + sin(t * 1.3 + j) * 4, y + sin(a) * 42)], "#2f4a3c", 5, .85)
    person(c, 520, 1388, t, 1.15, "stand", wind=1.1, coat="#f3ecdc", scarf="#b8423a", rim="#ffffff")
    for i in range(3):
        x = 180 + i * 60 + t * 26
        c.drawPath(curve([(x - 20, 1000 + i * 22 + 9 * sin(t * 5 + i)), (x, 1010 + i * 22), (x + 20, 1000 + i * 22 + 9 * sin(t * 5 + i))]), stroke("#1c1f22", 5, .8))


def seasons_outside(c, t, d):
    """선반의 트로피는 하루 만에 먼지가 앉고, 창밖의 나무는 사계절을 지나며 자란다."""
    k = clamp(t / d)
    room(c, "#5c4a6a", "#a88a9a", "#6a4a44", 1580)
    q = k * 3.99
    a, b, m = int(q), min(3, int(q) + 1), ease((q % 1 - .6) / .4)
    skies = (("#9ad0ea", "#f6e6ee"), ("#4fa6d9", "#d6f0e0"), ("#d98f5a", "#ffe0a8"), ("#8fa6c9", "#e9f0fa"))
    leaf = ("#ff9ab8", "#4f9f5c", "#e2783c", "#e9f0fa")
    gnd = ("#9ad08a", "#5fae6c", "#c9a05c", "#ffffff")

    def view():
        glow(c, 860, 980, 220, "#fff6c8", .8)
        rect(c, 380, 1390, 1020, 1520, mix(gnd[a], gnd[b], m))
        s = lerp(.75, 1.32, k)
        tree(c, 700, 1410, s, t, mix(leaf[a], leaf[b], m), seed=6, lush=1 - .45 * (m if b == 3 and a != 3 else 1 if a == 3 else 0))
        for i in range(16):
            z = (t * .35 + i * .37) % 1
            oval(c, 420 + (i * 97) % 560 + sin(t * 1.5 + i) * 26, 900 + z * 520, 8, 6 if a != 3 else 8, mix(leaf[a], leaf[b], m), .9 if a != 1 else .25)
    window(c, 400, 880, 590, 610, (mix(skies[a][0], skies[b][0], m), mix(skies[a][1], skies[b][1], m)), "#e9d9c0", view)
    rect(c, 60, 1250, 330, 1276, "#8a5a44", 5)                     # 트로피 선반
    shine = 1 - step(t, .3, d * .25)
    col = mix("#8a8070", "#ffd84d", shine)
    glow(c, 195, 1150, 210, "#ffe27a", .9 * shine)
    p = curve([(130, 1040), (138, 1120), (180, 1160), (195, 1165), (210, 1160), (252, 1120), (260, 1040)])
    p.close()
    c.drawPath(p, fill(col))
    for e in (-1, 1):
        c.drawPath(curve([(195 + e * 62, 1056), (195 + e * 104, 1064), (195 + e * 92, 1112), (195 + e * 48, 1126)]), stroke(col, 12))
    rect(c, 184, 1160, 206, 1216, col)
    rect(c, 140, 1212, 250, 1250, mix(col, INK, .35), 5)
    if shine < .6:
        c.drawPath(curve([(262, 1046), (300, 1100), (330, 1250)]), stroke("#ffffff", 2.5, .5))
        c.drawPath(curve([(262, 1080), (290, 1096), (316, 1160)]), stroke("#ffffff", 2.5, .5))
    person(c, 330, 1790, t, 1.6, "stand", wind=.1, coat="#4f6a6a", rim="#ffe9c0")


def height_marks(c, t, d):
    """문틀에 해마다 새긴 키 눈금. 어제의 눈금 바로 위에 오늘의 눈금을 긋는다."""
    room(c, "#8fb09a", "#d9e0b8", "#a8784f", 1660)
    for i in range(5):
        for j in range(4):
            oval(c, 80 + i * 240 + (j % 2) * 120, 900 + j * 200, 15, 15, "#ffffff", .28)
            oval(c, 80 + i * 240 + (j % 2) * 120, 900 + j * 200, 6, 6, "#e0a05c", .5)
    c.save()                                                       # 벽을 천천히 지나가는 햇살과 나뭇잎 그림자
    c.translate(lerp(-90, 90, t / d), 0)
    shape(c, [(40, 900), (400, 900), (500, 1560), (140, 1560)], "#fff3c0", .5, blur=10)
    for i in range(16):
        a = sin(t * 1.6 + i) * 14
        oval(c, 110 + (i * 97) % 330 + a, 930 + (i * 61) % 560 + a * .5, 40, 19, "#7f9a78", .38, blur=5)
    c.restore()
    rect(c, 640, 850, 1080, 1690, "#f7ecd6")
    rect(c, 640, 850, 724, 1690, "#e6d0a8")
    rect(c, 756, 930, 1080, 1690, "#c98f5a")
    rect(c, 800, 990, 1080, 1290, "#b57a48", 8)
    rect(c, 800, 1340, 1080, 1640, "#b57a48", 8)
    oval(c, 790, 1360, 20, 20, "#ffd84d")
    ys = (1590, 1548, 1500, 1462, 1420, 1392)
    for i, y in enumerate(ys):
        line(c, [(648, y), (704, y)], "#7a4f3a", 6)
        text(c, "어제" if i == 5 else str(i + 1), 610 if i == 5 else 616, y + (2 if i < 5 else 8), 38 if i == 5 else 26, "#5a3f34")
    k = step(t, d * .42, d * .22)
    ny = 1344
    line(c, [(646, ny), (646 + 74 * k, ny)], "#e2574c", 11)
    if k >= 1:
        g = clamp((t - d * .64) / .5)
        glow(c, 690, ny, 200, "#ffe27a", .8 * (1 - .4 * g))
        text(c, "오늘", 590, ny - 26, 54, "#e2574c", g)
    if k < 1 or t < d * .7:
        c.save()
        c.translate(646 + 74 * k + 260 * (1 - step(t, .1, d * .3)) + 260 * step(t, d * .66, .5), ny)
        hand(c, 0, 0, 14, .6, sleeve="#c0503f", tool="pen", length=1100)
        c.restore()
    up = 12 * sin(pi * clamp((t - d * .1) / (d * .35)))              # 까치발
    person(c, 470, 1770 - up, t, 1.72, "stand", wind=.05, coat="#e0a23c", scarf=None, rim="#fff6d8")
    line(c, [(420, 1362), (700, 1362)], "#ffffff", 4, .35 + .25 * sin(t * 4))


def one_more_marble(c, t, d):
    """창가의 유리병에 구슬을 하나씩 더한다."""
    room(c, "#3f7f8f", "#a9d9c9", "#d9a86c", 1600)
    window(c, 90, 880, 380, 420, ("#ffd9a0", "#fff3d0"), "#ffffff", lambda: (glow(c, 300, 1100, 260, "#ffffff", .9), birds(c, t, 130 + t * 20, 990, "#8a6a5a")))
    rect(c, 0, 1600, W, 1640, "#e9bd84")
    jx, w, top, bot = 640, 190, 1130, 1590
    cols = ("#e2574c", "#ffd84d", "#4f86a8", "#5fae6c", "#c9a4e0", "#ff9ab0")
    r = random.Random(2)
    n0, extra = 22, 5
    m = (t - .3) / (d * .82) * extra

    def spot(i):
        row, k = 0, i
        while k >= 6 - row % 2:
            k -= 6 - row % 2
            row += 1
        return jx - 145 + k * 58 + (row % 2) * 29, bot - 40 - row * 50
    rect(c, jx - w, top, jx + w, bot, "#ffffff", 60, .16)
    for i in range(n0 + extra):
        x, y = spot(i)
        q = 1 if i < n0 else clamp((m - (i - n0)) * 1.25)
        if q <= 0:
            continue
        if q < 1:
            x, y = lerp(jx + 20, x, q * q), lerp(1010, y, q * q)
        elif i >= n0 and m - (i - n0) < 1.4:
            glow(c, x, y, 120, "#fff0a0", 1.4 - (m - (i - n0)))
        oval(c, x, y, 28, 28, cols[i % 6])
        oval(c, x - 9, y - 10, 9, 7, "#ffffff", .7)
    rect(c, jx - w, top, jx + w, bot, "#ffffff", 60, .75, w=9)
    rect(c, jx - w + 24, top - 34, jx + w - 24, top + 8, "#ffffff", 18, .55)
    line(c, [(jx - w + 34, top + 90), (jx - w + 34, bot - 130)], "#ffffff", 15, .5)
    rect(c, jx - 96, 1250, jx + 96, 1330, "#fff6e0", 8)
    text(c, "하나 더", jx, 1290, 46, "#8a5030")
    dip = 26 * abs(sin(pi * clamp(m, 0, extra)))
    hand(c, jx + 40, 1000 - dip, -14, .85, sleeve="#c0503f")
    plant(c, 180, 1600, 1.25, t, "#4f9a6a", "#e2783c")
    glow(c, 300, 1100, 700, "#fff0c0", .35)


def forge(c, t, d):
    """대장간. 망치질 한 번마다 쇠가 단단해지고 불꽃이 튄다."""
    grad(c, 0, 0, W, H, "#1c1018", "#3f1c1c", "#24121a")
    for i in range(9):
        for j in range(7):
            rect(c, i * 140 - 60 + (j % 2) * 70, 880 + j * 98, i * 140 + 70 + (j % 2) * 70, 968 + j * 98, "#4a2a28", 8, .5)
    fl = .85 + .15 * sin(t * 9)
    c.drawPath(poly([(40, 1580), (40, 1190), (100, 1100), (290, 1100), (350, 1190), (350, 1580)], True), fill("#120a10"))
    glow(c, 195, 1430, 430, "#ff8a3c", .95 * fl)
    for i in range(6):
        h = (170 + 60 * sin(i * 2.1)) * (1 + .2 * sin(t * 10 + i * 1.7))
        x = 88 + i * 43
        c.drawPath(curve([(x - 30, 1570), (x - 32, 1570 - h * .5), (x + sin(t * 7 + i) * 9, 1570 - h), (x + 32, 1570 - h * .5), (x + 30, 1570)]), fill(("#ff7a3c", "#ffb84d", "#ffe08a")[i % 3]))
    rect(c, 0, 1580, W, H, "#2a1820")
    ax, ay = 720, 1500                                             # 모루
    shape(c, [(ax - 210, ay), (ax + 170, ay), (ax + 150, ay + 58), (ax + 60, ay + 80), (ax + 70, ay + 180), (ax + 120, ay + 220), (ax - 120, ay + 220), (ax - 70, ay + 180), (ax - 60, ay + 80), (ax - 120, ay + 58)], "#5a5a68")
    line(c, [(ax - 206, ay + 4), (ax + 168, ay + 4)], "#a9a9b8", 9)
    u = (t * 1.15) % 1
    lift = sin(pi * clamp(u / .78)) if u < .78 else 0
    hit = math.exp(-((u - .8) % 1) * 7)
    n = int(t * 1.15 - .8) + 1
    k = clamp(t / d)
    hot = mix("#ff6a2c", "#ffe9a0", hit)
    sw = lerp(170, 300, k)                                         # 칼날 모양으로 길어지는 쇠
    shape(c, [(ax - sw * .75, ay - 34), (ax + sw * .45, ay - lerp(40, 28, k)), (ax + sw * .75, ay - 12), (ax + sw * .45, ay), (ax - sw * .75, ay)], hot)
    glow(c, ax, ay - 20, 260 + 220 * hit, "#ffb05c", .7 + .3 * hit)
    c.save()
    c.translate(ax + 60, ay - 40)
    c.rotate(38 * lift)
    c.translate(0, -170 * lift)
    line(c, [(0, -36), (330, -70)], "#8a5a3c", 26)
    rect(c, -52, -92, 52, 0, "#8a8a98", 10)
    rect(c, -52, -18, 52, 0, "#c9c9d6", 6)
    line(c, [(250, -62), (620, 40)], "#8c4a4a", 84)
    oval(c, 262, -62, 44, 42, SKIN)
    c.restore()
    z = (u - .8) % 1
    q = random.Random(n)
    for i in range(26):
        a, v = q.uniform(-pi, 0), q.uniform(160, 460)
        x, y = ax + cos(a) * v * z * 1.6, ay - 30 + sin(a) * v * z * 1.6 + 620 * z * z
        if z < .7:
            line(c, [(x, y), (x - cos(a) * 20, y - sin(a) * 20 - 14 * z)], "#ffe08a", 5, 1 - z / .7)


SCENES = [endless_feed, ink_mountain, seasons_outside, height_marks, one_more_marble, forge]
