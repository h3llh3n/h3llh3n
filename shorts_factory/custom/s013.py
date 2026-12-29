"""혼자인 시간이 두렵지 않은 이유"""
from ..props import *


def empty_cinema(c, t, d):
    """텅 빈 극장. 빛줄기 아래, 수많은 빈 좌석 가운데 한 사람만 앉아 있다."""
    grad(c, 0, 0, W, H, "#141224", "#2a1f38")
    g = .82 + .1 * sin(t * 7) * sin(t * 3.1)
    rect(c, 130, 900, 950, 1300, mix("#8fa8c9", "#dfe9f2", g), 6)
    c.save()
    c.clipRect(skia.Rect(136, 906, 944, 1294), True)
    for i in range(3):
        oval(c, 540 + (i - 1) * 260 + sin(t * .7 + i) * 60, 1230 - i * 20, 190, 100, "#5f7a9a", .55)
    c.restore()
    glow(c, 540, 1100, 700, "#a9c4e6", .4 * g)
    shape(c, [(540, 0), (130, 900), (950, 900)], "#c9d9f0", .07 + .03 * g)
    for j in range(6):
        y, s = 1410 + j * 88, .62 + j * .13
        for i in range(-5, 6):
            x = 540 + i * 148 * s + (j % 2) * 74 * s
            if j == 3 and i == 0:
                oval(c, x, y - 96, 38, 42, SKIN)
                oval(c, x, y - 108, 43, 38, INK)
                rect(c, x - 62, y - 62, x + 62, y + 40, COAT, 34)
                line(c, [(x - 34, y - 56), (x + 34, y - 56)], SCARF, 22)
            rect(c, x - 58 * s, y - 40 * s, x + 58 * s, y + 90 * s, mix("#8a3648", "#1c1224", .62 - j * .08), 22 * s)
            rect(c, x - 58 * s, y - 40 * s, x + 58 * s, y - 22 * s, mix("#c95a64", "#1c1224", .5 - j * .06), 12 * s)
    motes(c, t, 30, "#dfe9ff", seed=4, y0=600, y1=1300)


def party_bubble(c, t, d):
    """모두 춤추는 파티 한가운데, 투명한 막 안에서 혼자만 색이 없다."""
    grad(c, 0, 0, W, H, "#4a2a62", "#a8466a")
    for i in range(9):
        x = 60 + i * 120
        line(c, [(x, 850), (x, 900 + 40 * sin(i))], "#ffe0a0", 4)
        oval(c, x, 920 + 40 * sin(i), 22, 28, ("#ffd84d", "#ff9f7a", "#9ad0a0", "#8fc3f0")[i % 4], .65 + .35 * sin(t * 4 + i))
    for i in range(4):
        a = sin(t * 1.4 + i * 1.7) * .35
        x = 130 + i * 270
        shape(c, [(x, 860), (x + sin(a) * 1000 - 130, 1800), (x + sin(a) * 1000 + 130, 1800)], ("#ffd84d", "#ff7a9f", "#7ad0e0", "#c9a4f0")[i], .13)
    grad(c, 0, 1640, W, H, "#6a3458", "#2f1a38")
    for i in range(9):
        x = 70 + i * 118
        if 3 <= i <= 5:
            continue
        y = 1690 + (i % 2) * 90 - abs(sin(t * 5 + i)) * 34
        person(c, x, y, t, 1.45, "stand", coat=("#ffb03a", "#4fb0a0", "#e2607a", "#6f86e0")[i % 4], scarf=None, face=1 if i < 4 else -1)
        for q in (-1, 1):
            line(c, [(x, y - 225), (x + q * 70, y - 290 - 40 * sin(t * 5 + i))], ("#ffb03a", "#4fb0a0", "#e2607a", "#6f86e0")[i % 4], 21)
    confetti(c, t, 46, 880, 1800, seed=5)
    oval(c, 540, 1590, 215, 275, "#8f93a6", .8)
    person(c, 540, 1800, t * .3, 1.6, "stand", coat="#6a6d7c", scarf="#9a9dac", rim="#c9ccd8")
    oval(c, 540, 1590, 215, 275, "#ffffff", .75, w=7)
    line(c, [(400, 1450), (430, 1400), (480, 1360)], "#ffffff", 14, .8)


def two_selves_sofa(c, t, d):
    """긴 소파 양 끝에 등을 돌리고 앉은 두 명의 나. 천천히 가까워져 마주 본다."""
    room(c, "#3f4a6a", "#6f7a94", "#8a6a5a", 1560)
    window(c, 390, 900, 300, 330, ("#8fa8d0", "#f0c9a0"))
    k = step(t, d * .35, d * .4)
    glow(c, 540, 1440, 560, "#ffd79a", .7 * k)
    rect(c, 70, 1380, 1010, 1640, "#4f7a80", 50)
    rect(c, 40, 1500, 1040, 1730, "#5f8f94", 44)
    for x in (70, 970):
        rect(c, x - 44, 1430, x + 60, 1730, "#467076", 40)
    for i in range(1, 3):
        line(c, [(70 + i * 313, 1510), (70 + i * 313, 1640)], "#467076", 7)
    for x in (120, 960):
        line(c, [(x, 1730), (x, 1780)], "#4a3a34", 20)
    f = 1 if k > .5 else -1
    person(c, lerp(200, 400, k), 1560, t, 1.75, "sit", face=f, wind=.3)
    person(c, lerp(880, 680, k), 1560, t + 1, 1.75, "sit", face=-f, wind=.3, coat="#7a86b0", scarf="#ffd86a")
    if k > .9:
        q = step(t, d * .72, .6)
        c.save()
        c.translate(540, 1240 - 20 * sin(t * 2))
        c.scale(q, q)
        for x in (-26, 26):
            oval(c, x, -14, 36, 36, "#ff8f8a")
        shape(c, [(-58, 2), (58, 2), (0, 70)], "#ff8f8a")
        c.restore()


def tea_for_two(c, t, d):
    """휴대폰을 바구니에 넣고 뚜껑을 닫는다. 맞은편 의자에 내 모습이 차츰 또렷해진다."""
    room(c, "#2f3550", "#5f5a74", "#6a4a42", 1500)
    lamp_g = .8 + .03 * sin(t * 5)
    line(c, [(540, 0), (540, 950)], "#2a2233", 7)
    glow(c, 540, 1040, 640, "#ffca80", lamp_g)
    shape(c, [(440, 1010), (500, 930), (580, 930), (640, 1010)], "#e0a060")
    oval(c, 540, 1010, 100, 17, "#fff2c9")
    k = step(t, d * .35, d * .45)
    person(c, 215, 1620, t, 1.7, "sit", wind=.2)
    rect(c, 130, 1640, 330, 1668, "#8a5a3c", 8)
    c.saveLayerAlpha(None, int(255 * (.12 + .8 * k)))
    person(c, 865, 1620, t + 1, 1.7, "sit", face=-1, coat="#8fa0d0", scarf="#ffe08a", wind=.2)
    c.restore()
    rect(c, 750, 1640, 950, 1668, "#8a5a3c", 8)
    for x in (150, 310, 770, 930):
        line(c, [(x, 1660), (x, 1800)], "#6a4430", 15)
    rect(c, 330, 1500, 750, 1534, "#c98f5f", 12)
    line(c, [(540, 1530), (540, 1800)], "#8a5a3c", 30)
    oval(c, 540, 1804, 120, 17, "#8a5a3c")
    mug(c, 420, 1500, t, .85)
    mug(c, 668, 1500, t + 2, .85, "#7f9ac9")
    z = step(t, d * .08, d * .2)
    y = lerp(1300, 1470, z)
    if z < 1:
        c.save()
        c.translate(540, y)
        c.rotate(-20 * (1 - z))
        rect(c, -28, -52, 28, 52, INK, 9)
        rect(c, -22, -44, 22, 44, "#a9d9ff", 5)
        c.restore()
    rect(c, 484, 1426, 596, 1500, "#a87848", 12)
    for i in range(4):
        line(c, [(486, 1440 + i * 17), (594, 1440 + i * 17)], "#805830", 4)
    rect(c, 476, 1408 - 70 * (1 - step(t, d * .3, .4)), 604, 1430 - 70 * (1 - step(t, d * .3, .4)), "#c99a62", 8)
    oval(c, 540, 1230, 82, 82, "#fff8e6")
    oval(c, 540, 1230, 82, 82, "#4a3a48", w=9)
    c.drawArc(skia.Rect(478, 1168, 602, 1292), -90, 60 + 300 * clamp(t / d), True, fill("#e2765a", .85))
    text(c, "10", 540, 1230, 58, "#3a2f3c")


def filled_silhouette(c, t, d):
    """유리로 된 사람 모양이 발끝부터 별과 꽃과 잔물결로 차오른다."""
    sky(c, "#1f2a4f", "#4f5f94", "#c9a4b8")
    oval(c, 540, 1800, 420, 60, "#ffe0d0", .25, 20)
    p = skia.Path()
    p.addCircle(540, 1080, 118)
    p2 = curve([(540, 1210), (400, 1222), (340, 1330), (330, 1560), (380, 1790), (540, 1796), (700, 1790), (750, 1560), (740, 1330), (680, 1222), (540, 1210)])
    p = skia.Op(p, p2, skia.PathOp.kUnion_PathOp)
    c.drawPath(p, fill("#dfe9ff", .16))
    k = ease(t / (d * .85))
    y = lerp(1810, 940, k)
    glow(c, 540, 1420, 700, "#ffe0a8", .5 * k)
    c.save()
    c.clipPath(p, True)
    wave = [(300 + i * 30, y + 14 * sin(t * 3 + i * .7)) for i in range(18)]
    shape(c, wave + [(820, 1860), (290, 1860)], "#5f7fd0")
    shape(c, [(a, b + 170) for a, b in wave] + [(820, 1860), (290, 1860)], "#a07ac9", .75)
    shape(c, [(a, b + 380) for a, b in wave] + [(820, 1860), (290, 1860)], "#f09a94", .75)
    r = random.Random(8)
    for i in range(64):
        x, yy = r.uniform(330, 750), r.uniform(960, 1800)
        if yy > y + 30:
            z = 1 + .3 * sin(t * 3 + i)
            if i % 3:
                oval(c, x, yy, 6 * z, 6 * z, "#fff8d0")
            else:
                for q in range(5):
                    a = q * TAU / 5 + t * .5 + i
                    oval(c, x + cos(a) * 14, yy + sin(a) * 14, 10, 10, ("#ffd0dc", "#fff0b0", "#ffffff")[i // 3 % 3])
                oval(c, x, yy, 7, 7, "#ffb84a")
    c.restore()
    c.drawPath(p2, stroke("#ffffff", 6, .75))
    oval(c, 540, 1080, 118, 118, "#ffffff", .75, w=6)
    line(c, [(462, 1040), (490, 1000)], "#ffffff", 13, .8)
    motes(c, t, 34, "#fff0c0", seed=9)


SCENES = [empty_cinema, party_bubble, two_selves_sofa, tea_for_two, filled_silhouette]
