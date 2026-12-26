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


def person(c, x, y, t, s=1.0, pose="walk", face=1, coat=COAT, rim="#ffd9a0", hold=None, speed=1.0, wind=1.0, feet=None,
           scarf=SCARF, hair=INK):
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
    if scarf:
        c.drawPath(poly(tail), stroke(mix(scarf, INK, .18), 15))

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
    cap = skia.Path()
    cap.addArc(skia.Rect(hx - 34, hy - 37, hx + 31, hy + 27), 128, 212)
    cap.quadTo(hx + 2, hy - 10, hx - 9, hy + 9)
    cap.close()
    c.drawPath(cap, fill(hair))
    blink = 1 if (t % 3.7) > .13 else .15
    c.drawOval(skia.Rect(hx + 13, hy - 1 - 5 * blink, hx + 19, hy - 1 + 5 * blink), fill(INK))
    if scarf:
        c.drawPath(poly([(lean - 17, sh + 1), (lean + 17, sh + 3)]), stroke(scarf, 19))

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
    elif hold == "book":
        for d in (-1, 1):
            pg = poly([(lean + 44, sh + 58), (lean + 44 + d * 27, sh + 44), (lean + 44 + d * 27, sh + 66), (lean + 44, sh + 80)], True)
            c.drawPath(pg, fill("#fff4d8" if d > 0 else "#e9d9b4"))
        _limb(c, lean, sh + 14, lean + 32, sh + 74, 34, 32, 1, arm)
    elif hold == "up":
        c.drawPath(poly([(lean, sh + 14), (lean + 26, sh - 14), (lean + 40, sh - 50)]), arm)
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


def beach(c, t, dur):
    """새벽 바닷가: 휴식, 비움, 파도처럼 오가는 감정."""
    sky(c, "#26325c", "#5b6a9a", "#f0a58a", "#ffd9a8")
    glow(c, 730, 1170, 720, "#ffc68a", .85)
    c.drawCircle(730, 1175, 104, fill("#fff1cf"))
    for i in range(3):
        cloud(c, (i * 470 + 60 + t * (8 + 3 * i)) % (W + 500) - 250, 820 + 80 * i, 1 + .2 * i, "#ffd2bd", .35)
    birds(c, t, 250 + t * 30, 950 - t * 5, "#3a3558")
    p = skia.Paint(Dither=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 1190), skia.Point(0, 1560)],
                                               [rgb("#e0a08c").toColor(), rgb("#3f7f98").toColor()]))
    c.drawRect(skia.Rect(0, 1190, W, 1700), p)
    r = random.Random(2)
    for i in range(60):                 # 윤슬
        k = r.random()
        y, w = 1200 + 270 * k * k, 16 + 70 * k
        x = 730 + r.uniform(-1, 1) * (70 + 460 * k) + math.sin(t * .7 + i) * 14
        c.drawLine(x - w / 2, y, x + w / 2, y, stroke("#fff0d2", 3 + 2 * k, .6 * abs(math.sin(t * 1.5 + i * 1.3))))
    tide = 1500 + 42 * math.sin(t * .9)
    edge = lambda x, o=0: tide + o + 16 * math.sin(x * .008 + t * .7) + 7 * math.sin(x * .021 - t)
    c.drawPath(poly([(0, H)] + [(x, 1545 + 10 * math.sin(x * .006)) for x in range(0, W + 13, 12)] + [(W, H)], True), fill("#e7c39c"))
    c.drawPath(poly([(0, H)] + [(x, max(1545, edge(x, 34))) for x in range(0, W + 13, 12)] + [(W, H)], True), fill("#cfa683"))
    c.drawPath(poly([(0, 1480)] + [(x, edge(x)) for x in range(0, W + 13, 12)] + [(W, 1480)], True), fill("#5f9fb0", .9))
    c.drawPath(poly([(x, edge(x)) for x in range(0, W + 13, 12)]), stroke("#fffaf0", 13, .9))
    c.drawPath(poly([(x, edge(x, -26)) for x in range(0, W + 13, 12)]), stroke("#fffaf0", 5, .5))
    for i in range(7):                  # 걸어온 발자국
        c.drawOval(skia.Rect(330 - i * 62, 1712 + (i % 2) * 20 + i * 7, 356 - i * 62, 1722 + (i % 2) * 20 + i * 7), fill("#a9805f", .7))
    c.drawOval(skia.Rect(350, 1700, 520, 1722), fill("#8d6a55", .45))
    person(c, 420, 1710, t, 1.5, "stand", wind=1.0)


def forest(c, t, dur):
    """빛이 드는 숲길: 탐색, 선택, 스스로 길 찾기."""
    sky(c, "#0f2b2b", "#23564c", "#8fbf83", "#e8efb0")
    glow(c, 760, 1050, 720, "#f6ffc2", .8)
    v = walk_speed(1.45, .75)
    for depth, (n, w, col, sp, base) in enumerate(((13, 34, "#5f9a78", .18, 1440), (9, 58, "#2f6a57", .42, 1480))):
        r = random.Random(depth + 3)
        for i in range(n):
            x = (i * 1500 / n + r.uniform(-30, 30) - t * v * sp) % 1500 - 200
            c.drawRect(skia.Rect(x, 0, x + w * r.uniform(.7, 1.2), base), fill(col))
        c.drawRect(skia.Rect(0, base - 6, W, H), fill(col))
    c.save()                            # 빛줄기
    c.rotate(24, 760, 600)
    for i in range(5):
        x = 420 + i * 170 + math.sin(t * .3 + i) * 20
        p = skia.Paint(AntiAlias=True, BlendMode=skia.BlendMode.kScreen)
        p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, 22))
        p.setColor4f(rgb("#f4ffb8", .13 + .06 * math.sin(t * .8 + i * 2)))
        c.drawRect(skia.Rect(x, 100, x + 74, 1750), p)
    c.restore()
    g = (1560, 16, .004, 1.0)
    hill(c, *g, "#1d4a3f", "#0c211f", t * v)
    ground = lambda x: hill_y(x + t * v, *g)
    grass(c, t, ground, "#2f6a4f", n=120, seed=6, h=38, scroll=t * v)
    person(c, 440, ground(440) + 5, t, 1.45, "walk", speed=.75, wind=.7, rim="#f4ffb8")
    sway = math.sin(t * .4) * 6         # 화면 양옆 앞쪽 나무 (주인공은 가리지 않는다)
    c.drawRect(skia.Rect(-20, 0, 74 + sway, H), fill("#0a1c1b"))
    c.drawRect(skia.Rect(W - 96 + sway, 0, W + 20, H), fill("#0a1c1b"))
    for i in range(5):                  # 위를 덮은 잎
        c.drawOval(skia.Rect(i * 260 - 160, -190 + 14 * math.sin(t * .6 + i), i * 260 + 260, 150 + 14 * math.sin(t * .6 + i)), fill("#0c2624"))
    motes(c, t, 34, "#f4ffb8", seed=12, y0=850, rise=18)


def train(c, t, dur):
    """달리는 기차 창가: 시간, 지나간 일, 떠남."""
    sky(c, "#2a2233", "#3a2f42", "#4a3a48")
    win = skia.RRect.MakeRectXY(skia.Rect(110, 830, 970, 1370), 46, 46)
    c.save()
    c.clipRRect(win, True)
    p = skia.Paint(Dither=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 830), skia.Point(0, 1370)],
                                               [rgb("#4b4f8c").toColor(), rgb("#f09a7a").toColor(), rgb("#ffd59a").toColor()]))
    c.drawRect(win.rect(), p)
    glow(c, 730, 1130, 380, "#ffd59a", .8)
    c.drawCircle(730, 1130, 58, fill("#fff3d0"))
    hill(c, 1190, 34, .006, 1, "#a8627c", scroll=t * 40)
    hill(c, 1250, 30, .007, 3, "#6d4668", scroll=t * 130)
    for i in range(7):
        x = (i * 230 - t * 300) % 1610 - 200
        c.drawOval(skia.Rect(x, 1195, x + 90, 1330), fill("#4b3252"))
    hill(c, 1325, 12, .01, 0, "#36243f", scroll=t * 420)
    for i in range(2):                  # 휙 지나가는 전신주
        x = (i * 900 - t * 1500) % 1800 - 300
        c.drawRect(skia.Rect(x, 800, x + 16, 1400), fill("#1c1524", .85))
        c.drawRect(skia.Rect(x - 50, 890, x + 66, 902), fill("#1c1524", .85))
    c.drawPath(poly([(110, 1370), (430, 830), (520, 830), (200, 1370)], True), fill("#ffffff", .06))
    c.restore()
    c.drawRRect(win, stroke("#a87f62", 20))
    c.drawRect(skia.Rect(70, 1376, 1010, 1404), fill("#a87f62"))
    c.drawRect(skia.Rect(0, 800 - 6, W, 806), fill("#a87f62", .5))
    for i in range(4):                  # 흔들리는 손잡이
        c.save()
        c.translate(150 + i * 260, 806)
        c.rotate(math.sin(t * 2.3 + i * .4) * 7)
        c.drawLine(0, 0, 0, 54, stroke("#d9b48a", 6))
        c.drawCircle(0, 78, 24, stroke("#f0d9b0", 8))
        c.restore()
    jolt = math.sin(t * 11) * 1.6
    c.drawRoundRect(skia.Rect(150, 1440 + jolt, 270, 1760), 34, 34, fill("#7c3f45"))
    person(c, 330, 1650 + jolt, t, 1.7, "sit", wind=.1, rim="#ffd59a")
    c.drawRoundRect(skia.Rect(170, 1652 + jolt, 480, 1735), 30, 30, fill("#94505a"))
    c.drawRect(skia.Rect(0, 1790, W, H), fill("#1d1622"))
    c.drawRoundRect(skia.Rect(690, 1560, 860, 1700), 16, 16, fill("#c98a4e"))   # 여행 가방
    c.drawRoundRect(skia.Rect(745, 1530, 805, 1566), 12, 12, stroke("#7a4f2c", 8))
    c.drawRect(skia.Rect(690, 1615, 860, 1628), fill("#7a4f2c"))
    c.drawRect(skia.Rect(640, 1700, 920, 1735), fill("#94505a"))


BOOKS = ("#a4574f", "#4f7a86", "#c99a5b", "#6b5a8e", "#7d9a6a", "#b8705a", "#3f5f7a")


@lru_cache(None)
def _shelf(seed, x0, x1, hmax):
    r, x, out = random.Random(seed), x0, []
    while x < x1 - 20:
        w = r.uniform(20, 42)
        out.append((x, min(w, x1 - x), r.uniform(.68, .94) * hmax, r.choice(BOOKS)))
        x += w + 3
    return out


def library(c, t, dur):
    """책이 떠오르는 도서관: 지식, 배움, 호기심."""
    sky(c, "#1c1730", "#2f2440", "#3d2c40")
    for row in range(6):
        y = 700 + row * 165
        for bay in range(3):
            x0 = 20 + bay * 353
            c.drawRect(skia.Rect(x0, y - 150, x0 + 333, y), fill("#241a2c"))
            for x, w, h, col in _shelf(row * 10 + bay, x0 + 8, x0 + 325, 140):
                c.drawRoundRect(skia.Rect(x, y - h, x + w, y), 3, 3, fill(mix(col, "#1c1730", .32)))
                c.drawRect(skia.Rect(x + 4, y - h + 18, x + w - 4, y - h + 23), fill("#ffdf9c", .35))
        c.drawRect(skia.Rect(0, y, W, y + 15), fill("#6e4a3c"))
    for x in (0, 353, 706, 1060):
        c.drawRect(skia.Rect(x, 535, x + 20, 1540), fill("#7d5646"))
    c.drawRect(skia.Rect(0, 1540, W, H), fill("#3a2630"))
    c.drawOval(skia.Rect(140, 1590, 940, 1720), fill("#8a4a4a", .65))
    glow(c, 470, 1330, 620, "#ffbf6b", .6 + .03 * math.sin(t * 5))
    c.drawLine(890, 1650, 780, 700, stroke("#b98a5c", 14))      # 사다리
    c.drawLine(970, 1650, 860, 700, stroke("#b98a5c", 14))
    for i in range(10):
        k = i / 10 + .05
        c.drawLine(lerp(890, 780, k), lerp(1650, 700, k), lerp(970, 860, k), lerp(1650, 700, k), stroke("#b98a5c", 9))
    for i, (x, y, s) in enumerate(((640, 1130, 1.0), (240, 1010, .8), (520, 920, .65))):
        k = ease((t - .5 - i * .7) / 1.4)
        if k <= 0:
            continue
        yy = y + (1 - k) * 260 + math.sin(t * 1.4 + i * 2) * 14
        glow(c, x, yy, 150 * s, "#ffe3a1", .7 * k)
        flap = 26 + 12 * math.sin(t * 4 + i)
        for d in (-1, 1):
            pg = poly([(x, yy), (x + d * 70 * s, yy - flap * s), (x + d * 70 * s, yy + (62 - flap) * s), (x, yy + 58 * s)], True)
            c.drawPath(pg, fill("#fff4d8" if d > 0 else "#efdfb8", k))
    person(c, 420, 1655, t, 1.5, "stand", hold="book", wind=.1, rim="#ffbf6b")
    motes(c, t, 40, "#ffdf9c", seed=18, y0=850, y1=1650, rise=30)


def snow(c, t, dur):
    """눈 내리는 밤거리: 외로움, 견디는 시간, 남는 발자국."""
    sky(c, "#101a3a", "#26345f", "#5a6c9a", "#a9b6d4")
    v = walk_speed(1.45, .62)
    r = random.Random(17)
    for i in range(9):                  # 불 켜진 집
        w, h = 190, r.uniform(210, 370)
        x = (i * 205 - t * v * .35) % 1845 - 260
        col = r.choice(("#2b3560", "#343c69", "#3a3560"))
        c.drawRect(skia.Rect(x, 1480 - h, x + w, 1500), fill(col))
        c.drawPath(poly([(x - 14, 1480 - h), (x + w / 2, 1390 - h), (x + w + 14, 1480 - h)], True), fill("#dfe8f7"))
        for wx in (x + 32, x + 112):
            for wy in range(int(1480 - h) + 36, 1420, 86):
                if r.random() < .75:
                    c.drawRect(skia.Rect(wx, wy, wx + 42, wy + 48), fill("#ffd48a", .9))
                    c.drawLine(wx + 21, wy, wx + 21, wy + 48, stroke(col, 4))
    g = (1550, 12, .005, 0.0)
    hill(c, *g, "#dbe5f5", "#7f90ba", t * v)
    for i in range(3):                  # 가로등
        x = (i * 620 + 420 - t * v) % 1860 - 300
        y = hill_y(x + t * v, *g) + 8
        c.drawLine(x, y, x, y - 480, stroke("#1d2444", 13))
        c.drawLine(x, y - 480, x + 54, y - 480, stroke("#1d2444", 10))
        glow(c, x + 56, y - 446, 270, "#ffd48a", .85)
        c.drawOval(skia.Rect(x + 36, y - 474, x + 78, y - 436), fill("#fff0c4"))
    for i in range(12):                 # 지나온 발자국이 땅과 함께 흘러간다
        step = 2 * STRIDE * 1.45
        x = 450 - (t * v % step) - i * step
        y = hill_y(x + t * v, *g) + 12
        c.drawOval(skia.Rect(x - 13, y - 4, x + 13, y + 5), fill("#8596bf", .8))
    person(c, 450, hill_y(450 + t * v, *g) + 8, t, 1.45, "walk", speed=.62, coat="#4a4270", rim="#ffd48a")
    r = random.Random(23)
    for _ in range(150):
        d = r.random()
        x, y = r.uniform(0, W + 120), r.uniform(0, H)
        yy = (y + t * (70 + 130 * d)) % (H + 40) - 20
        xx = (x - t * (20 + v * .5 * d) + math.sin(t * 1.2 + y) * 18) % (W + 120) - 60
        c.drawCircle(xx, yy, 2.5 + 5 * d, fill("#ffffff", .35 + .5 * d))


def mirror(c, t, dur):
    """거울 앞에서 나를 본다: 자존감, 자기 이해, 어제의 나."""
    sky(c, "#231c38", "#3a2c50", "#5a4260")
    for i in range(7):                  # 벽지 무늬
        c.drawRect(skia.Rect(i * 170 - 10, 0, i * 170 + 60, 1560), fill("#ffffff", .025))
    c.drawRect(skia.Rect(0, 1560, W, H), fill("#4a3040"))
    c.drawRect(skia.Rect(0, 1548, W, 1566), fill("#7d5646"))
    c.drawOval(skia.Rect(120, 1620, 960, 1760), fill("#7a4a62", .6))
    k = ease((t - 1) / (dur * .6))
    frame = skia.Rect(560, 960, 930, 1640)
    glow(c, 745, 1300, 480, "#ffd48a", .25 + .5 * k)
    c.drawOval(frame.makeOutset(22, 22), fill("#c4935a"))
    c.save()
    path = skia.Path()
    path.addOval(frame)
    c.clipPath(path, True)
    p = skia.Paint()
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 960), skia.Point(0, 1640)],
                                               [rgb(mix("#4a4a78", "#f0a87a", k)).toColor(), rgb(mix("#2c2c4c", "#ffe0a4", k)).toColor()]))
    c.drawRect(frame, p)
    glow(c, 745, 1220, 300, "#fff0c4", .8 * k)
    person(c, 760, 1612, t, 1.5, "stand", face=-1, coat=mix(COAT, "#7a5aa8", k), rim="#fff0c4", wind=.25 + .6 * k)
    c.drawPath(poly([(560, 1500), (820, 960), (880, 960), (620, 1500)], True), fill("#ffffff", .10))
    c.restore()
    c.drawOval(frame, stroke("#8a5f3a", 7))
    person(c, 330, 1690, t, 1.6, "stand", wind=.25, rim="#ffd48a")
    motes(c, t, int(30 * k), "#ffe3a1", seed=25, y0=950, y1=1650, rise=20)


def talk(c, t, dur):
    """찻집에서 마주 앉은 두 사람: 관계, 경청, 대화."""
    sky(c, "#33233a", "#54364a", "#7a4c4c")
    win = skia.Rect(250, 860, 830, 1260)
    p = skia.Paint()
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 860), skia.Point(0, 1260)],
                                               [rgb("#4c4a86").toColor(), rgb("#ffb27d").toColor()]))
    c.drawRect(win, p)
    c.save()
    c.clipRect(win)
    r = random.Random(40)
    for i in range(9):
        h = r.uniform(70, 190)
        c.drawRect(skia.Rect(240 + i * 70, 1260 - h, 300 + i * 70, 1260), fill("#5a3f66"))
    c.restore()
    c.drawRect(win, stroke("#a8745a", 18))
    c.drawLine(540, 860, 540, 1260, stroke("#a8745a", 10))
    sw = math.sin(t * .9) * 4
    c.drawLine(540, 0, 540 + sw, 1010, stroke("#231826", 5))
    c.drawPath(poly([(490 + sw, 1066), (518 + sw, 1008), (562 + sw, 1008), (590 + sw, 1066)], True), fill("#ffdf9c"))
    glow(c, 540 + sw, 1080, 560, "#ffc27a", .62)
    c.drawRect(skia.Rect(0, 1720, W, H), fill("#3a2430"))
    for x in (290, 790):                # 의자
        c.drawRoundRect(skia.Rect(x - 80, 1560, x + 80, 1592), 14, 14, fill("#8a5a4a"))
        for d in (-58, 58):
            c.drawLine(x + d, 1590, x + d * 1.15, 1725, stroke("#6b4238", 12))
    person(c, 290, 1562, t, 1.5, "sit", wind=.05, rim="#ffc27a")
    person(c, 790, 1562, t + 1.7, 1.5, "sit", face=-1, coat="#4f7a6a", scarf=None, hair="#7a4a35", rim="#ffc27a")
    c.drawRoundRect(skia.Rect(390, 1475, 690, 1497), 10, 10, fill("#b98058"))
    c.drawLine(540, 1497, 540, 1715, stroke("#8a5a40", 18))
    c.drawLine(470, 1718, 610, 1718, stroke("#8a5a40", 14))
    for x in (450, 630):
        c.drawRoundRect(skia.Rect(x - 22, 1434, x + 22, 1476), 8, 8, fill("#f3ead8"))
        for i in range(2):
            c.drawPath(poly([(x - 8 + i * 16 + math.sin(t * 2 + j * .5 + i) * j, 1426 - j * 7) for j in range(9)]), stroke("#ffffff", 4, .2))
    turn = int(t / 1.6) % 2             # 번갈아 말하고 듣는다
    q = (t % 1.6) / 1.6
    a = ease(q / .15) * ease((1 - q) / .15)
    bx, d = ((410, -1), (670, 1))[turn]
    c.drawRoundRect(skia.Rect(bx - 74, 1185, bx + 74, 1275), 40, 40, fill("#fff8ea", .95 * a))
    c.drawPath(poly([(bx + d * 20, 1262), (bx + d * 52, 1306), (bx + d * 54, 1254)], True), fill("#fff8ea", .95 * a))
    for i in range(3):
        c.drawCircle(bx - 32 + i * 32, 1230 - max(0, math.sin(t * 7 - i * .8)) * 9, 8, fill("#c9705a", a))


def clock(c, t, dur):
    """거대한 시계 앞을 걷는다: 시간, 우선순위, 늦었다는 마음."""
    sky(c, "#141a3c", "#2f2f66", "#7a4f80", "#e39a7f")
    stars(c, t, 80, 900, seed=61)
    cx, cy, R = 610, 1140, 330

    def gear(x, y, rr, teeth, ang, col):
        path = skia.Path()
        for i in range(teeth * 4):
            a = ang + i * TAU / (teeth * 4)
            q = rr if i % 4 in (0, 1) else rr * .84
            (path.moveTo if i == 0 else path.lineTo)(x + math.cos(a) * q, y + math.sin(a) * q)
        path.close()
        c.drawPath(path, fill(col))
        c.drawCircle(x, y, rr * .42, fill("#2a2450"))

    gear(230, 1330, 170, 12, t * .35, "#5a4a80")
    gear(1010, 1400, 150, 11, -t * .4, "#6a5288")
    glow(c, cx, cy, 560, "#ffd9a0", .55)
    c.drawCircle(cx, cy, R + 26, fill("#b98a5c"))
    c.drawCircle(cx, cy, R, fill("#fbeccb"))
    for i in range(60):
        a, big = i * TAU / 60, i % 5 == 0
        r0 = R - (52 if big else 30)
        c.drawLine(cx + math.cos(a) * r0, cy + math.sin(a) * r0, cx + math.cos(a) * (R - 16), cy + math.sin(a) * (R - 16),
                   stroke("#5a3d46", 11 if big else 4))
    m = t * .55 - 1.2
    for a, ln, w in ((m / 12 + 3.6, 175, 20), (m, 262, 12)):
        c.drawLine(cx - math.cos(a) * 34, cy - math.sin(a) * 34, cx + math.cos(a) * ln, cy + math.sin(a) * ln, stroke("#3a2a3c", w))
    sec = math.floor(t * 2) / 2 + ease((t * 2 % 1) / .3) / 2     # 똑딱이는 초침
    a = sec * TAU / 12
    c.drawLine(cx - math.cos(a) * 60, cy - math.sin(a) * 60, cx + math.cos(a) * 280, cy + math.sin(a) * 280, stroke(SCARF, 6))
    c.drawCircle(cx, cy, 19, fill(SCARF))
    v = walk_speed(1.4, .8)
    g = (1575, 14, .004, 2.0)
    hill(c, *g, "#3a2f5c", "#140f28", t * v)
    grass(c, t, lambda x: hill_y(x + t * v, *g), "#2a2148", n=80, seed=9, h=30, scroll=t * v)
    person(c, 400, hill_y(400 + t * v, *g) + 5, t, 1.4, "walk", speed=.8, coat="#4a3f78", rim="#ffd9a0")


def crowd(c, t, dur):
    """바쁘게 지나가는 사람들 속에 멈춰 선 나: 비교, 남의 시선, 나만의 속도."""
    sky(c, "#262b45", "#4a5070", "#8a8298", "#d9b3a0")
    r = random.Random(29)
    for i in range(10):
        h = r.uniform(300, 620)
        c.drawRect(skia.Rect(i * 115 - 30, 1480 - h, i * 115 + 74, 1500), fill(mix("#3c4260", "#6a6580", r.random())))
        for wy in range(int(1480 - h) + 30, 1420, 54):
            for wx in (i * 115 - 12, i * 115 + 34):
                if r.random() < .35:
                    c.drawRect(skia.Rect(wx, wy, wx + 20, wy + 26), fill("#ffd9a0", .5))
    c.drawRect(skia.Rect(0, 1480, W, H), fill("#4b4a63"))
    for i in range(6):                  # 횡단보도
        c.drawPath(poly([(i * 210 - 40, 1660), (i * 210 + 70, 1660), (i * 210 + 30, 1800), (i * 210 - 100, 1800)], True), fill("#8583a0", .45))

    def passer(i, y, s, col):
        rr = random.Random(100 + i)
        d, sp = (1 if i % 2 else -1), rr.uniform(.95, 1.3)
        x = (rr.uniform(0, 1500) + d * t * walk_speed(s, sp)) % 1500 - 210
        person(c, x, y, t + rr.uniform(0, 5), s, "walk", face=d, coat=mix(col, "#8a88a0", rr.random() * .4),
               scarf=None, hair=mix("#2b2a3c", "#6a6078", rr.random()), rim=col, speed=sp)

    for i in range(7):
        passer(i, 1560, 1.1, "#6c6a86")
    glow(c, 520, 1450, 430, "#ffd9a0", .75)
    c.drawOval(skia.Rect(400, 1648, 640, 1682), fill("#ffd9a0", .35))
    person(c, 510, 1668, t, 1.55, "stand", wind=.9)
    for i in range(7, 10):
        passer(i, 2010, 1.75, "#34324a")


def balloon(c, t, dur):
    """쥐고 있던 풍선을 놓아준다: 내려놓기, 용서, 후회와 작별."""
    sky(c, "#33427c", "#7a6aa8", "#f2a596", "#ffe0b0")
    glow(c, 300, 1200, 700, "#ffe0b0", .75)
    for i in range(4):
        cloud(c, (i * 390 + t * (10 + 3 * i)) % (W + 500) - 250, 850 + (i % 2) * 130, 1.1 + .15 * i, "#ffe3d6", .5)
    hill(c, 1360, 44, .0045, 2, "#a8768e", "#6d5078")
    g = (1560, 30, .0033, 4.1)
    y0 = hill_y(420, *g)
    hx, hy = 420 + 45 * 1.5, y0 - 222 * 1.5
    drop = dur * .28                    # 놓아주는 순간
    cols = (SCARF, "#ffd48a", "#8fc3d8", "#c9a4e0", "#9ad0a0")
    for i, col in enumerate(cols):
        f = max(0, t - drop - i * .32)
        ang = -.42 + i * .21
        bx = hx + math.sin(ang) * 235 + math.sin(t * 1.3 + i) * 9 + f * (34 + 12 * i)
        by = hy - math.cos(ang) * 235 + math.cos(t * 1.1 + i) * 6 - 62 * f - 16 * f * f
        s = 1 / (1 + .09 * f)
        knot = (bx, by + 66 * s)
        path = skia.Path()
        path.moveTo(*knot)
        if f == 0:
            path.quadTo((knot[0] + hx) / 2 + 8 * math.sin(t * 2 + i), (knot[1] + hy) / 2, hx, hy)
        else:
            path.quadTo(knot[0] + 22 * math.sin(t * 3 + i), knot[1] + 70 * s, knot[0] - 14 * s, knot[1] + 150 * s)
        c.drawPath(path, stroke("#fff4e0", 3, .8))
        c.drawPath(poly([(bx - 9 * s, by + 74 * s), (bx, by + 58 * s), (bx + 9 * s, by + 74 * s)], True), fill(col))
        c.drawOval(skia.Rect(bx - 52 * s, by - 64 * s, bx + 52 * s, by + 64 * s), fill(col, .95))
        c.drawOval(skia.Rect(bx - 30 * s, by - 42 * s, bx - 10 * s, by - 10 * s), fill("#ffffff", .45))
    hill(c, *g, "#5f4672", "#251a3a")
    grass(c, t, lambda x: hill_y(x, *g), "#4a365e", n=110, seed=13)
    person(c, 420, y0 + 5, t, 1.5, "stand", hold="up", wind=.8, rim="#ffe0b0")


SCENES = {f.__name__: f for f in (walk, grow, rain, climb, boat, desk, stargaze,
                                  beach, forest, train, library, snow, mirror, talk, clock, crowd, balloon)}
