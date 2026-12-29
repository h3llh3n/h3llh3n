"""조금 늦게 알아서 아쉬운 인생의 진실"""
from ..props import *


def bottle_message(c, t, d):
    """해변에 밀려온 유리병. 마개가 빠지고 오래된 편지가 펼쳐진다."""
    sky(c, "#3a4f86", "#d99a94", "#ffe2b0")
    oval(c, 250, 1180, 74, 74, "#fff2cf")
    glow(c, 250, 1180, 380, "#ffe6a8", .8)
    grad(c, 0, 1240, W, 1560, "#4f86a8", "#8fc3cc")
    for i in range(12):
        x = (i * 107 + t * 18) % 1250 - 90
        line(c, [(x, 1270 + (i * 47) % 190), (x + 70, 1270 + (i * 47) % 190)], "#ffe9cf", 6, .6)
    grad(c, 0, 1500, W, H, "#f0d6a8", "#c9a47a")
    w = 1540 + 44 * sin(t * 1.3)
    shape(c, [(0, 1480)] + [(i * 60, w + 18 * sin(i * .8 + t)) for i in range(19)] + [(W, 1480)], "#9ad0d6", .9)
    line(c, [(i * 60, w + 18 * sin(i * .8 + t)) for i in range(19)], "#ffffff", 15, .9)
    k = step(t, d * .32, d * .45)
    x = lerp(120, 330, step(t, 0, d * .22))
    pop = clamp((t - d * .24) / .7)
    c.save()
    c.translate(x, 1710)
    c.rotate(-14 + 5 * sin(t * 1.3) * (1 - k))
    rect(c, -150, -62, 100, 62, "#8fd0b8", 46, .75)
    rect(c, 90, -28, 178, 28, "#8fd0b8", 10, .75)
    if k <= 0:
        rect(c, -100, -26, 60, 26, "#fff2d0", 12)
    line(c, [(-110, -34), (50, -34)], "#ffffff", 11, .7)
    if pop <= 0:
        rect(c, 164, -23, 204, 23, "#b87f50", 6)
    c.restore()
    if 0 < pop < 1:
        rect(c, x + 200 + 260 * pop, 1650 - 420 * pop + 520 * pop * pop, x + 236 + 260 * pop, 1690 - 420 * pop + 520 * pop * pop, "#b87f50", 6)
    if k > 0:
        c.save()
        c.translate(lerp(x + 170, 640, k), lerp(1680, 1290, k))
        c.rotate(lerp(-14, 4, k) + sin(t * 1.4))
        c.scale(lerp(.3, 1, k), 1)
        h = lerp(26, 250, k)
        rect(c, -230, -h, 230, h, "#fff2d0", 6)
        rect(c, -244, -h - 22, 244, -h + 16, "#e6cf9f", 18)
        rect(c, -244, h - 16, 244, h + 22, "#e6cf9f", 18)
        for i in range(6):
            yy = -h + 66 + i * 70
            if yy < h - 50:
                m = clamp((t - d * .55) / (d * .35) * 6 - i)
                if m > 0:
                    line(c, [(-180 + q * 24, yy + 5 * sin(q * 1.7 + i)) for q in range(int((9 if i == 5 else 15) * m) + 1)] + [(-180 + 24 * int((9 if i == 5 else 15) * m) + 4, yy)], "#7a5f4a", 8, .8)
        c.restore()


def cake_slices(c, t, d):
    """케이크 한 판을 다 나눠 주려다 멈추고, 마지막 한 조각은 내 접시에 놓는다."""
    grad(c, 0, 0, W, H, "#5f4a70", "#b8788a")
    for i in range(12):
        for j in range(16):
            oval(c, 50 + i * 90 + (j % 2) * 45, 60 + j * 124, 7, 7, "#ffffff", .1)
    grad(c, 0, 1500, W, H, "#fff0dc", "#e6c9b0")
    for i in range(10):
        rect(c, i * 120, 1500, i * 120 + 60, H, "#f2a6a0", 0, .28)
    n = 6
    plates = [(130, 1010, "#8fc3d8"), (370, 950, "#ffd86a"), (640, 950, "#a9d0a0"), (900, 1010, "#c9a4e0")]
    for i, (x, y, col) in enumerate(plates):
        fed = t > d * (.1 + i * .13) + .5
        yy = y + 40 - (8 * abs(sin(t * 6)) if fed and i < 3 else 0)
        oval(c, x, yy + 130, 92, 104, col)
        oval(c, x, yy, 62, 66, SKIN)
        c.drawArc(skia.Rect(x - 66, yy - 72, x + 66, yy + 50), 180, 180, True, fill(("#4a3228", INK, "#8a5a3c", "#6a6470")[i]))
        for q in (-1, 1):
            oval(c, x + q * 22, yy + 8, 5, 7, INK)
        if i == 3:                                                  # 모두를 만족시킬 수는 없다
            line(c, [(x - 18, yy + 42), (x, yy + 32), (x + 18, yy + 42)], INK, 5)
        else:
            c.drawPath(curve([(x - 18, yy + 30), (x, yy + 46), (x + 18, yy + 30)]), stroke(INK, 5))
    cx, cy = 540, 1600
    oval(c, cx, cy + 40, 290, 84, "#ffffff")
    oval(c, cx, cy + 32, 290, 80, "#dfe6ee")

    def slice_(x, y, a0, s=1.0):
        c.save()
        c.translate(x, y)
        c.scale(s, s * .52)
        pts = [(0, 0)] + [(cos(a0 + q / 8 * TAU / n) * 220, sin(a0 + q / 8 * TAU / n) * 220) for q in range(9)]
        for z in range(9):
            shape(c, [(px, py - z * 17) for px, py in pts], "#e6a878" if z in (2, 3, 6) else "#fff2e0")
        shape(c, [(px, py - 150) for px, py in pts], "#ffb8c0")
        m = a0 + TAU / n / 2
        oval(c, cos(m) * 150, sin(m) * 150 - 178, 34, 50, "#e2404a")
        c.restore()

    order = sorted(range(n), key=lambda i: sin((i + .5) * TAU / n))
    gone = {5: 0, 4: 1, 3: 2, 0: 3}
    start = {i: d * (.08 + gone[i] * .13) for i in gone}
    start[1] = d * .66
    for i in order:
        if i in start and t > start[i]:
            continue
        slice_(cx, cy, i * TAU / n)
    for i, s0 in start.items():
        q = clamp((t - s0) / .7)
        if t <= s0:
            continue
        e = ease(q)
        if i == 1:
            continue
        x, y, _ = plates[gone[i]]
        if q < 1 or gone[i] < 3 or t < s0 + 1.2:
            slice_(lerp(cx, x, e), lerp(cy, y + 268, e) - 90 * sin(pi * e), i * TAU / n, lerp(1, .42, e))
    oval(c, 790, 1800, 200, 52, "#8fc3d8")
    oval(c, 790, 1794, 150, 36, "#dff0f6")
    q = clamp((t - start[1]) / .9)
    if q > 0:
        e = ease(q)
        glow(c, 790, 1760, 300, "#fff0a8", .9 * e)
        slice_(lerp(cx, 780, e), lerp(cy, 1770, e) - 120 * sin(pi * e), TAU / n, lerp(1, .85, e))
    a = step(t, d * .8, .4)
    if a > 0:
        text(c, "나", 460, 1815, 84, "#8a4a5a", a)


def hammock_boots(c, t, d):
    """숲속 해먹에서 흔들흔들 쉰다. 곁에서는 등산화 끈이 묶이고 물병이 차오른다."""
    sky(c, "#2f5f64", "#7fb89a", "#f0ecb8")
    for i in range(9):
        x = 30 + i * 128
        rect(c, x, 860, x + 30, 1600, mix("#3f6a58", "#7fae8a", (i % 3) * .3))
    grad(c, 0, 1560, W, H, "#7fae6a", "#4f7a4f")
    for x in (120, 960):
        rect(c, x - 40, 860, x + 40, 1660, "#6a4a38", 12)
        for j in range(6):
            line(c, [(x - 20 + (j % 2) * 26, 900 + j * 120), (x - 14 + (j % 2) * 26, 960 + j * 120)], "#4a3228", 7)
    for i in range(14):
        oval(c, i * 84, 880 + 22 * sin(i * 2 + t), 92, 60, ("#4f946a", "#5fa878")[i % 2])
    a = sin(t * 1.5) * 15
    c.save()
    c.translate(540, 1080)
    c.rotate(a * .45)
    c.translate(-540, -1080)
    line(c, [(130, 1180), (290, 1370)], "#f0e0c0", 9)
    line(c, [(950, 1180), (790, 1370)], "#f0e0c0", 9)
    line(c, [(390, 1410), (690, 1410)], COAT, 74)
    line(c, [(670, 1420), (770, 1376)], INK, 34)
    oval(c, 356, 1370, 52, 54, SKIN)
    c.drawArc(skia.Rect(300, 1312, 408, 1424), 130, 200, True, fill(INK))
    line(c, [(350, 1386), (366, 1388)], INK, 5)
    line(c, [(392, 1392), (420, 1440)], SCARF, 25)
    c.drawPath(curve([(280, 1362), (370, 1470), (540, 1510), (710, 1470), (800, 1362), (790, 1400), (700, 1540), (540, 1572), (380, 1540), (290, 1400), (280, 1362)]), fill("#e2765a"))
    for i in range(4):
        c.drawPath(curve([(330 + i * 9, 1430 + i * 27), (540, 1500 + i * 20), (750 - i * 9, 1430 + i * 27)]), stroke("#ffe0b0", 7, .7))
    c.restore()
    k = step(t, d * .3, d * .5)
    for i in range(2):
        x = 330 + i * 160
        shape(c, [(x - 44, 1690), (x + 24, 1690), (x + 34, 1770), (x + 96, 1790), (x + 96, 1830), (x - 50, 1830)], "#b87a48")
        rect(c, x - 54, 1826, x + 102, 1846, "#4a3228", 7)
        for j in range(4):
            if k * 4 > j:
                m = min(1, k * 4 - j)
                line(c, [(x - 18, 1706 + j * 21), (x - 18 + 44 * m, 1714 + j * 21)], "#fff0d0", 7)
        if k > .95:
            for s in (-1, 1):
                oval(c, x + 6 + s * 17, 1694, 17, 9, "#fff0d0", w=6)
    rect(c, 700, 1680, 780, 1840, "#dff0f6", 20)
    rect(c, 708, lerp(1832, 1712, k), 772, 1832, "#4f9ac9", 14)
    rect(c, 716, 1656, 764, 1686, "#3f6a8a", 7)
    motes(c, t, 20, "#fff6c0", seed=6, y0=1000, y1=1700)


def clock_rewind(c, t, d):
    """커다란 해시계. 저녁인 줄 알았던 그림자가 거꾸로 돌아, 아직 이른 아침을 가리킨다."""
    k = step(t, d * .3, d * .5)
    sky(c, mix("#2a2448", "#4a86b8", k), mix("#a85a64", "#a9d6dc", k), mix("#f09a5a", "#fff2c0", k))
    a = lerp(pi * .06, pi * .8, k)
    sx, sy = 540 + cos(a) * 470, 1420 - sin(a) * 440
    glow(c, sx, sy, 430, mix("#ff9a5a", "#fff0b0", k), .95)
    oval(c, sx, sy, 66, 66, mix("#ffb87a", "#fffbe0", k))
    hill(c, 1400, 40, .005, 2, mix("#5a3f5c", "#7fb58a", k))
    rect(c, 0, 1450, W, H, mix("#4a3650", "#8fc27f", k))
    oval(c, 540, 1690, 430, 156, mix("#3a2a40", "#5f8f5f", k))
    oval(c, 540, 1650, 420, 150, mix("#a88a90", "#d9d0c0", k))
    oval(c, 540, 1636, 420, 150, mix("#c9a8a0", "#f6efe0", k))
    oval(c, 540, 1636, 366, 126, "#a89888", w=6)
    for i, s in enumerate(("6", "4", "2", "12", "10", "8", "6")):
        q = pi - i * pi / 6
        text(c, s, 540 + cos(q) * 316, 1640 + sin(q) * 98, 48, "#5a4a58")
    b = lerp(.06, .82, k) * pi
    ex, ey = 540 - cos(b) * 260, 1640 + sin(b) * 78
    shape(c, [(526, 1630), (554, 1646), (ex, ey)], "#3a2f48", .65)
    shape(c, [(520, 1640), (566, 1640), (540, 1440)], mix("#8a5a50", "#c98f5f", k))
    for i in range(6):
        x = (100, 200, 890, 980, 60, 1030)[i]
        h = 90 * k * (1 + .2 * sin(i))
        y = 1850 - (i % 3) * 34
        if k > .05:
            line(c, [(x, y), (x + 5 * sin(t * 2 + i), y - h)], "#4f8a5a", 8)
            for q in range(6):
                g = q * TAU / 6
                oval(c, x + 5 * sin(t * 2 + i) + cos(g) * 19 * k, y - h + sin(g) * 19 * k, 13 * k, 13 * k, ("#ffffff", "#ffb8c0", "#ffd86a")[i % 3])
            oval(c, x + 5 * sin(t * 2 + i), y - h, 11 * k, 11 * k, "#f2a63c")


def tuck_in_today(c, t, d):
    """풀이 죽은 '오늘' 종이 한 장을 두 손으로 펴 주자, 구김이 풀리고 웃는다."""
    grad(c, 0, 0, W, H, "#3a3560", "#a87a8f")
    glow(c, 540, 1380, 760, "#ffd9a0", .35 + .5 * step(t, d * .3, d * .5))
    k = step(t, d * .25, d * .45)
    r = random.Random(3)
    c.save()
    c.translate(540, 1380 + 12 * sin(t * 1.6))
    c.rotate(lerp(-11, 0, k) + 2 * sin(t * 1.3) * k)
    n = 24
    pts = []
    for i in range(n):
        q = i / n * 4
        e, m = int(q), q - int(q)
        x, y = [(-270 + 540 * m, -330), (270, -330 + 660 * m), (270 - 540 * m, 330), (-270, 330 - 660 * m)][e]
        j = (1 - k) * 52
        pts.append((x * lerp(.82, 1, k) + r.uniform(-j, j), y * lerp(.74, 1, k) + r.uniform(-j, j)))
    shape(c, [(x + 16, y + 22) for x, y in pts], "#1c1430", .3)
    shape(c, pts, mix("#d9cbc0", "#fffaf0", k))
    for i in range(9):
        x, y = r.uniform(-200, 200), r.uniform(-230, 230)
        line(c, [(x, y), (x + r.uniform(-90, 90), y + r.uniform(-90, 90)), (x + r.uniform(-120, 120), y + r.uniform(-60, 60))], "#a8968f", 6, .7 * (1 - k))
    s = lerp(.82, 1, k)
    c.scale(s, s)
    rect(c, -250, -310, 250, -200, "#e2765a", 10)
    text(c, "오늘", 0, -255, 80, "#fff6e0")
    for q in (-1, 1):
        if (t % 2.4) < .14:
            line(c, [(q * 90 - 22, -20), (q * 90 + 22, -20)], INK, 11)
        else:
            oval(c, q * 90, -20, 19, 24, INK)
            oval(c, q * 90 + 6, -28, 6, 7, "#ffffff")
        oval(c, q * 158, 52, 40, 24, "#ff9f94", .75 * k)
    m = lerp(-34, 46, k)
    c.drawPath(curve([(-76, 92 - m * .4), (-40, 92 + m), (40, 92 + m), (76, 92 - m * .4)]), stroke(INK, 13))
    if k < .5:
        z = (t * .7) % 1
        oval(c, -92, 20 + 130 * z, 11, 17, "#7fb8e0", (1 - z) * (1 - k * 2))
    c.restore()
    p = sin(t * 2.6) * 10 * (1 - k)
    x = lerp(190, 268, step(t, 0, d * .25))
    hand(c, x + p, 1560, 128, 1.05, sleeve=COAT)
    hand(c, W - x - p, 1560, 52, 1.05, sleeve=COAT)
    motes(c, t, 26, "#ffe9b0", seed=8, y0=900, y1=1800)


SCENES = [bottle_message, cake_slices, hammock_boots, clock_rewind, tuck_in_today]
