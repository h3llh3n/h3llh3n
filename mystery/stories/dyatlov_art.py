"""디아틀로프 고개 편 그림. 화면 글자는 영어. 숨진 사람은 그리지 않고 작은 등불로 나타낸다."""
from ..snow import *
from ..film import _map
from .celeste_art import P2, note, tag
from .celeste_art import stamp as _stamp

PALE, RED = "#9fc4d0", "#f0705c"


def group_alpha(c, a): c.saveLayerAlpha(skia.Rect(0, 0, W, H), int(255 * clamp(a)))
def stamp(c, a, b, t, k=1):
    """밝은 눈 위에서도 읽히게 뒤를 어둡게 한다"""
    rect(c, 60, 800, 760, 170, "#04080c", .6 * ease(t / .6) * clamp(k), 40, 40); _stamp(c, a, b, t, k)


def shut(c, a): c.drawRect(skia.Rect(0, 0, W, H), fill("#000000", clamp(a)))


def lamp(c, x, y, t, a=1., s=1.):
    if a > 0: glow(c, x, y, 130 * s + 8 * sin(t * 7 + x), AMBER, .8 * a); c.drawCircle(x, y, 8 * s, fill("#ffe2a6", a))


def zoom(c, z, x=960, y=540): c.translate(960, 540); c.scale(z, z); c.translate(-x, -y)


# ---------------------------------------------------------------- 배경
def _hill(c, kind):
    vgrad(c, dict(day=DAY, night=NIGHT, dusk=DUSK)[kind]); n = kind == "night"
    mountain(c, 5, 640, 300, "#1b2c38" if n else "#56676f", "#6d8f9c" if n else "#c9d6d8"); mountain(c, 8, 700, 190, "#142430" if n else "#6d7e85", "#7fa3b0" if n else "#dbe5e6")
    field(c, slope(650, 830), "#6f8d9b" if n else SNOW, "#0f1d27" if n else "#3c515c")


def _wood(c, n=1):
    vgrad(c, NIGHT if n else DUSK); mountain(c, 12, 560, 260, "#152733" if n else "#47525d", "#6d8f9c"); forest(c, 700, 46, (120, 250), col="#0c1a23", seed=5, snow=.3)
    field(c, slope(720, 760, wave=9), "#6f8d9b" if n else "#9fb2ba", "#0f1d27"); forest(c, 800, 9, (330, 520), -60, 560, "#060d12", 6); forest(c, 800, 9, (330, 520), 1400, 1980, "#060d12", 7)


def _room(c):
    vgrad(c, ((0, "#0b0a0b"), (.6, "#221a16"), (1, "#070505"))); glow(c, 480, 420, 800, "#b9782f", .4)
    rect(c, 1130, 190, 470, 440, "#060a0d"); vgrad(c, ((0, "#1b3040"), (1, "#4a6673")), 206, 614, 1146, 1584); line(c, [(1365, 206), (1365, 614)], "#060a0d", 14); line(c, [(1146, 400), (1584, 400)], "#060a0d", 12)
    rect(c, 0, 850, W, 240, "#060404"); line(c, [(0, 850), (W, 850)], "#c79a62", 2, .35)


# ---------------------------------------------------------------- 장면
def s_open(c, t, L):
    c.save(); zoom(c, 1.02 + .006 * t, 960 + 4 * t); put(c, layer(_hill, "day")); tent(c, 1180, 800, .95, cut=1, bury=.8, sag=.8, t=t, rot=3)
    k = ease(L.s(1) / 5)
    for i in range(3): hiker(c, lerp(-220, 480, k) - i * 170, 742 + i * -8 + 10 * (1 - k), 265, 1, pack=i > 0, ski=True, walk=t * 3.2 + i, rim="#dbe5e6")
    c.restore(); drift(c, t, 720, .5); blizzard(c, t, 170, .5)
    stamp(c, "February 26, 1959", "Northern Ural Mountains", t - .4, 1 - L.q(2, .8))
    if L.s(3) > -.1: a = ease(L.q(3, .7)); group_alpha(c, a); s_inside(c, t, L.s(3)); c.restore()
    if L.s(4) > -.4: a = ease((L.s(4) + .4) / .5); group_alpha(c, a); s_canvas(c, t, max(0, L.s(4))); c.restore()


def _inside(c):
    vgrad(c, ((0, "#14140f"), (.6, "#2b2a20"), (1, "#0a0a08"))); shape(c, [(960, 60), (2100, 900), (-180, 900)], "#3a392b"); shape(c, [(960, 60), (1500, 860), (420, 860)], "#4a4836")
    for i in range(-5, 6): line(c, [(960, 60), (960 + i * 220, 900)], "#17170f", 3, .4)
    rect(c, 0, 850, W, 240, "#10110d")
    for i in range(6):                                                                 # 나란히 놓인 신발
        x = 420 + i * 190
        for d in (0, 62): shape(c, smooth([(x + d, 760), (x + d + 40, 758), (x + d + 42, 838), (x + d + 98, 858), (x + d + 100, 884), (x + d - 4, 884)], True, 6), "#1d1510"); line(c, [(x + d + 2, 762), (x + d + 38, 760)], "#c9a878", 3, .6); line(c, [(x + d - 2, 884), (x + d + 98, 884)], "#c9a878", 2, .3)
    for x, w, col in ((60, 270, "#2b3a34"), (1590, 300, "#3a2c22")): shape(c, smooth([(x, 890), (x + 20, 780), (x + w * .4, 740), (x + w * .8, 772), (x + w, 890)], n=7), col); line(c, smooth([(x + 20, 780), (x + w * .4, 740), (x + w * .8, 772)]), "#c9a878", 2, .4)


def s_inside(c, t, s):
    c.save(); zoom(c, 1.04 + .012 * s); put(c, layer(_inside)); c.restore(); glow(c, 960 + 300 * sin(t * .5), 640, 560, "#ffe6ae", .4); note(c, "Left behind", 960, 330, s / .9, 84)


def s_canvas(c, t, s):
    c.save(); zoom(c, 1.02 + .02 * s); vgrad(c, ((0, "#33321f"), (1, "#15150e")))
    for i in range(60): line(c, [(i * 34 - 40, 0), (i * 34 - 40 + 6 * sin(i), H)], "#0d0d08", 2, .28)
    k = ease(s / .7) * .7 + .3
    for q, w in ((((420, 250), (560, 420), (700, 560), (900, 760)), 70), (((1080, 240), (1130, 400), (1210, 540), (1330, 720)), 92), (((1480, 420), (1520, 520), (1600, 640)), 34)):
        q = np.array(smooth(q, n=8)); u = np.sin(np.linspace(0, np.pi, len(q))) * w * k; e = np.array([.8, -.6]); a, b = q + e * u[:, None], q - e * u[:, None]
        shape(c, [*a, *b[::-1]], "#8fb0bd"); c.save(); c.clipPath(poly([*a, *b[::-1]])); blizzard(c, t, 160, .9); c.restore(); line(c, a, "#8c8a66", 7, .9); line(c, b, "#090906", 9, .9)
    c.restore(); glow(c, 1000, 480, 700, PALE, .22)


def s_title(c, t, L):
    c.clear(rgb("#030507").toColor()); put(c, layer(_hill, "night"), 0, 60, .55); drift(c, t, 700, .5); blizzard(c, t, 120, .35); shut(c, .3); k, a = ease(L.q(0, 1.4)), ease(L.q(1, 1.2))
    text(c, "STRANGE ON RECORD", 960, 480, 104, BONE, k, "c", 24, 20 - 10 * k); line(c, [(960 - 330 * k, 540), (960 + 330 * k, 540)], BLOOD, 3); text(c, "CASE TWO", 960, 612, 34, AMBER, k, "c", 10, 8); text(c, "The Dyatlov Pass", 960, 704, 70, BONE, a, "c", 18, 4)


def _station(c):
    vgrad(c, DUSK); r = np.random.default_rng(3)
    for x in range(-20, W, 130):
        h = r.uniform(120, 320); rect(c, x, 640 - h, 118, h + 80, "#1a222b")
        for i in range(5):
            if r.random() < .6: rect(c, x + 14 + (i % 3) * 32, 660 - h + (i // 3) * 46, 14, 20, AMBER, .7)
    line(c, [(1500, 640), (1500, 150)], "#1a222b", 34); rect(c, 0, 700, W, 400, "#8ea2ab"); rect(c, 0, 860, W, 240, "#1a242b"); line(c, [(0, 860), (W, 860)], "#dbe5e6", 5, .7)


def _school(c):
    vgrad(c, DUSK); rect(c, 330, 330, 1260, 440, "#39434b"); shape(c, [(720, 330), (1200, 330), (960, 210)], "#46525a"); line(c, [(720, 330), (960, 210), (1200, 330)], "#dbe5e6", 5, .8)
    for i in range(6): rect(c, 740 + i * 80, 340, 26, 430, "#6d7c84")
    for x in [*range(370, 700, 82), *range(1250, 1560, 82)]:
        for y in (390, 510, 630): rect(c, x, y, 44, 74, "#c98f45", .75)
    field(c, slope(770, 780, wave=5), "#9fb2ba", "#1d2b34"); forest(c, 840, 5, (240, 380), -20, 260, seed=3); forest(c, 840, 5, (240, 380), 1660, 1960, seed=4)


def s_group(c, t, L):
    put(c, layer(_station)); off = -1900 * ease(L.s(0) / 9) - 60 * t
    for i in range(7):                                                                 # 떠나는 기차
        x = 700 + i * 560 + off; rect(c, x, 520, 540, 220, "#0c1318", 1, 14); line(c, [(x + 8, 522), (x + 532, 522)], "#dbe5e6", 6, .7)
        for j in range(6): rect(c, x + 34 + j * 84, 570, 52, 66, "#f0c070", .9, 5)
        for j in (90, 170, 370, 450): c.drawCircle(x + j, 748, 26, fill("#070b0e"))
    a = 1 - .75 * ease(L.q(3, 1))
    for i in range(10):
        k = ease((t - .2 - i * .12) / .6); hiker(c, 260 + i * 156, 960, 330 + 18 * (i % 3), 1 if i % 2 else -1, ski=False, a=k, rim="#f0c070", woman=i in (3, 7))
    blizzard(c, t, 80, .4); note(c, "10 hikers", 960, 290, L.q(0, 1.2) * (1 - L.q(1, .5)), 96); note(c, "8 men · 2 women", 960, 290, L.q(1, 1) * (1 - L.q(2, .4)), 84)
    if L.s(2) > 0: group_alpha(c, ease(L.q(2, .8)) * (1 - ease(L.q(3, .8)))); c.save(); zoom(c, 1.02 + .01 * L.s(2)); put(c, layer(_school)); c.restore(); blizzard(c, t, 90, .5); note(c, "Ural Polytechnic Institute", 960, 855, L.q(2, 1.2), 52, sub="Sverdlovsk, now Yekaterinburg"); c.restore()
    if L.s(3) > 0:
        group_alpha(c, ease(L.q(3, .8))); c.save(); zoom(c, 1.03 + .008 * L.s(3)); put(c, layer(_hill, "dusk"))
        for i in range(9): hiker(c, 1880 - i * 92, 800 - i * 5, 190, -1, a=ease(L.q(4, 1.5)), walk=t * 3 + i, rim="#dbe5e6")
        hiker(c, 700, 1010, 640, 1, ski=True, rim="#f0c9a0", walk=.4); c.restore(); blizzard(c, t, 90, .5); note(c, "Igor Dyatlov", 1330, 330, L.q(3, 1), 88, sub="Expedition leader, age 23"); c.restore()


VM = (62, 62, 22)
SV, OT = (60.6, 56.84), (59.4, 61.85)


def s_yudin(c, t, L):
    put(c, layer(_map, *VM)); A, B = P2(VM, SV), P2(VM, OT); q = route(c, VM, (SV, (60.9, 58.6), (60.5, 60.7), OT), ease((t - .3) / 3.2)); c.drawCircle(*A, 9, fill(AMBER)); c.drawCircle(*q, 7, fill(BONE)); pin(c, *B, t, k=L.q(0, 1.2))
    text(c, "Sverdlovsk", A[0] + 30, A[1] + 10, 34, BONE, 1, "l", 8); text(c, "Otorten", B[0] - 34, B[1] + 10, 40, RED, 1, "r", 8); text(c, "URAL MOUNTAINS", B[0] + 90, B[1] + 90, 26, PALE, .8, "l", 6, 6); text(c, "SOVIET UNION, 1959", 1500, 250, 30, PALE, .7, "c", 6, 6)
    if L.s(1) > 0:
        group_alpha(c, ease(L.q(1, .9))); put(c, layer(_wood, 0)); g = ease(L.s(2) / 7); f = 1 - ease(L.q(4, 1.6)); s = max(0, L.s(2))
        for i in range(9): hiker(c, 640 + i * 124 + s * 46, 900 - i * 4 - s * 3, 300 * (1 - .28 * g), 1, walk=(t * 3.4 + i) if s else .3 * i, a=f, rim="#dbe5e6", woman=i in (2, 6))
        hiker(c, lerp(470, 270, g), 930 + 26 * g, 340, 1 if s < .6 else -1, walk=t * 2.4 if s > .6 else 0, rim="#f0c9a0", bend=7 if s < .6 else 3)
        c.restore(); blizzard(c, t, 130, .5); note(c, "Yuri Yudin", 420, 440, L.q(1, 1) * (1 - L.q(3, .6)), 64); note(c, "9", 1250, 330, L.q(3, .9) * (1 - L.q(4, .5)), 150)
        if L.s(4) > .8: glow(c, 270, 800, 420, "#f0c9a0", .25)


def s_slope(c, t, L):
    c.save(); zoom(c, 1.04 + .003 * t); put(c, layer(_hill, "dusk"))
    for i in range(9): x = 330 + i * 128 + t * 14; hiker(c, x, 706 + (x - 0) * .094 + 60, 210, 1, walk=t * 2.6 + i * .9, rim="#c4d6da", bend=8)
    c.restore(); w = ease(L.q(1, 2)) * (1 - .8 * ease(L.q(2, 2.4))); drift(c, t, 600, .5 + w); c.drawRect(skia.Rect(0, 0, W, H), fill("#b9cbd1", .62 * w)); blizzard(c, t, 330, .7, 1.5)
    stamp(c, "February 1, 1959", "Heading for Otorten", L.s(0) - .3, 1 - L.q(1, .8))
    if L.s(2) > 0:
        group_alpha(c, ease(L.q(2, 1.4))); vgrad(c, NIGHT); z = 1 + .012 * L.s(2); c.save(); zoom(c, z, 960, 700); put(c, layer(_dead)); c.restore()
        for i in range(9): hiker(c, 700 + i * 30 + L.s(2) * 5, 884 - i * 2, 46, 1, walk=t * 4 + i)
        blizzard(c, t, 200, .5, 1.3); c.restore(); note(c, "Kholat Syakhl", 960, 230, L.q(3, 1.2), 92, sub="A Mansi name"); note(c, "“Dead Mountain”", 960, 690, L.q(4, 1), 84, RED)


def _dead(c):
    vgrad(c, NIGHT); mountain(c, 21, 560, 200, "#1a2c38", "#5d7f8c"); x = np.linspace(-60, W + 60, 80); y = 860 - 340 * np.exp(-((x - 1010) / 520) ** 2) + 9 * np.sin(x / 37) + 5 * np.sin(x / 13); field(c, list(zip(x, y)), "#8fa9b4", "#12222c")
    r = np.random.default_rng(8)
    for _ in range(26): a = r.uniform(620, 1400); b = 860 - 340 * np.exp(-((a - 1010) / 520) ** 2); shape(c, [(a - 26, b + 60), (a, b + r.uniform(8, 30)), (a + 30, b + 66)], "#24363f", .7)


# 옆에서 본 비탈: 왼쪽 위에 천막, 오른쪽 아래에 숲
def ys(x): return 480 + 360 * ease((x - 200) / 1500) + 6 * math.sin(x / 60)


def _side(c, kind="night"):
    vgrad(c, NIGHT if kind == "night" else DUSK); mountain(c, 31, 500, 210, "#1a2c38" if kind == "night" else "#4b5863", "#6d8f9c"); x = np.arange(-60, W + 80, 20.); field(c, [(q, ys(q)) for q in x], "#7f9dab" if kind == "night" else "#a9bcc4", "#0f1d27"); forest(c, 846, 16, (130, 250), 1560, 1960, "#060d12", 3)


def measure(c, a, b, s, k, col=BONE, up=70, size=44):
    if k <= 0: return
    n = (lerp(a[0], b[0], ease(k)), lerp(a[1], b[1], ease(k))); line(c, [a, n], col, 4, .9)
    for q in (a, n): c.drawCircle(*q, 7, fill(col))
    text(c, s, (a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - up, size, col, ease(k * 2 - 1), "c", 10)


def s_camp(c, t, L):
    n = ease(L.q(4, 2.5)); put(c, layer(_side, "dusk")); put(c, layer(_side, "night"), 0, 0, n)
    glow(c, 1740, 760, 420, "#8fd0b0", .5 * ease(L.q(0, 1.5)) * (1 - ease(L.q(2, 1)))); a = 1 - L.q(3, .6)
    if a > 0: group_alpha(c, a); measure(c, (520, ys(520) - 130), (1640, ys(1640) - 270), "about 1 mile (1.5 km)", L.q(0, 2.6), up=54); note(c, "Shelter", 1730, 500, L.q(1, .9) * (1 - L.q(2, .5)), 60, "#9fd8bc"); c.restore()
    p = ease(L.q(2, 1.6))
    for i in range(9): x = 240 + i * 62 + (110 if i > 3 else 0); hiker(c, x, ys(x) + 8, 112, 1 if i < 4 else -1, ski=False, walk=t * 2 + i if L.i < 2 else 0, a=1 - n)
    if p > 0: c.save(); c.translate(500, ys(500) + 14); c.scale(1, p); tent(c, 0, 0, .52, lit=n, t=t, rot=11); c.restore()
    blizzard(c, t, int(140 + 200 * n), .5 + .2 * n, 1 + n); note(c, "Why here?", 1130, 330, L.q(3, 1) * (1 - L.q(4, .8)), 100)


def calendar(c, x, y, d, s=1., m="FEBRUARY 1959", mark=False, a=1.):
    c.save(); c.translate(x, y); c.scale(s, s); c.rotate(-2); rect(c, -196, -240, 400, 500, "#000000", .5 * a, 8, 18); rect(c, -200, -250, 400, 500, "#ded3b8", a, 6); rect(c, -200, -250, 400, 96, "#8c2a22", a, 6); text(c, m, 0, -188, 36, "#f2e9d2", a, "c", 0, 2); text(c, str(d), 0, 150, 260, "#2a2019", a)
    if mark: c.drawOval(skia.Rect(-165, -110, 165, 200), stroke("#a3231d", 9, .9 * a))
    c.restore()


def s_wait(c, t, L):
    put(c, layer(_room)); c.save(); c.clipRect(skia.Rect(1146, 206, 1584, 614)); blizzard(c, t, 200, .6); c.restore()
    k = ease(L.q(3, 1.2))
    for x, h, kind, s, i in ((1020, 440, "woman", 1, 0), (1260, 480, "man", 1, .5), (1700, 420, "woman", -1, .9), (1480, 460, "man", -1, 1.3)): person(c, x, 1010, h, kind, "#070504", "#c79a62", s, ease(k * 2.4 - i))
    d = 12 if L.i < 1 else min(19, 12 + int(L.s(1) * 1.1)); calendar(c, 520, 520, d, 1.1, mark=L.s(0) > 1.8 and d == 12)
    note(c, "Telegram due", 520, 890, L.q(0, 1.4) * (1 - L.q(1, .5)), 44); note(c, "No word", 1365, 730, L.q(1, 1) * (1 - L.q(3, .4)), 72, RED)
    if L.s(4) > 0:
        group_alpha(c, ease(L.q(4, .9))); c.save(); zoom(c, 1.03); put(c, layer(_wood, 1)); s = L.s(4)
        for i in range(6): x = 300 + i * 190 + s * 60; hiker(c, x, 930 - i * 5, 300 - i * 8, 1, walk=t * 3.4 + i); torch(c, x + 80, 770 - i * 3, -4 + 7 * sin(t + i), t, .7)
        c.restore(); blizzard(c, t, 190, .55); u = ease(L.q(5, .8)); note(c, "February 20", 960, 290, L.q(4, 1) * (1 - u), 88, sub="First search parties leave"); note(c, "February 26", 960, 290, u, 88, sub="The tent is found"); c.restore()


def _trail(c):
    vgrad(c, DAY); mountain(c, 41, 520, 220, "#5f7078", "#c9d6d8"); forest(c, 610, 60, (50, 110), col="#22323a", seed=9, snow=.3); field(c, slope(600, 612, wave=6), "#b9cbd1", "#4a606c")


def walkers(i): o = (i - 4) * 1.; return [(620 + o * 34, 1000 + 8 * (i % 3)), (820 + o * 30, 860), (1080 + o * 22, 745), (1240 + o * 12, 668), (1330 + o * 7, 622)]


def foot(c, x, y, kind, s=1., rot=-6., a=1.):
    """눈에 찍힌 발 하나"""
    c.save(); c.translate(x, y); c.rotate(rot); c.scale(s, s); q = smooth([(-52, 150), (-66, 60), (-60, -60), (-40, -150), (20, -176), (62, -130), (60, -40), (40, 50), (44, 140), (0, 182)], True, 8)
    for dx, col, b in ((10, "#e9f1f2", 6), (0, "#2f4551", 0)): c.save(); c.translate(dx, dx); shape(c, q, col, a, b); c.restore()
    shape(c, q * .84 + [-5, 4], "#223641", a, 5)
    if kind == "bare":
        for i in range(5): c.drawOval(skia.Rect.MakeXYWH(-62 + i * 27, -222 - 16 * sin(i * .8 + .4) - (8 if i < 2 else 0), 27 - i * 1.5, 38 - i * 3), fill("#2a3f4b", a))
    if kind == "sock":
        for i in range(9): line(c, [(-44, -120 + i * 32), (42, -128 + i * 32)], "#4c6570", 4, .6 * a)
    if kind == "boot":
        rect(c, -50, 74, 92, 86, "#152630", .8 * a, 12)
        for i in range(5): line(c, [(-48, -110 + i * 36), (46, -110 + i * 36)], "#152630", 13, .8 * a)
    c.restore()


def _snowtop(c): vgrad(c, ((0, "#93abb5"), (.5, "#b4c7ce"), (1, "#6d8693"))); [line(c, smooth([(x, y), (x + 200, y - 10), (x + 420, y + 6)]), "#e6eff0", 3, .25) for x, y in np.random.default_rng(2).uniform((-200, 100), (W, H), (60, 2))]


def s_tracks(c, t, L):
    c.save(); zoom(c, 1.03 + .004 * t, 960, 560); put(c, layer(_trail)); tent(c, 400, 1010, .9, cut=1, bury=.5, sag=.7, t=t); fade = ease(L.q(5, 3))
    for i in range(9): prints(c, walkers(i), ease(L.s(0) / 5 - i * .05), (17, 4), a=.85 if fade == 0 else .85 * (1 - .15 * fade))
    if fade: shape(c, smooth([(900, 780), (1060, 660), (1330, 606), (1480, 640), (1420, 770), (1180, 830)], True), "#b9cbd1", .97 * fade, 26)
    c.restore(); blizzard(c, t, 120 + int(200 * fade), .5, 1 + fade); note(c, "8 or 9 people", 960, 290, L.q(1, 1) * (1 - L.q(2, .5)), 88); note(c, "Walking, not running", 960, 290, L.q(4, 1) * (1 - L.q(5, .5)), 78); note(c, "about 500 m", 960, 290, L.q(5, 1.2), 88, sub="Then the trail disappears")
    a = ease(L.q(2, .6)) * (1 - ease(L.q(4, .6)))
    if a > 0:
        group_alpha(c, a); s = L.s(2); c.save(); zoom(c, 1.02 + .01 * s); put(c, layer(_snowtop)); m = L.d(2)
        foot(c, 560, 560, "sock", 1.25, -8); foot(c, 860, 460, "sock", 1.25, 4); k = ease((s - m * .5) / .6); foot(c, 1240, 580, "boot", 1.25, -5, k); foot(c, 1520, 470, "sock", 1.25, 6, k); c.restore()
        if L.s(3) > -.3: b = ease((L.s(3) + .3) / .5); group_alpha(c, b); c.save(); zoom(c, 1.06 + .02 * max(0, L.s(3))); put(c, layer(_snowtop)); foot(c, 760, 680, "bare", 1.3, -8); foot(c, 1180, 560, "bare", 1.3, 6); c.restore(); c.restore()
        blizzard(c, t, 90, .7); c.restore()


def _cedar(c): put(c, layer(_wood, 1)); cedar(c, 960, 930, .92, broken=True)


def s_cedar(c, t, L):
    k = ease(L.s(3) / 2.5); c.save(); zoom(c, lerp(1.0, 1.12, k) + .004 * t, 960, lerp(560, 640, k)); put(c, layer(_cedar))
    s = L.s(1)
    if s > 0:                                                                          # 꺼진 모닥불
        q = L.q(1, 1); rect(c, 1090, 928, 150, 14, "#0a0d0f", q, 7); [line(c, [(1110 + i * 22, 934), (1128 + i * 22, 912 + 6 * (i % 2))], "#0a0706", 12, q) for i in range(5)]; glow(c, 1164, 926, 120 + 20 * sin(t * 3), "#b5481e", .6 * q)
        for i in range(4): u = (t * .22 + i / 4) % 1; c.drawCircle(1164 + 40 * u * sin(u * 6 + i), 910 - 260 * u, 14 + 44 * u, fill("#a9bcc4", .16 * (1 - u) * q, 16))
    if L.s(2) > 0: [lamp(c, x, 930, t, L.q(2, 1.2)) for x in (700, 770)]
    if L.s(3) > 0: measure(c, (1330, 930), (1330, 500), "", L.q(3, 1.8), AMBER); text(c, "5 m", 1360, 730, 64, AMBER, ease(L.q(3, 1.8) * 2 - 1), "l", 10)
    if L.s(4) > 0: a = L.q(4, 1.5); hiker(c, 985, 640, 200, -1, pack=False, ski=False, a=.95 * a, rim=AMBER); torch(c, 940, 545, 196, t, .8 * a, 900)
    c.restore(); blizzard(c, t, 170, .5); note(c, "A small fire", 960, 260, L.q(1, 1) * (1 - L.q(2, .5)), 72)
    if L.s(4) > 0: tag(c, "SPECULATIVE", L.q(4, .6))


THREE = ((1290, "300 m"), (1010, "480 m"), (740, "630 m"))                            # 나무에서 잰 거리


def s_three(c, t, L):
    c.save(); zoom(c, 1.02 + .003 * t); put(c, layer(_side, "night")); tent(c, 330, ys(330) + 12, .42, cut=1, rot=8, sag=.6, bury=.4); cedar(c, 1600, 850, .34, broken=True); a = L.q(0, 1)
    for i, (x, s) in enumerate(THREE):
        k = ease((L.s(0) - 1.2 - i * .5) / .6); lamp(c, x, ys(x) - 14, t, k); q = ease((L.s(2) - .2 - i * .5) / .5); line(c, [(x, ys(x) - 40), (x, ys(x) - 120)], AMBER, 2, .7 * q); text(c, s, x, ys(x) - 138, 38, BONE, q, "c", 8)
        g = ease(L.q(3, 2)); 
        if g: hiker(c, x - 26 * g - 8 * L.s(3), ys(x) + 4, 120, -1, pack=False, ski=False, a=.8 * g, walk=t * 1.6 + i, bend=9, rim=AMBER)
    text(c, "Tent", 330, ys(330) - 110, 34, PALE, a, "c", 8); text(c, "Cedar", 1600, 480, 34, PALE, a, "c", 8); c.restore(); blizzard(c, t, 200, .5); note(c, "Igor Dyatlov", 960, 270, L.q(1, 1) * (1 - L.q(2, .5)), 72); note(c, "Distance from the cedar", 960, 270, L.q(2, 1) * (1 - L.q(3, .4)), 46, PALE)


def _ravine(c):
    vgrad(c, NIGHT); forest(c, 420, 40, (110, 230), col="#0c1a23", seed=15); x = np.arange(-60, W + 80, 20.); y = 420 + 8 * np.sin(x / 90); field(c, list(zip(x, y)), "#8fa9b4", "#5f7d8b")
    g = [(-60, 520), (420, 540), (620, 640), (780, 850), (960, 900), (1140, 850), (1300, 640), (1500, 540), (W + 60, 520)]; shape(c, [*smooth(g), (W + 60, H + 40), (-60, H + 40)], "#0b1216"); line(c, smooth(g), "#6d8f9c", 4, .6); line(c, smooth([(820, 872), (900, 890), (1000, 892), (1100, 868)]), "#5fa0b5", 9, .8)
    for i in range(5): line(c, smooth([(-60, 445 + i * 14), (700, 450 + i * (70 if i else 14)), (960, 452 + i * 86), (1220, 450 + i * (70 if i else 14)), (W + 60, 445 + i * 14)]), "#e6eff0", 2, .18)


def s_ravine(c, t, L):
    put(c, layer(_wood, 1)); s = L.s(1)
    for i in range(5):
        x = 330 + i * 300 + 14 * sin(t * .4 + i); hiker(c, x, 940 + 12 * (i % 2), 320, 1 if i % 2 else -1, ski=False, pack=False); q = 24 * abs(sin(t * 1.3 + i)); line(c, [(x + (90 if i % 2 else -90), 640 + q), (x + (96 if i % 2 else -96), 960 + q)], "#0a0f13", 8); line(c, [(x + (92 if i % 2 else -92), 640 + q), (x + (97 if i % 2 else -97), 960 + q)], PALE, 2, .5)
    blizzard(c, t, 150, .5); note(c, "4 still missing", 960, 280, L.q(0, 1) * (1 - L.q(1, .5)), 88, RED); m = ("FEBRUARY", "MARCH", "APRIL", "MAY")[min(3, max(0, int(s * 1.05)))]; note(c, m, 960, 280, L.q(1, .5) * (1 - L.q(2, .5)), 88)
    if L.s(2) > 0:
        group_alpha(c, ease(L.q(2, .9))); c.save(); zoom(c, 1.02 + .008 * L.s(2), 960, 600); put(c, layer(_ravine)); [lamp(c, 850 + i * 72, 840 + (12 if i in (1, 2) else 0), t, ease(L.q(2, 3) * 2 - 1), .9) for i in range(4)]
        measure(c, (1120, 432), (1120, 838), "", L.q(3, 1.5), AMBER); text(c, "about 4 m", 1150, 650, 54, AMBER, ease(L.q(3, 1.5) * 2 - 1), "l", 10); c.restore(); note(c, "May 1959", 960, 270, L.q(2, 1) * (1 - L.q(4, .5)), 80)
        note(c, "Shared clothes", 960, 270, L.q(4, 1), 72, "#f0c9a0"); c.restore()


def _report(c):
    vgrad(c, ((0, "#0b0a09"), (1, "#040303"))); glow(c, 960, 430, 1000, "#a8682c", .4); c.save(); c.translate(960, 560); c.rotate(-1.5); rect(c, -560, -470, 1130, 1100, "#000000", .6, 6, 24); rect(c, -570, -480, 1130, 1100, "#d9cba8", 1, 4); r = np.random.default_rng(5)
    for i in range(17):                                                                # 읽을 수 없는 글줄. 내용을 지어내지 않는다
        x = -500
        while x < 440: w = r.uniform(30, 120); rect(c, x, -390 + i * 56, w, 12, "#5b4a36", .5); x += w + 18
    c.restore()


def figure(c, x, y, s, col, a=1.): c.drawCircle(x, y - 150 * s, 30 * s, fill(col, a)); c.drawRoundRect(skia.Rect(x - 40 * s, y - 112 * s, x + 40 * s, y + 10 * s), 26 * s, 26 * s, fill(col, a)); c.drawRoundRect(skia.Rect(x - 26 * s, y - 20 * s, x + 26 * s, y + 90 * s), 14 * s, 14 * s, fill(col, a))


def s_medical(c, t, L):
    c.save(); zoom(c, 1.02 + .006 * t); put(c, layer(_report)); c.restore(); a = ease(L.q(1, .7)) * (1 - ease(L.q(4, .7)))
    if a > 0:
        group_alpha(c, a); shut(c, .8)
        for i in range(9): cold = ease((L.s(1) - .4 - i * .13) / .4) if i < 6 else 0; hurt = ease((L.s(2) - .3 - (i - 6) * .2) / .4) if i > 5 else 0; figure(c, 400 + i * 140, 620, 1., mix(mix("#4a4f52", "#6fb4d8", cold), "#d8483a", hurt))
        note(c, "6 · cold", 750, 820, L.q(1, 1.6), 60, "#8fc8e4"); note(c, "3 · injuries", 1380, 820, L.q(2, 1.2), 60, RED); note(c, "Broken ribs · A fractured skull", 960, 330, L.q(3, 1), 62); c.restore()
    if L.s(4) > 0:                                                                     # 어둠 속 전조등
        group_alpha(c, ease(L.q(4, .5))); vgrad(c, ((0, "#05080b"), (1, "#0d151a"))); z = 1 + .5 * ease(L.s(4) / 6); b = 1 - .6 * ease(L.q(5, 1.2))
        for d in (-1, 1): glow(c, 960 + d * 230 * z, 600, 460 * z, "#fff0c8", .9 * b); c.drawCircle(960 + d * 230 * z, 600, 50 * z, fill("#fffbe8", b))
        blizzard(c, t, 200, .6); note(c, "Like a car crash", 960, 320, L.q(4, 1) * (1 - L.q(5, .4)), 88); note(c, "Beyond human strength?", 960, 320, L.q(5, 1), 80, RED, sub="The examiner's opinion, 1959"); c.restore()


def _file(c):
    vgrad(c, ((0, "#0b0a09"), (1, "#040303"))); glow(c, 960, 430, 1000, "#a8682c", .45); c.save(); c.translate(960, 560); c.rotate(-3); rect(c, -640, -390, 1300, 800, "#000000", .6, 10, 26); rect(c, -650, -330, 1290, 740, "#8a6a42", 1, 10); shape(c, [(-650, -320), (-630, -400), (-250, -400), (-215, -320)], "#8a6a42"); rect(c, -620, -300, 1230, 690, "#a8845a", 1, 6); line(c, [(-620, -300), (610, -300)], "#d9b98a", 3, .7); text(c, "CASE FILE", 0, -120, 74, "#3a2617", 1, "c", 0, 12); text(c, "1959", 0, -40, 54, "#3a2617"); c.restore()


def s_verdict(c, t, L):
    k = ease(L.q(2, 1)); c.save(); zoom(c, 1.02 + .006 * t); put(c, layer(_file)); s = ease(L.s(0) / .35 - 2.6)
    if s > 0: c.save(); c.translate(1010, 700); c.rotate(-11); c.scale(2 - s, 2 - s); c.drawRoundRect(skia.Rect(-250, -74, 250, 74), 10, 10, stroke("#a3231d", 11, s)); text(c, "CLOSED", 0, 32, 100, "#a3231d", s, "c", 0, 10); c.restore()
    c.restore(); note(c, "No suspect", 960, 270, L.q(1, 1) * (1 - k), 80)
    if k > 0: shut(c, .9 * k); u = 1 - ease(L.q(4, .8)); text(c, "a compelling natural force", 960, 500, 84, BONE, k * u, "c", 16); text(c, "the hikers were not able to overcome", 960, 610, 62, BONE, ease(L.q(3, 1)) * u, "c", 14); text(c, "Paraphrased from the 1959 case file", 960, 720, 28, PALE, k * u, "c", 8); text(c, "What force?", 960, 580, 130, RED, ease(L.q(4, 1)), "c", 18)


def _chum(c):
    put(c, layer(_wood, 1))
    for x, s in ((820, 1.), (1180, .74)): shape(c, [(x, 900 - 380 * s), (x + 230 * s, 910), (x - 230 * s, 910)], "#2a221b"); line(c, [(x, 900 - 380 * s), (x + 230 * s, 910)], "#c79a62", 4, .6); [line(c, [(x, 900 - 360 * s), (x + d * 46 * s, 900 - 440 * s)], "#120d09", 7) for d in (-1, 0, 1)]; glow(c, x, 850, 200 * s, AMBER, .7); shape(c, [(x, 780), (x + 40 * s, 910), (x - 40 * s, 910)], "#e2a24a")


def s_rumor(c, t, L):
    put(c, layer(_chum)); note(c, "RUMORS", 960, 300, L.q(0, 1) * (1 - L.q(1, .5)), 110, AMBER); blizzard(c, t, 130, .45); note(c, "The Mansi people", 960, 280, L.q(1, 1) * (1 - L.q(2, .5)), 76); note(c, "Did not fit an attack", 960, 280, L.q(2, 1) * (1 - L.q(3, .4)), 76, "#9fd8bc")
    if L.s(3) > 0:
        s = L.s(3); group_alpha(c, ease(L.q(3, .9))); c.save(); zoom(c, 1.03); put(c, layer(_hill, "night")); r = np.random.default_rng(6); [c.drawCircle(x, y, z, fill(BONE, .4 + .3 * sin(t * 2 + x))) for x, y, z in zip(r.uniform(0, W, 90), r.uniform(120, 420, 90), r.uniform(.8, 2.4, 90))]
        for i, (x, y) in enumerate(((420, 420), (760, 330), (1120, 380))): x += s * (56 + 8 * i); y -= s * (7 + 3 * i); glow(c, x, y, 210 + 14 * sin(t * 6 + i), "#ff7a26", .95 * ease(s - i * .35)); c.drawCircle(x, y, 20, fill("#ffd9a0", ease(s - i * .35), 3))
        for i in range(3): hiker(c, 420 + i * 120, 760 + i * 12, 190, 1, ski=False, rim="#ff9a50")
        c.restore(); note(c, "Orange lights", 960, 900, L.q(3, 1) * (1 - L.q(4, .5)), 64, "#ffb070"); note(c, "Missile tests?", 960, 900, L.q(4, 1), 72, "#ffb070"); c.restore(); tag(c, "THEORY", L.q(4, .5))


def _coat(c):
    vgrad(c, ((0, "#0a1012"), (.7, "#18262a"), (1, "#060a0b"))); glow(c, 640, 480, 760, "#7f9a98", .4); line(c, [(300, 210), (980, 210)], "#05080a", 12); line(c, smooth([(640, 214), (640, 250), (560, 290)]), "#8aa9aa", 6)
    shape(c, smooth([(560, 280), (420, 350), (330, 640), (400, 670), (468, 480), (460, 860), (820, 860), (812, 480), (880, 670), (950, 640), (860, 350), (720, 280), (640, 316)], True, 7), "#3a4238"); line(c, [(640, 330), (640, 856)], "#161b17", 6); [c.drawCircle(656, 400 + i * 96, 9, fill("#c9a878")) for i in range(5)]; line(c, smooth([(720, 280), (860, 350), (950, 640)]), "#a9bcae", 4, .6)


def s_radiation(c, t, L):
    put(c, layer(_coat)); a = ease(L.q(1, 1.2)); r = np.random.default_rng(int(t * 9)); q = np.random.default_rng(3)
    for x, y in zip(q.uniform(450, 830, 46), q.uniform(400, 840, 46)):
        if r.random() < .5: glow(c, x, y, 40, "#8ff0a0", .8 * a); c.drawCircle(x, y, 3.5, fill("#d8ffe0", a))
    x, y = 1370, 610; rect(c, x - 230, y - 210, 460, 380, "#0b1113", 1, 22); c.drawRoundRect(skia.Rect(x - 230, y - 210, x + 230, y + 170), 22, 22, stroke("#8aa9aa", 4, .6)); c.drawArc(skia.Rect(x - 170, y - 130, x + 170, y + 210), 200, 140, False, stroke(BONE, 5, .8))
    for i in range(9): u = math.radians(200 + i * 17.5); c.drawLine(x + 150 * cos(u), y + 40 + 150 * sin(u), x + 172 * cos(u), y + 40 + 172 * sin(u), stroke(BONE, 4, .9))
    u = math.radians(204 + a * (62 + 12 * sin(t * 13) + 8 * sin(t * 31))); line(c, [(x, y + 40), (x + 146 * cos(u), y + 40 + 146 * sin(u))], "#f0705c", 6); c.drawCircle(x, y + 40, 12, fill(BONE))
    note(c, "Traces of radiation", 1370, 290, L.q(1, 1) * (1 - L.q(2, .5)), 58, "#a8e8b4"); note(c, "Nuclear facility work", 1370, 290, L.q(2, 1) * (1 - L.q(3, .5)), 58); note(c, "Never settled", 1370, 290, (L.s(3) - .5) / .8, 72, RED)
    if L.s(3) > 0: tag(c, "UNPROVEN", 0)


def cloud(c, x, y, s, t, a=1.):
    r = np.random.default_rng(3)
    for i in range(26): c.drawCircle(x + r.uniform(-260, 260) * s + 10 * sin(t * 4 + i), y + r.uniform(-120, 90) * s, r.uniform(50, 130) * s, fill(r.choice(["#dfe9ec", "#b9cbd1", "#91a9b3"]), .5 * a, 16))


def s_reopen(c, t, L):
    put(c, layer(_side, "night")); n = 1959 + int(60 * ease(L.s(0) / 3)); note(c, str(n), 960, 340, 1 - L.q(1, .5), 170); note(c, "Case reopened", 960, 460, (L.s(0) - 2.8) / .8 * (1 - L.q(1, .5)), 56, AMBER); tent(c, 900, ys(900) + 10, .34, rot=14, lit=.6 * (1 - L.q(1, 2)))
    s = L.s(1)
    if 0 < s: u = ease(s / 4.5); cloud(c, lerp(-200, 880, u), ys(lerp(0, 880, u)) - 60, .5 + .5 * u, t, 1 - ease(L.q(2, .8)))
    note(c, "2020: an avalanche", 960, 300, (s - .8) * (1 - L.q(2, .5)), 88)
    if L.s(2) > 0:
        k = ease(L.q(2, .8)); shut(c, .45 * k); [person(c, 120 + i * 240, 1100, 380 + 30 * (i % 3), ("man", "woman")[i % 2], "#04070a", PALE, 1 if i % 2 else -1, k * (1 - ease(L.q(3, .6)))) for i in range(8)]; note(c, "Doubts", 960, 300, L.q(2, 1) * (1 - L.q(3, .4)), 96, RED)
    if L.s(3) > 0:
        k = ease(L.q(3, .7)); group_alpha(c, k); put(c, layer(_side, "dusk")); tent(c, 700, ys(700) + 8, .34, rot=11); q = ease(L.q(4, .6)); a, b = (560, ys(560) - 90), (1400, ys(1400) - 90); line(c, [a, b], RED, 6, 1 - q); line(c, [b, (560, b[1])], BONE, 4, .7 * (1 - q)); note(c, "Too gentle?", 1080, 330, L.q(3, 1) * (1 - q), 88); note(c, "No clear signs", 1080, 330, L.q(4, 1), 88)
        if q: [hiker(c, 860 + i * 150, ys(860 + i * 150) + 6, 150, -1, a=q, ski=False) for i in range(3)]
        blizzard(c, t, 120, .4); c.restore()


# 눈비탈의 단면. 땅은 계단처럼 꺾이고, 그 위에 눈이 쌓인다
GX = np.arange(-60, W + 80, 10.)
def ground_y(x): return 470 + .20 * x + 105 * np.tanh((x - 760) / 130)
def top_y(x, add=0.): return 385 + .245 * x + 50 * np.tanh((x - 820) / 420) - add * 92 * np.exp(-((x - 620) / 230) ** 2)


def s_model(c, t, L, bare=False):
    vgrad(c, ((0, "#0a141b"), (1, "#13232d"))); [c.drawLine(x, 0, x, H, stroke("#4d7680", 1, .16)) for x in range(0, W, 80)]; [c.drawLine(0, y, W, y, stroke("#4d7680", 1, .16)) for y in range(20, H, 80)]
    cut, add, go, hit = ease(L.q(2, 2)), ease(L.s(3) / 4), ease(L.s(4) / 3.2), ease(L.q(5, .9)); TX = 1010; T = top_y(GX, add); G = np.maximum(ground_y(GX), top_y(GX) + 30)
    m = (GX > 850) & (GX < 1190); flat = float(top_y(np.array([1190.]))[0]) - 6; T2 = np.where(m, lerp(T, np.maximum(T, flat), cut), T)
    shape(c, [*zip(GX, T2), (W + 80, H + 40), (-60, H + 40)], "#b4c9d2"); [line(c, list(zip(GX, np.maximum(T2, top_y(GX) + 26 * i))), "#6f8d9b", 2, .4) for i in (1, 2)]
    e = ease(L.q(1, 2)); shape(c, [*zip(GX, G), (W + 80, H + 40), (-60, H + 40)], mix("#b4c9d2", "#2a2621", e)); line(c, list(zip(GX, G)), AMBER, 6, e)
    if e and L.i < 3: note(c, "Hidden steep step", 520, 860, L.q(1, 1.4) * (1 - L.q(3, .5)), 46, AMBER)
    if add:                                                                            # 바람이 쌓은 눈과 떨어져 나오는 덩어리
        d = 250 * hit + 46 * go; x = np.arange(400, 846, 10.); up, lo = top_y(x, add), top_y(x) + 12; q = np.array([d, d * .27]); shape(c, [*(np.stack([x, up], 1) + q), *(np.stack([x, lo], 1) + q)[::-1]], mix("#eef5f6", "#ff9a86", .35 * go)); line(c, np.stack([x, up], 1) + q, "#ffffff", 4); 
        if go: line(c, list(zip(x, lo + 3)), "#c2272d", 7, go * (1 - .4 * hit)); line(c, [(400, float(up[0]) - 6), (400, float(lo[0]) + 6)], "#c2272d", 7, go)
    if L.s(2) > 0:
        p = ease(L.q(2, 2.6) * 2 - 1); c.save(); c.translate(TX, flat); c.scale(1, p * (1 - .55 * hit)); tent(c, 0, 0, .46, lit=.7, t=t, sag=hit); c.restore()
    note(c, "The tent's flat platform", 1330, 330, L.q(2, 1.4) * (1 - L.q(3, .5)), 50); note(c, "Wind-blown snow", 660, 280, L.q(3, 1.4) * (1 - L.q(4, .5)), 56); note(c, "A slab breaks loose", 960, 270, L.q(4, 1.4) * (1 - L.q(5, .4)), 72, RED); note(c, "2021", 960, 300, L.q(0, 1) * (1 - L.q(1, .5)), 130, sub="Johan Gaume and Alexander Puzrin")
    if L.s(3) > 0: blizzard(c, t, int(140 * (1 - go * .5)), .5, 1.2)
    if hit: cloud(c, 960 + 60 * hit, flat - 60, .55 * hit, t, .8 * math.exp(-max(0, L.s(5) - .5) / 2.5))
    tag(c, "MODEL · NOT TO SCALE", ease(L.q(1, .6)))


def s_crash(c, t, L):
    vgrad(c, ((0, "#0d1114"), (.72, "#28323a"), (.73, "#12181c"), (1, "#080b0d"))); s = L.s(0); hit = s - 2.2; x = min(930, 200 + max(0, s) * 332); j = 14 * math.exp(-max(0, hit) * 4) * sin(hit * 50) if hit > 0 else 0
    [rect(c, 1330 + i % 2 * 45, 300 + i * 45, 45, 45, AMBER if (i // 1) % 2 else "#0b0e10") for i in range(11)]; rect(c, 1420, 280, 130, 520, "#59656c"); c.save(); c.translate(x + j, 0); q = 90 * ease(hit / .15)
    shape(c, smooth([(-330, 760), (-335, 660), (-250, 630), (-150, 540), (90, 540), (190, 632), (370 - q, 660), (394 - q, 760)], True, 6), "#1b252b"); line(c, smooth([(-335, 660), (-250, 630), (-150, 540), (90, 540), (190, 632), (370 - q, 660)]), PALE, 4, .8); shape(c, [(-130, 556), (-20, 556), (-20, 626), (-215, 626)], "#6f8d9b", .7); shape(c, [(0, 556), (84, 556), (160, 626), (0, 626)], "#6f8d9b", .7); [c.drawCircle(d, 766, 58, fill("#07090b")) or c.drawCircle(d, 766, 26, fill("#59656c")) for d in (-215, 235 - q * .4)]
    for d in (-60, 60): c.drawCircle(d, 590, 0, fill(AMBER))
    c.restore()
    if 0 < hit < .2: shut(c, 0); c.drawRect(skia.Rect(0, 0, W, H), fill("#fff2d0", .5 * (1 - hit / .2)))
    note(c, "Crash-test data", 960, 250, L.q(0, 1.2) * (1 - L.q(1, .5)), 72)
    if L.s(1) > 0:                                                                     # 알갱이로 계산하는 눈
        group_alpha(c, ease(L.q(1, .7))); vgrad(c, ((0, "#0a141b"), (1, "#13232d"))); r = np.random.default_rng(1); n = 1500; u = clamp(L.s(1) / 4.5); a, b = r.uniform(0, 1, n), r.uniform(0, 1, n); px = 330 + a * 420 + u * (260 + 620 * r.uniform(.3, 1, n) * (1 - b * .5)); py = 330 + .32 * (px - 330) + (b * 150 - 150) * (1 - .55 * u * r.uniform(.4, 1, n)); line(c, [(200, 292), (1800, 804)], AMBER, 6)
        [c.drawCircle(float(x), float(y), 6, fill(mix("#6fb4d8", "#ffffff", float(z)), .85)) for x, y, z in zip(px, py, b)]; note(c, "Snow simulation", 960, 250, L.q(1, 1), 72); c.restore()
    if L.s(2) > 0:
        group_alpha(c, ease(L.q(2, .7))); vgrad(c, ((0, "#0a141b"), (1, "#13232d"))); y = lerp(330, 566, ease(L.s(2) / 1.6) ** 2); rect(c, 420, 720, 1080, 34, "#8a6a42", 1, 5); rect(c, 700, 640, 520, 78, "#5a6a72", 1, 38); c.drawCircle(640, 680, 40, fill("#5a6a72")); [c.drawArc(skia.Rect(860 + i * 34, 650, 890 + i * 34, 710), 90, 180, False, stroke(mix(BONE, "#d8483a", ease(L.s(2) - 1.4)), 5)) for i in range(6)]
        shape(c, [(660, y - 190), (1240, y - 210), (1270, y + 66), (640, y + 70)], "#dfe9ec"); line(c, [(660, y - 190), (1240, y - 210)], "#ffffff", 5); note(c, "Bones can break", 960, 250, L.q(2, 1.4) * (1 - L.q(3, .5)), 72, RED); note(c, "Severe, but not always deadly at once", 960, 250, L.q(3, 1), 58); c.restore()
    tag(c, "MODEL", 1)


def s_escape(c, t, L):
    s1 = L.s(1); hit = ease((s1 - .5) / .6); out = L.s(2); c.save(); j = 10 * math.exp(-max(0, s1 - .5) * 2) * sin(s1 * 40) if s1 > .5 else 0; zoom(c, 1.05, 960, 560 + j); put(c, layer(_hill, "night")); lit = 1 - .75 * hit; tent(c, 760, 800, 1., cut=ease((out - .3) / 1.2), lit=lit, sag=.7 * hit, t=t, rot=4)
    if hit: shape(c, smooth([(180, 800), (330, 720), (480, 680), (620, 712), (720, 790), (840, 850), (560, 880), (260, 850)], True), "#86a3b0", hit)
    if 0 < s1 < 6: cloud(c, lerp(150, 560, hit), 640, 1.1 * hit, t, 1 - ease((s1 - 1.4) / 2.5))
    for i in range(9):
        k = ease((out - 1 - i * .25) / .5); u = max(0, L.s(3)); x = 900 + i * 64 + (90 + i * 6) * min(u, 6) * .6; hiker(c, x, 850 + (i % 3) * 22 + .06 * (x - 900), 205, 1, pack=False, ski=False, a=k, walk=t * 3 + i if u else .4 * i, bend=8)
        if k and i % 3 == 0: torch(c, x + 50, 748 + (i % 3) * 22 + .06 * (x - 900), 8 + 6 * sin(t + i), t, .6 * k)
    c.restore(); blizzard(c, t, 330, .65, 1.6)
    if L.s(4) > 0: group_alpha(c, ease(L.q(4, 1))); put(c, layer(_cedar)); fire(c, 1170, 930, .8, t, 1 - .75 * ease(L.s(4) / 3.5)); blizzard(c, t, 260, .6, 1.4); c.drawRect(skia.Rect(0, 0, W, H), fill("#123048", .35 * L.q(4, 3))); c.restore()
    tag(c, "RECONSTRUCTION · SPECULATIVE")


def snowmobile(c, x, y, s): c.save(); c.translate(x, y); c.scale(s, s); shape(c, smooth([(-150, 0), (-150, -50), (-40, -66), (40, -110), (130, -60), (160, -20), (120, 0)], True, 6), "#7c2a22"); rect(c, -160, -8, 230, 32, "#0b0f12", 1, 16); line(c, smooth([(70, 24), (170, 22), (206, 2)]), "#0b0f12", 9); line(c, [(40, -108), (16, -140)], "#0b0f12", 9); hiker(c, -50, 10, 250, 1, ski=False, pack=True, rim="#f0c9a0"); c.restore()


def s_proof(c, t, L):
    c.save(); zoom(c, 1.03 + .004 * t); put(c, layer(_far)); s = max(0, L.s(1)); gone = ease(L.s(2) / 3.5); a = ease(L.q(1, 1.2)) * (1 - gone)
    for q in (((620, 400), (820, 372), (880, 480), (850, 590), (640, 610), (590, 500)), ((1130, 420), (1300, 408), (1350, 500), (1310, 600), (1150, 590))):
        if a > 0: shape(c, q, "#6b818c", .9 * a); line(c, q[:2], "#2f434e", 9, a); [shape(c, [(q[-2][0] + i * 40, q[-2][1] + 10), (q[-2][0] + 30 + i * 40, q[-2][1] - 14), (q[-2][0] + 46 + i * 40, q[-2][1] + 22)], "#dfe9ec", a) for i in range(-4, 2)]
    for i in range(2): snowmobile(c, min(720, 80 + t * 120) - i * 380 + 40, 930 + i * 14, .92)
    c.restore(); w = ease(L.q(2, 2)) * (1 - ease(L.q(3, 1))); drift(c, t, 520, .4 + .9 * w); blizzard(c, t, int(130 + 260 * w), .6, 1 + w); stamp(c, "January 2022", "Dyatlov Pass", L.s(0) - .3, 1 - L.q(1, .8)); note(c, "Two fresh slides", 960, 270, L.q(1, 1.2) * (1 - L.q(2, .4)), 80)
    if L.s(3) > 0: k = ease(L.q(3, .8)); shut(c, .6 * k); b = ease((L.s(3) - 1.2) / .6); calendar(c, 580, 560, 1, 1., a=k); calendar(c, 1340, 560, 26, 1., a=b); text(c, "25 days", 960, 570, 60, AMBER, b, "c", 10)


def _far(c): vgrad(c, DAY); mountain(c, 51, 420, 200, "#7c8f97", "#dbe5e6"); field(c, slope(330, 420, wave=26), "#c4d6da", "#7f98a4"); field(c, slope(760, 800, wave=10, seed=6), "#dbe5e6", "#5b727e")


def s_doubt(c, t, L):
    put(c, layer(_hill, "night")); tent(c, 1400, 812, .9, cut=1, bury=.7, sag=.8, t=t, rot=3); drift(c, t, 720, .5); blizzard(c, t, 170, .5); note(c, "Case solved?", 960, 340, L.q(0, 1) * (1 - L.q(1, .5)), 120); note(c, "Not completely", 960, 340, L.q(1, .8) * (1 - L.q(2, .5)), 110, RED)
    a = ease(L.q(2, .7)) * (1 - ease(L.q(4, .7)))
    if a > 0:
        group_alpha(c, a); rect(c, 170, 230, 780, 470, "#000000", .6, 6); text(c, "WHAT REMAINS", 220, 300, 34, AMBER, 1, "l", 0, 4); line(c, [(220, 322), (890, 322)], AMBER, 2, .6)
        for i, (x, j, d) in enumerate((("Why did they go so far?", 2, .4), ("What happened by the trees?", 2, 1.6), ("Was it an avalanche at all?", 3, .3))): text(c, x, 220, 400 + i * 100, 42, BONE, ease((L.s(j) - d) / .6), "l")
        c.restore()
    if L.s(4) > 0: group_alpha(c, ease(L.q(4, 1.2))); c.save(); zoom(c, 1.02 + .012 * L.s(4)); put(c, layer(_cedar)); fire(c, 1170, 930, .6, t, .5); c.restore(); blizzard(c, t, 180, .5); c.restore()


def s_end(c, t, L):
    c.save(); zoom(c, 1.08 - .004 * t, 960, 560); put(c, layer(_dead)); c.restore()
    for i in range(9):
        x = 560 + i * 100; y = 905 - 26 * sin(i * .8) - 24; on = ease((L.s(1) - .1 - i * .16) / .5) * (1 - ease((L.s(2) - .5 - i * .26) / .5)); lamp(c, x, y, t, on, .9)
    drift(c, t, 780, .5); blizzard(c, t, 150, .45); note(c, "Dyatlov Pass", 960, 270, L.q(0, 1.2) * (1 - L.q(1, .6)), 92, sub="Named after Igor Dyatlov"); note(c, "What do you think?", 960, 300, L.q(3, 1.2), 92, sub="Tell us in the comments")


SCENES = {k[2:]: v for k, v in dict(globals()).items() if k.startswith("s_") and k not in ("s_inside", "s_canvas")}
MOOD = {"open": "sea", "title": "title", "group": "tale", "yudin": "tale", "slope": "sea", "camp": "sea", "wait": "case", "tracks": "case", "cedar": "sea", "three": "sea", "ravine": "court", "medical": "court", "verdict": "case", "rumor": "case",
        "radiation": "case", "reopen": "case", "model": "case", "crash": "court", "escape": "sea", "proof": "tale", "doubt": "case", "end": "tale"}
SEA = set()
WIND = {"open", "title", "yudin", "slope", "camp", "tracks", "cedar", "three", "ravine", "escape", "proof", "doubt", "end"}
EVENTS = [("title", 0, 0, "hit"), ("wait", 5, 0, "hit"), ("verdict", 0, .9, "hit"), ("reopen", 1, .4, "rumble"), ("model", 4, .5, "crack"), ("crash", 0, 2.2, "crash"), ("escape", 1, .4, "rumble"), ("escape", 2, .3, "rip"), ("end", 1, .2, "bell")]


def thumb(c):
    put(c, layer(_hill, "night")); glow(c, 1390, 700, 700, AMBER, .5); tent(c, 1390, 850, 1.25, cut=1, lit=1, t=3, rot=3); blizzard(c, 3, 260, .6)
    c.drawRect(skia.Rect(0, 0, 1040, H), fill("#000000", .32, 90)); text(c, "CUT FROM", 80, 400, 178, BONE, 1, "l", 22); text(c, "INSIDE", 80, 620, 238, "#e8442f", 1, "l", 22); text(c, "The Dyatlov Pass, 1959", 90, 750, 66, BONE, 1, "l", 14)
