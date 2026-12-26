"""절차적 애니메이션 장면들.

모든 장면은 (t, dur) 만으로 결정되는 순수 함수라서 프레임을 병렬로 그려도 결과가 같다.
좌표계는 1080x1920 고정이다.
"""
import math
import random
from functools import lru_cache

import skia

W, H = 1080, 1920
TAU = math.tau


# ---------- 공통 도구 ----------
def lerp(a, b, k):
    return a + (b - a) * k


def clamp(x, lo=0.0, hi=1.0):
    return max(lo, min(hi, x))


def ease(x):
    x = clamp(x)
    return x * x * (3 - 2 * x)


def out_back(x):
    x = clamp(x) - 1
    return 1 + 2.2 * x**3 + 1.2 * x**2


def rgb(h, a=1.0):
    h = h.lstrip("#")
    return skia.Color4f(*(int(h[i:i + 2], 16) / 255 for i in (0, 2, 4)), a)


def mix(a, b, k):
    a, b = a.lstrip("#"), b.lstrip("#")
    return "#" + "".join(
        f"{round(lerp(int(a[i:i + 2], 16), int(b[i:i + 2], 16), clamp(k))):02x}" for i in (0, 2, 4))


def fill(color, a=1.0, blur=0.0, blend=None):
    p = skia.Paint(AntiAlias=True, Color4f=rgb(color, clamp(a)))
    if blur:
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, blur))
    if blend:
        p.setBlendMode(blend)
    return p


def stroke(color, w, a=1.0):
    p = fill(color, a)
    p.setStyle(skia.Paint.kStroke_Style)
    p.setStrokeWidth(w)
    p.setStrokeCap(skia.Paint.kRound_Cap)
    p.setStrokeJoin(skia.Paint.kRound_Join)
    return p


def sky(c, *stops):
    p = skia.Paint(Dither=True)
    p.setShader(skia.GradientShader.MakeLinear(
        [skia.Point(0, 0), skia.Point(0, H)], [rgb(s).toColor() for s in stops]))
    c.drawPaint(p)


def glow(c, x, y, r, color, a=1.0):
    p = skia.Paint(AntiAlias=True, Dither=True, BlendMode=skia.BlendMode.kScreen)
    p.setShader(skia.GradientShader.MakeRadial(
        skia.Point(x, y), r,
        [rgb(color, a).toColor(), rgb(color, a * .35).toColor(), rgb(color, 0).toColor()],
        [0, .35, 1]))
    c.drawCircle(x, y, r, p)


def poly(points, close=False):
    path = skia.Path()
    path.moveTo(*points[0])
    for q in points[1:]:
        path.lineTo(*q)
    if close:
        path.close()
    return path


def hill_y(x, base, amp, freq, phase):
    return base + amp * (math.sin(x * freq + phase) + .45 * math.sin(x * freq * 2.3 + phase * 1.7))


def hill(c, base, amp, freq, phase, top, bottom=None, scroll=0.0):
    pts = [(0, H)] + [(x, hill_y(x + scroll, base, amp, freq, phase)) for x in range(0, W + 13, 12)] + [(W, H)]
    p = skia.Paint(AntiAlias=True, Dither=True)
    p.setShader(skia.GradientShader.MakeLinear(
        [skia.Point(0, base - amp * 1.4), skia.Point(0, H)],
        [rgb(top).toColor(), rgb(bottom or top).toColor()]))
    c.drawPath(poly(pts, True), p)


@lru_cache(None)
def star_field(seed, n, ymax):
    r = random.Random(seed)
    return [(r.uniform(0, W), r.uniform(0, ymax), r.uniform(1, 3.4), r.uniform(0, TAU), r.uniform(.6, 2.2))
            for _ in range(n)]


def stars(c, t, n=130, ymax=1150, seed=7, a=1.0):
    for x, y, r, ph, sp in star_field(seed, n, ymax):
        k = (.45 + .55 * math.sin(t * sp + ph) ** 2) * a * (1 - .6 * y / ymax)
        c.drawCircle(x, y, r, fill("#fff6dc", k))


def cloud(c, x, y, s, color, a):
    p = fill(color, a, blur=5 * s)
    for dx, dy, r in ((-95, 8, 44), (-40, -20, 62), (30, -34, 74), (98, -2, 50)):
        c.drawCircle(x + dx * s, y + dy * s, r * s, p)
    c.drawRoundRect(skia.Rect(x - 140 * s, y, x + 150 * s, y + 48 * s), 24 * s, 24 * s, p)


def birds(c, t, x, y, color="#2a2233"):
    for i, (dx, dy) in enumerate(((0, 0), (52, 26), (-46, 34), (100, 58), (-92, 70))):
        f = math.sin(t * 7 + i * 1.3) * 11
        px, py = x + dx, y + dy + math.sin(t + i) * 7
        path = skia.Path()
        path.moveTo(px - 21, py - f)
        path.quadTo(px - 8, py - 8, px, py)
        path.quadTo(px + 8, py - 8, px + 21, py - f)
        c.drawPath(path, stroke(color, 4, .75))


def motes(c, t, n, color, seed=3, y0=700, y1=1900, rise=26):
    """떠오르는 빛 입자."""
    r = random.Random(seed)
    for _ in range(n):
        x, y, sp, ph, s = r.uniform(0, W), r.uniform(0, y1 - y0), r.uniform(.5, 1.5), r.uniform(0, TAU), r.uniform(2, 5)
        yy = y1 - (y + t * rise * sp) % (y1 - y0)
        k = math.sin(math.pi * (yy - y0) / (y1 - y0))
        c.drawCircle(x + math.sin(t * sp + ph) * 26, yy, s, fill(color, .65 * k * (.5 + .5 * math.sin(t * 2 * sp + ph)), blur=1.5))


def grass(c, t, base_fn, color, n=90, seed=1, h=46, scroll=0.0):
    r = random.Random(seed)
    span = W + 200
    for _ in range(n):
        x0, hh, ph = r.uniform(0, span), r.uniform(.5, 1.2) * h, r.uniform(0, 1)
        x = (x0 - scroll) % span - 100
        y = base_fn(x)
        sway = math.sin(t * 1.7 + x * .01 + ph) * 10
        path = skia.Path()
        path.moveTo(x, y + 6)
        path.quadTo(x + sway * .3, y - hh * .6, x + sway, y - hh)
        c.drawPath(path, stroke(color, 4))


# ---------- 주인공 ----------
INK, COAT, SKIN, SCARF = "#231c2e", "#3a3350", "#f0c6a4", "#ff7a59"


def _limb(c, x0, y0, x1, y1, l1, l2, bend, paint):
    """2관절 IK 로 팔다리를 그린다."""
    dx, dy = x1 - x0, y1 - y0
    d = clamp(math.hypot(dx, dy), 1, l1 + l2 - .5)
    ang = math.atan2(dy, dx)
    k = math.acos(clamp((l1 * l1 + d * d - l2 * l2) / (2 * l1 * d), -1, 1)) * bend
    kx, ky = x0 + math.cos(ang + k) * l1, y0 + math.sin(ang + k) * l1
    c.drawPath(poly([(x0, y0), (kx, ky), (x0 + math.cos(ang) * d, y0 + math.sin(ang) * d)]), paint)


STRIDE, CADENCE = 37, .85               # 보폭의 절반, 초당 걸음 주기


def gait(u):
    """걸음 주기 u(0~1) 에서 발의 (x, 높이, 발목 각도).

    앞 절반은 땅에 붙어 뒤로 밀려나고(몸이 앞으로 나감), 뒤 절반은 들려서 앞으로 나온다.
    """
    u %= 1
    if u < .5:
        return STRIDE * (1 - 4 * u), 0.0, 0.0
    q = (u - .5) * 2
    return STRIDE * (2 * ease(q) - 1), 22 * math.sin(math.pi * q), lerp(.6, -.25, q) * math.sin(math.pi * min(1, q + .15))


def walk_speed(s, speed=1.0):
    """발이 미끄러지지 않으려면 땅이 흘러야 하는 속도(px/s)."""
    return 4 * STRIDE * CADENCE * speed * s


def person(c, x, y, t, s=1.0, pose="walk", face=1, coat=COAT, rim="#ffd9a0", hold=None, speed=1.0, wind=1.0, feet=None):
    """(x, y) 는 발바닥(앉은 자세는 엉덩이) 위치. feet 를 주면 발 위치를 직접 정한다(계단)."""
    c.save()
    c.translate(x, y)
    c.scale(s * face, s)
    ph = t * TAU * CADENCE * speed
    bob = abs(math.sin(ph)) * 5 if pose == "walk" else math.sin(t * 1.8) * 2
    hip = -10 if pose == "sit" else -76 - bob if feet else -84 - bob
    sh = hip - 88                       # 어깨 높이
    lean = 5 if pose == "walk" else (4 if pose == "sit" else 0)
    leg = stroke(INK, 19)

    if pose == "walk":
        ln = 50 if feet else 47
        for i, off in enumerate((.5, 0)):      # 뒤쪽 다리 먼저
            fx, up, a = feet[i] if feet else gait(ph / TAU + off)
            _limb(c, 0, hip, fx, -up - 5, ln, ln, -1, leg)
            c.drawPath(poly([(fx, -up - 5), (fx + 13 * math.cos(a), -up - 4 + 13 * math.sin(a))]), stroke(INK, 14))
    elif pose == "sit":
        for off in (0, 14):
            _limb(c, 0, hip, 72 + off, 40 - 5, 50, 52, -1, leg)
            c.drawPath(poly([(72 + off, 33), (86 + off, 34)]), stroke(INK, 14))
    else:
        for fx in (-10, 12):
            c.drawPath(poly([(fx * .5, hip), (fx, -6)]), leg)
            c.drawPath(poly([(fx, -5), (fx + 12, -5)]), stroke(INK, 14))

    # 목도리 꼬리 (몸 뒤)
    tail = [(lean - 4, sh + 4)]
    for i in range(1, 9):
        tail.append((lean - 4 - i * 12 * wind, sh + 4 + i * (3 + 9 * (1 - wind)) + math.sin(t * 5 - i * .75) * i * 1.8 * wind))
    c.drawPath(poly(tail), stroke(mix(SCARF, INK, .18), 15))

    if pose == "walk":                  # 뒤쪽 팔
        _limb(c, lean, sh + 14, lean + math.cos(ph) * 30, sh + 74, 34, 34, 1, stroke(mix(coat, INK, .5), 16))

    body = skia.Path()
    body.moveTo(lean - 21, sh + 2)
    body.quadTo(lean, sh - 10, lean + 21, sh + 2)
    flap = math.sin(t * 4) * 3
    body.lineTo(33 + flap * .4, hip + 20)
    body.quadTo(0, hip + 30, -35 - flap, hip + 18)
    body.close()
    c.drawPath(body, fill(coat))
    c.save()
    c.clipPath(body, True)
    c.drawPath(poly([(lean + 23, sh), (37, hip + 24)]), stroke(rim, 7, .6))
    c.restore()

    hx, hy = lean + 5, sh - 34
    c.drawCircle(hx, hy, 29, fill(SKIN))
    hair = skia.Path()
    hair.addArc(skia.Rect(hx - 34, hy - 37, hx + 31, hy + 27), 128, 212)
    hair.quadTo(hx + 2, hy - 10, hx - 9, hy + 9)
    hair.close()
    c.drawPath(hair, fill(INK))
    blink = 1 if (t % 3.7) > .13 else .15
    c.drawOval(skia.Rect(hx + 13, hy - 1 - 5 * blink, hx + 19, hy - 1 + 5 * blink), fill(INK))
    c.drawPath(poly([(lean - 17, sh + 1), (lean + 17, sh + 3)]), stroke(SCARF, 19))

    arm = stroke(mix(coat, "#ffffff", .08), 16)
    if hold == "umbrella":
        ux, uy = lean + 34, sh + 26
        _limb(c, lean, sh + 14, ux, uy, 32, 30, 1, arm)
        c.drawPath(poly([(ux, uy + 16), (ux - 4, uy - 172)]), stroke("#d8cfc0", 5))
        cx, cy = ux - 6, uy - 134
        um = skia.Path()
        um.moveTo(cx - 132, cy)
        um.cubicTo(cx - 112, cy - 116, cx + 112, cy - 116, cx + 132, cy)
        for i in range(4):
            um.quadTo(cx + 132 - i * 66 - 33, cy - 24, cx + 132 - (i + 1) * 66, cy)
        um.close()
        c.drawPath(um, fill(SCARF))
        for k in (-66, 0, 66):
            rib = skia.Path()
            rib.moveTo(cx, cy - 87)
            rib.quadTo(cx + k * .8, cy - 70, cx + k, cy - 1)
            c.drawPath(rib, stroke(mix(SCARF, INK, .3), 3, .6))
    elif hold == "lantern":
        lx, ly = lean + 58, sh + 44
        _limb(c, lean, sh + 14, lx, ly - 14, 34, 34, 1, arm)
        sw = math.sin(t * 2.2) * 5
        c.drawPath(poly([(lx, ly - 12), (lx + sw, ly + 10)]), stroke(INK, 3))
        glow(c, lx + sw, ly + 28, 210, "#ffb347", .75 + .1 * math.sin(t * 9))
        c.drawRoundRect(skia.Rect(lx + sw - 13, ly + 10, lx + sw + 13, ly + 46), 6, 6, fill("#ffe3a1"))
        c.drawRoundRect(skia.Rect(lx + sw - 13, ly + 10, lx + sw + 13, ly + 46), 6, 6, stroke(INK, 4))
    elif pose == "walk":
        _limb(c, lean, sh + 14, lean - math.cos(ph) * 30, sh + 74, 34, 34, 1, arm)
    elif pose == "sit":
        _limb(c, lean, sh + 14, 44, hip - 8, 36, 36, 1, arm)
    else:
        c.drawPath(poly([(lean + 4, sh + 14), (lean + 13, sh + 76)]), arm)
    c.restore()


# ---------- 장면 ----------
def walk(c, t, dur):
    """노을 진 언덕을 걷는다: 시작, 여정."""
    k = t / dur
    sky(c, "#2b2350", "#8a4a78", "#f08a6b", "#ffd08a")
    stars(c, t, 40, 600, a=.6)
    sx, sy = 720, lerp(1130, 1080, k)
    glow(c, sx, sy, 760, "#ffb36b", .85)
    c.drawCircle(sx, sy, 128, fill("#fff0c9"))
    for i, (x, y, s) in enumerate(((180, 760, 1.2), (760, 640, .9), (1150, 880, 1.4))):
        cloud(c, (x - t * (9 + 5 * i)) % (W + 500) - 250, y, s, "#ffd6b8", .42)
    birds(c, t, 230 + t * 34, 860 - t * 6)
    hill(c, 1200, 58, .0042, 1.2, "#c06a78", "#8a4a70", t * 14)
    hill(c, 1300, 64, .0050, 2.8, "#8a4a70", "#5a3560", t * 34)
    sc, g = t * walk_speed(1.5, .8), (1475, 34, .0036, .4)
    far = t * 70
    for i in range(7):                  # 중경의 나무
        x = (i * 263 + 90 - far) % 1840 - 300
        y = hill_y(x + t * 34, 1300, 64, .0050, 2.8) + 14
        c.drawRect(skia.Rect(x - 5, y - 60, x + 5, y + 8), fill("#4a2a4e"))
        sway = math.sin(t * 1.3 + i) * 4
        c.drawOval(skia.Rect(x - 38 + sway, y - 165, x + 38 + sway, y - 35), fill("#5e3560"))
    hill(c, *g, "#43294f", "#1d1430", sc)
    ground = lambda x: hill_y(x + sc, *g)
    grass(c, t, ground, "#33203f", scroll=sc)
    person(c, 470, ground(470) + 5, t, 1.5, speed=.8)
    motes(c, t, 26, "#ffe2a8", y0=900)


def grow(c, t, dur):
    """씨앗이 나무가 된다: 꾸준함, 축적."""
    k = ease(t / (dur * .88))
    sky(c, mix("#24506a", "#4a9aa6", k), mix("#6aa5a0", "#a9d9c4", k), "#fdeec2")
    glow(c, 800, lerp(1000, 760, k), 700, "#fff2b0", .8)
    c.drawCircle(800, lerp(1000, 760, k), 92, fill("#fffbe2"))
    for i in range(3):
        cloud(c, (i * 480 + 120 + t * (12 + 4 * i)) % (W + 500) - 250, 730 + i * 95, .9 + .2 * i, "#ffffff", .5)
    hill(c, 1270, 55, .0045, .6, "#8fc3a0", "#5d9c80")
    g = (1470, 24, .0030, 2.1)
    bx, by = 600, hill_y(600, *g) + 6

    tips = []

    def branch(x, y, ang, ln, depth, start):
        p = clamp((k - start) / .30)
        if p <= 0:
            return
        ang += math.sin(t * 1.1 + depth) * .012 * (8 - depth)
        x2, y2 = x + math.cos(ang) * ln * p, y + math.sin(ang) * ln * p
        c.drawPath(poly([(x, y), (x2, y2)]), stroke("#5a3d36", max(3, 5.4 * depth * (.35 + .65 * k))))
        if depth <= 3:
            tips.append((x2, y2, start))
        if depth > 1 and p > .55:
            r = random.Random(round(start * 1e4) * 31 + depth * 7 + round(ln * 10))
            for a in (-.48, .42):
                branch(x2, y2, ang + a + r.uniform(-.12, .12), ln * r.uniform(.74, .84), depth - 1, start + .085)

    branch(bx, by, -math.pi / 2, 175, 7, .03)
    r = random.Random(5)
    greens = ("#3f8f68", "#5bb07a", "#86cf8d", "#ffb27d")
    for x, y, st in tips:
        s = out_back((k - st - .12) / .25)
        ox, oy, rr, col = r.uniform(-16, 16), r.uniform(-16, 16), r.uniform(20, 36), greens[min(3, int(r.random() * 3.35))]
        if s > .01:
            c.drawCircle(x + ox + math.sin(t * 1.5 + x) * 3, y + oy, rr * s, fill(col, .9))
    if k < .16:                         # 새싹
        s = out_back(k / .10)
        for d in (-1, 1):
            leaf = skia.Path()
            leaf.moveTo(bx, by - 22 * s)
            leaf.quadTo(bx + d * 20 * s, by - 62 * s, bx + d * 52 * s, by - 50 * s)
            leaf.quadTo(bx + d * 34 * s, by - 16 * s, bx, by - 22 * s)
            c.drawPath(leaf, fill("#5bb07a", 1 - ease((k - .09) / .07)))
    hill(c, *g, "#3f7f66", "#1d4540")
    grass(c, t, lambda x: hill_y(x, *g), "#2f6b57", n=110)
    person(c, 285, hill_y(285, *g) + 5, t, 1.35, "stand", wind=.7, rim="#fff2b0")
    for i in range(10):                 # 흩날리는 잎
        q = t * .16 + i * .137
        if k > .6:
            c.save()
            c.translate(bx + 160 - (q % 1) * 560 + i * 24, 960 + (q % 1) * 520)
            c.rotate(t * 90 + i * 40)
            c.drawOval(skia.Rect(-11, -5, 11, 5), fill("#ffb27d", ease((k - .6) / .2)))
            c.restore()


def rain(c, t, dur):
    """비가 그치고 빛이 든다: 고난, 걱정."""
    k = ease((t / dur - .45) / .5)
    sky(c, mix("#1d2638", "#35507a", k), mix("#33445c", "#7fa0b8", k), mix("#5a6b7c", "#ffd9a6", k))
    glow(c, 790, 950, 780, "#ffd48a", .9 * k)
    for i in range(5):
        cloud(c, (i * 300 - 60 + t * (15 + i * 4)) % (W + 560) - 280, 640 + (i % 3) * 95 - 60 * k,
              1.7, mix("#46566b", "#f4d9c4", k), .85 - .35 * k)
    road = t * walk_speed(1.45, .7)      # 카메라가 주인공을 따라간다
    r = random.Random(11)
    for i in range(12):                 # 먼 도시
        w, h = r.uniform(66, 100), r.uniform(120, 330)
        x = (i * 105 - 20 - road * .16) % 1260 - 110
        c.drawRect(skia.Rect(x, 1370 - h, x + w, 1480), fill(mix("#2b3850", "#7d7f97", k * .7)))
        for wy in range(int(1370 - h) + 24, 1360, 40):
            for wx in (x + 16, x + w - 28):
                if r.random() < .42:
                    c.drawRect(skia.Rect(wx, wy, wx + 12, wy + 17), fill("#ffcf7d", .5 + .3 * math.sin(t * .8 + wx)))
    p = skia.Paint(Dither=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 1440), skia.Point(0, H)],
                                               [rgb(mix("#2a3547", "#6d6a7c", k)).toColor(), rgb("#151b29").toColor()]))
    c.drawRect(skia.Rect(0, 1440, W, H), p)
    for i in range(9):                  # 뒤로 흘러가는 물웅덩이
        x, y, w = (i * 211 - road) % 1500 - 200, 1600 + (i * 97) % 260, 70 + (i * 53) % 80
        c.drawOval(skia.Rect(x - w, y - w * .13, x + w, y + w * .13), fill(mix("#8fa8c4", "#ffd9a6", k), .2))
    px = 430
    c.save()                            # 젖은 길에 비친 그림자
    c.translate(0, 2 * 1562)
    c.scale(1, -1)
    c.saveLayerAlpha(skia.Rect(0, 1000, W, 1600), 46)
    person(c, px, 1560, t, 1.45, "walk", hold="umbrella", speed=.7)
    c.restore()
    c.restore()
    person(c, px, 1560, t, 1.45, "walk", hold="umbrella", speed=.7, wind=.6, rim=mix("#9fb4cc", "#ffd48a", k))
    amt = 1 - k * .97
    r = random.Random(4)
    for _ in range(int(170 * amt)):
        x, y, sp, d = r.uniform(-100, W + 200), r.uniform(0, H), r.uniform(1300, 2100), r.uniform(.4, 1)
        yy = (y + t * sp) % (H + 100) - 50
        xx = x - yy * .10
        c.drawPath(poly([(xx, yy), (xx - 6 * d, yy + 58 * d)]), stroke("#cfe0f2", 2.4 * d, .38 * d))
    for _ in range(int(26 * amt)):
        x, y, ph = r.uniform(0, W), r.uniform(1590, 1880), r.random()
        q = (t * 1.3 + ph) % 1
        x -= q / 1.3 * walk_speed(1.45, .7)
        c.drawOval(skia.Rect(x - 42 * q, y - 11 * q, x + 42 * q, y + 11 * q), stroke("#cfe0f2", 2.5, .5 * (1 - q)))


def climb(c, t, dur):
    """별을 향해 계단을 오른다: 노력, 극복."""
    sky(c, "#0f1534", "#2c2f6b", "#6b4a8c", "#e08a8a")
    stars(c, t, 150, 1300, seed=21)
    gx, gy = 860, 800
    pul = 1 + .06 * math.sin(t * 2.4)
    glow(c, gx, gy, 520 * pul, "#ffe39a", .95)
    star = skia.Path()
    for i in range(10):
        a, rr = -math.pi / 2 + i * math.pi / 5 + math.sin(t * .7) * .08, (64 if i % 2 == 0 else 28) * pul
        (star.moveTo if i == 0 else star.lineTo)(gx + math.cos(a) * rr, gy + math.sin(a) * rr)
    star.close()
    c.drawPath(star, fill("#fff6d0"))
    for i in range(4):
        cloud(c, (i * 380 + 40 - t * (14 + 6 * i)) % (W + 560) - 280, 1330 + (i % 2) * 90, 1.5, "#8a6aa8", .4)
    sw, st, rate = 104, 54, 1.15         # 디딤판 폭/높이, 초당 계단 수
    adv = t * rate
    foot = 440
    frac = adv % 1
    for i in range(-6, 9):
        x = foot - sw / 2 + (i - frac) * sw
        y = 1500 - (i - frac) * st
        idx = i + int(adv)
        p = skia.Paint(AntiAlias=True)
        p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y), skia.Point(0, y + 420)],
                                                   [rgb("#5a4a8a").toColor(), rgb("#17142f").toColor()]))
        c.drawRect(skia.Rect(x, y, x + sw + 1, H), p)
        c.drawRect(skia.Rect(x, y, x + sw + 1, y + 11), fill("#ffcf9a" if idx % 5 == 0 else "#9a86c8"))
    # 한 발은 디딤판에 고정되어 계단과 함께 내려가고, 다른 발은 두 칸 위로 올라간다
    sc = 1.4
    local = lambda rel, up, a: ((rel + .5) * sw / sc, ((rel + .5) * st) / sc + up, a)
    planted = local(-frac, 0, 0)
    q = ease(frac)
    swing = local(-1 - frac + 2 * q, 30 * math.sin(math.pi * frac) + 8, .35 * (1 - 2 * frac) * math.sin(math.pi * frac))
    swing = (swing[0], swing[1] - 8 * (1 - math.sin(math.pi * frac)), swing[2])
    feet = (planted, swing) if int(adv) % 2 else (swing, planted)
    person(c, foot - sw / 2, 1500 + st / 2 + 3, t, sc, "walk", speed=rate / CADENCE / 2, coat="#4a3f70", rim="#ffe39a", feet=feet)
    motes(c, t, 34, "#ffe9b0", seed=9, y0=700)


def boat(c, t, dur):
    """등불을 든 밤바다의 배: 고독, 방향, 시간."""
    sky(c, "#0a1230", "#16285a", "#2f5a86", "#7fb0b8")
    stars(c, t, 170, 1200, seed=33)
    mx, my = 760, 760
    glow(c, mx, my, 560, "#dfe9ff", .7)
    c.drawCircle(mx, my, 104, fill("#f7f5e6"))
    for x, y, r in ((-34, -20, 20), (28, 26, 26), (30, -44, 12)):
        c.drawCircle(mx + x, my + y, r, fill("#dcd9c6", .8))
    q = (t - 1.6) / .9                  # 별똥별
    if 0 < q < 1:
        x, y = 160 + q * 420, 640 + q * 190
        c.drawPath(poly([(x - 150, y - 68), (x, y)]), stroke("#ffffff", 4, math.sin(q * math.pi) * .8))
    wave = lambda x, i: 1330 + i * 78 + math.sin(x * .0062 + t * (.9 - i * .06) + i * 1.9) * (12 + i * 5) + math.sin(x * .015 - t * 1.1 + i) * 5
    cols = ("#2a5580", "#234a74", "#1b3c63", "#142f51", "#0d223e", "#081730")

    def layer(i):
        c.drawPath(poly([(0, H)] + [(x, wave(x, i)) for x in range(0, W + 13, 12)] + [(W, H)], True), fill(cols[i]))
        r = random.Random(i)
        for j in range(9):              # 달빛 윤슬
            w = 30 + 60 * abs(math.sin(t * 1.4 + j * 1.7 + i))
            x = mx + r.uniform(-1, 1) * (40 + i * 42)
            yy = wave(x, i) + 16 + r.uniform(0, 48)
            c.drawPath(poly([(x - w / 2, yy), (x + w / 2, yy)]), stroke("#f3efcf", 4, .42 * abs(math.sin(t * 1.9 + j))))

    layer(0), layer(1)
    bx = 400 + math.sin(t * .4) * 26
    by = wave(bx, 2) + 8
    tilt = math.degrees(math.atan2(wave(bx + 90, 2) - wave(bx - 90, 2), 180)) * .8
    c.save()
    c.translate(bx, by)
    c.rotate(tilt)
    person(c, -26, -44, t, 1.3, "sit", hold="lantern", wind=.8, rim="#ffc97a")
    hull = skia.Path()
    hull.moveTo(-190, -58)
    hull.quadTo(0, -14, 205, -68)
    hull.quadTo(160, 46, 96, 50)
    hull.lineTo(-100, 50)
    hull.quadTo(-160, 40, -190, -58)
    c.drawPath(hull, fill("#6e4437"))
    rim = skia.Path()
    rim.moveTo(-190, -58)
    rim.quadTo(0, -14, 205, -68)
    c.drawPath(rim, stroke("#c98a5e", 10))
    c.restore()
    for i in range(2, 6):
        layer(i)


def desk(c, t, dur):
    """밤의 책상에서 책을 읽는다: 배움, 문장."""
    sky(c, "#2a1f3a", "#3b2a48", "#4a3350")
    win = skia.Rect(150, 760, 640, 1300)
    c.save()
    c.clipRect(win)
    p = skia.Paint()
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 760), skia.Point(0, 1300)],
                                               [rgb("#0f1a42").toColor(), rgb("#41598f").toColor()]))
    c.drawRect(win, p)
    stars(c, t, 170, 1300, seed=51)
    glow(c, 500, 880, 220, "#dfe9ff", .7)
    c.drawCircle(500, 880, 46, fill("#f7f5e6"))
    cloud(c, 60 + (t * 16) % 760, 1120, 1.0, "#8ea2cc", .45)
    c.restore()
    c.drawRect(win, stroke("#8a5f4c", 20))
    c.drawPath(poly([(395, 760), (395, 1300)]), stroke("#8a5f4c", 12))
    c.drawPath(poly([(150, 1030), (640, 1030)]), stroke("#8a5f4c", 12))
    r = random.Random(8)                # 책장
    for row in range(3):
        y, x = 930 + row * 170, 760
        while x < 1040:
            w, h = r.uniform(20, 38), r.uniform(92, 138)
            c.drawRoundRect(skia.Rect(x, y - h, x + w, y), 4, 4, fill(r.choice(("#a4574f", "#4f7a86", "#c99a5b", "#6b5a8e", "#7d9a6a")), .85))
            x += w + 4
        c.drawRect(skia.Rect(740, y, W, y + 13), fill("#8a5f4c"))
    fl = 1 + .03 * math.sin(t * 7) + .02 * math.sin(t * 13)
    lx, ly = 850, 1385
    person(c, 330, 1580, t, 1.75, "sit", wind=0.0, rim="#ffcf87")
    c.drawRect(skia.Rect(0, 1600, W, H), fill("#5b3a36"))
    c.drawRect(skia.Rect(0, 1588, W, 1612), fill("#9a6650"))
    bx, by = 560, 1582                  # 펼친 책과 넘어가는 책장
    for d in (-1, 1):
        pg = skia.Path()
        pg.moveTo(bx, by - 14)
        pg.quadTo(bx + d * 62, by - 48, bx + d * 128, by - 22)
        pg.lineTo(bx + d * 128, by + 2)
        pg.lineTo(bx, by + 4)
        pg.close()
        c.drawPath(pg, fill("#f6e8c8" if d < 0 else "#fff4d8"))
    q = (t % 3.4) / 1.1
    if q < 1:
        a = math.pi * ease(q)
        ex, ey = bx + math.cos(a) * 124, by - 20 - math.sin(a) * 104
        leaf = skia.Path()
        leaf.moveTo(bx, by - 14)
        leaf.quadTo(bx + math.cos(a) * 40, by - 40 - math.sin(a) * 90, ex, ey)
        c.drawPath(leaf, stroke("#fffaf0", 7))
    c.drawPath(poly([(lx, 1586), (lx, ly + 20)]), stroke("#d9a45f", 13))
    c.drawPath(poly([(lx - 52, 1588), (lx + 52, 1588)]), stroke("#d9a45f", 18))
    c.drawPath(poly([(lx - 44, ly - 62), (lx + 44, ly - 62), (lx + 84, ly + 26), (lx - 84, ly + 26)], True), fill("#ffdf9c"))
    glow(c, lx, ly + 20, 640 * fl, "#ffb95e", .62)
    cx = 165                            # 김이 나는 찻잔
    c.drawRoundRect(skia.Rect(cx - 36, 1520, cx + 36, 1588), 12, 12, fill("#d8e0e4"))
    for i in range(3):
        pts = [(cx - 16 + i * 16 + math.sin(t * 2 + j * .5 + i) * j * 1.3, 1508 - j * 10) for j in range(11)]
        c.drawPath(poly(pts), stroke("#ffffff", 5, .17))
    motes(c, t, 26, "#ffdf9c", seed=14, y0=1000, y1=1600, rise=14)


def stargaze(c, t, dur):
    """언덕에 앉아 별자리를 잇는다: 성찰, 깨달음."""
    sky(c, "#0b0f2a", "#1f1d55", "#54398a", "#c8748e")
    band = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen)
    band.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 70))
    band.setColor4f(rgb("#7a6ad0", .34))
    c.save()
    c.rotate(-32, 540, 900)
    c.drawOval(skia.Rect(-200, 800, 1300, 1000), band)
    c.restore()
    c.save()
    c.rotate(t * .5, 540, 1500)
    stars(c, t, 230, 1350, seed=77)
    c.restore()
    pts = [(250, 1010), (380, 900), (520, 940), (640, 820), (800, 870), (860, 1020), (700, 1080), (520, 940)]
    prog = clamp(t / (dur * .7)) * (len(pts) - 1)
    for i, (a, b) in enumerate(zip(pts, pts[1:])):
        q = ease(prog - i)
        if q > 0:
            c.drawPath(poly([a, (lerp(a[0], b[0], q), lerp(a[1], b[1], q))]), stroke("#ffe9b8", 4, .75))
    for i, (x, y) in enumerate(pts[:-1]):
        on = ease((prog - i + .25) * 3)
        glow(c, x, y, 66, "#ffe39a", on * .9)
        c.drawCircle(x, y, 5 + 5 * on, fill("#fff8e0", .5 + .5 * on))
    hill(c, 1380, 46, .0047, 1.4, "#4a3270", "#2c2050")
    g = (1540, 40, .0032, 3.6)
    hill(c, *g, "#241a44", "#0f0b22")
    grass(c, t, lambda x: hill_y(x, *g), "#1b1338", n=110)
    person(c, 480, hill_y(480, *g) - 12, t, 1.5, "sit", wind=.6, coat="#4c4180", rim="#c9b4ff")
    motes(c, t, 30, "#d9ff9a", seed=30, y0=1250, rise=12)


SCENES = {f.__name__: f for f in (walk, grow, rain, climb, boat, desk, stargaze)}
