"""겨울 산 그림 도구: 산, 눈보라, 천막, 등산객, 나무, 발자국. 모두 코드로 새로 그린다."""
from .film import *

NIGHT = ((0, "#070d14"), (.45, "#182b3a"), (.7, "#35505e"), (1, "#0c1820"))
DAY = ((0, "#39464d"), (.45, "#73858a"), (.7, "#a9b5b3"), (1, "#5a686c"))
DUSK = ((0, "#0d1420"), (.42, "#2b3b4c"), (.66, "#7c6f70"), (1, "#1a232c"))
SNOW, DARK = "#a9c0c8", "#04080c"


def ridge(seed, y, amp, x0=-60, x1=W + 60, step=12):
    """산등성이 선"""
    r = np.random.default_rng(seed); x = np.arange(x0, x1, step, dtype=float); h = np.zeros_like(x)
    for i in range(1, 9): h += np.abs(np.sin(x / r.uniform(620, 980) * i + r.uniform(0, 6))) / i ** 1.25
    return x, y - amp * (h - h.min()) / (h.max() - h.min())


def mountain(c, seed, y, amp, col, rim, a=.5, base=H + 40):
    x, h = ridge(seed, y, amp); shape(c, [*zip(x, h), (x[-1], base), (x[0], base)], col); line(c, list(zip(x, h)), rim, 3, a)
    r = np.random.default_rng(seed + 1)                                             # 바위 골의 그늘
    for i in range(4, len(x) - 6, 5):
        d = r.uniform(30, 160) * amp / 300; line(c, [(x[i], h[i] + 5), (x[i] + r.uniform(-40, 40), h[i] + d)], rim, r.uniform(1, 4), .16)


def field(c, pts, top=SNOW, low="#2a3f4b", a=.8):
    """눈밭. pts 는 위쪽 선"""
    p = skia.Paint(AntiAlias=True); y0 = min(q[1] for q in pts)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, H)], [rgb(top).toColor(), rgb(low).toColor()]))
    c.drawPath(poly([*pts, (pts[-1][0], H + 40), (pts[0][0], H + 40)]), p); line(c, pts, "#e6eff0", 3, a * .7)
    r = np.random.default_rng(len(pts))
    for _ in range(34):                                                              # 바람이 쓸고 간 결
        x, y, w = r.uniform(-60, W), r.uniform(y0 + 60, H), r.uniform(80, 340); line(c, smooth([(x, y), (x + w * .5, y - 7), (x + w, y + 4)]), "#e6eff0", r.uniform(1, 3), .13)


def slope(y0, y1, x0=-60, x1=W + 60, wave=16, seed=3):
    r = np.random.default_rng(seed); x = np.linspace(x0, x1, 40); return list(zip(x, np.linspace(y0, y1, 40) + wave * np.sin(x / 190 + r.uniform(0, 6)) + wave * .4 * np.sin(x / 71)))


def blizzard(c, t, n=240, a=.5, v=1., seed=9):
    """옆으로 날리는 눈"""
    r = np.random.default_rng(seed)
    for x, y, s, q in zip(r.uniform(0, W + 300, n), r.uniform(0, H, n), r.uniform(300, 1300, n), r.uniform(1, 4.2, n)):
        xx = W + 150 - (x + t * s * v) % (W + 300); yy = (y + t * s * .24 * v + 16 * sin(t * 2 + x)) % H
        c.drawLine(xx, yy, xx + 7 * v * s / 300, yy - 1.7 * v * s / 300, stroke("#e8f1f2", q, a * min(1, s / 800)))


def drift(c, t, y=700, a=.4): fog(c, t * 2.6, y, a, "#c4d6da")


def tent(c, x, y, s=1., cut=0., lit=0., bury=0., col="#5b5a44", t=0, sag=0., rot=0.):
    """긴 천막. (x, y) 는 앞쪽 바닥 가운데. cut 은 옆면이 찢긴 정도, bury 는 눈에 묻힌 정도"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); d = 74 * sag; f = 3 * sin(t * 5)
    a, b = (-250, -168 + d * .4), (250, -160 + d * 1.5)
    side = [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + 12 + d * .5 + f), b, (330, 0), (-300, 0)]
    if lit: glow(c, 0, -60, 420, AMBER, .5 * lit)
    shape(c, side, mix(col, "#c58a3c", .55 * lit)); shape(c, [b, (392, -8), (330, 0)], mix(col, DARK, .55)); line(c, side[:3], mix(col, "#ffffff", .45), 4, .8)
    for u in (.25, .5, .75): line(c, [(lerp(a[0], b[0], u), lerp(a[1], b[1], u) + 12 + d * .5), (lerp(-300, 330, u), 0)], DARK, 2, .35)
    for p, q in ((a, (-390, 6)), (b, (430, 4))): line(c, [p, q], "#1b2226", 3, .8)
    if cut:
        for (x0, y0), (x1, y1), w in (((-150, -132), (-40, -22), 34), ((20, -128), (76, -18), 26), ((-196, -60), (-120, -28), 12)):
            k = min(1, cut * 1.2); mx, my = (x0 + x1) / 2, (y0 + y1) / 2 + d * .5; y0 += d * .5; y1 = lerp(y0, y1, k)
            shape(c, smooth([(x0, y0), (mx + w * k, my - 10), (x1, y1), (mx - w * k, my + 12)], True), "#010203"); line(c, [(x0, y0), (mx + w * k, my - 10), (x1, y1)], mix(col, "#ffffff", .5), 3, .8)
            shape(c, [(mx + w * k, my - 10), (mx + w * k + 26 + f, my + 26), (x1, y1)], mix(col, "#ffffff", .16))
    if bury: shape(c, smooth([(-420, 26), (-300, -40 * bury), (-140, -104 * bury), (40, -46 * bury), (190, -92 * bury), (330, -30 * bury), (450, 26)], n=8), "#bccfd5"); line(c, smooth([(-300, -40 * bury), (-140, -104 * bury), (40, -46 * bury), (190, -92 * bury), (330, -30 * bury)]), "#eef5f5", 3, .7)
    c.restore()


def hiker(c, x, y, h, side=1, col="#070c11", rim="#9fc4d0", pack=True, ski=True, walk=0., a=1., woman=False, bend=0.):
    """두꺼운 옷에 모자를 쓴 등산객. (x, y) 는 발"""
    c.save(); c.translate(x, y); c.scale(h / 400 * side, h / 400); c.rotate(bend); p = fill(col, a); st = 34 * sin(walk)
    if ski:
        for d in (-1, 1): line(c, [(-110 + d * st, 2 + 5 * d), (120 + d * st, 2 + 5 * d), (142 + d * st, -12 + 5 * d)], col, 8, a)
    for d in (-1, 1): line(c, [(d * 12, -165), (d * 14 + d * st * .5, -80), (d * 16 + d * st, -4)], col, 38, a)
    c.drawPath(poly(smooth([(-52, -150), (-58, -240), (-50, -300), (-18, -322), (22, -322), (50, -300), (56, -240), (54, -150)], n=6)), p)
    if pack: c.drawRoundRect(skia.Rect(-112, -322, -38, -170), 22, 22, p); c.drawRoundRect(skia.Rect(-108, -348, -44, -316), 14, 14, p); line(c, [(-110, -300), (-110, -190)], rim, 3, .4 * a)
    s = 26 * sin(walk + 1.5)
    line(c, [(30, -290), (66, -232), (104 + s, -214)], col, 26, a)
    if ski: line(c, [(106 + s, -250), (86 + s * .4, 4)], col, 6, a)
    c.drawOval(skia.Rect(-28, -392, 34, -318), p); c.drawPath(poly(smooth([(-36, -352), (-34, -394), (0, -412), (34, -394), (38, -358), (0, -368)], True)), p); c.drawCircle(0, -414, 10, p)
    if woman: c.drawOval(skia.Rect(-46, -352, -14, -286), p)
    line(c, [(38, -386), (36, -330), (24, -318)], rim, 4, .85 * a); line(c, [(50, -300), (57, -240), (54, -156)], rim, 4, .7 * a)
    c.restore()


def pine(c, x, y, h, col="#081116", snow=.5, seed=0):
    r = np.random.default_rng(int(abs(seed * 7919 + x))); line(c, [(x, y), (x, y - h * .9)], col, h * .03 + 2)
    for i in range(7):
        u = i / 7; yy = y - h * (.12 + .8 * u); w = h * .23 * (1 - u) + 7; q = [(x, yy - h * .2), (x + w, yy + h * .03 + r.uniform(-4, 4)), (x, yy - h * .02), (x - w, yy + h * .03 + r.uniform(-4, 4))]
        shape(c, q, col)
        if snow: line(c, [(x, yy - h * .17), (x + w * .8, yy + h * .005)], "#c9dade", 1.5 + h / 200, snow * .6)


def forest(c, y, n=34, h=(150, 330), x0=-40, x1=W + 40, col="#081116", seed=2, snow=.4):
    r = np.random.default_rng(seed)
    for x in np.linspace(x0, x1, n): pine(c, x + r.uniform(-24, 24), y + r.uniform(-10, 18), r.uniform(*h), col, snow, seed)


def cedar(c, x, y, s=1., col="#05090c", rim="#8fb0ba", broken=False):
    """큰 나무. broken 이면 아래쪽 가지가 부러져 있다"""
    c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, smooth([(-52, 20), (-34, -200), (-26, -600), (-12, -900), (12, -900), (26, -600), (36, -200), (58, 20)], n=8), col); line(c, smooth([(30, -20), (26, -300), (18, -700)]), rim, 4, .55)
    r = np.random.default_rng(4)
    for i in range(20):
        yy = -170 - i * 38; d = 1 if i % 2 else -1; low = yy > -480; w = (70 if low and broken else 330 - i * 11) * r.uniform(.8, 1.1)
        e = (d * w, yy - 30 + (0 if low and broken else 64)); line(c, smooth([(0, yy), (d * w * .5, yy - 26), e]), col, 15 - i * .4)
        if low and broken: line(c, [(e[0], e[1] - 5), (e[0] + d * 10, e[1] + 9)], "#c9a878", 6)
        else:
            for u in (.45, .65, .85, 1.): c.drawOval(skia.Rect.MakeXYWH(d * w * u - 62, yy - 40 + 60 * u ** 2, 124, 58), fill(col)); line(c, [(d * w * u - 44, yy - 38 + 60 * u ** 2), (d * w * u + 40, yy - 38 + 60 * u ** 2)], "#c9dade", 4, .3)
    c.restore()


def prints(c, pts, k=1., size=(5, 17), col="#263b48", every=1, a=.85):
    """발자국 줄. pts 는 길, k 만큼 나타난다. 멀수록(처음) 작다"""
    q = smooth(pts, n=10); n = int(len(q) * clamp(k))
    for i in range(0, n - 1, every):
        d = q[i + 1] - q[i]; u = i / len(q); m = lerp(size[0], size[1], u); g = d / (np.hypot(*d) + 1e-6); o = np.array([-g[1], g[0]]) * m * (.9 if i // every % 2 else -.9)
        c.save(); c.translate(float(q[i][0] + o[0]), float(q[i][1] + o[1] * .6)); c.rotate(math.degrees(math.atan2(g[1], g[0]))); c.drawOval(skia.Rect(-m, -m * .4, m, m * .4), fill(col, a)); c.drawArc(skia.Rect(-m, -m * .4, m, m * .5), 20, 140, False, stroke("#e6eff0", 2, .5 * a)); c.restore()


def torch(c, x, y, ang, t, a=1., n=620):
    """손전등 빛줄기"""
    c.save(); c.translate(x, y); c.rotate(ang); p = skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(n, 0)], [rgb("#ffe6ae", .5 * a).toColor(), rgb("#ffe6ae", 0).toColor()])); p.setBlendMode(skia.BlendMode.kScreen); c.drawPath(poly([(0, -5), (n, -120), (n, 120), (0, 5)]), p); c.restore(); glow(c, x, y, 40, "#ffe6ae", .9 * a)


def fire(c, x, y, s, t, a=1.):
    f = 1 + .12 * sin(t * 13) + .06 * sin(t * 29); glow(c, x, y - 40 * s, 420 * s * f, "#e2702a", .75 * a)
    for d in (-1, 1): line(c, [(x - 60 * s * d, y + 8), (x + 50 * s * d, y - 16 * s)], "#120b07", 14 * s, a)
    for w, h, col in ((46, 130, "#e8762a"), (30, 92, "#f6ad48"), (15, 54, "#fff0c0")): shape(c, smooth([(x, y - h * s * f), (x + w * s, y - h * .35 * s), (x + w * .6 * s, y), (x - w * .6 * s, y), (x - w * s, y - h * .35 * s)], True), col, .9 * a, 5)
