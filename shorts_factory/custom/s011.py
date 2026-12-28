"""시간이 늘 부족한 진짜 이유"""
from ..props import *


def missed_bus(c, t, d):
    """출근길. 빵을 문 채 뛰어 보지만 버스는 또 떠나간다."""
    sky(c, "#4f7ab0", "#a9c9d9", "#ffe0b8")
    v = t * 360
    for lay, (sp, col, base, n) in enumerate(((.12, "#8fa6c0", 1440, 9), (.3, "#6a82a4", 1470, 7))):
        r = random.Random(lay + 2)
        for i in range(n):
            w, h = r.uniform(120, 190), r.uniform(230, 520 - lay * 130)
            x = (i * 1500 / n - v * sp) % 1500 - 220
            rect(c, x, base - h, x + w, 1520, col, 4)
            for a in range(int(h // 62)):
                for b in range(3):
                    rect(c, x + 18 + b * w * .3, base - h + 22 + a * 58, x + 44 + b * w * .3, base - h + 52 + a * 58, "#ffe9b8", 3, .75 if (a * 3 + b + i) % 4 else .2)
    rect(c, 0, 1500, W, 1560, "#c9c0b4")
    grad(c, 0, 1560, W, H, "#5a5a68", "#3a3a48")
    for i in range(6):
        x = (i * 260 - v) % 1560 - 240
        rect(c, x, 1690, x + 140, 1706, "#ffe9a8", 6, .9)
    k = step(t, d * .35, d * .55)
    bx = lerp(560, 1130, k) + 6 * sin(t * 9)                         # 버스
    by = 4 * sin(t * 21)
    rect(c, bx, 1240 + by, bx + 640, 1590 + by, "#3f9a72", 34)
    rect(c, bx, 1450 + by, bx + 640, 1486 + by, "#fff0c0")
    for i in range(4):
        rect(c, bx + 36 + i * 148, 1286 + by, bx + 160 + i * 148, 1414 + by, "#dff0f6", 12)
        oval(c, bx + 98 + i * 148, 1376 + by, 27, 30, ("#5a3a2c", INK, "#6a6478", INK)[i])
    oval(c, bx + 14, 1540 + by, 9, 17, "#ff5a4c")
    for x in (130, 500):
        oval(c, bx + x, 1594, 52, 52, INK)
        oval(c, bx + x, 1594, 22, 22, "#a9a9b8")
    for i in range(5):
        z = (t * 1.6 + i / 5) % 1
        oval(c, bx - 20 - z * 170, 1570 - z * 50, 16 + 34 * z, 13 + 26 * z, "#e6e6ee", .6 * (1 - z))
    x = 290 + 26 * sin(t * 1.4)
    c.save()
    c.translate(x, 1750)
    c.rotate(9)
    person(c, 0, 0, t, 1.7, "walk", speed=2.3, wind=1.5, coat="#4a4a70", rim="#fff0d0")
    rect(c, 36, -262, 76, -226, "#d9a05c", 8)                      # 입에 문 빵
    rect(c, 41, -257, 71, -231, "#ffe6b8", 6)
    c.restore()
    for i in range(3):                                             # 날아가는 서류
        z = (t * .55 + i / 3) % 1
        c.save()
        c.translate(x - 70 - z * 330, 1440 - 130 * sin(pi * z) + i * 40)
        c.rotate(t * 160 + i * 90)
        rect(c, -25, -33, 25, 33, "#ffffff", 3, 1 - z * .7)
        c.restore()
    c.save()
    c.translate(850, 1010)
    oval(c, 0, 0, 104, 104, "#fffaf0")
    oval(c, 0, 0, 104, 104, "#3a3a48", w=13)
    for i in range(12):
        a = TAU * i / 12
        oval(c, cos(a) * 80, sin(a) * 80, 5, 5, "#3a3a48")
    for a, ln, w in ((t * 5, 74, 8), (t * .42 + 4, 48, 12)):
        line(c, [(0, 0), (sin(a) * ln, -cos(a) * ln)], "#c0503f", w)
    c.restore()


def leaking_hourglass(c, t, d):
    """해 질 녘 사막의 거대한 모래시계. 금 간 틈으로 모래가 바람에 새어 나간다."""
    sky(c, "#3a2f5c", "#b0607a", "#ffb27d", "#ffe0a8")
    glow(c, 260, 1290, 520, "#fff0b8", .9)
    oval(c, 260, 1290, 76, 76, "#fffbe0")
    hill(c, 1430, 40, .004, 1, "#d98f64", "#a8604c", t * 8)
    for i in range(4):                                             # 무너진 기둥
        x, h = 820 + i * 74, (170, 90, 210, 60)[i]
        rect(c, x, 1450 - h, x + 40, 1470, "#c98a72")
    hill(c, 1640, 34, .0036, 3, "#c97f58", "#6a3a40")
    cx, top, mid, bot, w = 560, 900, 1270, 1640, 200
    k = clamp(t / d)
    out = lambda e: [(cx + e * w, top + 34), (cx + e * w, top + 170), (cx + e * w * .55, mid - 84), (cx + e * 17, mid - 8), (cx + e * 17, mid + 8), (cx + e * w * .55, mid + 84), (cx + e * w, bot - 170), (cx + e * w, bot - 34)]
    glass = curve(out(-1))
    for q in out(1)[::-1]:
        glass.lineTo(*q)
    glass.close()
    c.drawPath(glass, fill("#ffffff", .15))
    c.save()
    c.clipPath(glass, True)
    lv = lerp(top + 90, mid - 110, k)
    shape(c, [(cx - w, lv - 10), (cx, lv + 44), (cx + w, lv - 10), (cx + w, mid), (cx - w, mid)], "#ffd27a")
    line(c, [(cx, mid - 14), (cx, bot - 40)], "#ffd27a", 9)
    hh = lerp(50, 92, k)                                           # 아래에는 조금밖에 쌓이지 않는다
    shape(c, [(cx - w, bot), (cx - w * .8, bot - 40), (cx, bot - 40 - hh), (cx + w * .8, bot - 40), (cx + w, bot)], "#f0b85c")
    c.restore()
    c.drawPath(glass, stroke("#fff6e6", 9, .8))
    line(c, [(cx - w + 32, top + 70), (cx - w + 32, top + 160)], "#ffffff", 13, .6)
    for y in (top - 12, bot - 30):
        rect(c, cx - w - 46, y, cx + w + 46, y + 48, "#7a4a3c", 12)
        rect(c, cx - w - 46, y, cx + w + 46, y + 14, "#a8705a", 7)
    for e in (-1, 1):
        rect(c, cx + e * (w + 26) - 9, top + 30, cx + e * (w + 26) + 9, bot - 28, "#8a5a48")
    hx, hy = cx + w * .72, mid - 118                               # 금 간 틈
    line(c, [(hx - 34, hy - 52), (hx - 8, hy - 16), (hx - 24, hy + 8), (hx + 4, hy + 30)], "#5a3044", 7)
    r = random.Random(4)
    for i in range(150):
        z = (t * .42 + r.random()) % 1
        x = hx + z * 520
        y = hy + 60 * z - 210 * z * z + sin(z * 7 + t * 2 + i) * (12 + 70 * z) + r.uniform(-28, 28) * z
        oval(c, x, y, 5 - 2 * z, 5 - 2 * z, "#ffdf90", .95 * (1 - z * .85))
    person(c, 220, 1748, t, 1.25, "stand", hold="up", wind=1.2, coat="#f0e6d6", scarf="#a83244", rim="#fff0c0")


def coins_and_minutes(c, t, d):
    """동전이 떨어지면 소리가 나지만, 등 뒤에서 새처럼 날아가는 시계 숫자는 모른다."""
    grad(c, 0, 0, W, H, "#27445c", "#6f9a9a", "#3a4a54")
    cx, cy = 700, 1090
    oval(c, cx, cy, 214, 214, "#fff8e6")
    oval(c, cx, cy, 214, 214, "#8a5a44", w=22)
    late = d * .42
    for i in range(12):
        a = TAU * i / 12 - pi / 2 + TAU / 12
        z = clamp((t - late - i * d * .038) / (d * .34))
        x, y = cx + cos(a) * 165, cy + sin(a) * 165
        if z <= 0:
            text(c, str(i + 1), x, y, 46, "#4a3a44")
        elif z < 1:
            x += -z * 260 + sin(z * 6 + i) * 50
            y += -z * z * 330 - 30 * z
            f = sin(t * 13 + i) * 17
            for e in (-1, 1):
                c.drawPath(curve([(x, y), (x + e * 26, y - 22 - f), (x + e * 56, y - 6 - f * 1.6)]), stroke("#fff8e6", 7, 1 - z))
            text(c, str(i + 1), x, y, 46, "#ffe9b0", 1 - z)
    for a, ln, w in ((t * 1.7, 128, 9), (t * .14 + 1, 86, 14)):
        line(c, [(cx, cy), (cx + sin(a) * ln, cy - cos(a) * ln)], "#4a3a44", w)
    oval(c, cx, cy, 13, 13, "#c0503f")
    grad(c, 0, 1640, W, H, "#8a6a58", "#4a3a3c")
    person(c, 330, 1700, t, 1.75, "stand", face=-1, wind=.15, coat="#8c4a4a", rim="#fff0d0")
    rect(c, 236, 1470, 318, 1530, "#6a4030", 10)                   # 지갑
    rect(c, 282, 1486, 326, 1512, "#8a5a3c", 6)
    for i in range(4):
        z = (t - .25 - i * .28) / .55
        if z < 0:
            continue
        x = 236 - i * 40
        if z < 1:
            y = lerp(1530, 1748, z * z)
        else:
            y = 1748 - abs(sin((z - 1) * 5)) * 62 * math.exp(-(z - 1) * 2)
        sq = abs(cos(t * 9 + i)) if z < 2.2 else 1
        oval(c, x, y, 25, 25 * max(.35, sq) if z < 2.2 else 11, "#ffd84d")
        oval(c, x, y, 16, 16 * max(.35, sq) if z < 2.2 else 6, "#d99a2c", w=4)
        b = z - 1
        if 0 < b < .5:
            for e in (-1, 0, 1):
                line(c, [(x + e * 34, 1716), (x + e * 52, 1690 - (e == 0) * 14)], "#ffe9a0", 7, 1 - b * 2)
    if t < d * .42:
        text(c, "!", 285, 1262, 92, "#ffd84d", clamp((t - .7) * 4))


def year_of_lights(c, t, d):
    """하루 30분이 창문 불빛 하나. 365개의 불이 차례로 켜져 큰 나무 모양의 도시가 된다."""
    grad(c, 0, 0, W, H, "#0f1230", "#232a5c", "#141838")
    k = ease(clamp((t - .2) / (d * .78)))
    cols, n = 21, 365
    s, x0, y0 = 40, 540 - 21 * 20, 900
    cx, cy = 10, 6.6
    order = sorted(range(cols * 18), key=lambda i: (i // cols, i % cols))[:n]
    lit = int(k * n)
    for a, i in enumerate(order):
        x, y = x0 + i % cols * s, y0 + i // cols * s
        gx, gy = i % cols - cx, i // cols - cy
        leaf = (gx / 8.6) ** 2 + (gy / 6.2) ** 2 < 1 + .13 * sin(gx * 1.7 + gy)
        trunk = abs(gx) <= 1 and gy > 0 or gy > 9.2 and abs(gx) < 5
        on = clamp((k * n - a) / 6)
        c0 = ("#7ce0a0" if (i * 7) % 5 else "#ffe27a") if leaf else "#e0a06a" if trunk else "#5468b8"
        tw = .82 + .18 * sin(t * 3 + i * 1.7)
        rect(c, x + 4, y + 4, x + s - 4, y + s - 4, mix("#1d2350", c0, on * tw), 7)
        if on and a > lit - 7:
            glow(c, x + s / 2, y + s / 2, 90, "#fff0b0", .3)
    if lit < n:
        x, y = x0 + order[lit] % cols * s, y0 + order[lit] // cols * s
        glow(c, x, y, 150, "#ffe9a0", .6)
    e = step(t, d * .8, .5)
    glow(c, 540, 1190, 640, "#c9ffb0", .3 * e)
    g = int(180 * k)
    rect(c, 330, 1668, 750, 1790, "#0f1230", 60, .75)
    text(c, f"{g}시간", 540, 1730, int(80 + 12 * e), mix("#ffffff", "#ffe27a", e))


def reading_nook(c, t, d):
    """아침 서재. 휴대폰은 엎어 두고, 30분 타이머 곁에서 책장을 넘긴다."""
    room(c, "#5f4a3c", "#a8805c", "#6a4634", 1640)
    shelves(c, 40, 410, 1010, 4, 172, seed=3, dim=.12)
    window(c, 500, 880, 500, 470, ("#8fd0e8", "#e9f6dc", "#fff0b8"), "#f0e0c4",
           lambda: (glow(c, 860, 1010, 250, "#ffffff", .9), tree(c, 620, 1380, 1.05, t, "#6fbf7e", seed=5), birds(c, t, 690 + t * 14, 950, "#4a6a7a")))
    for e, x in ((-1, 480), (1, 1020)):                              # 커튼
        for i in range(4):
            c.drawPath(curve([(x - e * i * 23, 850), (x - e * i * 23 + sin(t * 1.2 + i) * 9, 1100), (x - e * i * 17, 1400)]), stroke(mix("#e9a08a", "#c0705c", i % 2 * .5), 27))
    line(c, [(440, 850), (1064, 850)], "#8a5a3c", 15)
    p = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen, Color4f=rgb("#ffe9b0", .2))
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 14))
    c.drawPath(poly([(520, 900), (990, 900), (780, 1760), (120, 1760)], True), p)
    rect(c, 0, 1570, W, 1612, "#c98f5a", 4)
    grad(c, 0, 1612, W, H, "#8a5a3c", "#4a3028")
    book(c, 480, 1500, 280, t, flips=[d * .18, d * .42, d * .66, d * .86], cover="#3f6f7a", seed=8, lines=9)
    for e in (-1, 1):                                              # 책을 잡은 두 손
        x = 480 + e * 300
        line(c, [(x + e * 150, 1900), (x + e * 60, 1690), (x + e * 10, 1590)], "#4f7a6a", 84)
        oval(c, x, 1574, 40, 34, SKIN)
        line(c, [(x - e * 6, 1566), (x - e * 40, 1540)], mix(SKIN, "#ffffff", .12), 24)
    mug(c, 890, 1572, t, 1.0, "#e9e0d0")
    rect(c, 958, 1546, 1060, 1570, "#23232e", 8)                    # 엎어 둔 휴대폰
    left = 1800 - int(clamp(t / d) * 58)
    rect(c, 810, 1650, 1030, 1756, "#fffaf0", 22)
    rect(c, 826, 1666, 1014, 1740, "#2f4a44", 12)
    text(c, f"{left // 60}:{left % 60:02d}", 920, 1703, 58, "#b8ffcf")
    motes(c, t, 26, "#fff3c8", y0=900, y1=1560, rise=18)


def shield_the_flame(c, t, d):
    """바람 부는 들판. 두 손으로 촛불을 감싸 지킨다."""
    sky(c, "#101a38", "#2f3f6a", "#7a5f7a")
    stars(c, t, 80, 1100)
    for i in range(3):
        cloud(c, (i * 480 + t * 130) % (W + 700) - 350, 890 + i * 76, 1.5, "#4a5580", .6)
    hill(c, 1560, 30, .004, 2, "#2f3a5c", "#1a2038")
    r = random.Random(6)
    for i in range(90):                                            # 바람에 눕는 풀
        x = r.uniform(-60, W)
        y, h = r.uniform(1600, 1880), r.uniform(50, 110)
        b = 46 + 22 * sin(t * 4 + x * .008)
        c.drawPath(curve([(x, y), (x + b * .4, y - h * .7), (x + b * 1.6, y - h)]), stroke("#3f4f74", 5, .8))
    for i in range(12):
        z = (t * .9 + i * .083) % 1
        y = 930 + (i * 157) % 800
        x = z * (W + 700) - 420
        c.drawPath(curve([(x + j * 46, y + 14 * sin(j * .9 + i)) for j in range(7)]), stroke("#cfdcff", 4, .32 * sin(pi * z)))
    k = step(t, d * .2, d * .35)
    cx, by = 540, 1560
    gust = (1 - k) * (30 + 16 * sin(t * 13)) + 3 * sin(t * 5)
    f = lerp(.62 + .18 * sin(t * 17), 1.12 + .04 * sin(t * 6), k)
    glow(c, cx, by - 130, lerp(330, 690, k), "#ffc26b", lerp(.6, .95, k))
    grad(c, cx - 52, by - 60, cx + 52, by + 210, "#fff3dc", "#e6c9a4", r=10)
    oval(c, cx, by - 58, 52, 13, "#fffaf0")
    c.drawPath(curve([(cx - 50, by - 44), (cx - 46, by + 16), (cx - 34, by + 60), (cx - 30, by - 30)]), fill("#fff8ea"))
    line(c, [(cx, by - 58), (cx + gust * .2, by - 84)], INK, 7)
    for s, col in ((1, "#ff9a3c"), (.7, "#ffd05c"), (.38, "#fffbe0")):
        w, h = 44 * s * f, 176 * s * f
        c.drawPath(curve([(cx - w * .5, by - 78), (cx - w, by - 78 - h * .34), (cx + gust * 1.7 * s, by - 78 - h), (cx + w, by - 78 - h * .34), (cx + w * .5, by - 78), (cx - w * .5, by - 78)]), fill(col))
    for e in (-1, 1):                                              # 감싸는 두 손
        x = cx + e * lerp(420, 128, k)
        c.save()
        c.translate(x, by - 60)
        c.scale(e, 1)
        line(c, [(150, 420), (90, 200), (40, 110)], "#5a4a7a", 100)
        lit = mix(SKIN, "#ffb870", .5 * k)
        line(c, [(40, 100), (20, 20)], lit, 84)
        for i in range(4):
            c.drawPath(curve([(34 - i * 3, 20 - i * 6), (22 - i * 4, -70 - i * 12), (-14 + i * 3, -136 - (1.5 - abs(i - 1.5)) * 20)]), stroke(mix(lit, "#8a4a3c", .1 * i), 27))
        c.drawPath(curve([(10, 60), (-34, 20), (-40, -30)]), stroke(mix(lit, "#ffffff", .15), 28))
        c.restore()


SCENES = [missed_bus, leaking_hourglass, coins_and_minutes, year_of_lights, reading_nook, shield_the_flame]
