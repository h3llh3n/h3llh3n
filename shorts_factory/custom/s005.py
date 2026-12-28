"""걱정이 많은 밤에 꺼내 읽는 말"""
from ..props import *


def sleepless(c, t, d):
    """새벽 침실. 눈을 뜬 채 누워 있고, 머리 위로 걱정이 하나씩 떠오른다."""
    room(c, "#141a38", "#2b3563", "#2a2440", 1560)

    def night():
        stars(c, t, 60, 1100, a=1)
        glow(c, 880, 930, 260, "#dfe8ff", .8)
        oval(c, 880, 930, 52, 52, "#f7f3dc")
        oval(c, 902, 918, 46, 46, "#26336b")
    window(c, 700, 830, 290, 380, ("#1a2558", "#43579b"), "#3c3a5e", night)
    p = skia.Path()
    p.addPoly([skia.Point(700, 1250), skia.Point(990, 1250), skia.Point(760, 1560), skia.Point(330, 1560)], True)
    c.drawPath(p, fill("#9fb6ff", .10, blur=14))
    rect(c, 90, 1290, 130, 1690, "#4a3550", 14)                     # 침대 머리판
    rect(c, 110, 1530, 1010, 1660, "#5b4260", 18)
    rect(c, 990, 1440, 1024, 1690, "#4a3550", 12)
    rect(c, 128, 1440, 1000, 1560, "#c9cfe8", 30)
    rect(c, 146, 1372, 400, 1470, "#eef0fb", 44)
    breathe = sin(t * 1.5) * 5
    oval(c, 300, 1372, 58, 56, SKIN)                                 # 누운 얼굴
    c.drawPath(curve([(244, 1392), (238, 1330), (286, 1306), (330, 1312), (300, 1336), (268, 1352), (252, 1396)]), fill(INK))
    oval(c, 262, 1366, 26, 44, INK)
    blink = .1 if t % 2.9 < .14 else 1
    oval(c, 318, 1350, 7, 9 * blink, INK)
    oval(c, 336, 1372, 8, 6, "#e0a585")
    line(c, [(318, 1396), (330, 1393)], "#8a4a40", 4)
    b = curve([(330, 1470), (360, 1412), (470, 1366 - breathe), (620, 1372 - breathe), (780, 1400), (900, 1376), (960, 1420), (1002, 1600)])
    b.lineTo(330, 1600)
    b.close()
    c.drawPath(b, fill("#55699f"))
    for i in range(4):
        c.drawPath(curve([(420 + i * 140, 1420), (440 + i * 140, 1490), (420 + i * 140, 1590)]), stroke("#455789", 5, .7))
    rect(c, 330, 1440, 1000, 1478, "#dfe4f6", 16)
    for i, (x, y, s) in enumerate(((330, 1160, 74), (520, 1040, 92), (250, 940, 70), (610, 1220, 56))):   # 걱정들
        k = out_back((t - .5 - i * .55) / .6)
        if k > 0:
            yy = y + sin(t * 1.3 + i * 2) * 12
            bubble(c, x, yy, s * 1.35 * k, s * k, (315, 1290) if i == 0 else (x - 20, yy + s * 1.5 * k), "#c3cdf2", .9, thought=i == 0)
            scribble(c, x, yy, s * .55 * k, t, i + 4, "#3a4478", 6)
    rect(c, 40, 1450, 108, 1700, "#3b2d48", 8)
    rect(c, 34, 1396, 112, 1452, "#12142a", 10)
    text(c, "2:47", 73, 1424, 30, "#ff8a70", .7 + .3 * (t % 1 < .5))


def shadow_monster(c, t, d):
    """작은 고양이의 그림자가 벽에서 괴물이 되었다가, 다시 고양이로 돌아온다."""
    k = step(t, .3, d * .35) * (1 - step(t, d * .62, d * .25))
    room(c, "#5a3550", "#a8604f", "#4a2c3c", 1500)
    glow(c, 540, 1240, 900, "#ffb566", .75 + .04 * sin(t * 9))
    s = lerp(1.5, 2.55, k)
    c.save()                                                       # 벽의 그림자
    c.translate(600, 1500)
    c.skew(-.06 + .02 * sin(t * 3), 0)
    c.scale(s, s)
    a = .62
    p = curve([(-62, 0), (-78, -80), (-50, -150), (-46, -190), (0, -200), (46, -190), (50, -150), (78, -80), (62, 0)])
    c.drawPath(p, fill("#23101f", a, blur=2))
    for e in (-1, 1):
        shape(c, [(e * 46, -170), (e * lerp(44, 62, k), lerp(-232, -262, k)), (e * 8, -196)], "#23101f", a)
        if k > .02:
            for j in range(3):                                     # 발톱
                shape(c, [(e * 60, -110 + j * 9), (e * (60 + 62 * k), -140 - 20 * k + j * 30), (e * 62, -92 + j * 9)], "#23101f", a * k)
            shape(c, [(e * 12, -168), (e * 34, -178), (e * 30, -156)], "#ffcf6b", k)
    if k > .02:
        shape(c, [(-32, -136)] + [(-32 + i * 8, -136 + (14 if i % 2 else 0)) for i in range(1, 8)] + [(32, -136), (20, -112), (-20, -112)], "#ffcf6b", k * .9)
    c.restore()
    shade(c, 540, 1668, 130, 20)
    oval(c, 540, 1612, 58, 58, "#f0b060")                           # 진짜 고양이
    oval(c, 540, 1540, 46, 42, "#f6bd70")
    for e in (-1, 1):
        shape(c, [(540 + e * 42, 1528), (540 + e * 38, 1478), (540 + e * 8, 1506)], "#f0b060")
        oval(c, 540 + e * 17, 1538, 6, 8 if t % 2.4 > .15 else 1, INK)
        line(c, [(540 + e * 22, 1556), (540 + e * 58, 1550)], "#fff0d0", 3)
        oval(c, 540 + e * 22, 1662, 18, 12, "#fbd79a")
    oval(c, 540, 1552, 5, 4, "#c0605a")
    c.drawPath(curve([(592, 1650), (650, 1640), (660 + sin(t * 2) * 14, 1580), (640 + sin(t * 2) * 20, 1540)]), stroke("#f0b060", 20))
    f = 1 + .12 * sin(t * 11)                                       # 촛불
    rect(c, 250, 1590, 300, 1690, "#f7e6cf", 8)
    oval(c, 275, 1692, 62, 14, "#7a4a3c")
    glow(c, 275, 1550, 300, "#ffd98a", .9)
    c.drawPath(curve([(262, 1588), (254, 1558), (275 + sin(t * 7) * 5, 1510 * 1 - 20 * f), (296, 1558), (288, 1588)]), fill("#ffe9a8"))


def torn_calendar(c, t, d):
    """벽 달력이 거꾸로 뜯겨 날아가고, 적어 둔 걱정들도 흐려진다."""
    room(c, "#3c5a63", "#7fa39a", "#6a4d42", 1560)
    for i in range(9):
        rect(c, i * 130 - 10, 0, i * 130 + 46, 1544, "#ffffff", a=.045)
    line(c, [(540, 850), (380, 930)], "#efe3cc", 4)
    line(c, [(540, 850), (700, 930)], "#efe3cc", 4)
    oval(c, 540, 850, 9, 9, "#3a2a2a")
    n = 6
    m = clamp(t / (d * .85)) * n

    def sheet(month, a=1.0):
        rect(c, -230, 0, 230, 470, "#fff8e8", 6, a)
        rect(c, -230, 0, 230, 92, ("#d9604c", "#e08a3c", "#5a9a72", "#4f86a8", "#8a6bb0", "#c0567a")[month % 6], 6, a)
        text(c, f"{(11 - month) % 12 + 1}월", 0, 46, 56, "#ffffff", a)
        r = random.Random(month)
        for i in range(30):
            x, y = -186 + i % 7 * 62, 140 + i // 7 * 66
            oval(c, x, y, 5, 5, "#b9a98c", a)
        for _ in range(4):
            i = r.randrange(28)
            scribble(c, -186 + i % 7 * 62, 140 + i // 7 * 66, 27, 0, month * 9 + i, "#d9604c", 5, a * .9, 3)
    for j in range(int(m) + 1, int(m) - 1, -1):
        if j < 0:
            continue
        q = clamp(m - j) if j <= m else 0
        c.save()
        c.translate(540, 930)
        if q:                                                      # 뜯겨 날아가는 장
            c.translate(q * q * 760, -q * 160 + q * q * 120)
            c.rotate(q * 50)
            c.scale(1 - q * .35, 1 - q * .25 * abs(sin(q * 8)))
        sheet(j, 1 - max(0, q - .75) * 4)
        c.restore()
    r = random.Random(8)
    for i in range(14):                                            # 흩어지는 종잇조각
        q = (t * .22 + r.random()) % 1
        c.save()
        c.translate(200 + r.uniform(0, 700) + q * 300, 1000 + q * 640)
        c.rotate(t * 80 + i * 40)
        rect(c, -14, -9, 14, 9, "#fff8e8", 2, .8 * sin(pi * q))
        c.restore()
    rect(c, 0, 1500, W, 1524, "#8a6654")
    person(c, 260, 1740, t, 1.55, "stand", wind=.1, coat="#8c4a4a", scarf=None, rim="#fff0d0")
    plant(c, 900, 1500, 1.0, t, pot="#e0b25c")


def needless_umbrella(c, t, d):
    """맑은 날 혼자 우산을 쓰고 그늘에 서 있다가, 우산을 내리자 햇살이 든다."""
    k = step(t, d * .62, .9)
    sky(c, "#3f8fc4", "#7cc3df", "#cdeee0", "#fff1c4")
    sx, sy = 830, 940
    glow(c, sx, sy, 640, "#fff3b0", .95)
    for i in range(12):
        q = TAU * i / 12 + t * .15
        line(c, [(sx + cos(q) * 124, sy + sin(q) * 124), (sx + cos(q) * (168 + 12 * sin(t * 2 + i)), sy + sin(q) * (168 + 12 * sin(t * 2 + i)))], "#ffe27a", 13)
    oval(c, sx, sy, 96, 96, "#fff0a0")
    for i in range(3):                                             # 멀리, 아직 오지 않은 비
        cloud(c, 60 + i * 95, 1130 + (i % 2) * 24, .75, "#5f7189", .95)
    for i in range(14):
        x, y = 0 + i * 21, 1175 + (t * 190 + i * 47) % 130
        line(c, [(x, y), (x - 6, y + 22)], "#6f86a3", 4, .7)
    hill(c, 1330, 34, .005, 1, "#8fd09a", "#5fae7c")
    hill(c, 1480, 22, .004, 3, "#6fbf7e", "#2f7a5c")
    r = random.Random(5)
    for i in range(46):                                            # 꽃밭
        x, y = r.uniform(0, W), r.uniform(1530, 1860)
        sw = sin(t * 1.6 + x * .01) * 7
        line(c, [(x, y), (x + sw, y - 44)], "#2f7a4c", 4)
        for j in range(5):
            q = TAU * j / 5
            oval(c, x + sw + cos(q) * 10, y - 46 + sin(q) * 10, 8, 8, ("#ff9aa8", "#fff0b0", "#ffffff", "#ffb870")[i % 4])
        oval(c, x + sw, y - 46, 6, 6, "#e8a030")
    px = 430
    oval(c, px - 50, 1710, 250 * (1 - k) + 60, 34, "#173a38", .55 * (1 - k * .5), blur=8)
    person(c, px, 1705, t, 1.75, "stand", hold="umbrella" if k < .5 else "up", wind=.7, rim=mix("#4a6a7a", "#fff0a0", k), coat="#46466e")
    if k > 0:
        glow(c, px, 1440, 460, "#fff0a0", .55 * k)
        c.save()
        c.translate(px + 60 + 330 * k, 1300 + 380 * k)
        c.rotate(150 * k)
        c.scale(.8, .8)
        u = curve([(-150, 0), (-120, -120), (0, -160), (120, -120), (150, 0)])
        u.close()
        c.drawPath(u, fill(SCARF, step(k, 0, .2)))
        line(c, [(0, -10), (0, 130)], "#d8cfc0", 8, k)
        c.restore()


def circle_it(c, t, d):
    """위에서 본 책상. 걱정 목록 가운데 하나에만 동그라미를 친다."""
    grad(c, 0, 0, W, H, "#5a3a30", "#9a6a4c", "#7a4f3a")
    for i in range(9):
        c.drawPath(curve([(-20, i * 230 + 40), (300, i * 230 + 60 + 14 * sin(i)), (700, i * 230 + 30), (1100, i * 230 + 66)]), stroke("#4a2e26", 4, .4))
    glow(c, 820, 860, 760, "#ffd08a", .55)
    c.save()
    c.translate(500, 1270)
    c.rotate(-4)
    rect(c, -318, -388, 342, 428, "#1c0f14", 8, .3)
    rect(c, -330, -400, 330, 420, "#fffaf0", 8)
    for i in range(11):
        line(c, [(-300, -318 + i * 66), (300, -318 + i * 66)], "#b9d0dc", 2, .7)
    line(c, [(-236, -400), (-236, 420)], "#e8a0a0", 3, .8)
    items = ("내일 발표", "사람들의 시선", "오늘 산책 30분", "먼 훗날의 일", "이미 지난 말")
    done = step(t, d * .72, .8)
    for i, s in enumerate(items):
        q = clamp((t - .2 - i * .34) / .4)
        y = -270 + i * 132
        c.save()
        c.clipRect(skia.Rect(-210, y - 50, -210 + 480 * q, y + 50))
        text(c, s, 30, y, 56, "#2f2a44", 1 if i == 2 else 1 - .68 * done)
        c.restore()
    p0, p1 = d * .42, d * .30
    q = clamp((t - p0) / p1)
    pt = lambda k: (34 + cos(-2.4 + k * TAU * 1.06) * (246 + 8 * k), -6 + sin(-2.4 + k * TAU * 1.06) * (66 + 7 * k))
    if q > 0:
        c.drawPath(curve([pt(q * i / 40) for i in range(41)]), stroke("#e2574c", 12))
    w = clamp((t - .2) / 1.75)
    if t < p0:
        i = min(4, int(w * 5))
        tip = (lerp(-200, 200, w * 5 % 1) + sin(t * 26) * 5, -260 + i * 132 + cos(t * 31) * 8)
        tip = tip if w < 1 else (lerp(200, pt(0)[0], step(t, 1.95, .5)), lerp(268, pt(0)[1], step(t, 1.95, .5)))
    else:
        tip = pt(q)
        e = step(t, p0 + p1 + .2, .9)
        tip = (tip[0] + 260 * e, tip[1] + 420 * e)
    hand(c, *tip, 42, .92, tool="pen", sleeve="#4f6a8c")
    c.restore()
    mug(c, 930, 960, t, 1.25, "#7fa6a0")


def hand_over(c, t, d):
    """밤의 나에게서 아침의 나에게로 짐 보따리가 건너간다. 밤의 나는 잠든다."""
    k = step(t, d * .22, d * .4)
    c.save()
    c.clipRect(skia.Rect(0, 0, 540, H))
    sky(c, "#0f1436", "#26306a", "#4a4a8c")
    stars(c, t, 120, 1300)
    oval(c, 170, 930, 62, 62, "#f7f0d0")
    oval(c, 198, 914, 56, 56, "#1c2454")
    hill(c, 1480, 26, .006, 1, "#2a2f62", "#141736")
    c.restore()
    c.save()
    c.clipRect(skia.Rect(540, 0, W, H))
    sky(c, "#e88a70", "#ffc08a", "#ffe9b8")
    glow(c, 860, 1180, 620, "#fff3c0", .95)
    oval(c, 860, 1180 - 60 * t / d, 84, 84, "#fffbe0")
    birds(c, t, 720 + t * 12, 960, "#7a4a4a")
    hill(c, 1480, 26, .006, 1, "#c99a5c", "#7a5a3c")
    c.restore()
    glow(c, 540, 1300, 240, "#ffe0b0", .5)
    for i in range(24):
        q = (i / 24 + t * .05) % 1
        oval(c, 540 + sin(t * 1.5 + i) * 16, 700 + q * 1200, 4, 4, "#fff0d0", .8 * sin(pi * q))
    gy = 1650
    zz = step(t, d * .66, .6)
    if zz < .5:
        person(c, 240, gy, t, 1.65, "stand", hold="up", wind=.4, coat="#3d4478", rim="#b9c6ff")
    else:                                                          # 편히 잠든 밤의 나
        person(c, 230, gy - 50, t * .3, 1.65, "sit", wind=.05, coat="#3d4478", rim="#b9c6ff")
        for i in range(3):
            q = (t * .4 + i / 3) % 1
            text(c, "z", 330 + q * 70, 1330 - q * 150, int(40 + 12 * i), "#dfe6ff", sin(pi * q))
    person(c, 850, gy, t, 1.65, "stand", face=-1, hold="up", wind=.5, coat="#c05a48", scarf="#ffd84d", rim="#fff3c0")
    x, y = lerp(320, 770, k), 1225 - 190 * sin(pi * k) + sin(t * 2) * 5
    glow(c, x, y, 190, "#ffd98a", .55)
    c.save()                                                       # 보따리
    c.translate(x, y)
    c.rotate(sin(t * 2) * 5)
    oval(c, 0, 18, 74, 62, mix("#6b6fb0", "#e8a04c", k))
    for e in (-1, 1):
        shape(c, [(0, -34), (e * 62, -84), (e * 44, -34)], mix("#8a8fce", "#ffc070", k))
    oval(c, 0, -38, 18, 15, mix("#8a8fce", "#ffc070", k))
    c.restore()


SCENES = [sleepless, shadow_monster, torn_calendar, needless_umbrella, circle_it, hand_over]
