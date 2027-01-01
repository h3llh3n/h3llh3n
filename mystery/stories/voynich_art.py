"""보이니치 문서 편 그림. 화면 글자는 영어. 책장, 글자, 식물은 모두 새로 지어낸 것이고 실제 문서를 베끼지 않았다."""
from ..film import *
from ..film import _map
from .celeste_art import P2, note, tag
from .roanoke_art import group_alpha, inout, lamp, shut, stamp, zoom

INKB, SKIN, GRN, RED, GOLD = "#3b2716", "#d9c69a", "#5f7f52", "#f0705c", "#e8bd5c"
PW, PH = 720, 900


# ---------------------------------------------------------------- 지어낸 글자
def _arc(x, y, r, a, b, n=9, ry=None): return [(x + r * cos(math.radians(q)), y + (ry or r) * sin(math.radians(q))) for q in np.linspace(a, b, n)]
GL = [
    [_arc(.3, .62, .28, 20, 340), [(.56, .7), (.75, .95)]],
    [[(.1, .35), (.3, 1), (.55, .35), (.72, 1)]],
    [[(.3, -.45), (.3, 1)], _arc(.5, -.25, .22, 180, 480)],
    [_arc(.35, .5, .25, -200, 60), [(.3, .74), (.15, 1), (.65, .95)]],
    [[(.1, .4), (.65, .4)], [(.38, .4), (.38, 1), (.6, .88)]],
    [_arc(.35, .68, .3, 0, 360, 12), [(.35, .38), (.35, .05)]],
    [[(.12, .95), (.2, .4), (.45, .35), (.5, .95)], [(.5, .95), (.75, .8)]],
    [[(.2, -.4), (.15, 1)], [(.6, -.4), (.55, 1)], [(.2, -.35), (.6, -.35)], _arc(.38, .1, .2, 0, 360)],
    [_arc(.4, .65, .32, 60, 300)],
    [[(.1, .4), (.35, .7), (.6, .4)], [(.35, .7), (.3, 1.3)]],
    [_arc(.3, .65, .25, 90, 400), [(.52, .5), (.6, 1.25), (.3, 1.4)]],
    [[(.15, .35), (.15, .95), (.4, .95), (.4, .5)], [(.4, .95), (.7, .9)]],
    [[(.15, 1), (.35, .35), (.58, 1)], [(.05, .3), (.65, .25)]],
    [_arc(.35, .5, .2, 0, 360), _arc(.35, .85, .16, 0, 360)],
    [[(.15, .4), (.55, .9)], [(.55, .4), (.15, .9)], [(.35, .1), (.35, .25)]],
    [[(.1, .9), (.1, .45)], _arc(.3, .5, .2, 180, 360), [(.5, .5), (.5, 1), (.75, 1.1)]],
]


def glyph(c, i, x, y, s, col=INKB, a=1., w=None):
    """(x, y) 는 왼쪽 위. s 는 낮은 글자의 키"""
    p = stroke(col, w or max(1.6, s * .11), a)
    for q in GL[i % len(GL)]: c.drawPath(poly(smooth([(x + u * s, y + v * s) for u, v in q], n=5), False), p)


def word(c, seed, x, y, s, col=INKB, a=1., n=None, k=1.):
    r = np.random.default_rng(seed); n = n or int(r.integers(2, 6))
    for j, g in enumerate(r.integers(0, len(GL), n)):
        if j < n * k: glyph(c, int(g), x + j * s * .82, y, s, col, a)
    return n * s * .82


def script(c, x, y, w, rows, s, seed=1, col=INKB, a=1., k=1., lead=2.1):
    """왼쪽에서 오른쪽으로 이어지는 글. k 만큼 써 내려간다"""
    r = np.random.default_rng(seed); u, row, n, m = x, 0, 0, rows * max(1, w / (s * 3.6))
    while row < rows and n < m * 2 * k + 1e-6:
        q = int(r.integers(1, 90)); L_ = int(np.random.default_rng(q).integers(2, 6)) * s * .82
        if u + L_ > x + w:
            row += 1; u = x
            if row >= rows: break
        if (row + (u - x) / w) / rows > k: break
        word(c, q, u, y + row * s * lead, s, col, a); u += L_ + s * .55; n += 1


# ---------------------------------------------------------------- 지어낸 식물과 책장
def plant(c, x, y, s, seed=1, k=1., hi=-1):
    """뿌리, 줄기, 잎, 꽃이 서로 다른 식물에서 온 듯한 그림. hi: 0 뿌리 1 잎 2 꽃을 밝힌다"""
    r = np.random.default_rng(seed); c.save(); c.translate(x, y); c.scale(s, s); f = lambda i: 1 if hi < 0 or hi == i else .28
    leaf, flo = (("#5f7f52", "#3f6a58", "#7a8246")[seed % 3], ("#3d5f94", "#a8442f", "#c79a3c")[(seed + seed // 3) % 3]); kind = seed % 3
    for i in range(7):
        b = (i - 3) * 30; q = smooth([(0, 180), (b * .6, 220), (b * 1.5 + r.uniform(-10, 10), 262 + r.uniform(0, 50)), (b * 1.9, 318 + r.uniform(-20, 30))], n=6); q = q[:max(2, int(len(q) * clamp(k * 3)))]
        line(c, q, "#7a4f2c", 15 if kind else 9, f(0)); line(c, q, "#a8774a", 5, .6 * f(0))
        if kind == 2 and k > .3: c.drawCircle(*q[-1], 16, fill("#8a5a34", f(0)))
    st = smooth([(0, 190), (r.uniform(-24, 24), 60), (r.uniform(-20, 20), -90), (0, -230)], n=10); n = max(2, int(len(st) * clamp(k * 2 - .3))); line(c, st[:n], "#4f6a3c", 13); line(c, st[:n], "#86995a", 4, .7)
    for i in range(6):
        g = ease(k * 3 - 1 - i * .18); d = -1 if i % 2 else 1; px, py = st[int(len(st) * (.16 + i * .13))]
        if g <= 0: continue
        w, h = (150 - i * 8) * g, (52 if kind == 0 else 34 if kind == 1 else 64) * g
        if kind == 1: q = [(px, py)] + [(px + d * w * (j / 9), py - j * 7 * g + (-h if j % 2 else -h * .25)) for j in range(1, 9)] + [(px + d * w, py - 60 * g)] + [(px + d * w * (j / 9), py - j * 7 * g + (h if j % 2 else h * .25)) for j in range(8, 0, -1)]
        else: q = smooth([(px, py), (px + d * w * .35, py - h - 18), (px + d * w * .8, py - h * .8 - 30), (px + d * w, py - 40), (px + d * w * .6, py + h * .5 - 10)], True, 6)
        shape(c, q, leaf, .92 * f(1)); c.drawPath(poly(q), stroke(INKB, 2.5, .8 * f(1))); line(c, [(px, py), (px + d * w * .9, py - 36 * g)], INKB, 2, .6 * f(1))
    g = ease(k * 3 - 2)
    if g > 0:
        for dx, dy, q in ((0, -262, 1), (-78, -226, .62), (82, -232, .66)):
            line(c, [(0, -200), (dx, dy)], "#4f6a3c", 6, f(2))
            for j in range(9): a = TAU * j / 9; c.save(); c.translate(dx, dy); c.rotate(math.degrees(a)); c.drawOval(skia.Rect.MakeXYWH(12 * q, -13 * q * g, 52 * q * g, 26 * q * g), fill(flo, .95 * f(2))); c.drawOval(skia.Rect.MakeXYWH(12 * q, -13 * q * g, 52 * q * g, 26 * q * g), stroke(INKB, 2, .6 * f(2))); c.restore()
            c.drawCircle(dx, dy, 18 * q * g, fill("#d9b35a", f(2))); c.drawCircle(dx, dy, 18 * q * g, stroke(INKB, 2, .7 * f(2)))
    c.restore()


def skin(c, w=PW, h=PH, seed=1):
    """가죽 책장"""
    p = skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(w, h)], [rgb(q).toColor() for q in ("#e2d1a6", "#d3bf90", "#b99f6c")])); e = np.random.default_rng(seed)
    ed = [(x, 4 * e.normal()) for x in np.linspace(0, w, 14)] + [(w + 4 * e.normal(), y) for y in np.linspace(0, h, 14)[1:]] + [(x, h + 4 * e.normal()) for x in np.linspace(w, 0, 14)[1:]] + [(4 * e.normal(), y) for y in np.linspace(h, 0, 14)[1:-1]]
    c.drawPath(poly(smooth(ed, True, 4)), p)
    for _ in range(34): a = e.uniform(16, 90); c.drawOval(skia.Rect.MakeXYWH(e.uniform(0, w - a), e.uniform(0, h - a), a, a * .7), fill("#7d5c2c", .07, 10))


def star(c, x, y, r, col="#c99a34", a=1., n=7):
    shape(c, [(x + (r if i % 2 == 0 else r * .42) * cos(TAU * i / (2 * n) - 1.57), y + (r if i % 2 == 0 else r * .42) * sin(TAU * i / (2 * n) - 1.57)) for i in range(2 * n)], col, a)


def wheel(c, x, y, R, rot=0., figs=False):
    """별과 둥근 글씨"""
    for q in (1, .8, .5, .24): c.drawCircle(x, y, R * q, stroke(INKB, 3, .85))
    c.save(); c.translate(x, y); c.rotate(rot)
    for i in range(24):
        c.save(); c.rotate(i * 15)
        glyph(c, i * 5 + 3, -12, -R * .955, 24 * R / 300, a=.9)
        if figs and i % 2 == 0:
            c.drawCircle(0, -R * .73, R * .035, fill("#c98a62")); shape(c, smooth([(-R * .05, -R * .53), (-R * .045, -R * .67), (R * .045, -R * .67), (R * .05, -R * .53)], n=4), ("#3d5f94", "#a8442f", GRN)[i // 2 % 3], .9); star(c, R * .085, -R * .74, R * .03)
        elif not figs: star(c, 0, -R * (.64 if i % 2 else .7), R * .05, "#c99a34" if i % 3 else "#3d5f94")
        c.restore()
    c.restore(); c.drawCircle(x, y, R * .2, fill("#d9a53c", .9))
    for i in range(12): a = TAU * i / 12 - math.radians(rot); line(c, [(x + R * .25 * cos(a), y + R * .25 * sin(a)), (x + R * .42 * cos(a), y + R * .42 * sin(a))], "#a8442f", 5, .8)
    for d in (-1, 1): c.drawCircle(x + d * R * .07, y - R * .03, R * .018, fill(INKB))
    c.drawArc(skia.Rect(x - R * .08, y - R * .03, x + R * .08, y + R * .1), 20, 140, False, stroke(INKB, 3))


def bather(c, x, y, s, col="#c98a62", hair="#8a5a34"):
    """물에 어깨까지 잠긴 작은 사람"""
    c.drawCircle(x, y - 46 * s, 17 * s, fill(hair)); c.drawCircle(x, y - 42 * s, 13 * s, fill(col)); shape(c, smooth([(x - 26 * s, y + 4 * s), (x - 20 * s, y - 22 * s), (x, y - 28 * s), (x + 20 * s, y - 22 * s), (x + 26 * s, y + 4 * s)], n=5), col)


def pool(c, x, y, w, h, n, t=0., s=1.):
    c.drawOval(skia.Rect.MakeXYWH(x - w, y - h, 2 * w, 2 * h), fill("#9fb58a")); [bather(c, x + (i - (n - 1) / 2) * w * 1.5 / n, y + 4 * sin(t * 1.2 + i), s) for i in range(n)]
    q = [(x + w * cos(a), y + h * sin(a)) for a in np.linspace(0, math.pi, 24)]; top = [(u, y - 2 + 3 * sin(u / 24 + t * 2)) for u in np.linspace(x - w, x + w, 24)]; shape(c, q + top, "#4f7f5a", .95); c.drawOval(skia.Rect.MakeXYWH(x - w, y - h, 2 * w, 2 * h), stroke(INKB, 3, .8))


def castle(c, x, y, s, col=INKB):
    for dx, w, h in ((-60, 34, 90), (0, 44, 130), (60, 34, 90)):
        q = [(x + (dx - w / 2) * s, y), (x + (dx - w / 2) * s, y - h * s), (x + (dx + w / 2) * s, y - h * s), (x + (dx + w / 2) * s, y)]; shape(c, q, "#cdb480"); line(c, q, col, 3.5)
        line(c, [(x + (dx - w / 2 - 4) * s, y - h * s), (x + dx * s, y - (h + 44) * s), (x + (dx + w / 2 + 4) * s, y - h * s)], "#a8442f", 4); rect(c, x + (dx - 5) * s, y - h * .7 * s, 10 * s, 18 * s, col)
    line(c, [(x - 78 * s, y - 44 * s), (x + 78 * s, y - 44 * s)], col, 3); line(c, [(x - 78 * s, y), (x + 78 * s, y)], col, 4)


def rosette(c, x, y, R, i):
    for q in (1, .74, .46): c.drawCircle(x, y, R * q, fill(("#c9b27c", "#b9c3a0", "#d9c69a")[int(q * 3) % 3], .6)); c.drawCircle(x, y, R * q, stroke(INKB, 2.5, .85))
    for j in range(16): a = TAU * j / 16; star(c, x + R * .6 * cos(a), y + R * .6 * sin(a), R * .07, ("#3d5f94", "#a8442f", "#c99a34")[(i + j) % 3]); line(c, [(x + R * .76 * cos(a), y + R * .76 * sin(a)), (x + R * .97 * cos(a), y + R * .97 * sin(a))], INKB, 2, .6)


def _rose(c, w, h):
    skin(c, w, h, 9)
    for i in range(9):
        x, y = w * (.2 + .3 * (i % 3)), h * (.18 + .32 * (i // 3))
        for dx, dy in ((1, 0), (0, 1)):
            if (i % 3 < 2 and dx) or (i // 3 < 2 and dy): line(c, [(x, y), (x + dx * w * .3, y + dy * h * .32)], "#8a9a78", 34, .9); line(c, [(x, y), (x + dx * w * .3, y + dy * h * .32)], INKB, 2, .5)
    for i in range(9): rosette(c, w * (.2 + .3 * (i % 3)), h * (.18 + .32 * (i // 3)), h * (.13 if i != 4 else .15), i)
    castle(c, w * .8, h * .21, h / 900 * .8)


def _page(c, kind, seed):
    skin(c, PW, PH, seed + 40)
    if kind == "plant": plant(c, 360, 440, 1.02, seed); script(c, 62, 70, 150, 6, 17, seed); script(c, 512, 70, 150, 6, 17, seed + 9); script(c, 70, 812, 580, 2, 19, seed + 3)
    elif kind == "star": wheel(c, 360, 420, 300); script(c, 80, 770, 560, 3, 19, seed)
    elif kind == "bath":
        line(c, smooth([(180, 260), (120, 430), (240, 560), (360, 650)]), "#6f8f9a", 20, .9); line(c, smooth([(540, 300), (610, 460), (480, 580), (380, 650)]), "#6f8f9a", 20, .9); pool(c, 190, 240, 130, 62, 3); pool(c, 530, 290, 130, 62, 3); pool(c, 360, 680, 230, 90, 5); script(c, 70, 60, 580, 3, 18, seed); script(c, 250, 400, 230, 5, 18, seed + 4); script(c, 70, 812, 580, 2, 18, seed + 7)
    else: script(c, 70, 66, 580, 19, 20, seed); [star(c, 44, 74 + i * 168, 13) for i in range(5)]
def page(c, x, y, kind="text", seed=1, s=1., a=1., rot=0.): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); put(c, layer(_page, kind, seed, w=PW + 10, h=PH + 10), -PW / 2, -PH / 2, a); c.restore()


def _desk(c, tone="warm"):
    vgrad(c, ((0, "#0b0806"), (1, "#2a1a10")) if tone == "warm" else ((0, "#080b10"), (1, "#1a222a"))); r = np.random.default_rng(6)
    for y in range(0, H, 90): line(c, [(0, y), (W, y + 6)], "#050302", 4, .5); [line(c, smooth([(x, y + q), (x + 180, y + q + 5), (x + 400, y + q - 3)]), "#5a3c24" if tone == "warm" else "#3a4a58", 2, .18) for x, q in zip(r.uniform(-100, W, 9), r.uniform(10, 80, 9))]


def book(c, x, y, s, L1, L2, a=1.):
    """펼친 책. L1, L2 는 (종류, 번호)"""
    c.save(); c.translate(x, y); c.scale(s, s); rect(c, -PW - 26, -PH / 2 - 10, 2 * PW + 52, PH + 44, "#000000", .7, 10, 34); rect(c, -PW - 18, -PH / 2 - 12, 2 * PW + 36, PH + 30, "#5a4326", 1, 8)
    for i in range(4): rect(c, -PW - 10 + i * 3, -PH / 2 + 10 - i * 2, 2 * PW + 20 - i * 6, PH, ("#a68c5c", "#bda26e")[i % 2], 1, 4)
    page(c, -PW / 2, 0, *L1, a=a); page(c, PW / 2, 0, *L2, a=a); p = skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(-120, 0), skia.Point(120, 0)], [rgb("#1a0f06", q).toColor() for q in (0, .62, 0)])); c.drawRect(skia.Rect(-120, -PH / 2, 120, PH / 2), p); c.restore()


def candle(c, x, y, t, s=1., a=1.):
    rect(c, x - 17 * s, y - 130 * s, 34 * s, 130 * s, "#cdbb8c", 1, 5); rect(c, x - 44 * s, y - 6, 88 * s, 16 * s, "#3a2a18", 1, 6); line(c, [(x, y - 130 * s), (x, y - 146 * s)], "#1a1008", 3)
    if a > 0: f = 1 + .08 * sin(t * 9) + .05 * sin(t * 23); glow(c, x, y - 165 * s, 420 * s * f, AMBER, .75 * a); shape(c, smooth([(x, y - 212 * s * f), (x + 13 * s, y - 166 * s), (x, y - 144 * s), (x - 13 * s, y - 166 * s)], True, 6), "#ffe9b0", a)


def lens(c, x, y, r, draw):
    """돋보기 안에 draw 를 그린다"""
    line(c, [(x + r * .72, y + r * .72), (x + r * 1.5, y + r * 1.5)], "#2a1a0e", 34); line(c, [(x + r * .78, y + r * .78), (x + r * 1.45, y + r * 1.45)], "#7a5632", 8, .7)
    c.save(); q = skia.Path(); q.addCircle(x, y, r); c.clipPath(q, True); rect(c, x - r, y - r, 2 * r, 2 * r, SKIN); draw(); glow(c, x - r * .4, y - r * .5, r * .9, "#ffffff", .22); c.restore(); c.drawCircle(x, y, r, stroke("#8a6a3c", 20)); c.drawCircle(x, y, r + 8, stroke("#2a1a0e", 5)); c.drawArc(skia.Rect(x - r, y - r, x + r, y + r), 200, 70, False, stroke("#f0dcae", 6, .8))


def shelves(c, col="#1c130b", rim="#6b4c2c", seed=3, y0=100, rows=4, x0=0, x1=W):
    r = np.random.default_rng(seed); rect(c, x0, y0 - 20, x1 - x0, rows * 190 + 30, col)
    for j in range(rows):
        y = y0 + 180 + j * 190; x = x0 + 12
        while x < x1 - 50:
            w, h = r.uniform(22, 52), r.uniform(110, 158)
            if r.random() > .08: rect(c, x, y - h, w, h, mix(("#4a2c1c", "#2e3a30", "#5a4426", "#3a2430", "#6a5a3a")[r.integers(5)], col, .35), 1, 3); line(c, [(x + 5, y - h * .8), (x + w - 5, y - h * .8)], "#b08d52", 3, .5); line(c, [(x + 3, y - h), (x + 3, y)], rim, 2, .5)
            x += w + 3
        rect(c, x0, y, x1 - x0, 14, rim, .8)


def _library(c): vgrad(c, ((0, "#0a0705"), (1, "#22160c"))); shelves(c); rect(c, 0, 870, W, 220, "#140c06"); rect(c, 820, 130, 280, 560, "#90a8a8"); glow(c, 960, 400, 620, "#dfe8d8", .55); [line(c, [(820 + i * 93, 130), (820 + i * 93, 690)], "#140c06", 9) for i in range(4)]; [line(c, [(820, 130 + i * 140), (1100, 130 + i * 140)], "#140c06", 9) for i in range(5)]; rect(c, 0, 690, W, 12, "#140c06", 0)


def coins(c, x, y, n, t, seed=2):
    r = np.random.default_rng(seed)
    for i in range(n):
        row = int((math.sqrt(8 * i + 1) - 1) / 2)
        u, v = x + r.uniform(-1, 1) * (330 - (i / n) * 250), y - (i / n) * 210 + r.uniform(-10, 10); k = ease(t * 1.4 - i * .012)
        if k > 0: v -= 260 * (1 - k); c.drawOval(skia.Rect.MakeXYWH(u - 30, v - 13, 60, 26), fill("#8a6420", k)); c.drawOval(skia.Rect.MakeXYWH(u - 30, v - 18, 60, 26), fill(GOLD if i % 3 else "#d0a040", k)); c.drawOval(skia.Rect.MakeXYWH(u - 21, v - 14, 42, 18), stroke("#8a6420", 2, .8 * k))


def dark(c, col="#e2a24a", x=960, y=480, a=.3): c.clear(rgb("#070605").toColor()); glow(c, x, y, 950, col, a)


# ---------------------------------------------------------------- 장면
def s_open(c, t, L):
    c.save(); zoom(c, 1.1 + .01 * t); put(c, layer(_desk)); k = ease((t - 1.4) / 1.6); book(c, 960, 560, .86, ("plant", 3), ("star", 2)) if k > .5 else None
    if k < 1:
        w = 620 * abs(1 - 2 * k) if k < .5 else 620 * (1 - k) * 2 * 0
        if k < .5: rect(c, 960 - w / 2 + 12, 190, w, 780, "#000000", .7, 10, 30); rect(c, 960 - w / 2, 170, w, 780, "#b79d6b", 1, 8); rect(c, 960 - w / 2, 170, 34, 780, "#8a7146", 1, 8); [line(c, [(960 - w / 2 + 34, 170 + i * 260 + 120), (960 + w / 2, 170 + i * 260 + 130)], "#7a6238", 3, .25) for i in range(3)]
    candle(c, 210, 900, t, 1.3); c.restore(); stamp(c, "MS 408", "Yale University", t - .6, 1 - L.q(1, .6))
    if L.s(1) > 0: s = L.s(1); group_alpha(c, ease(L.q(1, .8))); put(c, layer(_desk)); [page(c, 380 + i * 580, 540, q, i + 4, .8, ease((s - i * .7) / .6), (-5, 2, 5)[i]) for i, q in enumerate(("plant", "star", "bath"))]; candle(c, 90, 940, t); c.restore()
    if L.s(2) > 0: s = L.s(2); group_alpha(c, ease(L.q(2, .8))); c.save(); zoom(c, 1.5, 960, 420 + 26 * s); put(c, layer(_desk)); book(c, 960, 560, .86, ("text", 5), ("text", 8)); c.restore(); glow(c, 960, 500, 900, AMBER, .22); c.restore()
    if L.s(3) > 0:
        s = L.s(3); group_alpha(c, ease(L.q(3, .8))); c.save(); zoom(c, 1.25); put(c, layer(_desk)); book(c, 960, 560, .86, ("text", 5), ("text", 8)); c.restore(); shut(c, .35); x, y = 700 + 420 * ease(s / 4.5), 500 + 40 * sin(s); lens(c, x, y, 230, lambda: script(c, 380 - (x - 700) * .6, 330, 1500, 5, 62, 12)); c.restore()
    if L.s(4) > -.4: s = max(0, L.s(4)); group_alpha(c, ease((L.s(4) + .4) / .5)); dark(c, "#a8332a", a=.5); [glyph(c, g, 960 + (i - 2) * 250 - 90, 430, 220, "#ff8a6a", ease(s * 1.5 - i * .25), 22) for i, g in enumerate((2, 0, 9, 7, 3))]; c.restore()


def s_title(c, t, L):
    c.clear(rgb("#050403").toColor()); glow(c, 960, 520, 1000, "#6b4420", .35); r = np.random.default_rng(3)
    for i in range(70): glyph(c, i, r.uniform(0, W), (r.uniform(0, H) - t * r.uniform(8, 26)) % H, r.uniform(20, 64), "#b08a52", .16)
    shut(c, .15); k, a = ease(L.q(0, 1.4)), ease(L.q(1, 1.2))
    text(c, "STRANGE ON RECORD", 960, 480, 104, BONE, k, "c", 24, 20 - 10 * k); line(c, [(960 - 330 * k, 540), (960 + 330 * k, 540)], BLOOD, 3); text(c, "CASE FOUR", 960, 612, 34, AMBER, k, "c", 10, 8); text(c, "The Voynich Manuscript", 960, 704, 70, BONE, a, "c", 18, 3)


VI = (11, 44, 62)
def s_buy(c, t, L):
    put(c, layer(_map, *VI)); x, y = P2(VI, (12.5, 41.9)); pin(c, x, y, t, k=ease(t)); text(c, "Rome", x + 34, y + 12, 44, BONE, 1, "l", 10); text(c, "ITALY", *P2(VI, (11.2, 43.9)), 46, AMBER, .9, "c", 10, 8); stamp(c, "1912", "Italy", t - .4, 1 - L.q(1, .6)); note(c, "Wilfrid Voynich", 480, 330, ease((t - 2.2) / 1) * (1 - L.q(1, .5)), 78, sub="Rare book dealer")
    if L.s(1) > 0: s = L.s(1); group_alpha(c, ease(L.q(1, .8))); c.save(); zoom(c, 1.03 + .008 * s, 960, 500); put(c, layer(_library)); person(c, lerp(480, 640, ease(s / 5)), 1010, 620, "man", rim="#dfe8d8"); c.restore(); c.restore()
    if L.s(2) > 0:
        s = L.s(2); group_alpha(c, ease(L.q(2, .8))); put(c, layer(_desk)); glow(c, 960, 480, 900, AMBER, .35); r = np.random.default_rng(8)
        for i in range(9): x = 250 + i * 178; a = 1 - .75 * ease(s / 1.6) * (i != 4); rect(c, x - 74, 330 + r.uniform(-40, 40) * (i != 4), 148, 470, ("#4a2c1c", "#2e3a30", "#5a4426", "#3a2430")[i % 4] if i != 4 else "#c9b07a", a, 8); rect(c, x - 74, 430, 148, 6, "#c9a45c", .7 * a) if i != 4 else None
        note(c, "No title. No author.", 960, 260, ease((s - 2) / 1), 78); c.restore()
    if L.s(3) > 0: s = L.s(3); group_alpha(c, ease(L.q(3, .8))); c.clear(rgb(SKIN).toColor()); c.save(); zoom(c, 1.02 + .01 * s); script(c, 120, 190, 1680, 5, 76, 21, k=clamp(.15 + s / 3.4)); c.restore(); glow(c, 960, 540, 1100, "#ffe7b0", .2); c.restore()
    if L.s(4) > 0: s = L.s(4); group_alpha(c, ease(L.q(4, .8))); c.save(); zoom(c, 1.04); put(c, layer(_desk)); book(c, 1230, 560, .62, ("plant", 7), ("text", 3)); candle(c, 200, 920, t, 1.2); c.restore(); shut(c, .2); note(c, "The Voynich", 440, 430, L.q(4, 1), 92); note(c, "Manuscript", 440, 530, L.q(4, 1.3), 92); c.restore()


def s_plants(c, t, L):
    c.save(); zoom(c, 1.05 + .006 * t); put(c, layer(_desk)); book(c, 960, 560, .86, ("plant", 9), ("plant", 4)); candle(c, 120, 960, t); c.restore()
    if L.s(1) > 0: s = L.s(1); group_alpha(c, ease(L.q(1, .8))); c.clear(rgb("#cdb888").toColor()); [plant(c, 380 + i * 580, 530, 1.08, i + 6, clamp((s - i * .6) / 3)) for i in range(3)]; c.restore()
    if L.s(2) > 0:
        s = L.s(2); m = L.d(2); h = int(clamp((s - 1.4) / (m - 2.6) * 3, 0, 2.99)) if s > 1.6 else -1; group_alpha(c, ease(L.q(2, .7))); c.clear(rgb("#cdb888").toColor()); plant(c, 760, 560, 1.34, 11, 1, h)
        for i, (q, y) in enumerate((("roots of one?", 880), ("leaves of another?", 560), ("flowers of a third?", 260))):
            if h >= i: line(c, [(1010, y - 14), (1130, y - 14)], "#8a2a1c", 5); text(c, q, 1150, y, 56, "#5a1c12", 1, "l")
        c.restore()
    if L.s(3) > -.4:
        s = max(0, L.s(3)); group_alpha(c, ease((L.s(3) + .4) / .5)); dark(c, "#a8332a", a=.4)
        for i in range(8): c.save(); c.translate(250 + (i % 4) * 474, 340 + (i // 4) * 400); c.scale(.56, .56); rect(c, -210, -330, 420, 660, SKIN, .92, 6); plant(c, 0, 10, .92, i + 20); rect(c, -210, -330, 420, 660, "#1a0c08", .55 * ease(s * 1.4 - i * .16), 6); c.restore(); text(c, "?", 250 + (i % 4) * 474, 410 + (i // 4) * 400, 220, "#ff8a6a", ease(s * 1.4 - i * .16), "c", 12)
        c.restore()


def s_stars(c, t, L):
    c.clear(rgb("#cdb888").toColor()); wheel(c, 960, 540, 390, t * 5); [star(c, x, y, q, a=.9) for x, y, q in np.random.default_rng(5).uniform((60, 150, 12), (480, 930, 34), (14, 3))]; [star(c, x, y, q, "#3d5f94", a=.9) for x, y, q in np.random.default_rng(7).uniform((1440, 150, 12), (1860, 930, 34), (14, 3))]
    if L.s(1) > 0: group_alpha(c, ease(L.q(1, .8))); c.clear(rgb("#cdb888").toColor()); c.save(); zoom(c, 1.05); wheel(c, 960, 540, 400, -L.s(1) * 6, True); c.restore(); [script(c, x, 200, 330, 9, 30, 30 + x, a=.8) for x in (90, 1500)]; c.restore()
    if L.s(2) > 0:
        group_alpha(c, ease(L.q(2, .8))); c.clear(rgb("#cdb888").toColor())
        for q in ([(420, 420), (330, 560), (560, 690), (900, 740)], [(1480, 420), (1600, 570), (1360, 690), (1020, 740)], [(520, 330), (760, 240), (1160, 240), (1400, 330)]): line(c, smooth(q), INKB, 44); line(c, smooth(q), "#7f9fa6", 36); q = smooth(q, n=30); [c.drawCircle(*q[(int(t * 22) + j * 18) % len(q)], 7, fill("#dfeee8", .8)) for j in range(5)]
        pool(c, 440, 400, 250, 110, 3, t, 1.7); pool(c, 1470, 400, 250, 110, 3, t + 1, 1.7); pool(c, 960, 780, 420, 140, 5, t + 2, 1.9); c.restore()
    if L.s(3) > 0: s = L.s(3); z = ease((s - L.d(3) * .4) / 1.6); group_alpha(c, ease(L.q(3, .8))); c.clear(rgb("#17100a").toColor()); c.save(); w = lerp(.15, 1, ease(s / 1.8)); c.translate(960, 540); c.scale(1 + 2.1 * z, 1 + 2.1 * z); c.translate(-960 - 400 * z, -540 + 268 * z); c.translate(960, 0); c.scale(w, 1); put(c, layer(_rose, 1340, 850, w=1350, h=860), -670, 115); [line(c, [(x, 120), (x, 960)], "#7d5c2c", 4, .35) for x in (-223, 223)]; c.restore(); c.restore()
    if L.s(4) > 0: group_alpha(c, ease(L.q(4, .8))); c.clear(rgb("#17100a").toColor()); put(c, layer(_rose, 1340, 850, w=1350, h=860), 290, 115); shut(c, .5); tag(c, "SPECULATIVE"); note(c, "A map?", 960, 560, L.q(4, 1), 170); c.restore()


def s_script(c, t, L):
    c.clear(rgb(SKIN).toColor()); script(c, 130, 200, 1660, 6, 62, 33, k=clamp(t / (L.d(0) + .5))); glow(c, 960, 500, 1100, "#ffe7b0", .18)
    if L.s(1) > 0:
        s = L.s(1); group_alpha(c, ease(L.q(1, .7))); dark(c, a=.25)
        for i in range(24): x, y = 290 + (i % 8) * 170, 300 + (i // 8) * 190; k = ease(s * 2 - i * .11); rect(c, x, y - 44, 142, 164, SKIN, k, 8); (c.save(), c.translate(x + 71, y + 30), c.scale(-1 if i > 15 else 1, 1), glyph(c, i, -25, -24, 66, a=k), c.restore())
        note(c, "20 to 30 basic signs", 960, 210, L.q(1, 1.2), 64); c.restore()
    if L.s(2) > 0:
        s = L.s(2); group_alpha(c, ease(L.q(2, .7))); dark(c, a=.25)
        for i, (q, g) in enumerate((("a", 0), ("o", 5), ("c", 8))): k = ease(s * 1.6 - i * .3); x = 330 + i * 240; text(c, q, x, 430, 170, BONE, k); glyph(c, g, x - 45, 570, 130, AMBER, k, 13)
        text(c, "Latin", 130, 410, 36, PALE_, 1, "l"); text(c, "Voynich", 130, 650, 36, AMBER, 1, "l"); k = ease((s - L.d(2) * .45) / .8); line(c, [(1010, 250), (1010, 800)], BONE, 2, .4); [glyph(c, g, 1120 + (i % 3) * 230, 360 + (i // 3) * 250, 130, RED, k, 13) for i, g in enumerate((7, 2, 14, 10, 13, 12))]; text(c, "No known match", 1420, 870, 50, RED, k); c.restore()
    if L.s(3) > 0: s = L.s(3); group_alpha(c, ease(L.q(3, .7))); c.clear(rgb("#0a0705").toColor()); script(c, 30, 130, 1880, 15, 30, 44, "#b08a52", .4, clamp(s / 3)); glow(c, 960, 540, 700, "#000000", .85, skia.BlendMode.kSrcOver); text(c, f"{int(30000 * ease(s / 2.4)):,}+", 960, 570, 230, BONE, 1, "c", 24); note(c, "words, and no key", 960, 690, ease((s - 2.2) / 1), 66); c.restore()
PALE_ = "#a9c6b4"


def _prague(c):
    vgrad(c, ((0, "#0b1420"), (.55, "#3c4a56"), (.72, "#a87c52"), (1, "#14100c"))); r = np.random.default_rng(4)
    for x in range(-20, W, 92): h = r.uniform(110, 230); shape(c, [(x, 860), (x, 860 - h), (x + 48, 800 - h), (x + 96, 860 - h), (x + 96, 860)], mix("#0c0d10", "#2a2a2e", r.random() * .5)); [rect(c, x + 22 + 34 * j, 880 - h, 12, 20, AMBER, .8) for j in range(2) if r.random() > .5]
    for x, h in ((420, 430), (470, 430), (1180, 520), (1240, 560), (1300, 520), (1660, 380)): rect(c, x - 20, 860 - h, 40, h, "#08090c"); shape(c, [(x - 26, 862 - h), (x, 730 - h), (x + 26, 862 - h)], "#08090c"); line(c, [(x + 20, 860 - h), (x + 20, 800)], "#c79a62", 3, .5)
    rect(c, 1120, 620, 260, 240, "#08090c"); rect(c, 0, 850, W, 240, "#0a0b0d")


def letterpage(c, x, y, s, k=1., seed=2, head=None):
    """필기체로 쓴 편지"""
    c.save(); c.translate(x, y); c.rotate(-2); c.scale(s, s); rect(c, -300, -380, 620, 780, "#000000", .6, 4, 24); rect(c, -310, -390, 620, 780, "#dccdA4".lower(), 1, 4); line(c, [(-310, 0), (310, 4)], "#a08a5c", 3, .5); r = np.random.default_rng(seed)
    for j in range(13):
        if j / 13 > k: break
        y0 = -290 + j * 46; x1 = lerp(-250, 250 if j % 5 < 4 else 60, clamp(k * 13 - j)); q = np.arange(-250, x1, 2.5); line(c, [(u, y0 + 11 * sin(u * .33 + j) * (.5 + .5 * sin(u * .071 + j * 2)) + 4 * sin(u * .9)) for u in q], "#3a2a1c", 2.6, .85) if len(q) > 1 else None
    if head: text(c, head, -250, -330, 30, "#3a2a1c", 1, "l")
    c.restore()


def seal(c, x, y, r=46): c.drawPath(poly(smooth([(x + (r + 7 * sin(i * 2.3)) * cos(TAU * i / 12), y + (r + 7 * sin(i * 2.3)) * sin(TAU * i / 12)) for i in range(12)], True, 5)), fill("#8a1f18")); c.drawCircle(x, y, r * .66, stroke("#c9584a", 4, .8)); star(c, x, y, r * .4, "#c9584a")


def friar(c, x, y, h, rim=AMBER):
    c.save(); c.translate(x, y); c.scale(h / 400, h / 400); q = smooth([(-110, 0), (-84, -160), (-72, -270), (-52, -350), (0, -410), (52, -350), (72, -270), (84, -160), (110, 0)], n=7); shape(c, q, "#0a0705"); line(c, q[len(q) // 2:], rim, 4, .8); c.drawOval(skia.Rect(-26, -368, 30, -292), fill("#000000")); line(c, [(-70, -170), (70, -165)], "#b09a68", 7, .8); line(c, [(30, -166), (38, -60)], "#b09a68", 5, .7); c.restore()


VR = (13.5, 46, 52)
def s_letter(c, t, L):
    put(c, layer(_desk)); glow(c, 700, 480, 900, AMBER, .3); page(c, 560, 560, "star", 6, .84, 1, -4); k = ease((t - .6) / 1.6); letterpage(c, lerp(560, 1250, k), lerp(560, 540, k), 1.02, 1); candle(c, 1760, 940, t, 1.2)
    if L.s(1) > 0: s = L.s(1); group_alpha(c, ease(L.q(1, .8))); c.save(); zoom(c, 1.02 + .006 * s); put(c, layer(_prague)); c.restore(); note(c, "Johannes Marcus Marci", 960, 260, L.q(1, 1.3), 78, sub="Doctor in Prague, 1660s"); c.restore()
    if L.s(2) > 0:
        group_alpha(c, ease(L.q(2, .8))); put(c, layer(_map, *VR)); A, B = P2(VR, (14.4, 50.1)), P2(VR, (12.5, 41.9)); q = route(c, VR, ((14.4, 50.1), (11.5, 47), (11.2, 44), (12.5, 41.9)), ease((L.s(2) - .5) / 3.4)); c.drawCircle(*A, 10, fill(AMBER)); rect(c, q[0] - 26, q[1] - 34, 52, 64, "#c9b07a", 1, 4); rect(c, q[0] - 26, q[1] - 34, 10, 64, "#8a7146"); text(c, "Prague", A[0] + 40, A[1] + 12, 46, BONE, 1, "l", 10); text(c, "Rome", B[0] + 44, B[1] + 14, 46, BONE, 1, "l", 10); note(c, "Athanasius Kircher", 480, 420, L.q(2, 1.4), 70, sub="Scholar in Rome"); c.restore()
    if L.s(3) > 0: s = L.s(3); group_alpha(c, ease(L.q(3, .8))); dark(c, "#e2a24a", 960, 700, .5); coins(c, 960, 930, 150, s / 1.6); note(c, "600 gold coins?", 960, 330, L.q(3, 1.4), 110, GOLD, sub="Emperor Rudolf II"); tag(c, "SECONDHAND"); c.restore()
    if L.s(4) > 0: s = L.s(4); group_alpha(c, ease(L.q(4, .8))); put(c, layer(_library)); shut(c, .5); friar(c, 640, 1010, 700); candle(c, 1000, 960, t, 1.1); note(c, "Roger Bacon?", 1380, 430, L.q(4, 1.2), 96, sub="English friar, 1200s"); tag(c, "SECONDHAND"); c.restore()


def flask(c, x, y, s, col, t, kind=0):
    c.save(); c.translate(x, y); c.scale(s, s); q = smooth([(-16, -190), (-16, -110), (-70, -40), (-60, 0), (60, 0), (70, -40), (16, -110), (16, -190)], n=5) if kind == 0 else np.array([(-26, -170), (-26, 0), (26, 0), (26, -170)]); shape(c, q, "#a9c6c4", .16); c.save(); c.clipPath(poly(q), True); rect(c, -90, -62 - 40 * kind, 180, 110, col, .85); [c.drawCircle(-40 + 27 * i, -10 - (t * 30 + i * 23) % 60, 5, fill("#ffffff", .35)) for i in range(4)]; c.restore(); line(c, q, "#cfe3dc", 4, .7); glow(c, 0, -40, 130, col, .4); c.restore()


def _sphinx(c):
    vgrad(c, ((0, "#170f12"), (.5, "#6a3a24"), (.72, "#d08a4a"), (1, "#2a1810"))); glow(c, 1400, 640, 500, "#ffd08a", .6); shape(c, [(1150, 800), (1480, 360), (1810, 800)], "#3a2216"); shape(c, [(1480, 360), (1810, 800), (1560, 800)], "#24140c"); shape(c, [(1, 800), (180, 560), (390, 800)], "#3a2216")
    shape(c, smooth([(330, 830), (350, 700), (420, 640), (760, 620), (900, 600), (960, 660), (1010, 760), (1290, 770), (1310, 830)], n=8), "#160c08"); shape(c, smooth([(850, 690), (790, 620), (830, 440), (900, 385), (980, 385), (1050, 440), (1085, 620), (1030, 690)], n=8), "#160c08"); shape(c, smooth([(880, 620), (885, 470), (940, 440), (995, 470), (1000, 560), (950, 625)], True, 6), "#3a2216"); line(c, [(912, 510), (932, 510)], "#0a0604", 6); line(c, [(958, 510), (980, 510)], "#0a0604", 6); line(c, [(928, 585), (966, 585)], "#0a0604", 5); shape(c, [(0, 800), (W, 820), (W, H), (0, H)], "#1a0f0a")


def s_baresch(c, t, L):
    put(c, layer(_desk)); glow(c, 900, 480, 900, AMBER, .3); letterpage(c, 960, 560, 1.05, 1, 7); candle(c, 380, 940, t, 1.3); note(c, "The older letter", 1560, 360, ease((t - 1) / 1) * (1 - L.q(1, .5)), 62)
    if L.s(1) > 0: group_alpha(c, ease(L.q(1, .8))); put(c, layer(_library)); shut(c, .6); rect(c, 0, 850, W, 240, "#1a100a"); [flask(c, 900 + i * 215, 850, 1.3 + .2 * (i % 2), q, t + i, i % 2) for i, q in enumerate(("#5fae7a", "#c9584a", "#d9a53c", "#5a86c0"))]; person(c, 520, 1020, 640, "man", rim=AMBER, arm=.3); candle(c, 760, 850, t); note(c, "Georg Baresch", 1230, 350, L.q(1, 1), 88, sub="Alchemist in Prague"); c.restore()
    if L.s(2) > 0: s = L.s(2); group_alpha(c, ease(L.q(2, .8))); put(c, layer(_desk)); glow(c, 700, 500, 900, AMBER, .35); k = clamp(s / 3.6); letterpage(c, 720, 560, 1.05, k, 9); candle(c, 180, 940, t, 1.2); note(c, "1639", 1450, 420, L.q(2, 1), 170, sub="A letter to Kircher"); c.restore()
    if L.s(3) > 0: group_alpha(c, ease(L.q(3, .9))); c.save(); zoom(c, 1.03 + .01 * L.s(3), 960, 560); put(c, layer(_sphinx)); c.restore(); note(c, "“A riddle of the Sphinx”", 960, 260, L.q(3, 1.3), 84); c.restore()
    if L.s(4) > 0: s = L.s(4); group_alpha(c, ease(L.q(4, .8))); dark(c, "#5fae7a", 960, 600, .3); plant(c, 640, 560, 1.1, 17, clamp(s / 2.4)); flask(c, 1310, 820, 2.2, "#5fae7a", t); note(c, "Medicine?", 1310, 300, L.q(4, 1.2), 90); tag(c, "HIS GUESS"); c.restore()
    if L.s(5) > -.4: s = max(0, L.s(5)); group_alpha(c, ease((L.s(5) + .4) / .5)); k = 1 - ease((s - 1.6) / .5); put(c, layer(_desk)); shut(c, .25 + .5 * (1 - k)); book(c, 860, 600, .6, ("text", 5), ("plant", 9), 1); shut(c, .5 * (1 - k)); candle(c, 1560, 880, t, 1.5, k); [line(c, smooth([(1560 + 9 * sin(j * 1.3 + t * 2), 660 - j * 46) for j in range(6)]), "#8a8a86", 10, .2, 6) for _ in (0,) if k < .5]; c.restore()


def _hall(c): vgrad(c, ((0, "#120d09"), (1, "#2a1c10"))); rect(c, 330, 170, 1260, 560, "#3a2818"); rect(c, 356, 194, 1208, 512, "#1c2b26"); rect(c, 0, 850, W, 240, "#0d0805")


def micro(c, x, y, s, k, crack=False):
    """큰 글자 하나의 획. 안에 든 작은 획이거나 잉크가 갈라진 금"""
    glyph(c, 2, x - s * .35, y - s * .3, s, "#4a3018", 1, s * .2); r = np.random.default_rng(4)
    for i in range(46):
        q = GL[2][0] if i % 2 else GL[2][1]; q = smooth(q, n=8); u, v = q[r.integers(len(q))]; X, Y = x - s * .35 + u * s + r.uniform(-.07, .07) * s, y - s * .3 + v * s + r.uniform(-.05, .05) * s
        if i < 46 * k: line(c, [(X, Y), (X + r.uniform(-14, 14), Y + r.uniform(4, 16)), (X + r.uniform(-18, 18), Y + r.uniform(14, 30))], SKIN if crack else "#f0c050", 4 if crack else 3.4, .9)


def s_newbold(c, t, L):
    c.save(); zoom(c, 1.02 + .004 * t); put(c, layer(_hall)); [glyph(c, i * 3, 440 + i * 190, 340, 90, "#d8e0d0", ease(t - .5 - i * .2), 9) for i in range(6)]; text(c, "SOLVED", 960, 640, 120, "#e8ede0", ease((t - 2) / .6)); person(c, 300, 1000, 560, "man", rim="#d8e0d0", arm=.4); [c.drawCircle(520 + i * 118, 985 + 14 * (i % 2), 46, fill("#060403")) for i in range(12)]; c.restore(); stamp(c, "1921", "Philadelphia", t - .4, 1 - L.q(1, .6))
    if L.s(1) > 0: s = L.s(1); group_alpha(c, ease(L.q(1, .8))); c.save(); zoom(c, 1.2); put(c, layer(_desk)); page(c, 960, 560, "text", 5, 1.1); c.restore(); shut(c, .3); lens(c, 960, 500, 310, lambda: micro(c, 960, 480, 330, clamp((s - 1) / 3))); note(c, "William Newbold", 262, 360, L.q(1, 1), 52); note(c, "Hidden strokes?", 1660, 360, ease((s - 2) / 1), 52, GOLD); c.restore()
    if L.s(2) > 0: s = L.s(2); group_alpha(c, ease(L.q(2, .8))); put(c, layer(_library)); shut(c, .55); friar(c, 560, 1010, 620); glow(c, 1200, 520, 600, GOLD, .35); letterpage(c, 1220, 560, .92, clamp(s / 3), 12); note(c, "Bacon’s lost notes?", 540, 250, L.q(2, 1.2), 62); tag(c, "NEWBOLD'S CLAIM"); c.restore()
    if L.s(3) > 0: s = L.s(3); group_alpha(c, ease(L.q(3, .8))); put(c, layer(_desk, "cool")); glow(c, 1000, 480, 800, "#cfe0ea", .35); page(c, 960, 620, "text", 5, 1.05); x = lerp(1500, 1000, ease(s / 3)); lens(c, x, 500, 190, lambda: glyph(c, 2, x - 60, 440, 170, w=34)); note(c, "1931", 340, 420, L.q(3, 1), 150); c.restore()
    if L.s(4) > -.4: s = max(0, L.s(4)); group_alpha(c, ease((L.s(4) + .4) / .5)); c.save(); zoom(c, 1 + .03 * s); c.clear(rgb(SKIN).toColor()); micro(c, 900, 470, 620, clamp(s / 1.8), True); c.restore(); text(c, "Cracks", 1500, 560, 130, "#8a1f18", ease((s - 1.2) / .6)); c.restore()


def _office(c):
    vgrad(c, ((0, "#0a0f14"), (1, "#1a2026"))); rect(c, 1180, 150, 560, 420, "#22303a"); [line(c, [(1180, 150 + i * 30), (1740, 150 + i * 30)], "#0c1218", 9) for i in range(15)]; rect(c, 160, 190, 660, 380, "#c9b98c", .9); r = np.random.default_rng(3)
    for i in range(11): rect(c, 190 + (i % 4) * 155, 215 + (i // 4) * 115, 120, 92, "#e9dfc8", .9); [line(c, [(200 + (i % 4) * 155, 235 + (i // 4) * 115 + j * 15), (r.uniform(240, 300) + (i % 4) * 155, 235 + (i // 4) * 115 + j * 15)], "#3a3a3a", 3, .6) for j in range(4)]
    rect(c, 0, 820, W, 260, "#1c130c"); rect(c, 0, 820, W, 8, "#6b4c2c")


def s_war(c, t, L):
    c.save(); zoom(c, 1.02 + .006 * t); put(c, layer(_office)); [person(c, 420 + i * 290, 1010, 430 + 20 * (i % 2), "woman" if i == 2 else "man", rim="#c9d6dc", side=1 if i % 2 else -1, a=ease(t * 1.2 - i * .2)) for i in range(5)]; c.restore()
    if L.s(1) > 0: s = L.s(1); group_alpha(c, ease(L.q(1, .8))); c.save(); zoom(c, 1.05 + .01 * s); put(c, layer(_office)); person(c, 620, 1060, 700, "man", rim="#f0c9a0"); lamp(c, 1000, 760, t, 1, 2.2); c.restore(); note(c, "William Friedman", 1370, 420, L.q(1, 1), 88, sub="U.S. Army codebreaker"); c.restore()
    if L.s(2) > 0:
        s = L.s(2); group_alpha(c, ease(L.q(2, .8))); dark(c, "#8a4ad0", 960, 520, .5); r = np.random.default_rng(int(s * 9)); m = "MESSAGE BROKEN"
        for i in range(14): ok = s > 1.6 + i * .16; q = m[i] if ok else chr(65 + r.integers(26)); text(c, q, 245 + i * 110, 560, 110, BONE if ok else "#b98af0", 1, "c", 12)
        note(c, "“Purple,” 1940", 960, 320, L.q(2, 1), 84, "#cfa8ff"); c.restore()
    if L.s(3) > 0: s = L.s(3); group_alpha(c, ease(L.q(3, .8))); put(c, layer(_office)); shut(c, .55); glow(c, 960, 520, 700, "#ffd9a0", .6); shape(c, [(860, 230), (1060, 230), (1130, 320), (790, 320)], "#2f5a44"); line(c, [(960, 118), (960, 230)], "#0a0a0a", 6); [person(c, x, 920, 400, "woman" if i == 1 else "man", rim="#ffd9a0", side=q) for i, (x, q) in enumerate(((380, 1), (620, 1), (1310, -1), (1560, -1)))]; rect(c, 300, 800, 1320, 220, "#20140b", 1, 10); rect(c, 300, 800, 1320, 8, "#b08a52"); page(c, 870, 800, "text", 3, .22, 1, -4); page(c, 1040, 800, "plant", 3, .22, 1, 5); note(c, "1944: after work", 960, 210, L.q(3, 1), 66); c.restore()
    if L.s(4) > 0: s = L.s(4); group_alpha(c, ease(L.q(4, .8))); put(c, layer(_office)); k = ease(s / 3); [person(c, x + (-1 if x < 960 else 1) * 900 * k, 960, 420, "man", rim="#c9d6dc", side=-1 if x < 960 else 1) for x in (480, 700, 1240, 1480)]; shut(c, .35 + .25 * k); glow(c, 960, 800, 420, AMBER, .5); rect(c, 790, 815, 340, 24, "#0a0705", .7, 8); book(c, 960, 770, .2, ("text", 2), ("star", 3)); c.restore()


def envelope(c, x, y, s, op=0., rise=0.):
    c.save(); c.translate(x, y); c.scale(s, s); rect(c, -320, -190, 660, 410, "#000000", .6, 6, 24)
    if op > .5: shape(c, [(-320, -200), (0, -200 - 210 * (op - .5) * 2), (320, -200)], "#a8936a")
    rect(c, -320, -200, 640, 400, "#9a855c", 1, 4)
    if rise: rect(c, -280, -180 - 250 * rise, 560, 340, "#f0e6ca", 1, 3); [line(c, [(-230, -130 - 250 * rise + j * 34), (230 - (j % 3) * 60, -130 - 250 * rise + j * 34)], "#3a3a3a", 4, .6) for j in range(6)]
    shape(c, [(-320, -200), (0, 50), (320, -200), (320, 200), (-320, 200)], "#c9b585"); line(c, [(-320, 200), (-20, 0)], "#8a744a", 3, .7); line(c, [(320, 200), (20, 0)], "#8a744a", 3, .7)
    if op <= .5: shape(c, [(-320, -200), (0, 60 - 260 * op * 2), (320, -200)], "#d9c69a"); line(c, [(-320, -200), (0, 60 - 260 * op * 2), (320, -200)], "#8a744a", 4, .8); seal(c, 0, 46 - 240 * op * 2, 50)
    c.restore()


def s_envelope(c, t, L):
    c.save(); zoom(c, 1.04 + .008 * t); put(c, layer(_library)); shut(c, .5); rect(c, 0, 860, W, 230, "#150d07"); person(c, 760, 1030, 620, "man", rim=AMBER); lamp(c, 1060, 770, t, 1, 2.4); book(c, 1440, 830, .26, ("text", 2), ("text", 3)); c.restore()
    if L.s(1) > 0:
        s = L.s(1); group_alpha(c, ease(L.q(1, .8))); dark(c, a=.3); m = "HISTHEORYHIDDENINPLAINSIGHT"; r = np.random.default_rng(2); p = r.permutation(27); k = ease((s - 1) / 2.4)
        for i, q in enumerate(m): a, b = (i % 9, i // 9), (p[i] % 9, p[i] // 9); x, y = lerp(a[0], b[0], k), lerp(a[1], b[1], k); rect(c, 400 + x * 140 - 52, 420 + y * 150 - 62, 104, 124, SKIN, 1, 6); text(c, q, 400 + x * 140, 445 + y * 150, 72, INKB)
        note(c, "1959", 960, 270, L.q(1, 1), 90); tag(c, "ILLUSTRATION"); c.restore()
    if L.s(2) > 0: s = L.s(2); group_alpha(c, ease(L.q(2, .8))); put(c, layer(_desk)); glow(c, 960, 480, 900, AMBER, .35); envelope(c, 960, 560, 1.15 - .1 * ease(s / .6)); c.restore()
    if L.s(3) > 0: s = L.s(3); group_alpha(c, ease(L.q(3, .8))); put(c, layer(_desk, "cool")); glow(c, 960, 480, 900, "#dfe8f0", .35); envelope(c, 960, 640, 1.05, ease((s - .8) / 1), ease((s - 1.8) / 1.4)); c.restore()
    if L.s(4) > 0:
        s = L.s(4); group_alpha(c, ease(L.q(4, .8))); dark(c, a=.35); note(c, "An invented language?", 960, 250, L.q(4, 1.2), 84)
        for i in range(6): k = ease(s * 1.2 - .6 - i * .25); x = 380 + i * 232; glyph(c, i * 3 + 1, x - 45, 450, 130, AMBER, k, 13); line(c, [(x, 640), (x, 720)], BONE, 4, .6 * k); c.drawCircle(x, 800, 52, stroke(PALE_, 4, k)); ("sun", "leaf", "star", "water", "eye", "moon"); (c.drawCircle(x, 800, 26, fill(GOLD, k)) if i == 0 else star(c, x, 800, 32, BONE, k) if i == 2 else c.drawOval(skia.Rect(x - 16, 772, x + 16, 828), fill(GRN, k)) if i == 1 else line(c, smooth([(x - 32, 800), (x - 12, 788), (x + 12, 812), (x + 32, 800)]), "#7fb0c0", 8, k) if i == 3 else (c.drawOval(skia.Rect(x - 32, 782, x + 32, 818), stroke(BONE, 4, k)), c.drawCircle(x, 800, 11, fill(BONE, k))) if i == 4 else (c.drawCircle(x, 800, 30, fill("#dfe8d8", k)), c.drawCircle(x + 14, 792, 26, fill("#15100a", k))))
        tag(c, "FRIEDMAN'S THEORY"); c.restore()
    if L.s(5) > -.4: s = max(0, L.s(5)); group_alpha(c, ease((L.s(5) + .4) / .5)); dark(c, "#a8332a", a=.35); k = clamp(s / 3); [glyph(c, i * 3 + 1, 380 + i * 232 - 45, 470, 130, "#ff8a6a", 1 - ease(k * 3 - i * .35), 13) for i in range(6)]; note(c, "Never proven", 960, 800, ease((s - 1) / 1), 90, RED); c.restore()


def _yale(c):
    vgrad(c, ((0, "#121c28"), (.6, "#5a6a74"), (1, "#1a1a1a"))); rect(c, 360, 330, 1200, 430, "#cfcabc"); r = np.random.default_rng(5)
    for j in range(5):
        for i in range(14): x, y = 366 + i * 85.3, 336 + j * 84; rect(c, x, y, 79, 78, "#e4dfd0"); shape(c, [(x + 10, y + 39), (x + 39, y + 10), (x + 69, y + 39), (x + 39, y + 68)], mix("#d08a3c", "#f0c884", r.random()))
    rect(c, 420, 760, 1080, 90, "#e2a860", .8); [rect(c, x, 760, 26, 90, "#2a2a2a") for x in (380, 1514)]; rect(c, 0, 850, W, 240, "#2a2c2e"); [line(c, [(960 + (x - 960) * .5, 850), (x, H)], "#4a4c4e", 3) for x in range(-400, 2400, 200)]


def s_sale(c, t, L):
    put(c, layer(_desk)); glow(c, 960, 500, 800, AMBER, .3); rect(c, 660, 250, 600, 700, "#000000", .6, 10, 30); rect(c, 680, 220, 560, 700, "#b79d6b", 1, 8); rect(c, 680, 220, 32, 700, "#8a7146", 1, 8); [line(c, [(730, 400 + i * 190), (1230, 410 + i * 170)], "#7a6238", 3, .3) for i in range(3)]; c.save(); c.translate(1160, 330); c.rotate(8 + 3 * sin(t * 1.6)); line(c, [(0, -60), (0, 20)], "#d9c69a", 4); rect(c, -110, 20, 220, 120, "#e9dfc8", 1, 8); text(c, "FOR SALE", 0, 96, 42, "#8a1f18"); c.restore()
    if L.s(1) > 0:
        s = L.s(1); group_alpha(c, ease(L.q(1, .8))); dark(c, a=.3)
        for i, (k, n) in enumerate((("man", "Wilfrid Voynich"), ("woman", "Ethel, his widow"), ("woman", "Anne Nill, her friend"))): a = ease(s * .9 - i * 1.1); x = 400 + i * 560; rect(c, x - 190, 250, 380, 480, "#6b4c2c", a, 6); rect(c, x - 166, 274, 332, 432, "#8a7a5c", a); c.save(); c.clipRect(skia.Rect(x - 166, 274, x + 166, 706)); person(c, x, 900, 560, k, rim="#e9dfc8", a=a); c.restore(); text(c, n, x, 800, 42, BONE, a)
        u = ease(s * .45 - .1); x = lerp(400, 1520, u); rect(c, x - 42, 850, 84, 100, "#c9b07a", 1, 4); rect(c, x - 42, 850, 14, 100, "#8a7146"); c.restore()
    if L.s(2) > 0: s = L.s(2); group_alpha(c, ease(L.q(2, .8))); dark(c, "#5fae7a", a=.3); text(c, f"${int(24500 * ease(s / 2.6)):,}", 960, 600, 250, BONE, 1, "c", 24); note(c, "New York, 1961", 960, 300, L.q(2, 1), 70); c.restore()
    if L.s(3) > 0: s = L.s(3); group_alpha(c, ease(L.q(3, .8))); vgrad(c, ((0, "#0e0b0a"), (1, "#2a1d14"))); glow(c, 960, 360, 600, "#ffd9a0", .5); rect(c, 850, 470, 220, 260, "#3a2414"); book(c, 960, 420, .2, ("plant", 2), ("text", 3)); [(rect(c, x, 810 + j * 70, 90, 120, "#14100d", 1, 8), rect(c, x, 810 + j * 70, 90, 8, "#8a6a42")) for j in range(2) for x in range(180 + 50 * j, 1700, 150)]; note(c, "No buyer", 960, 240, ease((s - 1.5) / 1), 90); c.restore()
    if L.s(4) > 0: s = L.s(4); group_alpha(c, ease(L.q(4, .8))); c.save(); zoom(c, 1.02 + .01 * s); put(c, layer(_yale)); c.restore(); note(c, "Yale University, 1969", 960, 250, L.q(4, 1.1), 82); c.restore()


def s_date(c, t, L):
    put(c, layer(_desk, "cool")); glow(c, 960, 480, 1000, "#dfe8f0", .3); page(c, 760, 560, "plant", 9, .9)
    for i in range(4): k = ease(t - 1 - i * .7); y = 250 + i * 190; x = lerp(1078, 1380, k); rect(c, 1070, y, 20, 90, "#14100c", 1 if k > 0 else 0); rect(c, x, y, 16, 90, "#e2d1a6", 1 if k > 0 else 0); c.drawCircle(x + 8, y + 45, 74, stroke("#a9c6d4", 3, k)); text(c, str(i + 1), x + 120, y + 62, 46, BONE, k, "l")
    stamp(c, "2009", "University of Arizona", t - .3, 1 - L.q(1, .5))
    if L.s(1) > 0: s = L.s(1); group_alpha(c, ease(L.q(1, .8))); c.clear(rgb("#0a1016").toColor()); glow(c, 960, 540, 800, "#5a86a0", .4); c.save(); c.translate(600, 540); [(c.save(), c.rotate(i * 60 + s * 30), c.drawOval(skia.Rect(-250, -90, 250, 90), stroke("#7fb0c0", 4, .7)), c.drawCircle(250 * cos(s * 2 + i), 90 * sin(s * 2 + i), 13, fill("#cfe8f0")), c.restore()) for i in range(3)]; [c.drawCircle(38 * cos(TAU * i / 9) * (i % 3 + 1) / 2, 38 * sin(TAU * i / 9) * (i % 3 + 1) / 2, 19, fill("#e2a24a" if i % 2 else "#a8442f")) for i in range(14)]; c.restore(); note(c, "Carbon dating", 1340, 480, L.q(1, 1), 92, sub="It tells the age of the skin"); c.restore()
    X = lambda y: 200 + (y - 1200) / 300 * 1520
    if L.s(2) > 0:
        s = L.s(2); group_alpha(c, ease(L.q(2, .7))); c.clear(rgb("#0c0a08").toColor()); k = ease(L.s(3) / 1.2) if L.s(3) > 0 else 0; line(c, [(200, 700), (1720, 700)], BONE, 4, .7)
        for y in range(1200, 1501, 50): line(c, [(X(y), 685), (X(y), 715)], BONE, 3, .7); text(c, str(y), X(y), 770, 34, PALE_)
        w = ease((s - .4) / 1); glow(c, X(1421), 640, 300, AMBER, .6 * w); rect(c, X(1404), 700 - 170 * w, X(1438) - X(1404), 170 * w, AMBER, .9); text(c, "1404–1438", X(1421), 470, 84, BONE, w, "c", 12)
        if k: rect(c, X(1214), 700 - 110 * k, X(1292) - X(1214), 110 * k, "#a3231d", .9); text(c, "Roger Bacon’s life", X(1253), 550, 46, RED, k, "c", 10); line(c, [(X(1292), 640), (lerp(X(1292), X(1404), k), 640)], RED, 5); text(c, "100+ years", X(1348), 615, 40, RED, k, "c", 10)
        c.restore()
    if L.s(4) > 0:
        s = L.s(4); group_alpha(c, ease(L.q(4, .8))); dark(c, a=.25); k = ease((s - L.d(4) * .45) / .7); c.save(); c.translate(200, 250); skin(c, 640, 480, 3); c.restore(); c.save(); c.translate(1080, 250); skin(c, 640, 480, 4); script(c, 60, 60, 520, 7, 28, 51); c.restore(); text(c, "The skin: 1404–1438", 520, 840, 52, GOLD); text(c, "The words: unknown", 1400, 840, 52, RED, k); shut(c, 0); c.restore()


def crt(c, t):
    vgrad(c, ((0, "#05080a"), (1, "#10181a"))); rect(c, 200, 140, 1520, 800, "#2a2c28", 1, 50); rect(c, 260, 190, 1400, 690, "#04140c", 1, 40); glow(c, 960, 530, 800, "#3aa86a", .28); [line(c, [(270, y), (1650, y)], "#000000", 2, .25) for y in range(196, 880, 8)]
LG = "#8af0b4"


def s_numbers(c, t, L):
    crt(c, t); [script(c, 330, 250 + 0 * i, 1250, 9, 32, 60, LG, .85, clamp(t / 3.2)) for i in (0,)]
    if L.s(1) > 0:
        s = L.s(1); two = ease(L.s(2) / 1.5) if L.s(2) > 0 else 0; group_alpha(c, ease(L.q(1, .7))); crt(c, t); line(c, [(360, 270), (360, 800), (1580, 800)], LG, 4, .8)
        for i in range(16): h = 480 / (i + 1) ** .8; k = ease(s * 1.2 - .3 - i * .09); rect(c, 385 + i * 73, 798 - h * k, 42, h * k, LG, .45)
        text(c, "how often each word is used", 1560, 300, 38, LG, .9, "r")
        if two > 0: q = [(406 + i * 73, 798 - 480 / (i + 1) ** .8 * (1 + .05 * sin(i * 2.1))) for i in range(16)]; line(c, q[:max(2, int(16 * two))], GOLD, 8); [c.drawCircle(*p, 11, fill(GOLD)) for p in q[:int(16 * two)]]; text(c, "the Voynich words", 1560, 370, 44, GOLD, two, "r")
        text(c, "real languages", 1560, 440, 38, LG, .7, "r"); c.restore()
    if L.s(3) > 0:
        s = L.s(3); group_alpha(c, ease(L.q(3, .7))); crt(c, t); r = np.random.default_rng(6)
        for i, n in enumerate(("plants", "stars", "baths", "text")):
            x = 340 + i * 320; c.drawRect(skia.Rect.MakeXYWH(x, 290, 290, 460), stroke(LG, 3, .6)); text(c, n, x + 145, 820, 42, LG)
            for j in range(42): a = ease(s * 1.3 - .4 - j * .04); g = r.random() < .72; c.drawCircle(x + 30 + (j % 7) * 38, 325 + (j // 7) * 76, 13, fill((GOLD, "#f0705c", "#7fb0f0", "#cfa8ff")[i if g else r.integers(4)], a))
        c.restore()
    if L.s(4) > -.4: s = max(0, L.s(4)); group_alpha(c, ease((L.s(4) + .4) / .5)); crt(c, t); text(c, "LANGUAGE:", 340, 480, 90, LG, 1, "l"); text(c, "UNKNOWN", 340, 660, 200, RED, ease((s - 1) / .3), "l", 0, 6); rect(c, 340, 730, 60, 14, LG, .9 if int(t * 2) % 2 else 0); c.restore()


def s_strange(c, t, L):
    c.clear(rgb(SKIN).toColor()); c.save(); zoom(c, 1.05 + .012 * t); script(c, 130, 200, 1660, 6, 62, 71, a=.85); c.restore(); glow(c, 960, 500, 1000, "#ffe7b0", .2)
    if L.s(1) > 0: s = L.s(1); group_alpha(c, ease(L.q(1, .7))); c.clear(rgb(SKIN).toColor()); script(c, 130, 190, 1660, 1, 62, 72, a=.3); script(c, 130, 790, 1660, 1, 62, 73, a=.3); [(rect(c, 210 + i * 510, 400, 470, 250, "#a3231d", .16 * ease(s - .5 - i * .6), 14), word(c, 14, 260 + i * 510, 460, 92, "#8a1f18" if s > .5 + i * .6 else INKB, ease(s * 1.4 - i * .8), 5)) for i in range(3)]; c.restore()
    if L.s(2) > 0:
        s = L.s(2); group_alpha(c, ease(L.q(2, .7))); dark(c, a=.25)
        for i, (n, g) in enumerate((("first", (2, 7, 4)), ("middle", (5, 8, 13)), ("last", (9, 10, 15)))):
            x = 400 + i * 560; rect(c, x - 200, 300, 400, 380, SKIN, .95, 12); text(c, n, x, 780, 60, AMBER); k = s * 1.2 - i * .4; j = int(max(0, k) / .9) % 3; glyph(c, g[j], x - 75, 400, 200, a=ease(k), w=20)
        c.restore()
    if L.s(3) > 0: s = L.s(3); group_alpha(c, ease(L.q(3, .7))); dark(c, "#5a86a0", a=.3); [glyph(c, (i % 12) * 5 + (i // 12) % 2, 200 + (i % 12) * 130, 200 + (i // 12) * 125, 62, "#cfe3dc", ease(s * 2 - (i % 12) * .1 - (i // 12) * .1), 6) for i in range(72)]; c.restore()


def quill(c, x, y, s, col="#e9dfc8", rot=0.): c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); shape(c, smooth([(6, -60), (60, -190), (150, -330), (170, -300), (130, -170), (50, -60)], True, 6), col); line(c, [(0, 0), (40, -110), (158, -318)], "#7a5a34", 5); c.restore()


HANDS = ("#3b2716", "#8a2a1c", "#2c5560", "#5f7f2c", "#6a3a7a")
def s_hands(c, t, L):
    put(c, layer(_office)); shut(c, .35); person(c, 640, 1050, 660, "man", rim="#c9d6dc"); note(c, "Prescott Currier", 1330, 430, L.q(0, 1.2), 88, sub="Codebreaker, 1976"); page(c, 1330, 760, "text", 3, .3, 1, 4)
    if L.s(1) > 0: s = L.s(1); group_alpha(c, ease(L.q(1, .8))); put(c, layer(_desk)); glow(c, 960, 480, 900, AMBER, .25); [(c.save(), c.translate(190 + i * 810, 190), skin(c, 730, 590, 5 + i), script(c, 60, 60, 610, 7 - i, 32 + 8 * i, 81 + i * 7, HANDS[i], 1, 1, 2.2), c.restore()) for i in range(2)]; text(c, "Style A", 555, 880, 64, BONE, 1, "c", 10); text(c, "Style B", 1365, 880, 64, RED, 1, "c", 10); c.restore()
    if L.s(2) > 0: s = L.s(2); group_alpha(c, ease(L.q(2, .8))); c.clear(rgb(SKIN).toColor()); [(script(c, 160, 270 + i * 290, 1600, 1, 96, 90 + i, HANDS[i], k=clamp(s / 3.2)), quill(c, 180 + 1560 * clamp(s / 3.2), 360 + i * 290 + 6 * sin(t * 14), .9, ("#fffbee", "#e0b0a0")[i])) for i in range(2)]; c.restore()
    if L.s(3) > 0:
        s = L.s(3); group_alpha(c, ease(L.q(3, .8))); c.clear(rgb("#cdb888").toColor())
        for i in range(5): k = ease(s * 1.1 - i * .45); y = 185 + i * 152; rect(c, 150, y - 14, 110, 110, HANDS[i], k, 55); text(c, str(i + 1), 205, y + 66, 64, BONE, k); script(c, 310, y + 10, 1400, 1, 52 + 4 * (i % 3), 100 + i * 3, HANDS[i], k, clamp(s * .5 - i * .2))
        c.restore()
    if L.s(4) > -.4: s = max(0, L.s(4)); group_alpha(c, ease((L.s(4) + .4) / .5)); put(c, layer(_library)); shut(c, .72); [(friar(c, 300 + i * 330, 1010, 500 + 16 * (i % 2), "#d8694a"), glyph(c, i * 3 + 2, 270 + i * 330, 330, 70, "#ff8a6a", .9 * (1 - ease((s - 2.5) / 1.5)), 8)) for i in range(5)]; c.restore()


def grille(c, x, y, seed, a=1.):
    q = skia.Path(); q.addRoundRect(skia.Rect.MakeXYWH(x, y, 620, 330), 12, 12); [q.addRoundRect(skia.Rect.MakeXYWH(x + 60 + i * 190, y + 60 + (i * 7 + seed) % 3 * 72, 130, 66), 6, 6) for i in range(3)]; q.setFillType(skia.PathFillType.kEvenOdd); c.drawPath(q, fill("#000000", .5 * a, 16)); c.drawPath(q, fill("#4a2f1c", a)); c.drawPath(q, stroke("#b08a52", 3, .8 * a))


def s_hoax(c, t, L):
    c.save(); zoom(c, 1.05); put(c, layer(_desk)); book(c, 960, 560, .84, ("text", 8), ("plant", 4)); c.restore(); shut(c, ease(t / 3) * .6); note(c, "No secret at all?", 960, 560, ease((t - .8) / 1), 130); tag(c, "SPECULATIVE")
    if L.s(1) > 0:
        s = L.s(1); group_alpha(c, ease(L.q(1, .8))); put(c, layer(_desk)); glow(c, 760, 480, 900, AMBER, .25); rect(c, 110, 180, 1060, 640, SKIN, 1, 4)
        for j in range(6): [(line(c, [(110 + i * 177, 180), (110 + i * 177, 820)], INKB, 2, .4), word(c, j * 6 + i + 3, 130 + i * 177, 212 + j * 106, 38, n=3)) for i in range(6)]; line(c, [(110, 180 + j * 107), (1170, 180 + j * 107)], INKB, 2, .4)
        st = int(s / 1.1); f = ease((s % 1.1) / .5); pos = ((140, 220), (420, 330), (230, 440), (500, 260), (160, 380)); a, b = pos[st % 5], pos[(st + 1) % 5]; grille(c, lerp(a[0], b[0], f), lerp(a[1], b[1], f), 1); rect(c, 1240, 180, 560, 640, "#e2d1a6", 1, 4); script(c, 1290, 240, 470, 7, 34, 111, k=clamp(s / (L.d(1) * .95))); text(c, "table and card", 640, 890, 46, BONE, 1, "c", 10); text(c, "new “text”", 1520, 890, 46, AMBER, 1, "c", 10); tag(c, "SPECULATIVE"); c.restore()
    if L.s(2) > 0: s = L.s(2); group_alpha(c, ease(L.q(2, .8))); dark(c, "#e2a24a", 960, 700, .45); person(c, 400, 1000, 620, "man", rim=GOLD, arm=.3); person(c, 1530, 1000, 620, "man", rim=GOLD, side=-1); coins(c, 960, 930, 90, s / 1.4, 5); book(c, 960, 480, .28, ("plant", 7), ("star", 2)); note(c, "A clever fake?", 960, 260, L.q(2, 1.1), 88); tag(c, "SPECULATIVE"); c.restore()
    if L.s(3) > 0:
        s = L.s(3); group_alpha(c, ease(L.q(3, .8))); c.clear(rgb("#0c0a08").toColor()); X = lambda y: 260 + (y - 1400) / 200 * 1400; line(c, [(200, 720), (1720, 720)], BONE, 4, .7); [(line(c, [(X(y), 705), (X(y), 735)], BONE, 3, .7), text(c, str(y), X(y), 790, 36, PALE_)) for y in range(1400, 1601, 50)]
        rect(c, X(1404), 590, X(1438) - X(1404), 130, AMBER); text(c, "the skin", X(1421), 540, 50, AMBER); k = ease((s - 1) / 1); c.save(); c.translate(X(1550) - 155, 370); c.scale(.5, .5); grille(c, 0, 0, 1, k); c.restore(); line(c, [(X(1550), 560), (X(1550), 716)], RED, 5, k); text(c, "the card, about 1550", X(1550), 340, 46, RED, k); k = ease((s - 2.4) / 1); line(c, [(X(1438) + 12, 655), (lerp(X(1438) + 12, X(1550) - 12, k), 655)], BONE, 4, k); text(c, "100+ years", X(1494), 630, 42, BONE, k); c.restore()
    if L.s(4) > 0: s = L.s(4); group_alpha(c, ease(L.q(4, .8))); put(c, layer(_desk)); glow(c, 960, 480, 900, AMBER, .3); r = np.random.default_rng(3); [page(c, 960 + r.uniform(-640, 640), 560 + r.uniform(-170, 170), ("text", "plant", "star", "text")[i % 4], i % 6 + 1, .5, 1, r.uniform(-24, 24)) for i in range(int(clamp(s / 3.2) * 34))]; shut(c, .35); text(c, f"{int(200 * ease(s / 3))}+ pages", 960, 590, 170, BONE, 1, "c", 24); c.restore()


def paper(c, x, y, s, head, rot, seed=1, a=1.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rect(c, -330, -230, 670, 480, "#000000", .5 * a, 4, 20); rect(c, -340, -240, 680, 480, "#ddd6c4", a); text(c, "WORLD NEWS", 0, -186, 34, "#2a2a2a", a, "c", 0, 6); line(c, [(-310, -168), (310, -168)], "#2a2a2a", 3, a); text(c, head, 0, -84, min(78, 78 * 600 / font(78).measureText(head)), "#14100c", a); rect(c, -310, -40, 250, 240, "#8a8678", a); script(c, -290, 0, 210, 4, 22, seed, "#2a2620", a); [line(c, [(-30, -30 + j * 24), (300 - (j % 4) * 20, -30 + j * 24)], "#4a4a4a", 5, .55 * a) for j in range(10)]; c.restore()


def s_claims(c, t, L):
    put(c, layer(_desk)); glow(c, 960, 480, 900, AMBER, .25); [paper(c, 960 + (i % 3 - 1) * 400, 540 + (i // 3 - .5) * 190, .82, ("SOLVED!", "DECODED", "AT LAST?")[i % 3], (-8, 5, -3, 7, -6, 3)[i], i + 1, ease((t - .4 - i * .5) / .35)) for i in range(6)]
    if L.s(1) > 0: s = L.s(1); m = L.d(1); group_alpha(c, ease(L.q(1, .6))); dark(c, a=.3); glyph(c, 7, 850, 280, 230, "#b08a52", .35, 24); [text(c, q, 960, 340 + i * 160, 110, BONE if i < 3 else AMBER, ease((s - i * m * .22) / .4), "c", 14) for i, q in enumerate(("Latin?", "Hebrew?", "Turkish?", "A lost language?"))]; c.restore()
    if L.s(2) > 0: s = L.s(2); group_alpha(c, ease(L.q(2, .8))); dark(c, "#5a86a0", a=.35); z = lerp(.3, 1.5, ease(s / 1.3)); paper(c, 960, 560, z, "MYSTERY SOLVED?", -3 + 360 * (1 - ease(s / 1.3)), 4); note(c, "2019", 225, 300, ease((s - 1.2) / .8), 110); c.restore()
    if L.s(3) > 0:
        s = L.s(3); group_alpha(c, ease(L.q(3, .5))); dark(c, "#5a86a0", a=.35); paper(c, 960, 560, 1.5, "MYSTERY SOLVED?", -3, 4); k = ease((s - .6) / .25)
        if k > 0: c.save(); c.translate(960, 560); c.rotate(-14); c.scale(2 - k, 2 - k); c.drawRoundRect(skia.Rect(-470, -110, 470, 110), 14, 14, stroke("#a3231d", 14, k)); text(c, "REJECTED", 0, 54, 160, "#a3231d", k, "c", 0, 8); c.restore()
        c.restore()
    if L.s(4) > 0: s = L.s(4); group_alpha(c, ease(L.q(4, .8))); put(c, layer(_desk)); shut(c, .3); book(c, 960, 620, .56, ("text", 5), ("star", 6)); glow(c, 960, 560, 700, AMBER, .3); shut(c, .2); note(c, "Accepted solutions: 0", 960, 270, L.q(4, 1.1), 92); c.restore()


def die(c, x, y, s, n, rot):
    c.save(); c.translate(x, y); c.rotate(rot); rect(c, -s / 2 + 8, -s / 2 + 10, s, s, "#000000", .5, s * .16, 12); rect(c, -s / 2, -s / 2, s, s, "#ece2c6", 1, s * .16); P = {1: [(0, 0)], 2: [(-1, -1), (1, 1)], 3: [(-1, -1), (0, 0), (1, 1)], 4: [(-1, -1), (1, 1), (-1, 1), (1, -1)], 5: [(-1, -1), (1, 1), (-1, 1), (1, -1), (0, 0)], 6: [(-1, -1), (1, 1), (-1, 1), (1, -1), (-1, 0), (1, 0)]}; [c.drawCircle(u * s * .27, v * s * .27, s * .085, fill("#2a1a10")) for u, v in P[n]]; c.restore()


def card(c, x, y, s, suit, rot, a=1.):
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); rect(c, -94, -140, 200, 300, "#000000", .5 * a, 14, 14); rect(c, -100, -150, 200, 300, "#ece2c6", a, 14); c.drawRoundRect(skia.Rect(-86, -136, 86, 136), 8, 8, stroke("#8a6a3c", 3, .7 * a))
    for dy in (-70, 0, 70): star(c, 0, dy, 30, "#a3231d", a, 5) if suit == 0 else c.drawCircle(0, dy, 26, fill(GOLD, a)) if suit == 1 else shape(c, [(-8, dy + 30), (-20, dy - 20), (0, dy - 34), (20, dy - 20), (8, dy + 30)], GRN, a) if suit == 2 else line(c, [(-24, dy + 24), (24, dy - 24)], "#2c5560", 11, a)
    c.restore()


def s_cards(c, t, L):
    put(c, layer(_desk)); glow(c, 960, 480, 900, AMBER, .3); k = ease(t / 2); r = np.random.default_rng(int(t * 10)); [die(c, lerp(-200, 700 + i * 260, k), 760 - 160 * abs(sin(t * 5 + i)) * (1 - k), 130, (5, 3)[i] if k > .97 else int(r.integers(1, 7)), 900 * (1 - k) + 12 - 30 * i) for i in range(2)]; [card(c, 600 + i * 240, 400, 1.05, i, (i - 1.5) * 9, ease(t * 1.1 - .8 - i * .3)) for i in range(4)]; stamp(c, "2025", "A new experiment", t - .4, 1 - L.q(1, .5))
    if L.s(1) > 0:
        s = L.s(1); group_alpha(c, ease(L.q(1, .8))); put(c, layer(_desk)); glow(c, 960, 480, 900, AMBER, .25); m = "LUNA"; die(c, 230, 300, 120, int(s * 1.2) % 6 + 1, 10 + 90 * (int(s * 1.2) % 4)); card(c, 230, 620, .95, int(s * .9) % 4, -6)
        for i, q in enumerate(m): k = ease((s - .6 - i * .9) / .6); x = 690 + i * 310; rect(c, x - 110, 230, 220, 190, "#e9dfc8", 1, 10); text(c, q, x, 372, 130, "#2a1a10"); line(c, [(x, 440), (x, 440 + 110 * k)], GOLD, 8, k); shape(c, [(x - 22, 545), (x + 22, 545), (x, 580)], GOLD, k); rect(c, x - 140, 600, 280, 200, SKIN, k, 10); word(c, 200 + i * 3, x - 105, 660, 68, a=k, n=4)
        text(c, "Latin", 520, 345, 44, BONE, 1, "r", 10); text(c, "Code", 520, 720, 44, AMBER, 1, "r", 10); c.restore()
    if L.s(2) > 0: s = L.s(2); group_alpha(c, ease(L.q(2, .8))); dark(c, a=.25); [(c.save(), c.translate(150 + i * 850, 200), skin(c, 770, 560, 7 + i), script(c, 60, 60, 650, 7, 32, 121 + i * 5, k=clamp(s / 2.4)), c.restore()) for i in range(2)]; text(c, "from the book", 535, 860, 52, BONE); text(c, "from the cards", 1385, 860, 52, AMBER); tag(c, "RECREATION"); c.restore()
    if L.s(3) > 0: s = L.s(3); group_alpha(c, ease(L.q(3, .8))); put(c, layer(_desk)); [card(c, 420 + i * 360, 620, 1.3, i, (i - 1.5) * 7) for i in range(4)]; shut(c, .78); note(c, "Not the answer", 960, 480, L.q(3, 1), 130, sub="“almost certainly not” how it was made"); c.restore()
    if L.s(4) > 0: s = L.s(4); group_alpha(c, ease(L.q(4, .8))); c.clear(rgb(SKIN).toColor()); k = ease((s - 1) / 2); script(c, 130, 190, 1660, 6, 62, 131, a=1 - .72 * k); [text(c, q, 420 + i * 155, 590, 190, "#8a1f18", ease((s - 1.4 - i * .18) / .6)) for i, q in enumerate("MESSAGE?")]; c.restore()


def s_maybe(c, t, L):
    dark(c, a=.25); m = L.d(0)
    for i, (n, q) in enumerate((("A code", "#cfa8ff"), ("A lost language", PALE_), ("An invented one", "#7fb0f0"), ("A beautiful fake", GOLD))):
        k = ease((t - .5 - i * m * .2) / .5); x = 275 + i * 457; rect(c, x - 190, 260, 380, 500, "#1a130d", k, 10); c.drawRoundRect(skia.Rect.MakeXYWH(x - 190, 260, 380, 500), 10, 10, stroke(q, 4, .8 * k)); text(c, n, x, 840, 46, q, k)
        c.save(); c.translate(x, 500)
        if i == 0: [(c.drawCircle(0, 0, 130 - j * 42, stroke(q, 8, k)), [line(c, [((130 - j * 42) * cos(TAU * a / 12 + t * (.3 - j * .3)), (130 - j * 42) * sin(TAU * a / 12 + t * (.3 - j * .3))), ((112 - j * 42) * cos(TAU * a / 12 + t * (.3 - j * .3)), (112 - j * 42) * sin(TAU * a / 12 + t * (.3 - j * .3)))], q, 6, k) for a in range(12)]) for j in range(3)]
        elif i == 1: person(c, -62, 170, 320, "woman", rim=q, a=k); person(c, 70, 170, 330, "man", rim=q, side=-1, a=k)
        elif i == 2: quill(c, -70, 110, .9, q); glyph(c, 7, -120, 60, 90, q, k)
        else: coins(c, 0, 0, 0, 1); [c.drawOval(skia.Rect.MakeXYWH(-80 + 10 * (j % 2), 90 - j * 30, 150, 50), fill(GOLD if j % 2 else "#b08430", k)) for j in range(8)]
        c.restore()
    if L.s(1) > 0:
        s = L.s(1); group_alpha(c, ease(L.q(1, .8))); dark(c, a=.3); q = [(520, 260, "#cfa8ff"), (980, 250, PALE_), (520, 560, "#7fb0f0"), (980, 560, GOLD)]
        for i, (x, y, col) in enumerate(q): k = ease(s * 1.2 - i * .3); dx = (1 - k) * (-500 if x < 900 else 500); rect(c, x + dx, y, 420, 280, col, .8 * k, 8); c.drawCircle(x + dx + (420 if x < 900 else 210), y + (140 if x < 900 else 280 if y < 400 else 0), 46, fill(col if x < 900 else "#15100b", .9 * k)) if i in (0, 2) else None
        c.drawCircle(950, 550, 120, fill("#0a0705")); text(c, "?", 950, 610, 170, RED, ease((s - 2) / .8)); c.restore()
    if L.s(2) > 0: s = L.s(2); group_alpha(c, ease(L.q(2, .8))); c.save(); zoom(c, 1.05 + .015 * s); put(c, layer(_desk)); book(c, 960, 560, .84, ("plant", 9), ("text", 5)); q = [(960, 180)] + [(980 + 26 * (i % 2) + 10 * sin(i * 3.1), 180 + i * 47) for i in range(17)] + [(960, 940)]; [shape(c, [(x + j * 22, y) for x, y in q], ("#8a7146", "#bda26e", "#a68c5c")[j]) for j in (2, 1, 0)]; c.restore(); glow(c, 1000, 540, 500, "#000000", .2, skia.BlendMode.kSrcOver); c.restore()


def _case(c):
    vgrad(c, ((0, "#120d0a"), (1, "#241a12"))); [rect(c, 60 + i * 148, 118, 130, 560, "#3a2a1c") for i in range(13)]; [shelves(c, "#2a1c12", "#8a643c", 11 + i, 130, 3, 70 + i * 620, 620 + i * 620) for i in range(3)]; rect(c, 0, 720, W, 370, "#15100c"); glow(c, 960, 560, 760, "#ffe2b0", .5); rect(c, 620, 760, 680, 330, "#3a2a1c"); rect(c, 620, 760, 680, 10, "#b08a52")


def s_end(c, t, L):
    c.save(); zoom(c, 1.02 + .01 * t, 960, 620); put(c, layer(_case)); book(c, 960, 620, .31, ("star", 2), ("text", 3)); rect(c, 660, 420, 600, 342, "#cfe3ea", .1, 6); c.drawRoundRect(skia.Rect(660, 420, 1260, 762), 6, 6, stroke("#dfeef2", 4, .6)); line(c, [(700, 740), (840, 440)], "#ffffff", 10, .14); c.restore(); stamp(c, "Today", "Beinecke Library, Yale", t - .4, 1 - L.q(1, .5))
    if L.s(1) > 0: s = L.s(1); group_alpha(c, ease(L.q(1, .8))); vgrad(c, ((0, "#0a1016"), (1, "#1a2430"))); glow(c, 960, 540, 900, "#9fc4d8", .35); rect(c, 360, 170, 1200, 760, "#14181c", 1, 40); rect(c, 400, 210, 1120, 680, "#05080a", 1, 10); c.save(); c.clipRect(skia.Rect(400, 210, 1520, 890)); u = s * .9; i = int(u); f = ease((u - i) / .45); K = ("plant", "star", "bath", "text"); [page(c, 960 + (j - f + 0) * 760 + 0, 550, K[(i + j) % 4], (i + j) % 4 + 2, .7) for j in range(-1, 3)]; c.restore(); c.restore()
    if L.s(2) > 0:
        s = L.s(2); group_alpha(c, ease(L.q(2, .9))); c.save(); zoom(c, 1.03 + .008 * s, 900, 540); vgrad(c, ((0, "#080605"), (1, "#1c120a"))); rect(c, 1260, 180, 260, 400, "#1a2a3a"); c.drawCircle(1400, 290, 34, fill("#dfe8d8")); line(c, [(1390, 180), (1390, 580)], "#080605", 10); rect(c, 0, 800, W, 290, "#1a0f08"); rect(c, 0, 800, W, 8, "#8a643c"); friar(c, 720, 990, 640); page(c, 1010, 790, "text", 5, .24, 1, -3); quill(c, 1000 + 20 * sin(t * 2), 800, .5); candle(c, 1240, 800, t, 1.2); c.restore(); tag(c, "IMAGINED SCENE"); c.restore()
    if L.s(3) > -.4: s = max(0, L.s(3)); group_alpha(c, ease((L.s(3) + .4) / .5)); k = 1 - ease((s - 1.3) / .6); c.clear(rgb("#050302").toColor()); candle(c, 960, 800, t, 2, k); [line(c, smooth([(960 + 14 * sin(j * 1.2 + t * 2), 500 - j * 50) for j in range(7)]), "#8a8a86", 12, .25 * (1 - k), 7)]; c.restore()
    if L.s(4) > 0: s = L.s(4); group_alpha(c, ease(L.q(4, .9))); c.save(); zoom(c, 1.12 + .01 * s); put(c, layer(_desk)); book(c, 960, 560, .86, ("plant", 3), ("text", 8)); c.restore(); shut(c, .62); note(c, "What do you think it says?", 960, 560, L.q(4, 1.1), 104); c.restore()


SCENES = {k[2:]: v for k, v in dict(globals()).items() if k.startswith("s_")}
MOOD = {"open": "case", "title": "title", "buy": "tale", "plants": "case", "stars": "tale", "script": "case", "letter": "tale", "baresch": "court", "newbold": "case", "war": "court", "envelope": "case", "sale": "tale", "date": "case", "numbers": "court", "strange": "case", "hands": "court", "hoax": "case", "claims": "court", "cards": "case", "maybe": "tale", "end": "tale"}
SEA, WIND = set(), {"title", "baresch", "maybe"}
EVENTS = [("title", 0, 0, "hit"), ("buy", 2, .4, "creak"), ("letter", 1, .5, "bell"), ("newbold", 0, 2, "hit"), ("envelope", 2, .4, "hit"), ("sale", 4, .5, "bell"), ("hoax", 0, .8, "rumble"), ("claims", 3, .7, "hit"), ("cards", 0, 1, "creak"), ("end", 0, .5, "bell")]


def thumb(c):
    c.save(); zoom(c, 1.25, 960, 600); put(c, layer(_desk)); book(c, 960, 580, .9, ("plant", 9), ("star", 2)); c.restore(); glow(c, 960, 560, 900, AMBER, .3); shut(c, .1)
    c.drawRect(skia.Rect(0, 0, W, 370), fill("#000000", .8, 80)); c.drawRect(skia.Rect(0, 820, W, H), fill("#000000", .85, 70)); text(c, "NO ONE CAN READ IT", 960, 250, 176, BONE, 1, "c", 26); text(c, "600 years. 0 words solved.", 960, 1000, 116, "#ff6a50", 1, "c", 26)
