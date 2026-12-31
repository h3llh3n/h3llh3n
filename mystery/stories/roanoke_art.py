"""로어노크 식민지 편 그림. 화면 글자는 영어. 숨진 사람은 그리지 않는다. 섬 지도는 단순하게 그린 약도다."""
from ..snow import *
from ..film import _map
from .celeste_art import P2, note, tag
from .celeste_art import stamp as _stamp

PALE, RED, GREEN = "#a9c6b4", "#f0705c", "#9fd8bc"
DAWN = ((0, "#1a2430"), (.4, "#5c5f63"), (.62, "#d09a6a"), (1, "#3a3630"))
EVE = ((0, "#0c141c"), (.42, "#29383f"), (.64, "#8a6b4c"), (1, "#12181a"))
DARKN = ((0, "#04080d"), (.45, "#0e1d28"), (.65, "#1d3540"), (1, "#060c10"))
MIST = ((0, "#26343a"), (.5, "#5d7270"), (.7, "#8d9c8c"), (1, "#26312c"))


def group_alpha(c, a): c.saveLayerAlpha(skia.Rect(0, 0, W, H), int(255 * clamp(a)))
def shut(c, a): c.drawRect(skia.Rect(0, 0, W, H), fill("#000000", clamp(a)))
def zoom(c, z, x=960, y=540):
    """화면 밖이 드러나지 않게 가운데를 제한한다"""
    x, y = clamp(x, 960 / z, W - 960 / z), clamp(y, 540 / z, H - 540 / z); c.translate(960, 540); c.scale(z, z); c.translate(-x, -y)
def inout(L, i, j, d=.7): return ease(L.q(i, d)) * (1 - ease(L.q(j, d)))
def stamp(c, a, b, t, k=1): rect(c, 60, 800, 800, 170, "#04080c", .6 * ease(t / .6) * clamp(k), 40, 40); _stamp(c, a, b, t, k)
def lamp(c, x, y, t, a=1., s=1.):
    if a > 0: glow(c, x, y, 150 * s + 8 * sin(t * 7 + x), AMBER, .8 * a); c.drawCircle(x, y, 8 * s, fill("#ffe2a6", a))


# ---------------------------------------------------------------- 풀, 나무, 울타리
def grass(c, y, n=260, h=(30, 90), col="#0c1612", rim="#7c8a5c", seed=3, t=0., x0=-20, x1=W + 20):
    r = np.random.default_rng(seed)
    for x, q, b, k in zip(r.uniform(x0, x1, n), r.uniform(*h, n), r.uniform(-14, 26, n), r.random(n)):
        w = b + 7 * sin(t * 1.4 + x / 130); line(c, smooth([(x, y + 30), (x + w * .3, y - q * .5), (x + w, y - q)], n=4), rim if k > .86 else col, 3.5 if k < .86 else 2, .95 if k < .86 else .5)


def oak(c, x, y, s=1., col="#070d0c", rim="#8a9a70", seed=1):
    """옆으로 퍼진 참나무"""
    r = np.random.default_rng(seed); c.save(); c.translate(x, y); c.scale(s, s)
    shape(c, smooth([(-60, 20), (-30, -120), (-36, -300), (0, -330), (38, -300), (32, -120), (66, 20)], n=7), col); line(c, smooth([(30, -10), (24, -140), (30, -280)]), rim, 4, .4)
    for a, l in ((-160, 300), (-130, 280), (-95, 240), (-55, 280), (-22, 310)):
        e = (l * cos(math.radians(a)), -290 + l * .75 * sin(math.radians(a))); line(c, smooth([(0, -270), (e[0] * .5, (e[1] - 270) / 2 - 24), e]), col, 24)
        for _ in range(9): q = r.uniform(50, 105); u, v = e[0] + r.uniform(-90, 90), e[1] + r.uniform(-55, 40); c.drawOval(skia.Rect.MakeXYWH(u - q, v - q * .5, q * 2, q), fill(col)); c.drawArc(skia.Rect.MakeXYWH(u - q, v - q * .5, q * 2, q), 200, 90, False, stroke(rim, 2.5, .22))
    c.restore()


def fence(c, x0, x1, y, h, col="#1a1812", rim="#a08a5e", seed=5, w=46, skip=()):
    """끝이 뾰족한 통나무 울타리"""
    r = np.random.default_rng(seed)
    for i, x in enumerate(np.arange(x0, x1, w)):
        q = h * r.uniform(.92, 1.06)
        if i in skip: continue
        shape(c, [(x, y), (x, y - q), (x + w * .47, y - q - w * .7), (x + w * .94, y - q), (x + w * .94, y)], mix(col, "#3a3324", r.uniform(0, .5))); line(c, [(x + w * .8, y - 6), (x + w * .8, y - q)], rim, 2.5, .35); line(c, [(x + w * .3, y - r.uniform(0, q * .4)), (x + w * .3, y - q * r.uniform(.6, .95))], "#0a0906", 3, .6)
    for u in (.3, .75): line(c, [(x0, y - h * u), (x1, y - h * u)], "#0a0906", 9, .55)


def cottage(c, x, y, s=1., col="#17140f", rim="#a08a5e", lit=1., a=1.):
    c.save(); c.translate(x, y); c.scale(s, s)
    rect(c, -150, -150, 300, 152, col, a); shape(c, [(-190, -140), (-90, -280), (90, -280), (190, -140)], mix(col, "#4a3d26", .5), a); line(c, [(-190, -140), (-90, -280), (90, -280), (190, -140)], rim, 4, .7 * a)
    for q in (-148, -60, 50, 148): line(c, [(q, -140), (q, 0)], rim, 5, .4 * a)
    rect(c, -40, -96, 70, 98, "#050403", a); rect(c, 76, -104, 44, 44, AMBER if lit else "#050403", (lit or 1) * a); c.restore()


def longhouse(c, x, y, s=1., col="#1c1812", rim="#b09a68", lit=.8):
    """나무껍질을 덮은 둥근 지붕 집"""
    c.save(); c.translate(x, y); c.scale(s, s); q = smooth([(-190, 0), (-186, -110), (-120, -176), (0, -190), (120, -176), (186, -110), (190, 0)], n=8); shape(c, q, col); line(c, q, rim, 4, .6)
    for i in range(1, 5): line(c, [(-188 + i * 6, -i * 36), (188 - i * 6, -i * 36)], rim, 2, .22)
    for u in range(-150, 160, 50): line(c, [(u, 0), (u * .92, -165 + abs(u) * .28)], "#080705", 3, .5)
    c.drawPath(poly(smooth([(-34, 0), (-30, -76), (0, -96), (30, -76), (34, 0)])), fill("#050403")); glow(c, 0, -34, 130, "#e2822a", lit); c.restore()


# ---------------------------------------------------------------- 배경
def _shore(c, kind="dawn"):
    vgrad(c, dict(dawn=DAWN, eve=EVE, night=DARKN, mist=MIST)[kind]); n = kind == "night"
    rect(c, 0, 640, W, 160, "#0a1820" if n else "#5d6f72"); [line(c, [(x, y), (x + w, y)], "#cfe3dc", 2, .2) for x, y, w in np.random.default_rng(4).uniform((0, 650, 40), (W, 790, 260), (50, 3))]
    x = np.linspace(-60, W + 60, 70); y = 790 - 26 * np.sin(x / 420) + 5 * np.sin(x / 47); p = skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 760), skia.Point(0, H)], [rgb("#1b2320" if n else "#a18a66").toColor(), rgb("#070a09" if n else "#3a3022").toColor()])); c.drawPath(poly([*zip(x, y), (W + 60, H + 40), (-60, H + 40)]), p)


def _wood(c, kind="mist"):
    vgrad(c, dict(dawn=DAWN, eve=EVE, night=DARKN, mist=MIST)[kind]); n = kind == "night"
    forest(c, 640, 44, (180, 330), col="#16221f" if n else "#44564f", seed=5, snow=0); forest(c, 710, 26, (280, 470), col="#0d1614" if n else "#25332d", seed=8, snow=0)
    rect(c, 0, 640, W, 120, "#0d1614" if n else "#25332d"); x = np.linspace(-60, W + 60, 50); shape(c, [*zip(x, 720 + 9 * np.sin(x / 130)), (W + 60, H + 40), (-60, H + 40)], "#0a110e" if n else "#1f2a22"); grass(c, 760, 300, (20, 56), "#0a110e" if n else "#18221b", "#6f8060", 6)


def _yard(c, kind="mist", houses=0):
    put(c, layer(_wood, kind)); fence(c, -20, W + 40, 780, 250, seed=5)
    for i in range(houses): cottage(c, 330 + i * 420, 850 + 18 * (i % 2), .95)
    grass(c, 860, 260, (16, 50), "#141c15", "#6f8060", 9)


def _wall(c):
    """울타리 기둥을 가까이에서"""
    vgrad(c, ((0, "#2a241a"), (.5, "#4a3f2c"), (1, "#15110b"))); r = np.random.default_rng(12)
    for i, (x, w) in enumerate(((-60, 420), (380, 440), (840, 760), (1620, 420))):
        p = skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeLinear([skia.Point(x, 0), skia.Point(x + w, 0)], [rgb(k).toColor() for k in ("#171209", "#6b5a3d", "#83704c", "#3a2f1e", "#120e08")], [0, .3, .5, .82, 1])); c.drawRect(skia.Rect(x, 0, x + w, H), p)
        for _ in range(46): q = x + r.uniform(14, w - 14); y = r.uniform(-100, H); line(c, smooth([(q, y), (q + r.uniform(-7, 7), y + 120), (q + r.uniform(-9, 9), y + r.uniform(180, 420))]), "#1a140b", r.uniform(2, 5), .5)
        line(c, [(x + w + 10, 0), (x + w + 10, H)], "#050403", 26)


def carve(c, s, x, y, size, k, col="#120c05", gap=18):
    """글자를 한 자씩 새긴다. 홈의 아래쪽에 빛이 닿는다"""
    f = font(size); ws = [f.measureText(q) + gap for q in s]; u = x - (sum(ws) - gap) / 2; n = len(s) * clamp(k)
    for i, (q, w) in enumerate(zip(s, ws)):
        a = clamp(n - i)
        for dx, dy, z, b in ((3, 4, "#d8bd86", .55), (-2, -3, "#050301", .8), (0, 0, col, 1)): c.drawString(q, u + dx, y + dy, f, fill(z, a * b))
        u += w


def post(c, k, t=0, red=0.):
    put(c, layer(_wall)); glow(c, 1180, 470, 900, "#ffd9a0", .28); carve(c, "CROATOAN", 1220, 560, 122, k)
    if red: glow(c, 1200, 520, 900, "#d8483a", .3 * red)


def _sheet(c, col="#cbb88c"):
    vgrad(c, ((0, "#12100c"), (1, "#050403"))); rect(c, 90, 60, 1740, 980, "#000000", .7, 6, 30); rect(c, 80, 50, 1740, 980, col, 1, 4); r = np.random.default_rng(2)
    for _ in range(70): c.drawOval(skia.Rect.MakeXYWH(r.uniform(80, 1700), r.uniform(60, 960), r.uniform(40, 220), r.uniform(20, 90)), fill("#8a7244", .06, 14))


LANDW = [(-77.7, 36.7), (-76.0, 36.7), (-75.93, 36.4), (-75.9, 36.2), (-76.0, 36.13), (-76.3, 36.11), (-76.7, 36.05), (-76.76, 35.98), (-76.7, 35.93), (-76.35, 35.95), (-76.05, 35.97), (-75.9, 35.94), (-75.79, 35.86), (-75.74, 35.66), (-75.83, 35.55), (-76.0, 35.42), (-76.2, 35.33), (-76.45, 35.36), (-76.6, 35.42), (-76.5, 35.27), (-76.6, 35.1), (-76.4, 34.9), (-77.7, 34.8)]
BANKS = [[(-75.86, 36.6), (-75.73, 36.2), (-75.62, 35.97), (-75.57, 35.85)], [(-75.545, 35.8), (-75.49, 35.62), (-75.46, 35.45), (-75.5, 35.3), (-75.53, 35.235), (-75.68, 35.215), (-75.76, 35.19)], [(-75.8, 35.18), (-75.98, 35.1), (-76.05, 35.05)]]
ROA, CRO, SIX, CHE = (-75.67, 35.89), (-75.56, 35.27), (-76.66, 35.9), (-75.95, 36.3)
def G(p): return 960 + (p[0] + 76.12) * 760, 540 - (p[1] - 35.68) * 940


def _chart(c):
    put(c, layer(_sheet)); c.save(); c.clipRect(skia.Rect(96, 66, 1804, 1014)); rect(c, 80, 50, 1740, 980, "#9fae9a", .45)
    q = smooth([G(p) for p in LANDW], n=5); shape(c, q, "#d6c492"); line(c, q, "#4a3820", 4, .9); [line(c, q + [i * 5, i * 4], "#4a3820", 1.5, .25) for i in (1, 2, 3)]
    for b in BANKS: b = smooth([G(p) for p in b]); line(c, b, "#4a3820", 24); line(c, b, "#d6c492", 16)
    x, y = G(ROA); o = smooth([(x - 26, y - 62), (x + 12, y - 48), (x + 28, y + 30), (x + 14, y + 62), (x - 16, y + 26)], True, 7); shape(c, o, "#e2cf98"); line(c, o, "#4a3820", 4); r = np.random.default_rng(3)
    for _ in range(46):
        x, y = G((r.uniform(-77.2, -76.8), r.uniform(35.2, 36.2))); shape(c, [(x, y - 26), (x + 11, y), (x - 11, y)], "#5d5a34", .5)
    c.restore()


def chart(c, t=0, roa=1.): put(c, layer(_chart)); label(c, "Roanoke Island", (ROA[0] - .12, ROA[1] - .1), roa, 34, "r"); label(c, "ATLANTIC OCEAN", (-75.24, 35.42), .75, 25, "c", track=2)
def label(c, s, p, k=1., size=36, al="l", col="#2e2010", track=0): x, y = G(p); text(c, s, x, y, size, col, clamp(k), al, 0, track)


def trail(c, a, b, k, col=BLOOD, bend=60, w=7):
    """약도 위의 점선 길"""
    if k <= 0: return
    a, b = np.array(G(a)), np.array(G(b)); d = b - a; m = (a + b) / 2 + np.array([d[1], -d[0]]) / np.hypot(*d) * bend; q = smooth([a, m, b], n=26); n = int(len(q) * clamp(k))
    for i in range(0, n - 4, 7): line(c, q[i:i + 4], col, w, .95)
    if k >= 1: u = q[-1] - q[-8]; u /= np.hypot(*u); v = np.array([-u[1], u[0]]); shape(c, [q[-1] + u * 16, q[-1] - u * 16 + v * 15, q[-1] - u * 16 - v * 15], col)


def crowd(c, y, a=1., n=11, h=300, x0=360, dx=120, rim=AMBER, col="#070c0b", seed=4):
    r = np.random.default_rng(seed)
    for i in range(n): k = ("man", "woman", "man", "woman", "child")[i % 5]; person(c, x0 + i * dx + r.uniform(-14, 14), y + r.uniform(-12, 14), h * (.62 if k == "child" else r.uniform(.94, 1.06)), k, col, rim, 1 if i % 2 else -1, a)


# ---------------------------------------------------------------- 장면
def s_open(c, t, L):
    c.save(); zoom(c, 1.02 + .005 * t); put(c, layer(_shore, "dawn")); ship(c, 1450, 676, .36, 2 * sin(t * .7), t, col="#1c2326", rim="#e8c79a"); rowboat(c, lerp(1250, 900, ease(t / 6)), 770 + 4 * sin(t * 1.4), .7, 0, 5, col="#12181a", rim="#e8c79a", t=t); c.restore(); grass(c, 1000, 240, (60, 190), t=t, x1=760); grass(c, 1010, 150, (40, 150), t=t, x0=1300, seed=8)
    stamp(c, "August 18, 1590", "Roanoke Island", t - .4, 1 - L.q(1, .8))
    if L.s(1) > 0:
        group_alpha(c, ease(L.q(1, .9))); c.save(); zoom(c, 1.03 + .004 * L.s(1)); put(c, layer(_yard, "mist")); g = inout(L, 2, 3, 1.2)
        if g: crowd(c, 930, .5 * g, col="#c9d6c4", rim="#ffffff"); [cottage(c, 330 + i * 420, 850, .95, "#c9d6c4", "#ffffff", 0, .22 * g) for i in range(4)]
        person(c, lerp(250, 520, ease(L.s(1) / 7)), 1010, 470, "man", rim="#f0c9a0"); lamp(c, lerp(250, 520, ease(L.s(1) / 7)) + 96, 820, t); c.restore(); fog(c, t, 760, .5, "#a9b8a8"); note(c, "John White", 1050, 330, L.q(1, 1) * (1 - L.q(2, .5)), 80, sub="Governor of the colony"); c.restore()
    if L.s(4) > -.4: group_alpha(c, ease((L.s(4) + .4) / .5)); c.save(); zoom(c, 1.02 + .02 * max(0, L.s(4)), 1200, 540); post(c, 1, t, 1); c.restore(); c.restore()


def s_title(c, t, L):
    c.clear(rgb("#030507").toColor()); put(c, layer(_wood, "night"), 0, 0, .7); fog(c, t, 760, .4, "#7f9a90"); shut(c, .25); k, a = ease(L.q(0, 1.4)), ease(L.q(1, 1.2))
    text(c, "STRANGE ON RECORD", 960, 480, 104, BONE, k, "c", 24, 20 - 10 * k); line(c, [(960 - 330 * k, 540), (960 + 330 * k, 540)], BLOOD, 3); text(c, "CASE THREE", 960, 612, 34, AMBER, k, "c", 10, 8); text(c, "The Lost Colony of Roanoke", 960, 704, 70, BONE, a, "c", 18, 3)


VA, LON, NC = (-38, 43, 16.5), (-4, 50.2), (-75.5, 35.9)
SEAWAY = (LON, (-16, 38), (-36, 24), (-60, 18.5), (-70, 25), NC)


def _easel(c):
    vgrad(c, ((0, "#0e0c0a"), (.6, "#2c2218"), (1, "#070504"))); glow(c, 1300, 380, 800, "#e2b070", .45); rect(c, 1420, 170, 330, 420, "#8fa6a2"); line(c, [(1585, 170), (1585, 590)], "#0a0806", 12); line(c, [(1420, 380), (1750, 380)], "#0a0806", 12); c.drawRect(skia.Rect(1420, 170, 1750, 590), stroke("#0a0806", 18))
    for a, b in (((850, 960), (980, 250)), ((1130, 960), (1000, 250)), ((990, 250), (990, 900))): line(c, [a, b], "#0a0705", 14)
    c.save(); c.translate(990, 500); c.rotate(-3); rect(c, -210, -160, 420, 320, "#dccb9e", 1, 3); [line(c, smooth([(-170, 60 + i * 18), (-60, 30 + i * 20), (60, 70 + i * 12), (180, 40 + i * 18)]), "#5d7a74", 5, .6) for i in range(4)]; line(c, smooth([(-120, 20), (-90, -70), (-20, -96), (60, -60), (70, 20)]), "#6b4a2a", 6, .8); c.restore()


def s_voyage(c, t, L):
    put(c, layer(_map, *VA)); A, B = P2(VA, LON), P2(VA, NC); q = route(c, VA, SEAWAY, ease((t - .3) / 6)); c.drawCircle(*A, 9, fill(AMBER)); c.drawCircle(*q, 8, fill(BONE)); text(c, "England", A[0] + 26, A[1] + 8, 38, BONE, 1, "l", 10); text(c, "North America", 330, 300, 34, PALE, .8, "c", 8, 3); stamp(c, "Summer, 1587", "Crossing the Atlantic", t - .3, 1 - L.q(1, .6))
    if L.s(1) > 0: s = L.s(1); group_alpha(c, ease(L.q(1, .9))); sky(c, t, DAWN, None, 4, "#3a4048"); sea(c, t, 660, start=0, amp=11); ship(c, lerp(1150, 880, ease(s / 9)), 690 + 7 * sin(t), 1.05, 3 * sin(t * .8), t, rim="#e8c79a"); sea(c, t, 660, start=2, amp=11); note(c, "More than 100 settlers", 960, 250, L.q(1, 1.2), 72); c.restore()
    if L.s(2) > 0: group_alpha(c, ease(L.q(2, .8))); c.save(); zoom(c, 1.02 + .008 * L.s(2)); put(c, layer(_easel)); person(c, 660, 990, 640, "man", rim="#f0c9a0", arm=.25 + .06 * sin(t * 2)); c.restore(); note(c, "John White", 330, 330, L.q(2, 1), 72, sub="Governor and artist"); c.restore()
    if L.s(3) > 0:
        group_alpha(c, ease(L.q(3, .8))); chart(c, t, L.q(4, .8)); label(c, "Chesapeake Bay", (CHE[0] - .12, 36.05), L.q(3, .8), 40, "r"); label(c, "the plan, farther north", (CHE[0] - .12, 36.0), L.q(3, 1.2), 26, "r"); trail(c, (-75.35, 35.5), (-75.45, 36.14), L.q(3, 2) * (1 - L.q(4, .5)), "#3a5a52", -20)
        if L.s(4) > 0: trail(c, (-75.2, 35.6), (-75.62, 35.88), L.q(4, 1.2), BLOOD, 30); pin(c, *G(ROA), t, k=ease(L.q(4, 1)))
        c.restore()


def _village(c, kind="eve"):
    put(c, layer(_wood, kind)); [longhouse(c, x, y, s) for x, y, s in ((420, 800, .8), (860, 780, .7), (1290, 795, .78), (1690, 830, .9))]; grass(c, 870, 220, (16, 60), "#0c130f", "#8a8a5c", 11)


def soldier(c, x, y, h, a=1., rim="#c9b48a", side=1): person(c, x, y, h, "man", "#060908", rim, side, a); line(c, [(x + 58 * h / 400 * side, y), (x + 70 * h / 400 * side, y - h * 1.35)], "#060908", 7, a); shape(c, [(x + 62 * h / 400 * side, y - h * 1.33), (x + 70 * h / 400 * side, y - h * 1.46), (x + 80 * h / 400 * side, y - h * 1.33)], rim, a)


def _fort(c):
    put(c, layer(_wood, "mist")); fence(c, 240, 1700, 790, 210, seed=9, skip=(3, 4, 11, 19, 20, 21, 27)); cottage(c, 960, 860, 1.15, lit=0); grass(c, 900, 420, (40, 150), "#141c15", "#8a9a70", 14); grass(c, 1010, 200, (60, 170), "#0c130f", "#6f8060", 15)


def s_past(c, t, L):
    c.save(); zoom(c, 1.02 + .004 * t); put(c, layer(_village, "eve")); [person(c, 640 + i * 230, 930 + 10 * (i % 2), 200 if i != 2 else 130, "woman" if i == 1 else "child" if i == 2 else "man" if 0 else "woman", rim="#e2a24a", side=1 if i % 2 else -1) for i in range(3)]; fire(c, 1010, 920, .6, t); c.restore(); m = ease(L.q(1, 1.2))
    if m: [soldier(c, lerp(-300, 150 + i * 120, m), 1030 + 12 * (i % 2), 460, side=1) for i in range(5)]
    note(c, "1585–1586", 1250, 280, L.q(1, 1) * (1 - L.q(2, .5)), 80, sub="The first English soldiers")
    if L.s(2) > 0: group_alpha(c, ease(L.q(2, .8))); vgrad(c, DARKN); put(c, layer(_wood, "night"), a=.8); fire(c, 960, 900, max(.25, .8 - .1 * L.s(2)), t, .8); note(c, "Wingina", 960, 420, L.q(2, 1), 120, sub="Killed in 1586"); c.restore()
    if L.s(3) > 0:
        s = L.s(3); group_alpha(c, ease(L.q(3, .8))); c.save(); zoom(c, 1.02 + .008 * s); put(c, layer(_fort)); a = 1 - ease(L.q(4, .8) if L.s(4) > 0 else 0); [soldier(c, 330 + i * 92, 940 + 10 * (i % 3), 210, a * ease((s - i * .07) / .5), side=1 if i % 2 else -1) for i in range(15)]; c.restore()
        note(c, "About 15 men", 960, 290, L.q(3, 1) * (1 - L.q(4, .4)), 88)
        if L.s(4) > 0: fog(c, t, 700, .8, "#a9b8a8"); note(c, "Only one man's bones", 960, 330, L.q(4, 1), 88, RED)
        c.restore()


def s_howe(c, t, L):
    c.save(); zoom(c, 1.02 + .006 * t); put(c, layer(_shore, "eve")); [line(c, [(x, y + 3 * sin(t * 2 + x)), (x + 120, y + 3 * sin(t * 2 + x))], "#e8c79a", 2, .25) for x, y in ((300, 700), (720, 730), (1180, 690), (1500, 745))]
    line(c, [(900, 1000), (1040, 610)], "#0b0a07", 13); line(c, [(904, 1000), (1043, 612)], "#c79a62", 2, .6); [line(c, [(1040, 612), (1040 + d * 24, 560)], "#0b0a07", 8) for d in (-1, 1)]; rect(c, 1130, 850, 150, 100, "#1a140c", 1, 14); [line(c, [(1130 + i * 30, 852), (1136 + i * 28, 948)], "#c79a62", 3, .4) for i in range(6)]; c.restore(); grass(c, 1020, 200, (60, 190), t=t, x1=700); note(c, "George Howe", 1450, 330, L.q(0, 1.2), 76, sub="Late July, 1587")
    if L.s(1) > 0:
        s = L.s(1); group_alpha(c, ease(L.q(1, .8))); c.save(); zoom(c, 1.02 + .006 * s); put(c, layer(_village, "night")); f = 1 - ease(L.q(2, 1.4)); [(soldier(c, lerp(-200, 180 + i * 130, ease(s / 4)), 1020 + 10 * (i % 2), 400, f), lamp(c, lerp(-200, 180 + i * 130, ease(s / 4)) + 70, 760, t, f)) for i in range(5)]
        k = ease(L.q(2, 1.4)); glow(c, 1230, 880, 420, "#e2822a", .55 * k); [person(c, 1010 + i * 150, 960 + 8 * (i % 2), (230, 240, 150, 225)[i], ("woman", "woman", "child", "woman")[i], rim=AMBER, side=-1 if i % 2 else 1, a=k) for i in range(4)]; c.restore(); note(c, "The wrong village", 960, 280, L.q(1, 2.2) * (1 - L.q(2, .5)), 92, RED); note(c, "The Croatoan", 960, 280, L.q(2, 1), 92, sub="Friends of the settlers"); c.restore()
    if L.s(3) > 0: group_alpha(c, ease(L.q(3, .8))); c.save(); zoom(c, 1.02 + .008 * L.s(3)); put(c, layer(_yard, "mist", 3)); person(c, 700, 1010, 520, "man", rim="#f0c9a0"); manteo(c, 1010, 1010, 520); c.restore(); note(c, "Manteo", 1430, 340, L.q(3, 1), 88, sub="A Croatoan man"); c.restore()


def manteo(c, x, y, h, side=-1, a=1., rim="#f0c9a0"):
    """모자 없이 어깨에 망토를 두른 사람. 얼굴 생김새는 그리지 않는다"""
    c.save(); c.translate(x, y); c.scale(h / 400 * side, h / 400); p = fill("#0a0f0d", a)
    for d in (-1, 1): line(c, [(d * 18, -140), (d * 22, -4)], "#0a0f0d", 34, a)
    q = smooth([(-66, -110), (-72, -230), (-54, -304), (-18, -326), (20, -326), (54, -302), (66, -230), (58, -120)], n=7); c.drawPath(poly(q), p); c.drawOval(skia.Rect(-29, -392, 29, -322), p); c.drawPath(poly(smooth([(-28, -360), (-22, -400), (6, -406), (28, -374)], n=5)), p); line(c, [(-30, -372), (-44, -300)], "#0a0f0d", 13, a)
    line(c, smooth([(28, -376), (30, -345), (18, -322)]), rim, 4, .85 * a); line(c, smooth([(54, -302), (66, -230), (58, -120)]), rim, 4, .8 * a); line(c, smooth([(-60, -262), (0, -216), (60, -250)]), rim, 3, .4 * a); c.restore()


def _room(c):
    vgrad(c, ((0, "#0c0a08"), (.6, "#33261a"), (1, "#080504"))); [rect(c, x, 118, 34, 760, "#0c0906") for x in (160, 700, 1260, 1720)]; line(c, [(0, 250), (W, 250)], "#0c0906", 30); rect(c, 1360, 330, 250, 230, "#1c2c34"); c.drawRect(skia.Rect(1360, 330, 1610, 560), stroke("#0c0906", 16)); line(c, [(1485, 330), (1485, 560)], "#0c0906", 10); rect(c, 0, 880, W, 220, "#070504"); line(c, [(0, 880), (W, 880)], "#c79a62", 2, .35)


def cradle(c, x, y, s, t):
    c.save(); c.translate(x, y); c.rotate(3 * sin(t * 1.5)); c.scale(s, s); shape(c, smooth([(-150, -110), (-130, 0), (130, 0), (150, -110)], n=6), "#1a120a"); line(c, [(-150, -110), (150, -110)], "#c79a62", 5, .7); shape(c, smooth([(-120, -108), (-60, -150), (60, -146), (124, -108)], n=6), "#d8c49a", .85); c.drawCircle(-78, -138, 24, fill("#e6c79c")); c.drawPath(poly(smooth([(-150, -110), (-160, -200), (-90, -220), (-66, -170)], n=6)), fill("#1a120a")); c.drawArc(skia.Rect(-160, -40, 160, 40), 20, 140, False, stroke("#1a120a", 14)); c.restore()


def keg(c, x, y, s=1.):
    c.save(); c.translate(x, y); c.scale(s, s); shape(c, smooth([(-60, 0), (-76, -80), (-60, -160), (60, -160), (76, -80), (60, 0)], True, 6), "#2a1d10"); [line(c, smooth([(-68, -160 * u), (0, -160 * u + 12), (68, -160 * u)]), "#c79a62", 5, .5) for u in (.2, .8)]; c.drawOval(skia.Rect(-58, -174, 58, -146), fill("#050302")); c.drawOval(skia.Rect(-58, -174, 58, -146), stroke("#c79a62", 3, .6)); c.restore()


def s_baby(c, t, L):
    c.save(); zoom(c, 1.03 + .004 * t, 960, 600); put(c, layer(_room)); person(c, 640, 960, 460, "woman", rim=AMBER); cradle(c, 960, 950, 1.1, t); person(c, 1290, 970, 500, "man", rim=AMBER, side=-1); lamp(c, 1130, 640, t, 1, 2); line(c, [(1130, 650), (1130, 900)], "#0c0906", 12); c.restore()
    note(c, "Eleanor Dare", 640, 330, L.q(0, 1.2) * (1 - L.q(1, .5)), 72, sub="White's daughter"); note(c, "Virginia Dare", 960, 235, L.q(1, 1) * (1 - L.q(3, .4)), 88, "#f6d9a8", sub="Born August 18, 1587")
    if L.s(3) > 0: group_alpha(c, ease(L.q(3, .8))); c.save(); zoom(c, 1.02 + .008 * L.s(3)); put(c, layer(_yard, "mist", 0)); [keg(c, 520 + i * 200, 950 + 14 * (i % 2), 1.15) for i in range(5)]; c.restore(); note(c, "Not enough supplies", 960, 330, L.q(3, 1) * (1 - L.q(4, .5)), 84, RED); c.restore()
    if L.s(4) > 0: group_alpha(c, ease(L.q(4, .8))); c.save(); zoom(c, 1.02 + .008 * L.s(4)); put(c, layer(_yard, "eve", 4)); crowd(c, 980, 1, 9, 340, 640, 130); person(c, 350, 1010, 460, "man", rim="#f0c9a0"); c.restore(); note(c, "“Go home. Bring help.”", 960, 290, L.q(4, 1), 72, sub="Not an exact quote"); c.restore()
    if L.s(5) > 0: s = L.s(5); group_alpha(c, ease(L.q(5, .8))); put(c, layer(_shore, "eve")); ship(c, lerp(1050, 1420, ease(s / 9)), 690, lerp(.55, .34, ease(s / 9)), 1.5 * sin(t), t, col="#12181a", rim="#e8c79a"); crowd(c, 960, 1, 8, 260, 260, 100); grass(c, 1020, 260, (40, 130), t=t); note(c, "Late August, 1587", 960, 270, L.q(5, 1), 72); c.restore()


def _plank(c):
    vgrad(c, ((0, "#1a140c"), (1, "#0a0704"))); p = skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 200), skia.Point(0, 880)], [rgb(k).toColor() for k in ("#4a3a24", "#8a7248", "#6b5636", "#2a2012")])); c.drawRoundRect(skia.Rect(260, 200, 1660, 880), 30, 30, p); r = np.random.default_rng(6); [line(c, smooth([(x, y), (x + 200, y + r.uniform(-8, 8)), (x + 460, y + r.uniform(-10, 10))]), "#1a140c", r.uniform(2, 5), .4) for x, y in r.uniform((270, 220), (1200, 860), (54, 2))]


def cross(c, x, y, s, k, col="#120c05", dash=False):
    """넓은 끝을 가진 십자가"""
    c.save(); c.translate(x, y); c.scale(s, s); q = [p for a in range(4) for p in ((cos(a * TAU / 4 - .3) * 100, sin(a * TAU / 4 - .3) * 100), (cos(a * TAU / 4) * 84, sin(a * TAU / 4) * 84), (cos(a * TAU / 4 + .3) * 100, sin(a * TAU / 4 + .3) * 100), (cos(a * TAU / 4 + TAU / 8) * 16, sin(a * TAU / 4 + TAU / 8) * 16))]
    if dash: p = stroke(col, 5, k); p.setPathEffect(skia.DashPathEffect.Make([16, 14], 0)); c.drawPath(poly(q), p)
    else: c.save(); c.translate(3, 4); shape(c, q, "#d8bd86", .5 * k); c.restore(); shape(c, q, col, k)
    c.restore()


def s_code(c, t, L):
    c.save(); zoom(c, 1.02 + .005 * t); put(c, layer(_plank)); glow(c, 960 + 200 * sin(t * .4), 480, 800, "#ffd9a0", .28); carve(c, "PLACE NAME", 960, 700, 130, L.q(1, 2.6)); cross(c, 960, 400, 1.3, ease(L.q(2, 1))); c.restore(); a = 1 - L.q(1, .5)
    if a > 0: note(c, "A secret signal", 960, 570, L.q(0, 1.2) * a, 110)
    note(c, "= We have moved", 960, 830, L.q(1, 2) * (1 - L.q(2, .4)), 56); note(c, "= Danger", 1290, 420, L.q(2, 1), 76, RED)
    if L.s(3) > 0: group_alpha(c, ease(L.q(3, .8))); chart(c, t); pin(c, *G(ROA), t); trail(c, (-75.76, 35.93), (-76.62, 35.86), L.q(3, 2.5), BLOOD, -50); label(c, "about 50 miles inland?", (-76.2, 35.7), L.q(3, 2), 44, "c"); c.restore()


VE = (-5, 47, 46)


def s_war(c, t, L):
    put(c, layer(_map, *VE)); A, B = P2(VE, (-4.1, 50.35)), P2(VE, (-9.1, 38.7)); [text(c, s, *P2(VE, p), 38, BONE, 1, "c", 10) for s, p in (("England", (-1.3, 52)), ("Spain", (-4, 42)), ("France", (2.4, 46.8)))]; route(c, VE, ((-25, 49), (-15, 49.6), (-4.6, 50.1)), ease(t / 3)); c.drawCircle(*A, 9, fill(AMBER)); stamp(c, "November 1587", "White returns to England", t - .4, 1 - L.q(1, .6))
    if L.s(1) > 0:
        s = L.s(1); group_alpha(c, ease(L.q(1, .9))); sky(c, t, ((0, "#160d0c"), (.45, "#4a2a22"), (.62, "#b06a42"), (1, "#160f0e")), None, 6, "#1c1210"); [ship(c, 130 + i * 190 + s * 8, 640 + (i % 3) * 14, .3 + .05 * (i % 3), 1.5 * sin(t + i), t, col="#140d0b", rim="#d08a5a") for i in range(10)]; sea(c, t, 660, ("#5a3a30", "#34211c", "#1f1412", "#0c0807"), 12); [ship(c, 300 + i * 620 + s * 14, 770, .8, 2.5 * sin(t * .8 + i), t, col="#0a0605", rim="#d08a5a") for i in range(3)]; sea(c, t, 760, ("#1f1412", "#150d0b", "#0f0908", "#080505"), 12, start=2); note(c, "The Spanish Armada", 960, 250, L.q(1, 1.2), 84); c.restore()
    if L.s(2) > 0: group_alpha(c, ease(L.q(2, .9))); vgrad(c, EVE); [cottage(c, 160 + i * 210, 640, .8, lit=1) for i in range(9)]; [ship(c, 330 + i * 420, 700, .62, .8 * sin(t + i), t, rim="#c79a62", sails=0) for i in range(4)]; sea(c, t, 710, amp=6); person(c, 960, 1010, 380, "man", rim="#f0c9a0"); note(c, "Every ship is needed", 960, 270, L.q(2, 1.2), 76); c.restore()
    if L.s(3) > 0:
        s = L.s(3); m = L.d(3); b = ease((s - m * .5) / .8); group_alpha(c, ease(L.q(3, .8))); sky(c, t, ((0, "#0a141b"), (.45, "#2d444a"), (.62, "#6f8784"), (1, "#0c1a20")), None, 8); x = 620 + 60 * s - 220 * max(0, s - m * .62); ship(c, x, 700, .5, 4 * sin(t), t); ship(c, x - 260, 716, .4, 4 * sin(t + 1), t); c.save(); c.translate(1560 - 40 * s, 0); c.scale(-1, 1); ship(c, 0, 720, 1.05, 2 * sin(t * .7), t, col="#0a0605", rim="#d08a5a"); c.restore(); sea(c, t, 690, start=1)
        for i in range(3): u = s - m * .5 - i * .5; glow(c, 1350 - i * 50 - 40 * s, 640, 160, "#ffb060", .9 * math.exp(-u * 4)) if u > 0 else None
        note(c, "1588: a failed attempt", 960, 260, L.q(3, 1), 76); c.restore()
    if L.s(4) > -.4: s = max(0, L.s(4)); group_alpha(c, ease((L.s(4) + .4) / .5)); c.clear(rgb("#050709").toColor()); glow(c, 960, 560, 800, "#7a2a22", .35); text(c, str(min(1590, 1587 + int(s * 1.5))), 960, 640, 380, BONE, 1, "c", 20); c.restore()


def _island(c):
    put(c, layer(_shore, "night")); forest(c, 660, 60, (60, 150), -40, W + 40, "#050b0d", 7, 0)


def s_night(c, t, L):
    sky(c, t, EVE, None, 3); forest(c, 646, 70, (24, 60), 500, W + 40, "#1a2422", 7, 0); [ship(c, x, 690, .55, 2 * sin(t * .8 + x), t, rim="#c79a62") for x in (430, 820)]; sea(c, t, 690, amp=12); stamp(c, "August 1590", "Off the coast of Roanoke", t - .4, 1 - L.q(1, .6))
    if L.s(1) > 0:
        s = L.s(1); r = ease((s - 1.4) / 1.6); group_alpha(c, ease(L.q(1, .7))); sky(c, t, ((0, "#0a1116"), (.5, "#2d3f45"), (.65, "#667a78"), (1, "#0a1418")), None, 5, "#0a1118", .4); sea(c, t * 1.4, 600, amp=34); rowboat(c, 900 + 30 * s, 740 + 24 * sin(t * 1.7) + 30 * r, 1.5, lerp(8 * sin(t * 1.7), 168, r), 7 if r < .25 else 0, oars=r < .2, t=t); sea(c, t * 1.4, 640, amp=34, start=2); rain(c, t, 90, .15); note(c, "7 men lost", 960, 270, L.q(1, 3.6) if s > 2.4 else 0, 84, RED); c.restore()
    if L.s(2) > 0:
        s = L.s(2); group_alpha(c, ease(L.q(2, .9))); c.save(); zoom(c, 1.02 + .003 * s, 1200, 600); put(c, layer(_island)); q = 1 - .85 * ease(L.q(4, 2.5)); glow(c, 1330, 610, 430 + 30 * sin(t * 5), "#e2702a", .8 * q); glow(c, 1330, 640, 130 + 14 * sin(t * 9), "#ffc070", q); [line(c, [(1300 - 30 * i % 70, 690 + i * 18), (1360 + 20 * i % 60, 690 + i * 18)], "#e2902a", 3, .4 * q) for i in range(5)]; c.restore(); rect(c, 0, 760, W, 340, "#060d11"); sea(c, t, 780, amp=8, start=1)
        rowboat(c, 620, 860 + 6 * sin(t * 1.2), 1.7, 1.5 * sin(t), 6, oars=False, rim="#e2902a")
        if L.s(3) > 0 and L.s(4) < 0: line(c, [(720, 742), (830, 700)], "#c79a62", 9); shape(c, [(818, 694), (880, 640), (912, 728), (834, 712)], "#c79a62"); [c.drawArc(skia.Rect(860 - 60 - 420 * u, 690 - 40 - 300 * u, 860 + 60 + 420 * u, 690 + 40 + 300 * u), -50, 70, False, stroke(BONE, 4, .7 * (1 - u))) for i in range(3) for u in [((L.s(3) * .5 + i / 3) % 1)]]
        note(c, "A fire on the island", 960, 280, L.q(2, 1.2) * (1 - L.q(3, .5)), 76, "#ffc070"); note(c, "No answer", 960, 300, L.q(4, 1.6), 110, RED); c.restore()


def _bark(c):
    vgrad(c, ((0, "#5d6d5e"), (1, "#1c251d"))); forest(c, 760, 20, (400, 760), col="#36463a", seed=9, snow=0); p = skia.Paint(AntiAlias=True); p.setShader(skia.GradientShader.MakeLinear([skia.Point(460, 0), skia.Point(1460, 0)], [rgb(k).toColor() for k in ("#0c0a07", "#4a4032", "#7a6b52", "#4a4032", "#0e0b07")])); q = [*smooth([(520, -20), (500, 400), (470, 800), (400, H + 40)]), *smooth([(1540, H + 40), (1450, 800), (1430, 400), (1420, -20)])]; c.drawPath(poly(q), p); r = np.random.default_rng(17); c.save(); c.clipPath(poly(q))
    for _ in range(170): x, y = r.uniform(440, 1480), r.uniform(-60, H); line(c, smooth([(x, y), (x + r.uniform(-14, 14), y + 60), (x + r.uniform(-20, 20), y + r.uniform(90, 190))]), "#120e08", r.uniform(3, 9), .6)
    c.drawOval(skia.Rect(620, 330, 1310, 730), fill("#8a7650", .85, 26)); c.restore()


def s_morning(c, t, L):
    c.save(); zoom(c, 1.02 + .004 * t); put(c, layer(_wood, "dawn")); r = np.random.default_rng(3)
    for x in (640, 980, 1300): line(c, smooth([(x, 800), (x + 10, 640), (x - 14, 500)]), "#0c0906", 22); line(c, [(x + 4, 640), (x + 60, 560)], "#0c0906", 10); fire(c, x + 40, 830, .35, t + x, .8)
    for i in range(12): u = (t * .1 + i / 12) % 1; c.drawCircle(640 + (i % 3) * 330 + 60 * sin(u * 5 + i), 790 - 520 * u, 30 + 110 * u, fill("#c9c4b4", .2 * (1 - u), 24))
    c.restore()
    if L.s(1) > 0: group_alpha(c, ease(L.q(1, .8))); vgrad(c, ((0, "#a18a66"), (1, "#5d4c34"))); [line(c, smooth([(x, y), (x + 200, y - 10), (x + 420, y + 6)]), "#d8c090", 3, .25) for x, y in np.random.default_rng(2).uniform((-200, 100), (W, H), (60, 2))]; prints(c, [(300, 1000), (760, 800), (1130, 560), (1500, 220)], L.q(1, 2.6), (64, 38), "#3a2d1c", 3); note(c, "Fresh footprints", 520, 330, L.q(1, 1), 72); c.restore()
    if L.s(2) > 0: s = L.s(2); group_alpha(c, ease(L.q(2, .8))); c.save(); zoom(c, 1 + .012 * s, 960, 540); put(c, layer(_bark)); glow(c, 960, 500, 640, "#ffe0a8", .25); carve(c, "CRO", 966, 620, 250, (s - L.d(2) * .42) / 1.1, gap=34); c.restore(); c.restore()
    if L.s(3) > 0:
        group_alpha(c, ease(L.q(3, .8))); vgrad(c, ((0, "#0b0a09"), (1, "#040303"))); glow(c, 960, 520, 800, "#e2a24a", .3 + .25 * ease(L.q(4, 2))); k = ease(L.q(4, .8)) if L.s(4) > 0 else 0; text(c, "August 18, 1590", 960, lerp(570, 330, k), 120, BONE, 1, "c", 16)
        if k: person(c, 960, 930, 330, "child", "#0a0806", AMBER, a=k); c.drawCircle(960, 700, 190, fill("#f6d9a8", .05 * k, 40)); text(c, "Virginia Dare", 1290, 640, 60, "#f6d9a8", k, "l", 10); text(c, "3 years old", 1290, 710, 42, BONE, k, "l", 10)
        c.restore()


def _ruin(c):
    vgrad(c, ((0, "#3a4634"), (1, "#121811"))); grass(c, 500, 200, (60, 200), "#28341f", "#6f8060", 21); rect(c, 0, 520, W, 580, "#1a2217"); grass(c, 640, 260, (60, 180), "#1c2618", "#7c8a5c", 22)
    c.save(); c.translate(620, 760); c.rotate(-7); rect(c, -260, -36, 540, 120, "#0a0a07", .6, 8, 20); shape(c, [(-250, 40), (-20, 58), (-10, -70), (-240, -96)], "#c9b98e"); shape(c, [(250, 32), (-20, 58), (-10, -70), (230, -100)], "#b8a67a"); [line(c, [(-222, -66 + i * 22), (-36, -46 + i * 20)], "#5b4a36", 5, .35) for i in range(4)]; [line(c, smooth([(20, -50 + i * 24), (120, -60 + i * 22), (214, -70 + i * 22)]), "#5b7a74", 5, .4) for i in range(4)]; shape(c, [(120, 44), (180, 10), (230, 60), (262, 120), (170, 110)], "#d2c49c"); c.restore()
    q = smooth([(1170, 560), (1250, 520), (1300, 548), (1350, 520), (1440, 556), (1462, 680), (1420, 820), (1200, 826), (1150, 690)], True, 7); shape(c, q, "#6a5c4c"); line(c, q, "#c79a72", 4, .6); line(c, smooth([(1302, 552), (1312, 690), (1306, 822)]), "#2a1f16", 7); r = np.random.default_rng(4); c.save(); c.clipPath(poly(q)); [c.drawOval(skia.Rect.MakeXYWH(x, y, w, w * .6), fill("#a3552a", .55, 7)) for x, y, w in r.uniform((1140, 510, 30), (1440, 800, 110), (26, 3))]; c.restore(); grass(c, 930, 330, (50, 230), "#0f160d", "#7c8a5c", 24)


def s_post(c, t, L):
    c.save(); zoom(c, 1.02 + .006 * t); put(c, layer(_yard, "mist")); a = ease(L.q(1, 2.4)); [cottage(c, 330 + i * 420, 890, .95, "#c9d6c4", "#ffffff", 0, .4 * (1 - a) * ease(L.q(1, .6))) for i in range(4)] if L.s(1) > 0 else 0; person(c, 960, 1020, 430, "man", rim="#f0c9a0"); c.restore(); fog(c, t, 760, .45, "#a9b8a8"); note(c, "The houses are gone", 960, 270, L.q(1, 1.2), 76)
    if L.s(2) > 0: group_alpha(c, ease(L.q(2, .8))); c.save(); zoom(c, 1.03 + .008 * L.s(2), 1000, 640); put(c, layer(_ruin)); c.restore(); note(c, "Torn books", 620, 370, L.q(2, 2.4), 56); note(c, "Rusted armor", 1310, 370, L.q(2, 3.6), 56); c.restore()
    if L.s(3) > 0:
        s = L.s(3); n = L.s(4); group_alpha(c, ease(L.q(3, .8))); c.save(); zoom(c, 1.02 + .006 * s, 1180, 540); post(c, .12 * ease(s / 2) if n < 0 else .12 + .88 * n / .8, t, ease(L.q(5, .8)) if L.s(5) > 0 else 0); k = ease(L.q(5, 1)) if L.s(5) > 0 else 0
        if k: cross(c, 1220, 330, 1.05, .75 * k * (.7 + .3 * sin(t * 3)), "#ffb09a", True)
        c.restore(); note(c, "No cross", 430, 420, k, 96, RED, sub="No sign of danger"); c.restore()


def s_island(c, t, L):
    chart(c, t); pin(c, *G(ROA), t); trail(c, (ROA[0] + .04, 35.82), (CRO[0] + .04, CRO[1] + .05), L.q(0, 3), BLOOD, 60); k = L.q(0, 1.6); label(c, "Croatoan", (CRO[0] - .1, CRO[1] + .12), k, 56, "r", "#8c1f18"); label(c, "about 50 miles", (-75.36, 35.56), L.q(0, 2.6), 36, "l"); label(c, "now Hatteras Island", (CRO[0] - .1, CRO[1] + .06), L.q(1, 1), 34, "r")
    if L.s(1) > 0: pin(c, *G(CRO), t, k=ease(L.q(1, .8)))
    if L.s(2) > 0: group_alpha(c, ease(L.q(2, .9))); c.save(); zoom(c, 1.02 + .006 * L.s(2)); put(c, layer(_shore, "eve")); [longhouse(c, x, y, s) for x, y, s in ((980, 850, .75), (1300, 840, .7), (1640, 870, .85))]; manteo(c, 560, 1000, 420, 1); [person(c, 800 + i * 330, 960, 220, "woman" if i != 1 else "child", rim=AMBER) for i in range(3)]; c.restore(); grass(c, 1030, 230, (40, 150), t=t); note(c, "The home of Manteo's people", 960, 270, L.q(2, 1.2), 68); c.restore()
    if L.s(3) > 0: group_alpha(c, ease(L.q(3, .8))); c.save(); zoom(c, 1.02 + .008 * L.s(3)); put(c, layer(_shore, "dawn")); glow(c, 1500, 600, 760, "#ffd9a0", .5 * ease(L.q(3, 2.5))); person(c, 640, 1000, 480, "man", rim="#ffe0b0"); c.restore(); grass(c, 1030, 200, (40, 150), t=t); note(c, "“I will find them there.”", 1280, 340, L.q(3, 1.4), 60, sub="Imagined words"); c.restore()


def s_storm(c, t, L):
    w = ease(L.q(1, 2)); sky(c, t, ((0, "#0a1217"), (.5, "#25383f"), (.65, "#4d615f"), (1, "#0a1418")), None, 2, "#070c10", .3 + .3 * w); sea(c, t * (1 + .4 * w), 640, amp=14 + 30 * w); ship(c, 960 - 40 * L.s(1) * (L.s(1) > 0), 690 + (10 + 22 * w) * sin(t * 1.3), .95, (3 + 9 * w) * sin(t * 1.1), t, torn=w > .6, rim="#7aa3a8"); sea(c, t * (1 + .4 * w), 660, amp=14 + 30 * w, start=2); rain(c, t, int(260 * w), .3)
    f = math.sin(t * 2.3) * math.sin(t * 7.1); c.drawRect(skia.Rect(0, 0, W, H), fill("#cfe3ec", .35 * w * max(0, f - .8) * 5)); note(c, "To Croatoan", 960, 260, L.q(0, 1) * (1 - L.q(1, .5)), 80)
    if L.s(2) > 0: group_alpha(c, ease(L.q(2, .9))); put(c, layer(_map, *VA)); q = route(c, VA, ((-75.5, 35.9), (-60, 39), (-38, 43), (-18, 48), LON), ease(L.s(2) / 3.4), "#a9c6b4"); c.drawCircle(*q, 8, fill(BONE)); x, y = P2(VA, NC); c.drawCircle(x, y, 9, fill(BLOOD)); text(c, "Croatoan", x + 26, y + 40, 36, RED, 1, "l", 10); text(c, "England", P2(VA, LON)[0] + 26, P2(VA, LON)[1] + 8, 38, BONE, 1, "l", 10); c.restore()
    if L.s(3) > -.4: group_alpha(c, ease((L.s(3) + .4) / .5)); c.save(); zoom(c, 1.02 + .006 * max(0, L.s(3)), 1100, 540); put(c, layer(_room)); glow(c, 1485, 450, 420, "#8fb0bd", .4); person(c, 1180, 1010, 520, "man", rim="#9fc4d0", side=1); lamp(c, 500, 820, t, max(.15, 1 - L.s(3) * .12), 1.4); line(c, [(500, 830), (500, 940)], "#0c0906", 14); c.restore(); c.restore()
    if L.s(4) > 0: group_alpha(c, ease(L.q(4, 1))); put(c, layer(_yard, "night")); fog(c, t, 740, .6, "#7f9a90"); note(c, "Never proven", 960, 330, L.q(4, 1.2), 96); c.restore()


def s_powhatan(c, t, L):
    chart(c, t); pin(c, *G(ROA), t); text(c, "?", 700, 680, 420, "#8c1f18", .85 * ease(L.q(0, 1)), "c")
    if L.s(1) > 0: group_alpha(c, ease(L.q(1, .9))); c.save(); zoom(c, 1.02 + .006 * L.s(1)); put(c, layer(_shore, "eve")); fence(c, 760, 1700, 850, 200, seed=2); [cottage(c, 900 + i * 220, 690, .6) for i in range(4)]; fence(c, 640, 1800, 900, 170, seed=7); ship(c, 330, 720, .5, 1.5 * sin(t), t, rim="#e8c79a"); c.restore(); grass(c, 1020, 230, (40, 130), t=t); note(c, "Jamestown, 1607", 960, 270, L.q(1, 1.2), 84); c.restore()
    if L.s(2) > 0:
        group_alpha(c, ease(L.q(2, .9))); c.save(); zoom(c, 1.03 + .006 * L.s(2)); vgrad(c, ((0, "#0c0a08"), (1, "#241a10"))); glow(c, 1450, 330, 900, AMBER, .5); c.save(); c.translate(740, 640); c.rotate(-5); rect(c, -430, -300, 860, 640, "#000000", .6, 4, 24); rect(c, -440, -310, 860, 640, "#d9cba8", 1, 4); r = np.random.default_rng(9); n = int(L.s(2) * 34)
        for i in range(min(n, 160)): u, v = i % 16, i // 16; line(c, smooth([(-390 + u * 48, -240 + v * 54), (-378 + u * 48, -254 + v * 54 + r.uniform(-6, 6)), (-358 + u * 48, -238 + v * 54)], n=4), "#3a2a18", 5, .7)
        i = min(n, 159); c.restore(); x, y = 740 - 390 + (i % 16) * 48 + 40, 640 - 220 + (i // 16) * 52 + 14 * sin(t * 14); line(c, [(x, y), (x + 150, y - 250)], "#efe6d0", 13); line(c, [(x, y), (x + 28, y - 46)], "#1a120a", 7); lamp(c, 1520, 420, t, 1, 2.2); c.restore(); note(c, "Powhatan", 1500, 660, L.q(2, 1.6) * (1 - L.q(3, .5)), 76, sub="A powerful chief"); note(c, "Secondhand", 1500, 660, L.q(3, 1), 76, RED); c.restore(); tag(c, "DISPUTED", L.q(2, .6))


def rock(c, x, y, s, seed, col="#6d6a60", a=1.):
    r = np.random.default_rng(seed); th = np.arange(9) * TAU / 9; q = smooth(np.stack([x + s * 1.2 * np.cos(th) * r.uniform(.85, 1.1, 9), y + s * .85 * np.sin(th) * r.uniform(.85, 1.1, 9)], 1), True, 6); c.save(); c.translate(8, 14); shape(c, q, "#000000", .6 * a, 14); c.restore(); shape(c, q, col, a); line(c, q[30:54] if len(q) > 54 else q, "#d8d2bd", 4, .4 * a); c.save(); c.clipPath(poly(q)); [c.drawCircle(x + r.uniform(-s, s), y + r.uniform(-s, s), r.uniform(2, s * .05 + 2), fill("#2c2a24", .35 * a)) for _ in range(50)]; c.restore()


def scratch(c, x, y, s, seed, n=6):
    """읽을 수 없는 새김 자국. 내용을 지어내지 않는다"""
    r = np.random.default_rng(seed)
    for i in range(n):
        u = -s * .62
        while u < s * .55: w = r.uniform(.05, .13) * s; line(c, [(x + u, y + (i - n / 2) * s * .17), (x + u + w, y + (i - n / 2) * s * .17 + r.uniform(-.05, .05) * s)], "#1f1c15", max(2, s * .02), .75); u += w + s * .05


def _table(c): vgrad(c, ((0, "#15110c"), (1, "#2c2114"))); [line(c, [(0, y), (W, y + 6)], "#0a0704", 5, .6) for y in range(200, 1080, 130)]


def s_stones(c, t, L):
    c.save(); zoom(c, 1.02 + .005 * t); put(c, layer(_table)); glow(c, 960, 420, 900, "#ffd9a0", .35); rock(c, 960, 550, 300, 5); scratch(c, 960, 480, 300, 8, 5); k = ease(L.q(1, 1)); carve(c, "E W D", 960, 750, 90, k * 1.01); c.restore(); note(c, "1937", 330, 420, L.q(0, 1.2) * (1 - L.q(1, .5)), 110); note(c, "Eleanor White Dare", 960, 190, L.q(1, 1.2) * (1 - L.q(2, .4)), 60, sub="Her initials")
    if L.s(2) > 0:
        group_alpha(c, ease(L.q(2, .8))); put(c, layer(_table)); glow(c, 960, 420, 900, "#ffd9a0", .3); r = np.random.default_rng(7); f = 1 - .85 * ease(L.q(4, 1.2))
        for i in range(32):
            x, y = 230 + (i % 8) * 208 + r.uniform(-20, 20), 260 + (i // 8) * 190 + r.uniform(-14, 14); a = ease((L.s(2) - i * .08) / .4)
            if a > 0 and i != 11: rock(c, x, y, 74, i, a=a * f); scratch(c, x, y, 74, i, 4) if a > .9 and f > .9 else 0
        rock(c, 854, 450, 74, 11); scratch(c, 854, 450, 74, 11, 4)
        if L.s(4) > 0: glow(c, 854, 450, 300, "#ffe0a8", .7 * ease(L.q(4, 1)))
        s = ease(L.s(3) / .35 - 1.5) if L.s(3) > 0 else 0
        if s and L.s(4) < .6: b = 1 - ease(L.q(4, .5)); c.save(); c.translate(960, 560); c.rotate(-9); c.scale(2 - s, 2 - s); rect(c, -330, -120, 660, 240, "#0a0704", .8 * s * b, 12); c.drawRoundRect(skia.Rect(-330, -120, 330, 120), 12, 12, stroke("#d8483a", 13, s * b)); text(c, "HOAX", 0, 58, 180, "#d8483a", s * b, "c", 0, 14); c.restore()
        note(c, "Still debated", 960, 800, L.q(4, 1.2), 76); c.restore()


def _swamp(c):
    vgrad(c, MIST); forest(c, 660, 30, (300, 560), col="#4f6058", seed=3, snow=0); rect(c, 0, 690, W, 400, "#22302b"); r = np.random.default_rng(6)
    for x, w in ((180, 80), (560, 60), (900, 92), (1330, 66), (1680, 84)):
        shape(c, smooth([(x - w * 1.9, 850), (x - w * .8, 700), (x - w * .5, 300), (x - w * .4, -20), (x + w * .4, -20), (x + w * .5, 300), (x + w * .8, 700), (x + w * 1.9, 850)], n=7), "#121a16"); [line(c, smooth([(x + d * w, 850), (x + d * w * .45, 690), (x + d * w * .3, 300)]), "#8a9a80", 3, .25) for d in (-1.2, -.5, .3, 1)]; [line(c, [(x + q, y), (x + q + 8, y + h)], "#7f8f78", 3, .4) for q, y, h in r.uniform((-w * 2.4, 130, 60), (w * 2.4, 260, 220), (12, 3))]; line(c, [(x - w * 1.7, 852), (x + w * 1.7, 852)], "#a9b8a8", 3, .4)
        line(c, smooth([(x - w * 2.6, 170), (x, 120), (x + w * 2.6, 180)]), "#121a16", 18)


def _rings(c):
    vgrad(c, ((0, "#0c0906"), (1, "#050302"))); r = np.random.default_rng(8); R = 1500; x, y = 420, 1240; c.drawCircle(x, y, R, fill("#c39a62"))
    while R > 40:
        c.drawCircle(x + 14 * sin(R / 90), y, R, stroke("#5b3a1c", r.uniform(2, 6), .75)); R -= r.uniform(16, 40) if not 900 < R < 960 else 11
    for _ in range(14): a = r.uniform(-1.5, -.05); line(c, [(x + 300 * cos(a), y + 300 * sin(a)), (x + 1480 * cos(a), y + 1480 * sin(a))], "#5b3a1c", 2, .25)


def _field(c):
    vgrad(c, ((0, "#4a3a28"), (.45, "#b08a54"), (.6, "#d8b070"), (1, "#4a3420"))); glow(c, 1450, 330, 500, "#ffe6ae", .8); rect(c, 0, 650, W, 440, "#6b4c2c"); r = np.random.default_rng(5); pts = r.uniform((0, 670), (W, H), (90, 2))
    for i, p in enumerate(pts):
        for j in np.argsort(np.hypot(*(pts - p).T))[1:4]: m = (p + pts[j]) / 2 + r.uniform(-14, 14, 2); line(c, smooth([p, m, pts[j]], n=4), "#24160a", 1.5 + (p[1] - 650) / 130, .45)
    for x in range(120, W, 190):
        h = r.uniform(150, 260); line(c, smooth([(x, 880), (x + 8, 880 - h * .6), (x + 30, 880 - h)]), "#2c2010", 9); [line(c, smooth([(x + 6, 880 - h * u), (x + d * 50, 880 - h * u - 16), (x + d * 76, 880 - h * u + 56)]), "#3a2a14", 7) for u, d in ((.35, 1), (.5, -1), (.7, 1), (.85, -1))]


def s_drought(c, t, L):
    c.save(); zoom(c, 1.02 + .005 * t); put(c, layer(_swamp)); c.restore(); fog(c, t, 740, .6, "#b9c8b8"); note(c, "Ancient cypress trees", 960, 960 - 60, L.q(1, 1.2), 60)
    k = ease((L.s(1) - 2.4) / 1.) if L.s(1) > 0 else 0
    if k:
        group_alpha(c, k); s = max(0, L.s(2)); z = lerp(1.0, 1.25, ease(s / 5)); c.save(); zoom(c, z, 1080, 560); put(c, layer(_rings)); q = ease(L.q(2, 1)) if L.s(2) > 0 else 0
        [c.drawArc(skia.Rect(420 - R, 1240 - R, 420 + R, 1240 + R), -88, 84, False, stroke("#e8442f", 7, q)) for R in (916, 930, 944)]; glow(c, 420 + 930 * cos(-.8), 1240 + 930 * sin(-.8), 320, "#e8442f", .4 * q); c.restore(); rect(c, 1270, 210, 560, 190, "#060403", .9 * q, 20, 14); note(c, "1587 – 1589", 1550, 300, q, 80, RED, sub="Narrow rings: severe drought"); rect(c, 180, 195, 640, 110, "#060403", .7 * (1 - q), 20, 20); note(c, "Tree rings, 1998 study", 500, 270, 1 - q, 56); c.restore()
    if L.s(3) > 0: group_alpha(c, ease(L.q(3, .9))); c.save(); zoom(c, 1.02 + .008 * L.s(3)); put(c, layer(_field)); c.restore(); c.restore(); tag(c, "SPECULATIVE", L.q(3, .6))


def fortmark(c, x, y, s, a=1.):
    """요새 표시: 네 모서리가 튀어나온 별 모양"""
    q = []
    for i in range(4): m = i * TAU / 4 + TAU / 8; q += [(x + s * 1.25 * cos(m - .2), y + s * 1.25 * sin(m - .2)), (x + s * 1.4 * cos(m), y + s * 1.4 * sin(m)), (x + s * 1.25 * cos(m + .2), y + s * 1.25 * sin(m + .2)), (x + s * .84 * cos(m + TAU / 8), y + s * .84 * sin(m + TAU / 8))]
    shape(c, q, "#c0392b", a); c.drawPath(poly(q), stroke("#2a5a9a", s * .12, a))


def s_patch(c, t, L):
    z = lerp(1.02, 2.1, ease(L.q(1, 2.2)) if L.s(1) > 0 else 0); x, y = G(SIX); c.save(); zoom(c, z, lerp(960, x + 160, (z - 1.02) / 1.08), lerp(540, y + 60, (z - 1.02) / 1.08)); chart(c, t, 1); g = ease((L.s(1) - 2) / 1.6) if L.s(1) > 0 else 0
    glow(c, x, y, 190, "#fff2c8", .8 * g); fortmark(c, x, y, 24, g); rect(c, x - 58, y - 46, 116, 92, "#e6d6a8", 1 - .72 * g, 2); c.drawRect(skia.Rect(x - 58, y - 46, x + 58, y + 46), stroke("#8a7244", 2, .8)); c.restore(); a = ease(L.q(0, 1.2)) * (1 - ease(L.q(1, .5))); text(c, "White's map", 830, 640, 76, "#2e2010", a); text(c, "Simplified drawing", 830, 700, 34, "#2e2010", a); text(c, "A hidden fort?", 1130, 800, 92, "#8c1f18", g * (1 - L.q(2, .4)))
    if L.s(2) > 0: group_alpha(c, ease(L.q(2, .8))); chart(c, t); pin(c, *G(ROA), t); trail(c, (-75.76, 35.93), (SIX[0] + .06, SIX[1]), L.q(2, 2.4), BLOOD, -50); fortmark(c, x, y, 26, ease(L.q(2, .6))); label(c, "about 50 miles", (-76.2, 35.72), L.q(2, 2), 44, "c"); c.restore()
    if L.s(3) > 0:
        group_alpha(c, ease(L.q(3, .8))); c.save(); zoom(c, 1.02 + .006 * L.s(3)); put(c, layer(_dig)); r = np.random.default_rng(3)
        for i, (px, py, s, col) in enumerate(((560, 700, 84, "#5d8a4a"), (820, 760, 66, "#c9b27a"), (1050, 690, 92, "#5d8a4a"), (1300, 770, 70, "#a86a3a"))): a = ease((L.s(3) - .4 - i * .35) / .5); q = [(px + s * cos(m) * r.uniform(.7, 1.2), py + s * .75 * sin(m) * r.uniform(.7, 1.2)) for m in (0, 1.1, 2.2, 3.4, 4.7, 5.5)]; shape(c, [(u + 6, v + 9) for u, v in q], "#000000", .5 * a, 8); shape(c, q, col, a); line(c, [*q, q[0]], "#efe0b4", 5, .7 * a); line(c, [q[0], q[3]], "#efe0b4", 3, .3 * a)
        c.restore(); note(c, "English pottery", 960, 330, L.q(3, 1.2) * (1 - L.q(4, .5)), 80); note(c, "A small group?", 960, 330, L.q(4, 1), 80, "#f6d9a8"); c.restore(); tag(c, "SPECULATIVE", L.q(4, .6))


def _dig(c):
    vgrad(c, ((0, "#8a6a42"), (.25, "#6b4c2c"), (1, "#24160a"))); rect(c, 220, 440, 1480, 520, "#3a2614"); rect(c, 220, 440, 1480, 40, "#1a0f06", .8); line(c, [(220, 440), (1700, 440), (1700, 960), (220, 960), (220, 440)], "#efe0b4", 4, .8); [c.drawCircle(x, y, w, fill("#1a0f06", .4)) for x, y, w in np.random.default_rng(2).uniform((230, 480, 2), (1690, 950, 9), (260, 3))]; [rect(c, x - 7, y - 50, 14, 74, "#c79a62") for x, y in ((220, 440), (1700, 440), (220, 960), (1700, 960))]


def s_hatteras(c, t, L):
    c.save(); zoom(c, 1.02 + .005 * t); put(c, layer(_shore, "dawn")); rect(c, 700, 860, 640, 130, "#24160a", 1, 6); [person(c, x, y, 300, k, rim="#ffe0b0", side=d) for x, y, k, d in ((760, 980, "man", 1), (1240, 990, "woman", -1), (1500, 960, "man", -1))]; line(c, [(880, 990), (820, 780)], "#0a0806", 9); c.restore(); grass(c, 1030, 200, (40, 130), t=t); note(c, "Hatteras Island", 960, 280, L.q(0, 1.2) * (1 - L.q(1, .4)), 84)
    if L.s(1) > 0:
        s = L.s(1); group_alpha(c, ease(L.q(1, .8))); c.save(); zoom(c, 1.02 + .006 * s); put(c, layer(_dig)); c.save(); c.translate(660, 700); c.rotate(-24); rect(c, -20, -16, 250, 30, "#7a6f60", 1, 4); shape(c, [(230, -16), (262, -4), (244, 14), (228, 14)], "#7a6f60"); c.drawOval(skia.Rect(-60, -70, 10, 70), stroke("#a3703a", 14)); rect(c, -190, -14, 150, 28, "#4a3018", 1, 12); c.drawCircle(-204, 0, 24, fill("#a3703a")); c.restore(); r = np.random.default_rng(11); k = ease((s - L.d(1) * .45) / 1.)
        for px, py, w in r.normal((1300, 710, 9), (110, 60, 4), (70, 3)): shape(c, [(px, py), (px + abs(w) * 2, py - 4), (px + abs(w) * 1.6, py + abs(w))], "#9aa6ac", k); glow(c, px, py, 14, "#dfeaf0", .3 * k * abs(sin(t * 2 + px)))
        c.restore(); note(c, "Sword hilt", 640, 400, L.q(1, 1.2), 60); note(c, "Flakes from a forge", 1300, 400, k, 60); c.restore()
    if L.s(2) > 0: group_alpha(c, ease(L.q(2, .9))); s_camp(c, t, L.s(2)); note(c, "One community?", 960, 280, L.q(2, 1.4), 84, "#f6d9a8"); c.restore(); tag(c, "SPECULATIVE", L.q(2, .6) * (1 - L.q(3, .5)))
    if L.s(3) > 0: group_alpha(c, ease(L.q(3, .8))); c.save(); zoom(c, 1.02 + .006 * L.s(3)); put(c, layer(_dig)); c.restore(); shut(c, .55); note(c, "Settlers, or trade?", 960, 560, L.q(3, 1.2), 110, sub="Experts disagree"); c.restore()


def s_camp(c, t, s):
    """불가에 함께 앉은 두 무리"""
    c.save(); zoom(c, 1.02 + .006 * s); put(c, layer(_village, "night")); fire(c, 960, 960, 1.1, t); person(c, 560, 1000, 340, "woman", rim=AMBER); person(c, 420, 990, 200, "child", rim=AMBER); person(c, 270, 1010, 370, "man", rim=AMBER); manteo(c, 1330, 1000, 370, -1, rim=AMBER); person(c, 1520, 1000, 330, "woman", rim=AMBER, side=-1); person(c, 1660, 990, 190, "child", rim=AMBER, side=-1); c.restore()


def _eyes(c):
    p = skia.Paint(); p.setShader(skia.GradientShader.MakeRadial(skia.Point(960, 560), 1100, [rgb(k).toColor() for k in ("#7a5236", "#3a2417", "#080504")], [0, .5, 1])); c.drawRect(skia.Rect(0, 0, W, H), p)
    for d in (-1, 1):
        x = 960 + d * 330; q = [*smooth([(x - 190, 560), (x - 90, 486), (x + 30, 470), (x + 190, 548)]), *smooth([(x + 190, 548), (x + 70, 628), (x - 70, 632), (x - 190, 560)])]; c.save(); c.clipPath(poly(q)); rect(c, x - 200, 440, 400, 220, "#d9d2c4"); c.drawCircle(x, 548, 84, fill("#7f929a")); r = np.random.default_rng(5)
        for a in np.linspace(0, TAU, 70): line(c, [(x + 34 * cos(a), 548 + 34 * sin(a)), (x + r.uniform(60, 82) * cos(a), 548 + r.uniform(60, 82) * sin(a))], "#cfdde2", 2.5, .6)
        c.drawCircle(x, 548, 84, stroke("#33424a", 8)); c.drawCircle(x, 548, 34, fill("#050607")); c.drawCircle(x + 26, 518, 13, fill("#ffffff", .95)); rect(c, x - 200, 440, 400, 60, "#000000", .35, 0, 16); c.restore(); line(c, q[:len(q) // 2], "#120a06", 12); line(c, q[len(q) // 2:], "#2a170d", 5, .8); line(c, smooth([(x - 180, 510), (x - 60, 432), (x + 60, 424), (x + 200, 500)]), "#2a170d", 5, .5); line(c, smooth([(x - d * 200, 400), (x - d * 20, 350), (x + d * 220, 398)]), "#120a06", 30, .9, 4)


def s_eyes(c, t, L):
    c.save(); zoom(c, 1.03 + .005 * t); vgrad(c, ((0, "#0c0a08"), (1, "#2c2014"))); glow(c, 960, 380, 900, AMBER, .45)
    for d in (-1, 1): q = [*smooth([(960, 360), (960 + d * 260, 310), (960 + d * 600, 350)]), *smooth([(960 + d * 620, 880), (960 + d * 280, 850), (960, 900)])]; shape(c, q, "#d9cba8"); [line(c, smooth([(960 + d * 60, 430 + i * 48), (960 + d * 300, 408 + i * 48), (960 + d * 540, 424 + i * 48)]), "#5b4a36", 6, .3) for i in range(8)]
    line(c, [(960, 360), (960, 900)], "#3a2a18", 8); c.restore(); note(c, "John Lawson, 1709", 960, 260, L.q(1, 1.2), 84)
    if L.s(2) > 0: group_alpha(c, ease(L.q(2, .9))); c.save(); zoom(c, 1.02 + .006 * L.s(2)); put(c, layer(_village, "night")); fire(c, 960, 960, 1., t); person(c, 640, 1010, 400, "man", rim=AMBER); manteo(c, 1290, 1010, 400, -1, rim=AMBER); person(c, 1470, 1000, 350, "woman", rim=AMBER, side=-1); c.restore(); note(c, "“Our ancestors could read”", 960, 280, L.q(2, 1.6), 72, sub="As Lawson retold it"); c.restore()
    if L.s(3) > -.4:
        s = max(0, L.s(3)); group_alpha(c, ease((L.s(3) + .4) / .5)); c.save(); zoom(c, 1.02 + .02 * s, 960, 550); put(c, layer(_eyes)); b = max(0, 1 - abs(s - 1.1) / .13)
        if b: [rect(c, 960 + d * 330 - 210, 420, 420, 232 * b, "#4a2f1e", 1, 40) for d in (-1, 1)]
        c.restore(); note(c, "Gray eyes", 960, 850, L.q(3, 1.6), 92); c.restore()


def s_maybe(c, t, L):
    chart(c, t); pin(c, *G(ROA), t); trail(c, (-75.76, 35.93), (SIX[0] + .06, SIX[1]), L.q(1, 1.8), "#2a5a7a", -50); trail(c, (ROA[0] + .04, 35.82), (CRO[0] + .04, CRO[1] + .05), (L.s(1) - L.d(1) * .5) / 1.8, BLOOD, 60); label(c, "Inland?", (-76.3, 35.72), L.q(1, 1.2), 54, "c", "#2a5a7a"); label(c, "Croatoan?", (CRO[0] - .1, CRO[1] + .1), (L.s(1) - L.d(1) * .5) / 1., 54, "r", "#8c1f18")
    if L.s(2) > 0: group_alpha(c, ease(L.q(2, .9))); s_camp(c, t, L.s(2)); c.restore()
    if L.s(3) > 0: group_alpha(c, ease(L.q(3, .9))); c.save(); zoom(c, 1.02 + .006 * L.s(3)); put(c, layer(_wood, "mist")); c.restore(); grass(c, 1010, 320, (60, 200), t=t); fog(c, t, 760, .6, "#a9b8a8"); note(c, "Nothing proven", 960, 330, L.q(3, 1.2), 100); c.restore()
    tag(c, "SPECULATIVE", L.q(1, .6) * (1 - L.q(3, .4)))


def s_end(c, t, L):
    c.save(); zoom(c, 1.02 + .004 * t); put(c, layer(_yard, "eve")); c.restore(); fog(c, t, 760, .5, "#a99a80"); note(c, "The Lost Colony", 960, 300, L.q(0, 1.4), 100)
    if L.s(1) > 0: group_alpha(c, ease(L.q(1, .9))); c.save(); zoom(c, 1.03 + .006 * L.s(1), 1200, 540); post(c, 1, t); c.restore(); c.restore()
    if L.s(2) > -.4: s = max(0, L.s(2)); group_alpha(c, ease((L.s(2) + .4) / .5)); sky(c, t, DARKN, (1660, 260, 44), 3); forest(c, 654, 60, (30, 80), 1050, W + 40, "#060c0e", 7, 0); glow(c, 1500, 640, 150, AMBER, .6); sea(c, t, 660, glint=1660); ship(c, 820 - 26 * s, 730, .8 - .012 * s, 2.4 * sin(t * .8), t, lamp=True, rim="#7aa3a8"); sea(c, t, 680, start=2); note(c, "What do you think?", 960, 330, L.q(3, 1.2), 96); c.restore()


SCENES = {k[2:]: v for k, v in dict(globals()).items() if k.startswith("s_") and k != "s_camp"}
MOOD = {"open": "sea", "title": "title", "voyage": "tale", "past": "court", "howe": "sea", "baby": "tale", "code": "case", "war": "court", "night": "sea", "morning": "case", "post": "sea", "island": "tale", "storm": "sea", "powhatan": "court", "stones": "case", "drought": "court", "patch": "case", "hatteras": "case", "eyes": "sea", "maybe": "tale", "end": "tale"}
SEA = {"open", "voyage", "howe", "war", "night", "island", "storm", "end"}
WIND = {"title", "past", "morning", "post", "drought", "maybe"}
EVENTS = [("title", 0, 0, "hit"), ("voyage", 1, .5, "creak"), ("baby", 5, .3, "bell"), ("war", 3, 3, "blast"), ("night", 1, 1.4, "crash"), ("morning", 2, 3, "hit"), ("post", 4, 0, "hit"), ("storm", 1, .5, "rumble"), ("stones", 3, .3, "hit"), ("end", 1, .3, "bell")]


def thumb(c):
    c.save(); zoom(c, 1.12, 1180, 560); put(c, layer(_wall)); glow(c, 1180, 470, 900, "#ffd9a0", .3); c.restore(); shut(c, .12); carve(c, "CROATOAN", 960, 700, 300, 1, "#1c0503", 16)
    c.drawRect(skia.Rect(0, 0, W, 380), fill("#000000", .5, 90)); text(c, "100+ PEOPLE. GONE.", 960, 270, 176, BONE, 1, "c", 26); text(c, "They left one word.", 960, 960, 104, "#ff6a50", 1, "c", 26)
