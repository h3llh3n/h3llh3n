"""결심이 사흘을 못 가는 이유 4가지"""
from ..props import *


def wrong_key(c, t, d):
    """힘껏 돌려도 안 열리던 자물쇠가, 맞는 열쇠를 넣자 열린다."""
    k = step(t, d * .5, .7)
    grad(c, 0, 0, W, H, "#1d3a3a", "#2f5a52", "#1a2f30")
    for i in range(7):
        rect(c, i * 160 - 20, 0, i * 160 + 130, H, mix("#2f6a5c", "#1a2f30", .2 + .25 * (i % 2)), 4)
    for y in (960, 1700):
        rect(c, 0, y, W, y + 50, "#8a7a5a")
        for i in range(9):
            oval(c, 60 + i * 120, y + 25, 13, 13, "#d9c48a")
    opened = step(t, d * .74, .35)
    glow(c, 540, 1330, 620, "#ffe08a", .3 + .6 * opened)
    p = skia.Path()
    lift = 70 * opened
    p.moveTo(430, 1290 - lift * (1 - 0))
    p.lineTo(430, 1190 - lift)
    p.cubicTo(430, 1040 - lift, 650, 1040 - lift, 650, 1190 - lift)
    p.lineTo(650, 1290 - lift)
    c.drawPath(p, stroke("#cfd6dc", 44))
    grad(c, 370, 1260, 710, 1560, "#f2c65c", "#b57a2c", r=40)
    rect(c, 370, 1260, 710, 1560, "#7a4a1c", 40, w=6, a=.6)
    oval(c, 540, 1384, 36, 36, "#3a2418")
    shape(c, [(524, 1390), (556, 1390), (570, 1476), (510, 1476)], "#3a2418")
    shake = sin(t * 38) * 9 * (t < d * .42)
    turn = -80 * step(t, d * .64, .4)

    def key(x, y, col, a, rot):
        c.save()
        c.translate(x, y)
        c.rotate(rot)
        oval(c, 0, 175, 62, 62, col, a, w=26)
        line(c, [(0, 112), (0, -8)], col, 24, a)
        for i in (0, 1):
            line(c, [(0, 8 + i * 34), (36, 8 + i * 34)], col, 17, a)
        c.restore()
    gone = step(t, d * .42, .4)
    key(540 + shake + 330 * gone, 1420 + 330 * gone * gone, "#9aa0a8", 1 - gone * .9, shake * 1.4 + 60 * gone)
    if k > 0:
        key(540, 1420 + 260 * (1 - k), "#ffe27a", k, turn)
    if t < d * .42:
        for i in range(3):
            a = -pi * .2 - i * .5
            z = (t * 3 + i * .3) % 1
            oval(c, 760 + cos(a) * 90 * z, 1300 + sin(a) * 120 * z, 10, 15, "#bfe0ff", 1 - z)


def too_big_boulder(c, t, d):
    """비탈에서 집채만 한 바위를 민다. 꿈쩍도 하지 않는다."""
    sky(c, "#6a86b0", "#c9b8c0", "#ffd9a8")
    glow(c, 900, 960, 500, "#fff0c8", .8)
    for i in range(3):
        cloud(c, (i * 420 + t * 20) % (W + 500) - 250, 880 + i * 90, 1.1, "#ffffff", .55)
    shape(c, [(0, 1400), (420, 1330), (800, 1180), (1080, 1010), (W, H), (0, H)], "#b08a78")
    shape(c, [(0, 1690), (380, 1650), (1080, 1330), (W, H), (0, H)], "#6a4a50")
    push = abs(sin(t * 3.2))
    slip = 14 * push
    c.save()
    c.translate(720 + slip * .35, 1230)
    c.rotate(push * 1.6)
    r = random.Random(4)
    pts = [(cos(TAU * i / 13) * 300 * r.uniform(.88, 1.06), sin(TAU * i / 13) * 292 * r.uniform(.9, 1.05)) for i in range(13)]
    shape(c, pts, "#5a5464")
    shape(c, [(x * .86 - 26, y * .84 - 30) for x, y in pts], "#7a7284")
    shape(c, [(-190, -120), (-60, -210), (90, -190), (-40, -90)], "#a39aa8", .7)
    c.drawPath(curve([(60, -60), (110, 20), (80, 90), (140, 170)]), stroke("#4a4454", 8))
    c.restore()
    c.save()
    c.translate(330 - slip, 1662)
    c.rotate(17)
    person(c, 0, 0, t * 1.6, 1.35, "stand", wind=.1, coat="#8c4a4a", rim="#ffe6c0")
    c.restore()
    line(c, [(364 - slip, 1530), (440, 1420 + slip * .3)], "#a85c58", 25)
    oval(c, 446, 1414 + slip * .3, 16, 18, SKIN)
    for i in range(4):
        z = (t * 1.3 + i / 4) % 1
        oval(c, 350 + i * 22 - z * 60, 1360 - z * 90 + z * z * 110, 8, 12, "#a9d8ff", 1 - z)
    for i, (x, y, s) in enumerate(((180, 1720, 26), (250, 1748, 18), (120, 1760, 20))):   # 들 수 있는 작은 돌
        oval(c, x, y, s, s * .72, "#c9b8b0")
        glow(c, x, y, s * 3, "#ffe08a", .4 + .3 * sin(t * 3 + i))


def homeless_note(c, t, d):
    """요일표 앞에서 '운동' 쪽지가 앉을 자리를 찾지 못하고 떠다닌다."""
    room(c, "#d98f74", "#f0c09a", "#7a4f5a", 1640)
    rect(c, 86, 920, 1006, 1560, "#1c0f14", 14, .25)
    rect(c, 74, 904, 994, 1544, "#fffaf0", 14)
    for i, s in enumerate("월화수목금토일"):
        x = 74 + 920 / 7 * (i + .5)
        rect(c, x - 60, 918, x + 60, 994, ("#4f86a8", "#e2574c")[i == 6], 10)
        text(c, s, x, 956, 46, "#ffffff")
        for j in range(4):
            rect(c, x - 58, 1010 + j * 132, x + 58, 1130 + j * 132, "#efe4d0", 8)
    for i, j, s, col in ((0, 0, "회의", "#c9d8e6"), (2, 1, "약속", "#d6e6c9"), (4, 0, "마감", "#e6cfc9"), (5, 2, "장보기", "#e6e0c0"), (1, 2, "전화", "#d9cfe6")):
        x = 74 + 920 / 7 * (i + .5)
        rect(c, x - 54, 1014 + j * 132, x + 54, 1126 + j * 132, col, 8)
        text(c, s, x, 1070 + j * 132, 36, "#4a4454")
    q = t * .95
    x = 540 + 340 * sin(q * 1.3 + .5)
    y = 1290 + 190 * sin(q * 2.1)
    c.save()
    c.translate(x, y)
    c.rotate(sin(q * 3) * 13)
    rect(c, -76, -66, 92, 92, "#1c0f14", 6, .28)
    rect(c, -86, -80, 80, 80, "#ffd84d", 6)
    text(c, "운동", -3, -8, 62, "#5a3a20")
    text(c, "언제?", -3, 48, 32, "#c0503f", .5 + .5 * sin(t * 5))
    c.restore()
    for i in range(5):                                             # 지나온 자국
        w = q - .09 * (i + 1)
        oval(c, 540 + 340 * sin(w * 1.3 + .5), 1290 + 190 * sin(w * 2.1) + 96, 9 - i, 9 - i, "#e0a030", .7 - i * .12)
    person(c, 200, 1810, t, 1.05, "stand", wind=.1, coat="#4f6a8c", hold="up")


def domino_days(c, t, d):
    """하루가 쓰러지자 남은 날들이 줄줄이 넘어간다."""
    grad(c, 0, 0, W, H, "#28304f", "#4f5f8a", "#3a3a5c")
    grad(c, 0, 1560, W, H, "#c98f64", "#7a4a3c")
    glow(c, 540, 1300, 640, "#ffd9a0", .4)
    n = 8
    for i in range(n - 1, -1, -1):
        x = 150 + i * 108
        q = clamp((t - d * .3 - i * .17) / .42)
        ang = (64 if i < n - 1 else 88) * q * q
        c.save()
        c.translate(x + 26, 1590)
        c.rotate(ang)
        rect(c, -52, -300, 0, 0, "#cbbca4", 10)
        rect(c, -62, -300, -10, 0, "#fff5e0", 10)
        text(c, str(i + 1), -36, -240, 40, "#5a4a5a")
        line(c, [(-54, -196), (-18, -196)], "#cbbca4", 4)
        if i != 0:
            check_mark(c, -38, -130, .52, 1, "#5a9a72", 11)
        else:
            line(c, [(-52, -148), (-22, -112)], "#e2574c", 9)
            line(c, [(-22, -148), (-52, -112)], "#e2574c", 9)
        c.restore()
    k = clamp((t - .2) / (d * .3 - .2))
    tip = lerp(-60, 96, ease(k)) - 260 * step(t, d * .36, .6)
    c.save()
    c.translate(tip, 1330)
    c.scale(-1, 1)
    hand(c, 0, 0, 8, .95, sleeve="#8c4a4a")
    c.restore()
    for i in range(9):
        z = clamp((t - d * .3 - n * .17 - .3) / .8)
        if 0 < z < 1:
            oval(c, 940 + cos(i) * 120 * z, 1590 - abs(sin(i * 2)) * 80 * z, 18 * (1 - z) + 6, 14, "#e6cfb0", .6 * (1 - z))


def dusty_shoes(c, t, d):
    """벽은 멋진 계획표로 가득한데, 운동화에는 거미줄이 쳐졌다."""
    room(c, "#4f6a58", "#8fae8a", "#8a6048", 1500)
    r = random.Random(6)
    n = 11
    for i in range(n):
        q = out_back((t - .15 - i * .2) / .35)
        if q <= 0:
            continue
        x, y = 150 + (i % 4) * 255 + r.uniform(-20, 20), 920 + (i // 4) * 185 + r.uniform(-14, 14)
        c.save()
        c.translate(x, y)
        c.rotate(r.uniform(-7, 7))
        c.scale(q, q)
        rect(c, -96, -70, 104, 82, "#1c1f14", 6, .25)
        rect(c, -100, -76, 98, 76, ("#fffaf0", "#ffe9a0", "#cfe6e0", "#ffd0c0")[i % 4], 6)
        if i % 3 == 0:
            for j in range(4):
                rect(c, -76 + j * 42, 54 - (j + 1) * 25, -48 + j * 42, 54, ("#4f86a8", "#e2574c")[j == 3], 3)
        elif i % 3 == 1:
            c.drawPath(curve([(-78, 40), (-36, 10), (4, 22), (76, -46)]), stroke("#e2574c", 8))
            shape(c, [(80, -58), (82, -28), (56, -42)], "#e2574c")
        else:
            for j in range(3):
                rect(c, -78, -48 + j * 38, -56, -26 + j * 38, "#8a7a6a", 3, w=4)
                line(c, [(-38, -37 + j * 38), (70 - j * 20, -37 + j * 38)], "#8a7a6a", 6)
        oval(c, 0, -66, 9, 9, "#d9483c")
        c.restore()
    shade(c, 690, 1742, 270, 24)
    for x in (560, 812):                                           # 운동화
        p = curve([(x - 104, 1716), (x - 108, 1640), (x - 62, 1628), (x - 18, 1668), (x + 62, 1676), (x + 104, 1700), (x + 104, 1722)])
        p.close()
        c.drawPath(p, fill("#5a86b0" if x < 700 else "#6a96c0"))
        rect(c, x - 112, 1712, x + 110, 1738, "#f0ece0", 12)
        for j in range(3):
            line(c, [(x - 38 + j * 24, 1660 + j * 5), (x - 14 + j * 24, 1646 + j * 8)], "#ffffff", 7)
    for i in range(7):                                             # 거미줄
        a = pi + i * pi / 12
        line(c, [(900, 1740), (900 + cos(a) * 190, 1740 + sin(a) * 190)], "#ffffff", 2.5, .55)
    for j in range(1, 5):
        c.drawPath(curve([(900 + cos(pi + i * pi / 12) * 44 * j, 1740 + sin(pi + i * pi / 12) * 44 * j) for i in range(7)]), stroke("#ffffff", 2.5, .55))
    sy = 1560 + 50 * sin(t * 1.5)
    line(c, [(760, 1500), (760, sy)], "#ffffff", 2.5, .6)
    oval(c, 760, sy + 12, 14, 16, INK)
    for e in (-1, 1):
        for j in range(3):
            line(c, [(760, sy + 10), (760 + e * 24, sy - 2 + j * 12), (760 + e * 30, sy + 14 + j * 11)], INK, 3)
    motes(c, t, 20, "#fff6d8", y0=1400, y1=1800, rise=12)
    person(c, 220, 1770, t, 1.35, "stand", wind=.1, coat="#c98a3c", scarf="#5a7a9a", hold="up")


def among_columns(c, t, d):
    """로마의 긴 회랑. 토론하던 두루마리를 내려놓고 빛 쪽으로 걸어 나간다."""
    grad(c, 0, 0, W, H, "#6a4f5c", "#d9a07a", "#f7dba8")
    glow(c, 760, 1240, 760, "#fff6d0", .95)
    hill(c, 1390, 22, .006, 2, "#b0a07a", "#8a7a5c")
    for i in range(5):                                             # 멀리 사이프러스
        x = 130 + i * 230
        oval(c, x, 1310, 24, 96, "#6a7a54")
    v = walk_speed(1.55, .8) * t
    grad(c, 0, 1500, W, H, "#d9b890", "#7a5a50")
    for i in range(10):
        x = (i * 190 - v) % 1900 - 300
        line(c, [(x, 1500), (x - 120, H)], "#a88468", 5, .7)
    for i in range(4):                                             # 기둥
        x = (i * 430 - v) % 1720 - 260
        grad(c, x, 800, x + 116, 1500, "#f3e2c4", "#c9a888")
        for j in range(4):
            line(c, [(x + 20 + j * 26, 830), (x + 20 + j * 26, 1476)], "#b8987c", 5, .6)
        rect(c, x - 26, 1470, x + 142, 1506, "#e6d0b0", 6)
        rect(c, x - 30, 800, x + 146, 842, "#e6d0b0", 6)
        shape(c, [(x, 1506), (x + 116, 1506), (x - 60, H), (x - 230, H)], "#5a3f44", .28)
    rect(c, 0, 740, W, 806, "#c9a888")
    bx = 830 - v                                                   # 벤치에 남겨 둔 두루마리
    rect(c, bx, 1560, bx + 330, 1590, "#efe0c4", 5)
    for x in (bx + 24, bx + 260):
        rect(c, x, 1590, x + 44, 1660, "#d6c0a0")
    for i in range(3):
        rect(c, bx + 50 + i * 74, 1530, bx + 116 + i * 74, 1560, "#fff3d6", 15)
        oval(c, bx + 52 + i * 74, 1545, 8, 15, "#c9a878")
    person(c, 420, 1700, t, 1.55, "walk", speed=.8, coat="#f0e6d6", scarf="#a83244", rim="#ffffff", wind=.8)


def out_the_door(c, t, d):
    """현관문이 열리고, 첫발을 내딛는 만큼 빛이 쏟아진다."""
    k = step(t, d * .16, d * .34)
    grad(c, 0, 0, W, H, "#2a2436", "#4a3a4c", "#241c2c")
    rect(c, 0, 1560, W, H, "#3a2a34")
    x0, y0, x1, y1 = 330, 860, 750, 1600
    grad(c, x0, y0, x1, y1, "#8fd0e8", "#d9f0d8", "#fff0b8")
    c.save()
    c.clipRect(skia.Rect(x0, y0, x1, y1))
    glow(c, 620, 1080, 340, "#fff6c0", 1)
    oval(c, 620, 1080, 52, 52, "#fffbe0")
    hill(c, 1430, 20, .009, 1, "#7cc58a", "#4f9a6a")
    shape(c, [(500, 1420), (560, 1420), (760, 1610), (320, 1610)], "#f3dcae")
    tree(c, 400, 1470, .7, t, "#5fae6c", seed=3)
    birds(c, t, 420 + t * 22, 980, "#3a5a6a")
    c.restore()
    p = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen, Color4f=rgb("#ffe9a8", .42 * k))
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 18))
    c.drawPath(poly([(x0, y1), (x0 + 420 * k, y1), (x0 + 420 * k + 260, H), (x0 - 260, H)], True), p)
    w = lerp(420, 70, k)                                           # 문짝
    dy = 60 * k
    shape(c, [(x0, y0), (x0 + w, y0 - dy), (x0 + w, y1 + dy), (x0, y1)], "#b5503f")
    for a, b in ((.08, .44), (.54, .92)):
        shape(c, [(x0 + w * .16, lerp(y0, y1, a)), (x0 + w * .84, lerp(y0 - dy, y1 + dy, a)), (x0 + w * .84, lerp(y0 - dy, y1 + dy, b)), (x0 + w * .16, lerp(y0, y1, b))], "#963c30")
    oval(c, x0 + w * .9, 1250, 15 * (w / 420) + 5, 17, "#ffd84d")
    rect(c, x0 - 22, y0 - 22, x1 + 22, y0, "#d9b48a")
    rect(c, x0 - 22, y0 - 22, x0, y1, "#d9b48a")
    rect(c, x1, y0 - 22, x1 + 22, y1, "#d9b48a")
    rect(c, 830, 1380, 1000, 1610, "#5a4454", 10)                  # 신발장
    for i in range(2):
        rect(c, 846, 1398 + i * 104, 984, 1486 + i * 104, "#3a2c3c", 6)
        for j in range(2):
            oval(c, 882 + j * 62, 1470 + i * 104, 25, 13, ("#8fc3d8", "#e0b25c", "#d98f74", "#9ad0a0")[i * 2 + j])
    g = step(t, d * .45, d * .5)
    s = lerp(1.65, .95, g)
    person(c, lerp(300, 555, g), lerp(1750, 1560, g), t, s, "walk" if 0 < g < 1 else "stand", wind=.6, rim="#fff0b0", coat="#3f6f7a")


SCENES = [wrong_key, too_big_boulder, homeless_note, domino_days, dusty_shoes, among_columns, out_the_door]
