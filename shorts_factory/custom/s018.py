"""책을 많이 읽어도 그대로인 이유"""
from ..props import *


def book_tower_grows(c, t, d):
    """책 탑은 천장까지 쌓여 가는데, 곁에 선 사람의 키는 그대로다."""
    room(c, "#4a5a70", "#8a94a0", "#a87f60", 1700)
    n = 4 + int(t / d * 13)
    cols = ("#b8483f", "#3f7a8a", "#d9a03c", "#5a6a9c", "#6f9a62", "#a8627f")
    r = random.Random(9)
    y = 1790
    for i in range(18):
        h, w, dx = r.uniform(38, 56), r.uniform(120, 160), r.uniform(-22, 22)
        if i < n:
            f = 1
        elif i == n:
            f = (t / d * 13) % 1
        else:
            break
        yy = y - (1 - ease(f)) * 130
        x = 700 + dx + sin(t * 2.2) * i * i * .07
        rect(c, x - w, yy - h, x + w, yy, cols[i % 6], 7, clamp(f * 3))
        rect(c, x + w - 24, yy - h + 7, x + w + 3, yy - 7, "#fff2d6", 3, clamp(f * 3))
        rect(c, x - w + 26, yy - h, x - w + 40, yy, "#ffe2a0", 0, .7 * clamp(f * 3))
        y -= h
    person(c, 250, 1790, t, 1.55, "stand", rim="#ffe9c0")
    line(c, [(90, 1790), (90, 1400)], "#e6d3b0", 26)
    for i in range(8):
        line(c, [(78, 1770 - i * 50), (98 if i % 2 else 104, 1770 - i * 50)], "#6a4a38", 5)
    line(c, [(70, 1790 - 250), (330, 1790 - 250)], "#e2574c", 7, .55 + .45 * sin(t * 4))


def fog_and_tightrope(c, t, d):
    """앞쪽은 책 더미 속 안개에 갇힌 사람, 뒤쪽은 지도 없이 외줄 위에서 흔들리는 사람."""
    k = step(t, d * .46, d * .12)
    c.save()
    c.translate(-W * k, 0)
    grad(c, 0, 0, W, H, "#4f5a6c", "#a3a8ae")
    for i in range(7):
        x = 60 + i * 160
        for j in range(5 + (i * 3) % 4):
            rect(c, x - 74 + (j % 2) * 10, 1790 - (j + 1) * 56, x + 70, 1790 - j * 56 - 5, mix(("#7a5a5a", "#5a6f7a", "#8a7a5a")[(i + j) % 3], "#a3a8ae", .3), 5)
    grad(c, 0, 1786, W, H, "#6a6f7a", "#4a4f5a")
    person(c, 540 + 60 * sin(t * .9), 1800, t, 1.65, "walk", speed=.7, face=1 if cos(t * .9) > 0 else -1)
    for i in range(8):
        oval(c, (i * 210 + t * (50 + i * 7)) % 1500 - 200, 1230 + (i * 97) % 560, 270, 74, "#d9dce2", .42, 26)
    for i in range(3):
        a = .5 + .5 * sin(t * 2 + i * 2)
        text(c, "?", 330 + i * 210, 1180 + 24 * sin(t + i), 110, "#f2f4f8", .8 * a)
    c.restore()
    c.save()
    c.translate(W * (1 - k), 0)
    c.clipRect(skia.Rect(0, 0, W, H))
    sky(c, "#4a2f58", "#c9605a", "#f6b070")
    for x, w in ((-40, 220), (900, 240)):
        grad(c, x, 1420, x + w, H, "#4a2f40", "#2a1c2c")
    sag = lambda x: 1420 + 60 * sin(pi * clamp((x - 180) / 720))
    c.drawPath(curve([(180 + i * 72, sag(180 + i * 72)) for i in range(11)]), stroke("#ffe6b8", 8))
    x = lerp(330, 660, clamp((t - d * .45) / (d * .55)))
    w = sin(t * 4.2) * 15
    c.save()
    c.translate(x, sag(x))
    c.rotate(w)
    line(c, [(-240, -170 + w * 2), (240, -170 - w * 2)], "#6a4a38", 11)
    person(c, 0, 4, t, 1.45, "walk", speed=.6, rim="#ffe0a0")
    c.restore()
    for i in range(5):
        z = (t * .6 + i / 5) % 1
        oval(c, 560 + 60 * sin(i * 4), 1560 + 340 * z, 10, 10, "#ffe6b8", 1 - z)
    c.restore()


def rice_bowl_digest(c, t, d):
    """밥 한 그릇. 한 숟갈이 배 속으로 내려가 천천히 빛이 되어 온몸으로 퍼진다."""
    grad(c, 0, 0, W, H, "#3f5a58", "#a8b88a")
    k = clamp(t / (d * .4))
    g = step(t, d * .42, d * .5)
    glow(c, 640, 1480, 700, "#ffe28a", .75 * g)
    body = curve([(640, 1220), (490, 1240), (430, 1350), (420, 1560), (440, 1800), (840, 1800), (860, 1560), (850, 1350), (790, 1240), (640, 1220)])
    c.drawPath(body, fill(COAT))
    oval(c, 640, 1085, 116, 124, SKIN)
    c.drawArc(skia.Rect(516, 950, 764, 1190), 175, 190, True, fill(INK))
    line(c, [(560, 1232), (720, 1232)], SCARF, 50)
    ch = abs(sin(t * 9)) if t < d * .4 else 0
    for q in (-1, 1):
        c.drawPath(curve([(640 + q * 48 - 17, 1096), (640 + q * 48, 1086), (640 + q * 48 + 17, 1096)]), stroke(INK, 7))
        oval(c, 640 + q * 74, 1128, 24, 15 + 5 * ch, "#f09a84", .7)
    oval(c, 640, 1150, 17, 5 + 8 * ch, "#8a3f3a")
    oval(c, 640, 1500, 128, 110, "#f2d0b8", .28)
    oval(c, 640, 1500, 128, 110, "#ffe0c8", .8, w=8)
    line(c, [(640, 1262), (640, 1392)], "#ffe0c8", 8, .5)
    for i in range(3):                                             # 내려가는 밥알
        z = clamp(k * 3 - i)
        if 0 < z < 1:
            oval(c, 640, lerp(1170, 1480, z), 21, 17, "#fffaf0")
    m = k * (1 - g)
    r = random.Random(5)
    for i in range(15):
        if i < k * 15:
            x, y = 640 + r.uniform(-74, 74) + 7 * sin(t * 2 + i), 1530 + r.uniform(-40, 44) + 5 * sin(t * 3 + i)
            oval(c, x, y, 17, 12, mix("#fffaf0", "#ffd24a", g))
    if g > 0:
        for i in range(20):
            a = i * TAU / 20 + .1
            z = (t * .55 + i * .37) % 1
            x, y = 640 + cos(a) * 180 * z, 1500 + sin(a) * 270 * z
            glow(c, x, y, 54, "#ffe28a", g * (1 - z))
            oval(c, x, y, 9, 9, "#fff6cf", g * (1 - z))
    rect(c, 0, 1770, W, H, "#a8744a")
    rect(c, 0, 1770, W, 1788, "#d9a474")
    oval(c, 220, 1640, 148, 62, "#fffaf0")
    for i in range(7):
        oval(c, 120 + i * 34, 1612 + 12 * cos(i * 2) + 30 * k, 32, 27, "#fffdf6")
    shape(c, [(66, 1650), (374, 1650), (300, 1780), (140, 1780)], "#4f7f9a")
    line(c, [(84, 1684), (356, 1684)], "#dff0f6", 9)
    for i in range(3):
        c.drawPath(curve([(160 + i * 60 + 12 * sin(t * 2 + j + i), 1560 - j * 36) for j in range(5)]), stroke("#ffffff", 9, .35))


def one_line_museum(c, t, d):
    """미술관. 다른 액자들은 휙휙 지나가고, 한 줄이 적힌 액자 앞에서 걸음이 멈춘다."""
    k = ease(clamp(t / (d * .45)))
    off = (1 - k) * 2600
    grad(c, 0, 0, W, 1620, "#2f3a48", "#5f6a78")
    grad(c, 0, 1620, W, H, "#a87a54", "#5f4030")
    rect(c, 0, 1596, W, 1624, "#d9cbb0")
    for i in range(-10, 1):
        x = 540 + i * 330 + off - 130
        if i == 0 or not -240 < x < W + 240:
            continue
        rect(c, x - 118, 1080, x + 118, 1380, "#b8904a", 6)
        rect(c, x - 98, 1100, x + 98, 1360, ("#8fae9a", "#c98f7a", "#8a94b8", "#d9c08a")[i % 4])
        oval(c, x + 20, 1200, 40, 40, "#fff0d0", .6)
        line(c, [(x - 90, 1330), (x, 1270), (x + 90, 1320)], "#4a4a5a", 15, .5)
    x = 540 + off
    if x < W + 400:
        g = step(t, d * .45, .8)
        glow(c, x, 1190, 560, "#ffe6a8", .4 + .45 * g)
        shape(c, [(x - 60, 830), (x + 60, 830), (x + 330, 1400), (x - 330, 1400)], "#fff0c0", .16 * (.4 + g))
        rect(c, x - 290, 990, x + 290, 1360, "#d9a84a", 10)
        rect(c, x - 256, 1024, x + 256, 1326, "#fffaf0", 3)
        q = step(t, d * .5, d * .35)
        pts = [(x - 180 + j * 9, 1176 + 17 * sin(j * 1.2) * (.6 + .4 * cos(j * .4))) for j in range(41)]
        line(c, pts, "#3a3448", 11, .35)
        if q > 0:
            line(c, pts[:max(2, int(41 * q))], "#c9503f", 13)
    person(c, 540, 1800, t, 1.75, "walk" if k < .995 else "stand", speed=1.5 if k < .8 else .8, rim="#ffe9b8", wind=1.2 - .8 * k)
    if k > .99:
        for i in range(3):
            z = (t * .5 + i / 3) % 1
            oval(c, 540, 1812, 80 + 180 * z, 14 + 28 * z, "#ffe6a8", .5 * (1 - z), w=5)


def fridge_magnet_list(c, t, d):
    """냉장고 문. 빽빽한 쪽지를 떼어 내고 한 장만 남긴 뒤, 할 일 하나에 표시한다."""
    grad(c, 0, 0, W, H, "#5a4f5f", "#a88f80")
    for i in range(9):
        for j in range(8):
            rect(c, i * 124 + 4, 860 + j * 124, i * 124 + 120, 976 + j * 124, "#c9b8a4", 6, .22)
    grad(c, 130, 880, 950, 1900, "#dff0ec", "#a9ccc6", r=44)
    line(c, [(130, 1090), (950, 1090)], "#7fa8a4", 11)
    for y0, y1 in ((950, 1050), (1140, 1370)):
        line(c, [(190, y0), (190, y1)], "#6a8f8c", 24)
    r = random.Random(12)
    for i in range(9):
        x, y, a = r.uniform(300, 860), r.uniform(1160, 1700), r.uniform(-13, 13)
        q = clamp((t - d * (.08 + i * .035)) / .8)
        if q < 1:
            c.save()
            c.translate(x + (420 if i % 2 else -420) * q * q, y + 1000 * q * q - 60 * sin(pi * q))
            c.rotate(a + 200 * q * (1 if i % 2 else -1))
            rect(c, -88, -74, 88, 74, ("#fff2b0", "#ffd0c8", "#d0e6f6", "#dff0c0")[i % 4], 4)
            for j in range(3):
                line(c, [(-60, -34 + j * 34), (50 - j * 16, -34 + j * 34)], "#6a5a68", 6, .6)
            oval(c, 0, -66, 13, 13, "#e2574c")
            c.restore()
    k = out_back(step(t, d * .42, .7))
    if k > 0:
        c.save()
        c.translate(560, 1440)
        c.rotate(-3 + sin(t * 1.5))
        c.scale(k, k)
        rect(c, -258, -190, 268, 206, "#3a4a4c", 8, .25)
        rect(c, -265, -200, 265, 196, "#fffaf0", 8)
        text(c, "해볼 일 하나", 0, -110, 66, "#4a7f78")
        rect(c, -206, 0, -126, 80, "#4a7f78", 10, w=9)
        z = clamp((t - d * .56) / (d * .2))
        n = int(30 * z)
        if n > 1:
            line(c, [(-86 + j * 10, 44 + 17 * sin(j * 1.25) * (.6 + .4 * cos(j * .5))) for j in range(n)], "#3a3448", 9)
        check_mark(c, -168, 40, 1.15, step(t, d * .78, .5))
        oval(c, 0, -192, 25, 25, "#e2574c")
        c.restore()


def closed_book_path(c, t, d):
    """책이 덮이고, 표지 위로 길이 뻗어 나온다. 그 길을 따라 걸어 나간다."""
    sky(c, "#24345f", "#7f7aa8", "#ffc99a")
    stars(c, t, 60, 1000, seed=18)
    k = step(t, d * .05, d * .28)
    q = step(t, d * .34, d * .3)
    glow(c, 800, 1080, 480, "#ffe9a8", .9 * q)
    hill(c, 1330, 60, .005, 1, mix("#4a4a70", "#6f9a86", q))
    hill(c, 1410, 44, .007, 3, mix("#3f3f64", "#5a8a74", q))
    rect(c, 0, 1440, W, H, mix("#35355a", "#4f7f68", q))
    if q > 0:
        pts = [(540, 1640), (400, 1560), (330, 1500), (520, 1440), (720, 1390), (760, 1330), (800, 1290)]
        for i in range(60):
            z = i / 60
            if z > q:
                break
            j = min(5, int(z * 6))
            m = z * 6 - j
            x, y = lerp(pts[j][0], pts[j + 1][0], ease(m)), lerp(pts[j][1], pts[j + 1][1], m)
            oval(c, x, y, lerp(84, 10, z), lerp(24, 5, z), "#ffe6b0")
    x0, x1, y0, y1 = 250, 830, 1640, 1790
    shape(c, [(x0 - 40, y1), (x1 + 40, y1), (x1, y0), (x0, y0)], "#8c3f3f")
    rect(c, x0 - 40, y1, x1 + 40, y1 + 74, "#fff2d6")
    for i in range(4):
        line(c, [(x0 - 34, y1 + 14 + i * 16), (x1 + 34, y1 + 14 + i * 16)], "#c9b08a", 4)
    rect(c, x0 - 48, y1 + 68, x1 + 48, y1 + 88, "#6f2f34", 5)
    if k < 1:                                                       # 덮이는 표지
        shape(c, [(x0 - 32, y1 - 6), (x1 + 32, y1 - 6), (x1 - 4, y0 + 6), (x0 + 4, y0 + 6)], "#fff2d6")
        for i in range(5):
            line(c, [(x0 + 60 - i * 8, y0 + 34 + i * 24), (x1 - 60 + i * 8, y0 + 34 + i * 24)], "#a8927a", 5, .7)
        a = pi / 2 * k * 1.0
        h = 340 * cos(a) + 150 * sin(a) * k
        ty = y0 - 340 * cos(a) + 150 * sin(a)
        ex = 40 * sin(a)
        shape(c, [(x0, y0), (x1, y0), (x1 + ex, ty), (x0 - ex, ty)], mix("#6f2f34", "#a84a48", k))
    else:
        shape(c, [(x0 + 30, y1 - 22), (x1 - 30, y1 - 22), (x1 - 56, y0 + 20), (x0 + 56, y0 + 20)], "#a85050")
        oval(c, 540, 1716, 96, 34, "#f2c14e", w=9)
    z = clamp((t - d * .5) / (d * .5))
    if t > d * .3:
        e = z
        i = min(4, int(e * 5))
        path = [(540, 1716), (470, 1610), (350, 1520), (480, 1455), (650, 1415), (750, 1370)]
        m = e * 5 - i
        x, y = lerp(path[i][0], path[i + 1][0], m), lerp(path[i][1], path[i + 1][1], m)
        a = step(t, d * .3, .5)
        c.saveLayerAlpha(None, int(255 * a))
        person(c, x, y, t, lerp(1.5, .5, e), "walk" if z > 0 else "stand", face=-1 if i < 2 and z > 0 else 1, rim="#ffe9b0")
        c.restore()


SCENES = [book_tower_grows, fog_and_tightrope, rice_bowl_digest, one_line_museum, fridge_magnet_list, closed_book_path]
