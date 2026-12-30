"""반도체 2부의 장면 (다큐멘터리, 도트 없음). 공용 그림은 semi1_art, 도구는 eng/film.py.
색 약속: 켜짐과 1은 금색, 꺼짐과 0은 회청색, 전자 하늘색, 엔형 파랑, 피형 붉은색, 유리 옅은 하늘색. 크기와 개수는 개략 그림이다."""
from ..film import *
from ..film import F as CANVAS
from .semi1_art import WH, bust, campus, chap, chip, circuit, gate, lab, lamp_room, note, phone, sand, big, solo

DOC = True
OFF, GLASS = "#6f86ad", "#bfe6ff"
on_ = lambda v: GOLD if v else OFF


def tag(g, n, s):
    g.bar(44, 118, 5, 40, GOLD); g.hd(f"Clue {n}  {s}", 64, 114, 32, "#dfe6f2", "body")


def plate(g):
    """그림이 꽉 찬 장면에서 왼쪽 위 제목이 읽히게"""
    g.bar(28, 102, 400, 72, "#05070c", .85)


def likeness(g, right=False):
    g.src("Illustration, not an actual likeness", .6) if right else note(g, "Illustration, not an actual likeness")


def relay(g, x, y, k, on, t=0):
    """전자석이 쇠막대를 끌어당겨 접점을 붙인다"""
    g.rr(x - 230 * k, y + 120 * k, 460 * k, 34 * k, 8 * k, sh=lin((0, y + 120 * k), (0, y + 154 * k), ["#6b7688", "#1c222c"]))
    if on: g.glow(x - 60 * k, y + 20 * k, 260 * k, "#ffb060", .4)
    g.rr(x - 60 * k - 22 * k, y - 92 * k, 44 * k, 214 * k, 6 * k, sh=lin((x - 82 * k, 0), (x - 38 * k, 0), ["#59626f", "#eef2f8", "#3a4250"]))
    for n in range(13):
        yy = y - 66 * k + n * 14 * k; g.rr(x - 150 * k, yy, 180 * k, 13 * k, 6 * k, sh=lin((x - 150 * k, 0), (x + 30 * k, 0), ["#5a2c12", "#ffb070" if on else "#e0935a", "#a85a2a", "#3a1a0a"], [0, .3, .65, 1]))
    a = -.035 if on else -.20; px, py = x - 210 * k, y - 104 * k; ex, ey = px + 420 * k * cos(a), py + 420 * k * sin(a)
    g.rr(x - 226 * k, y - 116 * k, 30 * k, 240 * k, 6 * k, sh=lin((x - 226 * k, 0), (x - 196 * k, 0), ["#8d98a8", "#2a303a"]))
    g.line([(px, py), (ex, ey)], "#20262f", 26 * k); g.line([(px, py - 3 * k), (ex, ey - 3 * k)], "#dfe6f0", 13 * k); g.orb(ex - 8 * k, ey + 16 * k, 13 * k, GOLD)
    g.rr(x + 176 * k, y - 82 * k, 36 * k, 204 * k, 6 * k, sh=lin((x + 176 * k, 0), (x + 212 * k, 0), ["#a9782e", "#ffe6a8", "#6b4a16"])); g.orb(x + 194 * k, y - 86 * k, 13 * k, GOLD)
    if on: g.glow(x + 194 * k, y - 94 * k, 90 * k, "#ffe9b0", .8)


def lever(g, x, y, k, v):
    """0 과 1 의 스위치"""
    g.rr(x - 46 * k, y - 84 * k, 92 * k, 168 * k, 22 * k, sh=lin((0, y - 84 * k), (0, y + 84 * k), ["#1a2230", "#0a0e16"]), edge="#59627a")
    yy = y - 74 * k * v; g.rr(x - 36 * k, yy, 72 * k, 74 * k, 16 * k, sh=lin((0, yy), (0, yy + 74 * k), ["#fff0c4", GOLD, "#8a5a1a"] if v > .5 else ["#aab8d0", "#5a6b8a", "#2a3448"]))
    if v > .5: g.glow(x, yy + 36 * k, 130 * k, GOLD, .55)


def wood(g, t, k=1.0):
    g.c.drawPaint(K(Shader=rad(CX, 440, 1200, ["#6b4a30", "#2e1d12", "#070403"], [0, .55, 1])))
    for n in range(14): y = 90 + n * 64; g.line([(u, y + 7 * sin(u * .004 + n * 2)) for u in range(-20, 1960, 60)], "#1a0f08", 3, .35)


def kit(g, t, a, b):
    """위에서 본 부엌의 덧셈기. a, b: 누른 쇳조각"""
    wood(g, t); one, two = a != b, a and b
    g.rr(300, 170, 1330, 640, 14, "#000000", a=.6, soft=20); g.rr(290, 150, 1340, 640, 12, sh=lin((290, 150), (1630, 790), ["#d9b27e", "#b98a54", "#8a6238"]))
    for n in range(9): g.line([(300 + u, 190 + n * 68 + 8 * sin(u * .006 + n)) for u in range(0, 1321, 60)], "#7a5230", 2, .35)
    w = lambda pts, v: (g.line(pts, "#3a2414", 9), g.line(pts, "#ffd98a" if v else "#8a4a2a", 5, 1, .9 if v else 0))
    w([(470, 330), (470, 240), (1270, 240), (1270, 330)], two); w([(470, 330), (470, 210), (1500, 210), (1500, 330)], one)
    w([(700, 480), (700, 610)], a); w([(1000, 480), (1000, 610)], b); w([(850, 400), (930, 400)], a or b); w([(1130, 470), (1190, 520), (1270, 520), (1270, 460)], two); w([(1130, 480), (1180, 570), (1500, 570), (1500, 460)], one)
    g.rr(400, 330, 140, 300, 20, sh=lin((400, 0), (540, 0), ["#2a1c14", "#c8743a", "#e8b07a", "#4a2614"])); g.rr(400, 400, 140, 230, 16, sh=lin((400, 0), (540, 0), ["#101216", "#4a5260", "#15181f"])); g.rr(452, 312, 36, 24, 6, "#e8edf5")
    relay(g, 740, 400, .62, a, t); relay(g, 1010, 400, .62, b, t)
    for x, v in ((700, a), (1000, b)):
        g.rr(x - 58, 600, 116, 150, 8, sh=lin((x - 58, 600), (x + 58, 750), ["#8d98a8", "#f4f7fb", "#9aa6b8", "#59626f"] if not v else ["#a9782e", "#fff0c4", GOLD, "#8a5a1a"])); g.oval(x, 725, 9, 9, "#2a303a")
        if v: g.glow(x, 680, 150, "#ffe3a0", .6)
    for x, v in ((1270, two), (1500, one)): g.bulb(x, 370, 1.15, 1 if v else 0)


def kitchen(g, t):
    lamp_room(g, t, "#4a3a2a"); g.glow(CX, 180, 700, "#ffcf8a", .5); g.poly([(860, 80), (1060, 80), (1150, 190), (770, 190)], sh=lin((770, 0), (1150, 0), ["#3a1c14", "#b8503a", "#3a1c14"])); g.glow(CX, 200, 160, "#fff0c4", .9)
    bust(g, CX, 610, 1.3, t, "#ffcf94", 1, 1); g.rr(220, 690, 1480, 40, 8, sh=lin((0, 690), (0, 730), ["#c08a5a", "#5a3a22"])); g.rr(270, 730, 1380, 240, 2, sh=lin((0, 730), (0, 900), ["#2a1a10", "#080504"]))
    relay(g, 800, 640, .32, sin(t * 2) > 0, t); relay(g, 1000, 640, .32, sin(t * 1.3) > .3, t); g.bulb(1180, 645, .42, max(0, sin(t * 2))); g.bulb(1270, 645, .42, max(0, -sin(t * 2)))


def open_(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: kitchen(g, t); note(g, "Illustration"); g.place("1937", "A kitchen table", s - .3, 110, 150)
    elif i == 1:
        wood(g, t)
        for k, (n, x) in enumerate((("Relays", 330), ("Battery", 770), ("Bulbs", 1150), ("Tobacco-can strips", 1560))):
            a = ease((s - .4 - k * 1.1) / .5)
            if a <= 0: continue
            y = 420 + 26 * (1 - a)
            if k == 0: relay(g, x - 20, y - 90, .62, False); relay(g, x + 40, y + 120, .62, False)
            elif k == 1: g.rr(x - 70, y - 150, 140, 300, 20, sh=lin((x - 70, 0), (x + 70, 0), ["#2a1c14", "#c8743a", "#e8b07a", "#4a2614"])); g.rr(x - 70, y - 80, 140, 230, 16, sh=lin((x - 70, 0), (x + 70, 0), ["#101216", "#4a5260", "#15181f"])); g.rr(x - 18, y - 168, 36, 24, 6, "#e8edf5")
            elif k == 2: g.bulb(x - 80, y - 20, 1.1, 0); g.bulb(x + 80, y - 20, 1.1, 0)
            else: [g.rr(x - 130 + n_ * 150, y - 150 + n_ * 30, 110, 260, 8, sh=lin((x - 130, y - 150), (x + 120, y + 130), ["#8d98a8", "#f4f7fb", "#9aa6b8", "#59626f"])) for n_ in range(2)]
            lab(g, n, x, 680, 46, "#ffe6b8", a=a, kind="serif")
    elif i <= 4:
        p = s > (1.0 if i == 2 else .9 if i == 3 else 1.3); a, b = {2: (p, False), 3: (False, p), 4: (p, p)}[i]; kit(g, t, a, b); note(g, "Illustration")
    elif i == 5: kit(g, t, True, True); g.c.drawPaint(K(Color=col("#05070c", .72))); big(g, "1 + 1 = 2", 340, 230, a=ease(s / .5))
    else: kit(g, t, True, True); g.glow(1270, 370, 520, "#ffcf70", .35 + .1 * sin(t * 3)); note(g, "Illustration")


def title(g, t, L):
    cam = Cam(.5 + t * .12, .32, 520 + 24 * t, CX, 500); g.back("#0c2b33", t=t); g.crystal(cam); g.c.drawPaint(K(Color=col("#03060b", .66)))
    g.hd("Semiconductor", CX, 270, 190, WH, "serif", "c", ease((t - .4) / .9)); w = 760 * ease((t - .9) / 1); g.bar(CX - w / 2, 560, w, 3, GOLD); g.hd("Part 2   How Does a Switch Do Math?", CX, 600, 58, "#ffd98a", "serif", "c", ease((t - 1.4) / .8))


def recap(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0:
        if s < 2.0: g.back("#2c2114", "#090604", CX, 700, 1200, False); sand(g, t)
        else: g.back("#0f3a3a", t=t); g.glow(CX, 360, 520, SI, .4); g.can(CX, 330, 1.9, "#7fc9c0", .6); lab(g, "Transistor", CX, 710, 96, a=ease((s - 2.2) / .5), kind="serif")
    elif i == 1: g.back(t=t); v = s > 2.0 and (s - 2.0) % 2.4 < 1.2; circuit(g, t, v); lab(g, "On" if v else "Off", CX, 660, 84, "#ffd98a" if v else "#aeb8c9", kind="serif")
    elif i == 2:
        g.back(t=t); circuit(g, t, False, 320)
        for k, (m, d) in enumerate((("Add?", .5), ("Remember?", 1.9))): lab(g, m, 620 + k * 680, 570, 110, "#ffd98a" if k == 0 else E, kind="serif", a=ease((s - d) / .5))
    else: kitchen(g, t); note(g, "Illustration")


def stibitz(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: solo(g, t); likeness(g, True); g.name("George Stibitz", "Researcher, Bell Labs", s - .3, 1130, 420); return
    if i == 4: kit(g, t, True, False); g.c.drawPaint(K(Color=col("#05070c", .74))); big(g, "Model K", 330, 210, a=ease(s / .5), sub="K for kitchen", ya=20); return
    g.back("#2a2018" if i < 5 else "#12263a", t=t)
    if i == 5:
        for k in range(5): v = (int(t * 1.3) >> (4 - k)) & 1; lever(g, 480 + k * 240, 400, 1.35, v); lab(g, str(v), 480 + k * 240, 580, 120, "#ffd98a" if v else "#9fb0cc", kind="sub")
        return
    v = i > 1 and (s > 1.6 if i == 2 else s % 2.4 < 1.3)
    relay(g, 760 if i == 3 else CX, 450, 1.55 if i < 3 else 1.3, v, t)
    if i == 1: lab(g, "Relay", CX, 740, 84, "#ffd98a", kind="serif", a=ease((s - 1) / .5))
    if i == 2:
        lab(g, "Coil", 480, 560, 52, "#ffb48a", "r", ease((s - .6) / .4)); lab(g, "Contact", 1330, 300, 52, "#ffd98a", "l", ease((s - 2.2) / .4))
        for k in range(8): g.el(520 + (k * 60 + t * 180) % 470, 480 + 26 * sin(k + t * 6), 9, 1 if s > .8 else 0)
    if i == 3:
        g.line([(1040, 330), (1330, 330), (1500, 330), (1500, 420)], GOLD if v else "#566074", 8, 1, 1 if v else 0); g.bulb(1500, 490, 1.4, 1 if v else 0)
        g.line([(130, 520), (520, 520)], E if v else "#566074", 8, 1, 1 if v else 0); lab(g, "Electricity", 300, 560, 44, E if v else "#8fa0bb")


def binary(g, t, L):
    i, s = L.i, L.s(L.i); g.back(t=t)
    if i == 1:
        for k in range(10): lab(g, str(k), 285 + k * 150, 360, 170, WH, kind="serif", a=ease((s - k * .16) / .35))
        lab(g, "Ten digits", CX, 640, 52, "#ffd98a", a=ease((s - 1.8) / .5))
    elif i == 2:
        for k, (m, n, d) in enumerate((("Off", "0", 2.2), ("On", "1", 3.4))):
            x = 640 + k * 640; lever(g, x - 110, 450, 1.9, k); a = ease((s - d) / .4); lab(g, n, x + 100, 320, 230, "#ffd98a" if k else "#9fb0cc", kind="serif", a=a); lab(g, m, x, 680, 56)
    elif i == 3:
        for k, (d, b) in enumerate((("0", "0"), ("1", "1"), ("2", "10"), ("3", "11"), ("4", "100"))):
            a = ease((s - (0 if k < 2 else 2.6 + (k - 2) * .8)) / .4); x = 360 + k * 300; lab(g, d, x, 240, 100, "#aeb8c9", kind="serif", a=a); g.arrow(x, 400, x, 470, "#59627a", 6, a); lab(g, b, x, 500, 130, "#ffd98a", kind="sub", a=a)
        lab(g, "How we write it", 110, 180, 32, "#aeb8c9", "l"); lab(g, "How switches write it", CX, 710, 44, "#ffd98a")
    elif i == 4:
        q = ease((s - 1.2) / max(1, L.d(4) - 2.0)); n = 255 if q > .985 else int(255 * q)
        for k in range(8): v = (n >> (7 - k)) & 1; x = 330 + k * 180; lever(g, x, 370, 1.1, v); lab(g, str(v), x, 490, 90, "#ffd98a" if v else "#9fb0cc", kind="sub"); lab(g, str(1 << (7 - k)), x, 200, 34, "#8fa0bb")
        lab(g, f"= {n}", CX, 650, 120, WH, kind="serif")
    elif i == 5:
        for k, (m, d) in enumerate((("Letters", .1), ("Photos", 1.0), ("Music", 1.9))):
            a = ease((s - d) / .5); x = 390 + k * 570
            if a <= 0: continue
            g.rr(x - 220, 210, 440, 400, 24, sh=lin((x - 220, 210), (x + 220, 610), ["#22314a", "#0b1220"]), a=a, edge="#33456b")
            if k == 0: lab(g, "A", x, 220, 190, kind="serif", a=a); lab(g, "01000001", x, 500, 56, "#ffd98a", kind="sub", a=a)
            elif k == 1:
                for r in range(8):
                    for c in range(10): h = (c - 6.6) ** 2 + (r - 2) ** 2 < 2.6; m_ = r > 4 + 1.6 * abs(sin(c * .7)); g.rr(x - 190 + c * 38, 242 + r * 42, 36, 40, 3, "#ffe08a" if h else "#2f6b58" if m_ else mix("#2b4f86", "#e09a6a", r / 8), a=a)
            else: g.wave(x - 190, x + 190, 410, 90 * a, t, GOLD, 6, .05)
            lab(g, m, x, 660, 52, a=a, kind="serif")
    chap(g, L, 1, "Zero and One")


def rack(g, t, x0=120, x1=1800, dim=1.0):
    """릴레이가 가득한 기계"""
    g.back("#2b241c", "#050403", CX, 420, 1200, False); g.rr(x0 - 30, 110, x1 - x0 + 60, 790, 10, sh=lin((0, 110), (0, 900), ["#39414f", "#12161d"]), edge="#59627a"); n = int((x1 - x0) / 210)
    for r in range(6):
        for c in range(n): v = (c * 5 + r * 3 + int(t * 2.6 + c * .37 + r * .61)) % 4 == 0; relay(g, x0 + 105 + c * (x1 - x0) / n, 190 + r * 122, .36, v, t)
    if dim < 1: g.c.drawPaint(K(Color=col("#05070c", 1 - dim)))


def shannon(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 1: solo(g, t, 1300); note(g, "Illustration, not an actual likeness"); g.name("Claude Shannon", "Graduate student, MIT, 1937", s - 2.2, 180, 420)
    elif i == 2: rack(g, t); note(g, "Illustration"); plate(g)
    else:
        g.back(t=t)
        if i == 3: g.hd("George Boole", CX, 250, 130, WH, "serif", "c", ease(s / .6)); g.hd("1815 – 1864", CX, 430, 44, "#aeb8c9", "body", "c", ease((s - .4) / .5)); g.hd("x and y      x or y      not x", CX, 590, 84, "#ffd98a", "serif", "c", ease((s - 1.4) / .6))
        elif i == 4:
            for k, m in enumerate(("True", "False")): lab(g, m, 620 + k * 680, 400, 180, "#ffd98a" if k == 0 else "#9fb0cc", kind="serif", a=ease((s - 1.8 - k * .9) / .4))
        elif i == 5:
            for k, R in enumerate((("True", "On", "1"), ("False", "Off", "0"))):
                y = 260 + k * 250
                for j, m in enumerate(R):
                    a = ease((s - j * 1.0) / .4); lab(g, m, 480 + j * 480, y, 130, "#ffd98a" if k == 0 else "#9fb0cc", kind="serif", a=a)
                    if j: lab(g, "=", 240 + j * 480, y, 110, "#59627a", kind="serif", a=a)
    chap(g, L, 2, "Logic")


def sw(g, x, y, v, w=190):
    a = 0 if v else -.5; g.line([(x, y), (x + w * cos(a), y + w * sin(a))], "#20262f", 22); g.line([(x, y - 2), (x + w * cos(a), y - 2 + w * sin(a))], "#ffe6a8" if v else "#c4ccda", 11, 1, .5 if v else 0); [g.orb(q, y, 17, "#cfa65a") for q in (x, x + w)]


def sym(g, kind, x, y, k, v):
    """논리 게이트 기호. v: 켜짐"""
    p = skia.Path(); c = on_(v)
    if kind == "AND": p.moveTo(x - 90 * k, y - 80 * k); p.lineTo(x, y - 80 * k); p.arcTo(skia.Rect.MakeLTRB(x - 80 * k, y - 80 * k, x + 80 * k, y + 80 * k), -90, 180, False); p.lineTo(x - 90 * k, y + 80 * k); p.close()
    elif kind == "OR": p.moveTo(x - 100 * k, y - 80 * k); p.quadTo(x + 20 * k, y - 84 * k, x + 90 * k, y); p.quadTo(x + 20 * k, y + 84 * k, x - 100 * k, y + 80 * k); p.quadTo(x - 50 * k, y, x - 100 * k, y - 80 * k); p.close()
    else: p.moveTo(x - 80 * k, y - 76 * k); p.lineTo(x + 62 * k, y); p.lineTo(x - 80 * k, y + 76 * k); p.close()
    if v: g.glow(x, y, 190 * k, GOLD, .45)
    g.c.drawPath(p, K(AntiAlias=True, Shader=lin((x, y - 80 * k), (x, y + 80 * k), [mix(c, "#ffffff", .25), mix(c, "#0b1220", .55)]))); g.c.drawPath(p, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=5 * k, Color=col(mix(c, "#ffffff", .5))))
    if kind == "NOT": g.oval(x + 80 * k, y, 17 * k, 17 * k, "#0b1220", edge=mix(c, "#ffffff", .5), ew=5 * k)


def wire(g, pts, v, w=7): g.line(pts, GOLD if v else "#4a5a7a", w, 1, .7 if v else 0)


def net(g, t, a=1.0):
    """켜지고 꺼지는 게이트 그물"""
    X = (250, 610, 970, 1330, 1690); v = {}
    for c, x in enumerate(X):
        for r in range(4): v[c, r] = (c * 3 + r * 5 + int(t * 1.4 + c * .5)) % 3 != 0
    for c in range(4):
        for r in range(4):
            for d in (0, 1):
                q = (r + d * (1 + c % 2)) % 4; y0, y1 = 210 + r * 190, 210 + q * 190 + (-30 if d else 30); m = X[c] + 190 + r * 14; wire(g, [(X[c] + 70, y0), (m, y0), (m, y1), (X[c + 1] - 70, y1)], v[c, r], 5)
    for (c, r), z in v.items(): sym(g, ("AND", "OR", "NOT")[(c + r) % 3], X[c], 210 + r * 190, .72, z)
    if a < 1: g.c.drawPaint(K(Color=col("#05070c", 1 - a)))


def gates(g, t, L):
    i, s = L.i, L.s(L.i); g.back(t=t); a, b = ((0, 0), (1, 0), (0, 1), (1, 1))[min(3, int(max(0, s - .3) / max(.6, (L.d(i) - 1.4) / 4)))]
    if i == 0:
        o = a and b; wire(g, [(250, 430), (460, 430)], 1); wire(g, [(650, 430), (900, 430)], a); wire(g, [(1090, 430), (1500, 430)], o); sw(g, 460, 430, a); sw(g, 900, 430, b); g.bulb(1560, 400, 1.35, o); lab(g, "AND", CX, 640, 130, "#ffd98a", kind="serif", a=ease((s - 1) / .5))
    elif i == 1:
        o = a or b; wire(g, [(250, 430), (520, 430), (520, 310), (720, 310)], 1); wire(g, [(520, 430), (520, 540), (720, 540)], 1); wire(g, [(910, 310), (1120, 310), (1120, 430)], a); wire(g, [(910, 540), (1120, 540), (1120, 430)], b); wire(g, [(1120, 430), (1500, 430)], o); sw(g, 720, 310, a); sw(g, 720, 540, b); g.bulb(1560, 400, 1.35, o); lab(g, "OR", CX, 660, 130, "#ffd98a", kind="serif", a=ease((s - .8) / .5))
    elif i == 2:
        v = (s % 2.6) < 1.3; wire(g, [(480, 420), (820, 420)], v, 10); wire(g, [(1110, 420), (1430, 420)], not v, 10); sym(g, "NOT", CX, 420, 1.7, not v); lab(g, str(int(v)), 400, 330, 150, "#ffd98a" if v else "#9fb0cc", kind="sub"); lab(g, str(int(not v)), 1520, 330, 150, "#ffd98a" if not v else "#9fb0cc", kind="sub"); lab(g, "NOT", CX, 640, 130, "#ffd98a", kind="serif", a=ease((s - 1) / .5))
    elif i == 3:
        for k, m in enumerate(("AND", "OR", "NOT")): x = 440 + k * 520; sym(g, m, x, 370, 1.5, int(t * 1.5) % 3 == k); lab(g, m, x, 530, 70, kind="serif")
        lab(g, "Logic gates", CX, 700, 80, "#ffd98a", kind="serif", a=ease((s - 1.2) / .5))
    else: net(g, t); plate(g)
    tag(g, 2, "Logic")


def adder(g, t, L):
    i, s = L.i, L.s(L.i)
    if i <= 1:
        kit(g, t, i == 1 and s > 2, i == 1 and s > 4.2)
        if i == 1: [(g.rr(x - 100, 610, 200, 70, 12, "#10141c", a=.85 * ease((s - d) / .4)), lab(g, m, x, 618, 44, "#ffd98a", a=ease((s - d) / .4))) for m, x, d in (("Ones", 1500, 1.6), ("Carry", 1270, 3.0))]
        note(g, "Illustration"); return
    g.back(t=t)
    if i <= 3:
        a, b = ((1, 0), (0, 1), (1, 1), (0, 0))[int(s / 1.25) % 4]
        for m, y, v in (("A", 300, a), ("B", 560, b)): lab(g, m, 190, y - 40, 60, "#8fa0bb", kind="serif"); lever(g, 320, y, .95, v); lab(g, str(v), 430, y - 62, 90, "#ffd98a" if v else "#9fb0cc", kind="sub")
        if i == 2:
            o = a & b; wire(g, [(500, 300), (700, 300), (700, 390), (830, 390)], a); wire(g, [(500, 560), (700, 560), (700, 470), (830, 470)], b); wire(g, [(1080, 430), (1450, 430)], o); sym(g, "AND", 940, 430, 1.6, o); g.bulb(1520, 400, 1.4, o); lab(g, "Carry", 1520, 600, 60, "#ffd98a", kind="serif")
        else:
            r, n = a | b, 1 - (a & b); o = r & n
            wire(g, [(500, 300), (640, 300), (640, 270), (760, 270)], a); wire(g, [(640, 300), (640, 570), (760, 570)], a); wire(g, [(500, 560), (590, 560), (590, 340), (760, 340)], b); wire(g, [(590, 560), (590, 640), (760, 640)], b)
            wire(g, [(910, 305), (1200, 305), (1200, 410), (1260, 410)], r); wire(g, [(910, 605), (1000, 605)], a & b); wire(g, [(1120, 605), (1200, 605), (1200, 480), (1260, 480)], n); wire(g, [(1420, 445), (1590, 445)], o)
            sym(g, "OR", 830, 305, 1.0, r); sym(g, "AND", 830, 605, 1.0, a & b); sym(g, "NOT", 1050, 605, .85, n); sym(g, "AND", 1340, 445, 1.0, o); g.bulb(1650, 415, 1.3, o); lab(g, "Ones", 1650, 600, 60, "#ffd98a", kind="serif")
    else:
        A, B = (0, 1, 1, 1), (0, 0, 0, 1); st = int(max(0, s - .8) / .8); c = [0] * 5; S = [0] * 4
        for k in range(4): r = 3 - k; z = A[r] + B[r] + c[k]; S[r] = z & 1; c[k + 1] = z >> 1
        for r in range(4):
            k = 3 - r; x = 390 + r * 380; done = st > k; g.rr(x - 130, 340, 260, 190, 22, sh=lin((x - 130, 340), (x + 130, 530), ["#2f4468", "#0e1626"]), edge=GOLD if done else "#33456b", ew=4); lab(g, "adder", x, 400, 50, "#cdd6e6")
            lab(g, str(A[r]), x - 60, 150, 90, "#ffd98a" if A[r] else "#9fb0cc", kind="sub"); lab(g, str(B[r]), x + 60, 150, 90, "#ffd98a" if B[r] else "#9fb0cc", kind="sub"); wire(g, [(x - 60, 270), (x - 60, 336)], A[r]); wire(g, [(x + 60, 270), (x + 60, 336)], B[r])
            wire(g, [(x, 534), (x, 610)], done and S[r]); lab(g, str(S[r]) if done else "·", x, 620, 110, "#ffd98a" if S[r] else "#9fb0cc", kind="sub")
            if r: cv = done and c[k + 1]; g.arrow(x - 134, 435, x - 244, 435, GOLD if cv else "#4a5a7a", 9)
        lab(g, "7 + 1 = 8", CX, 780, 60, WH, kind="serif", a=ease((s - 4.0) / .3))
    tag(g, 2, "Logic")


def hall(g, t):
    g.c.drawPaint(K(Shader=lin((0, 80), (0, 820), ["#1c3158", "#7a86a8", "#f0c08a"]))); g.poly([(0, 760), (1920, 745), (1920, 940), (0, 940)], sh=lin((0, 740), (0, 920), ["#2c4030", "#0a100c"])); W = ["#f4ecda", "#a89a80"]
    g.rr(330, 400, 1260, 370, 2, sh=lin((330, 0), (1590, 0), ["#a8543e", "#6b2e22"])); g.poly([(300, 405), (CX, 230), (1620, 405)], sh=lin((0, 230), (0, 405), W)); g.poly([(420, 390), (CX, 262), (1500, 390)], sh=lin((0, 262), (0, 390), ["#cbbd9c", "#8a7c62"]))
    for k in range(10):
        x = 380 + k * 122
        for y in (450, 600): g.rr(x, y, 62, 96, 3, "#ffe2a0" if (k + y) % 3 else "#26324a", edge="#efe4cc", ew=5)
    for k in range(6): x = 640 + k * 118; g.rr(x, 405, 40, 365, 4, sh=lin((x, 0), (x + 40, 0), ["#8a7c62", "#fffaf0", "#b8aa8c"]))
    g.rr(600, 762, 720, 26, 2, sh=lin((0, 762), (0, 788), W)); g.rr(925, 130, 70, 120, 3, sh=lin((925, 0), (995, 0), W)); g.poly([(915, 132), (CX, 84), (1005, 132)], "#4a6b5a")


def link(g, t, back):
    """다트머스와 뉴욕을 잇는 선"""
    g.back(t=t); u = np.linspace(0, 1, 60); X = 420 + 1000 * u; Y = 420 - 150 * np.sin(u * pi); g.line(list(zip(X, Y)), "#4a5a7a", 6)
    for k in range(7): q = (t * .45 + k / 7) % 1; q = 1 - q if back else q; g.glow(420 + 1000 * q, 420 - 150 * sin(q * pi), 60, E if not back else GOLD, .9); g.orb(420 + 1000 * q, 420 - 150 * sin(q * pi), 11, E if not back else GOLD)
    x = 340; g.rr(x - 170, 400, 340, 200, 18, sh=lin((0, 400), (0, 600), ["#59626f", "#1b2028"]), edge="#8d99ac"); g.rr(x - 120, 300, 240, 130, 4, sh=lin((0, 300), (0, 430), ["#fffaf0", "#d8caa6"]))
    for r in range(3):
        for c in range(9): d = (int(t * 7) * 5) % 27 == r * 9 + c; g.oval(x - 136 + c * 34, 480 + r * 36 + 5 * d, 12, 12, "#ffe0a0" if d else "#dfe6f0")
    for r in range(3): g.rr(x - 96, 326 + r * 28, 150 - r * 26, 8, 2, "#4a4234")
    g.rr(1420, 300, 330, 320, 14, sh=lin((0, 300), (0, 620), ["#39414f", "#12161d"]), edge="#59627a")
    for r in range(3):
        for c in range(2): relay(g, 1505 + c * 160, 360 + r * 100, .3, (r * 2 + c + int(t * 3)) % 3 == 0)
    lab(g, "Dartmouth", x, 650, 56, kind="serif"); lab(g, "New York", 1585, 650, 56, kind="serif")


def remote(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: hall(g, t); note(g, "Illustration"); g.place("September 1940", "Dartmouth College, New Hampshire", s - .3, 110, 130)
    elif i == 1: link(g, t, False); note(g, "Illustration")
    elif i == 2:
        if s < L.d(2) * .6: rack(g, t, dim=1 - .6 * ease((s - 1.2) / .6)); big(g, "about 450 relays", 380, 130, a=ease((s - 1.4) / .5)); note(g, "Illustration")
        else: link(g, t, True); note(g, "Illustration")
    elif i == 3:
        g.back("#2a2018", t=t); v = s % 1.4 < .7; relay(g, CX, 450, 1.6, v, t)
        if s % 1.4 < .16: g.glow(CX + 310, 300, 260, "#cfe8ff", 1)
        for k, (m, d) in enumerate((("Slow", 1.8), ("Wears out", 2.6))): lab(g, m, 330 + k * 1260, 690, 70, "#ff9aa9", kind="serif", a=ease((s - d) / .4))
    else: g.back(t=t); circuit(g, t, False); lab(g, "A better switch", CX, 620, 100, "#ffd98a", kind="serif", a=ease((s - .8) / .5))


def furnace(g, t, fire, s=0):
    """긴 관 모양의 확산 가마"""
    g.back("#2a1712", "#050303", CX, 480, 1200, False); g.glow(CX, 470, 800, "#ff6a2a", .35); g.rr(330, 250, 1260, 440, 40, sh=lin((0, 250), (0, 690), ["#6b7688", "#2a303a", "#14171d"]), edge="#8d99ac")
    for k in range(17): g.rr(400 + k * 68, 300, 26, 340, 12, sh=lin((0, 300), (0, 640), ["#7a2a10", "#ff9a4a", "#ffd08a", "#ff9a4a", "#7a2a10"]), a=.75 + .2 * sin(t * 2 + k))
    g.rr(150, 380, 1620, 180, 90, sh=lin((0, 380), (0, 560), [col("#ffe9d0", .55), col("#ffb070", .25), col("#ffe0c0", .4)]), edge="#ffe9d0", ew=3)
    for k in range(8): x = 640 + k * 88; g.oval(x, 470, 16, 66, sh=lin((x - 16, 0), (x + 16, 0), ["#3a4660", "#c4d6f0", "#59708f"]))
    g.rr(420, 540, 1100, 12, 5, "#e8d8c0", a=.8)
    for k in range(14): q = (t * .35 + k / 14) % 1; g.glow(180 + 1540 * q, 430 + (k * 37) % 80, 26, "#bfe6ff", .4)
    if fire > 0:
        for k in range(26):
            q = (t * 1.7 + k * .137) % 1; x = 230 + 150 * ((k * .31) % 1) + 30 * sin(t * 9 + k); g.glow(x, 500 - 210 * q, 95 * (1 - q) + 15, mix("#fff0b0", "#ff5a1a", q), .75 * fire * (1 - q))


def coat(g, t, q, calm=None):
    """실리콘 위의 유리층. calm: 표면 전자가 잠잠해진 정도"""
    cam = Cam(.0, -.42, 130, CX, 520, 4800); g.box(cam, -4.6, 4.6, -.3, 1.0, -1.4, 1.4, SI, 1.0)
    if q > 0: g.box(cam, -4.6, 4.6, -.3 - .34 * q, -.3, -1.4, 1.4, GLASS, .42)
    if calm is not None:
        for z in (.9, 0, -.9):
            for k in range(14): p = cam([(-4.2 + k * .64, -.36, z)])[0]; g.el(p[0] + 5 * sin(t * 13 + k * 3 + z) * (1 - calm), p[1], 13, 1 - .85 * calm)
    return cam


def oxide(g, t, L):
    i, s = L.i, L.s(L.i)
    if i <= 1:
        g.back(t=t); gate(g, t, 0 if i == 0 else 2); note(g)
        if i == 1: lab(g, "Trapped electrons", 1690, 270, 42, E, kind="serif", a=ease((s - 1.4) / .5))
    elif i <= 3:
        furnace(g, t, 0 if i == 2 else max(0, min(1, (s - 3.6) / .4)) * (1 - ease((s - 6.6) / .8)))
        if i == 3: g.place("1955", "Bell Labs", s - .2, 110, 120)
        note(g, "Illustration")
    elif i == 4:
        g.back("#1c2a3a", t=t); q = ease((s - 1.4) / 2); coat(g, t, q)
        for k in range(16): u = (t * .5 + k * .173) % 1; g.orb(420 + (k * 211) % 1080, 150 + 260 * u, 11, "#bfe6ff", 1 - q * .7)
        lab(g, "Water vapor", 330, 170, 46, "#cfeaff", a=1 - ease((s - 3) / .6)); lab(g, "Glass", 1700, 400, 60, "#dff4ff", a=q, kind="serif"); note(g)
    elif i == 5: g.back("#2c2114", "#090604", CX, 700, 1200, False); sand(g, t); big(g, "Silicon dioxide", 250, 130, a=ease(s / .5), sub="the main ingredient of most sand")
    elif i == 6: g.back(t=t); q = ease((s - 2.6) / 1.6); coat(g, t, 1, q); lab(g, "Restless surface" if q < .5 else "Quiet surface", CX, 200, 70, "#ffb48a" if q < .5 else "#dff4ff", kind="serif"); note(g)
    else:
        lamp_room(g, t); [(g.glow(x, 330, 420, "#ffdca8", .3), bust(g, x, 600, 1.3, t, "#ffcf94", 1, k * 3, .8 - 1.6 * k)) for k, x in enumerate((620, 1300))]
        g.name("John Atalla", "Bell Labs", s - 1.2, 110, 150); g.name("Dawon Kahng", "Bell Labs, born in Seoul", s - 1.9, 1440, 150); likeness(g)


MC = lambda y=540: Cam(0, -.36, 150, CX, y, 5200)


def fet(g, t, islands=1.0, top=1.0, v=0.0, flow=False, cam=None, x0=5.0):
    """모스펫의 단면. v: 게이트 전압이 오른 정도"""
    cam = cam or MC(); g.box(cam, -x0, x0, 0, 1.75, -1.2, 1.2, "#b84a5c", 1.0, edge=.3)
    if islands > 0:
        for a, b in ((-4.0, -1.5), (1.5, 4.0)): g.box(cam, a, b, -.004, .8 * islands, -1.2, 1.21, N, 1.0, edge=.5)
        for sd in (0, 1):
            for j in range(9): x = (-3.8 if sd == 0 else 1.7) + ((j * .37 + t * (.5 if flow else .06)) % 1) * 2.1; p = cam([(x, .16 + (j * .29) % .5, 1.21)])[0]; g.el(p[0], p[1], 12, islands)
    for j in range(16):                       # 피형의 정공은 밀려나고 전자가 표면으로 온다
        p = cam([(-4.7 + (j * .613) % 9.4, 1.0 + (j * .37) % .6, 1.21)])[0]; g.hole(p[0], p[1], 12, .8)
    if v > 0:
        a = cam([(-1.55, .02, 1.21), (1.55, .02, 1.21), (1.55, .24, 1.21), (-1.55, .24, 1.21)])[:, :2]; g.poly(a, E, .35 * v); g.poly(cam([(-1.55, -.002, -1.2), (1.55, -.002, -1.2), (1.55, -.002, 1.2), (-1.55, -.002, 1.2)])[:, :2], E, .30 * v)
        for j in range(12):
            u = (j / 12 + (t * .55 if flow else 0)) % 1; p = cam([(-1.45 + 2.9 * u, .12 + (1 - v) * (.5 + .4 * ((j * .37) % 1)), 1.21)])[0]; g.el(p[0], p[1], 13, min(1, v * 1.6))
    if top > 0:
        dy = -1.0 * (1 - top); g.box(cam, -1.75, 1.75, -.22 + dy, dy, -1.2, 1.2, GLASS, .5 * top); g.box(cam, -1.75, 1.75, -.72 + dy * 1.6, -.22 + dy * 1.6, -1.2, 1.2, mix("#8d99ac", GOLD, .3 + .7 * v), top)
        if v > 0: g.glow(*cam([(0, -.5, 1.2)])[0][:2], 330, GOLD, .3 * v)
    return cam


def mosfet(g, t, L):
    i, s = L.i, L.s(L.i); g.back(t=t); XY = lambda x, y, z=1.21: MC()([(x, y, z)])[0]
    if i == 1:
        q = ease((s - 2.2) / .8); fet(g, t, q, 0); lab(g, "P-type silicon", CX, 846, 38, "#ffd0d6")
        for m, x, d in (("Source", -2.75, L.d(1) * .66), ("Drain", 2.75, L.d(1) * .84)): lab(g, m, XY(x, 0)[0], 300, 64, "#9cc8ff", kind="serif", a=ease((s - d) / .4))
    elif i == 2: fet(g, t, 1, 0); lab(g, "Blocked", CX, 270, 80, "#ff9aa9", kind="serif", a=ease((s - .8) / .4)); g.arrow(XY(-1.4, .4)[0], 640, XY(-.5, .4)[0], 640, "#ff9aa9", 10, ease((s - .8) / .4)); g.line([(CX - 40, 590), (CX - 40, 690)], "#ff5a6a", 14, ease((s - 1.2) / .3), .6)
    elif i in (3, 4, 5, 6, 7):
        v = {3: 0, 4: ease((s - 1.4) / 1.6), 5: 1, 6: 1 - ease((s - .6) / .9), 7: 1}[i]; fl = i in (5, 7) and (s > 1.2 or i == 7) or i == 6 and s < .7; fet(g, t, 1, ease(s / 1.3) if i == 3 else 1, v, fl)
        if i == 3: lab(g, "Glass", 1330, 405, 48, "#dff4ff", "l", ease((s - 1.6) / .4)); g.line([(1235, 440), (1315, 440)], "#dff4ff", 3, ease((s - 1.6) / .4)); lab(g, "Gate", CX, 220, 72, "#ffd98a", kind="serif", a=ease((s - 2.8) / .4))
        if i in (4, 5, 6): lab(g, "+" if v > .5 else "0", CX, 424, 84, "#fff3cf" if v > .5 else "#dfe6f2", kind="sub")
        if i == 4: [g.arrow(CX - 180 + k * 120, 720, CX - 180 + k * 120, 640, E, 7, ease((s - 2) / .4) * (1 - ease((s - 4.6) / .4))) for k in range(4)]
        if i in (5, 6):
            on = fl; c = GOLD if on else "#566074"; g.line([(420, 500), (420, 330), (150, 330), (150, 800)], c, 7, 1, .7 * on); g.line([(1500, 500), (1500, 330), (1760, 330)], c, 7, 1, .7 * on); g.bulb(1760, 410, 1.0, 1 if on else 0)
            lab(g, "Current flows" if on else "No bridge, no current", CX, 190, 72, "#ffd98a" if on else "#aeb8c9", kind="serif")
        if i == 7:
            for k in range(5): x = CX - 200 + k * 100; g.arrow(x, 470, x, 545, "#ffe9b0", 6, .5 + .5 * sin(t * 4 - k) ** 2)
            lab(g, "Through the glass, no contact", CX, 200, 64, "#dff4ff", kind="serif", a=ease((s - 1) / .5))
    if i: note(g)
    chap(g, L, 3, "The MOSFET")


def memo(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: g.back(t=t); fet(g, t, 1, 1, 0); g.c.drawPaint(K(Color=col("#05070c", .55 * ease((s - .8) / .8)))); lab(g, "Not made into a product", CX, 210, 84, "#c4ccda", kind="serif", a=ease((s - 1) / .5))
    elif i == 1: phone(g, t); note(g, "Illustration"); [lab(g, m, 330 + k * 1260, 300, 62, "#ffd98a", kind="serif", a=ease((s - d) / .4)) for k, (m, d) in enumerate((("Slow", .3), ("No urgent need", 2.4)))]
    elif i == 2: g.back("#2a2118", t=t); g.quote(["...ease of fabrication and the possibility", "of application in integrated circuits."], "Dawon Kahng, Bell Labs memo, 1961 (quoted by the Computer History Museum)", s, 340, 68)
    else: g.back("#0a1a22", dust=False); chip(g, t, L.q(3, 5))


def pairfet(g, t, v, a=1.0, mark=False):
    """씨모스 한 쌍: 위는 0에서, 아래는 1에서 켜진다"""
    X = 1000; g.rr(X - 330, 126, 660, 14, 6, GOLD); g.rr(X - 330, 806, 660, 14, 6, "#59708f"); lab(g, "1", X - 390, 90, 70, "#ffd98a", kind="sub"); lab(g, "0", X - 390, 770, 70, "#9fb0cc", kind="sub")
    wire(g, [(X, 140), (X, 200)], 1); wire(g, [(X, 390), (X, 560)], not v); wire(g, [(X, 470), (1440, 470)], not v, 9); g.line([(X, 750), (X, 806)], "#59708f", 7)
    wire(g, [(420, 470), (640, 470), (640, 295), (X - 160, 295)], v); wire(g, [(640, 470), (640, 655), (X - 160, 655)], v)
    for y, on, c, m in ((295, not v, "#ff9aa9", "on at 0"), (655, v, "#9cc8ff", "on at 1")):
        g.rr(X - 130, y - 95, 260, 190, 20, sh=lin((0, y - 95), (0, y + 95), [mix(c, "#0b1220", .55), "#0b1220"]), edge=GOLD if on else "#4a5a7a", ew=5); g.rr(X - 158, y - 60, 14, 120, 5, GOLD if v else OFF)
        g.line([(X, y - 95), (X, y - 45)], on_(on), 9, 1, .6 * on); g.line([(X, y + 45), (X, y + 95)], on_(on), 9, 1, .6 * on); g.line([(X, y - 45), (X + (0 if on else 62), y + (45 if on else 26))], "#ffe6a8" if on else "#aeb8c9", 11, 1, .6 * on); lab(g, m, X + 160, y - 28, 40, c, "l", a)
        if mark and not on: g.rr(X - 145, y - 110, 290, 220, 26, edge="#ff5a6a", ew=7); lab(g, "Off", X + 170, y + 40, 52, "#ff9aa9", "l", kind="serif")
    lab(g, str(int(v)), 330, 380, 160, "#ffd98a" if v else "#9fb0cc", kind="sub"); lab(g, str(int(not v)), 1530, 380, 160, "#ffd98a" if not v else "#9fb0cc", kind="sub"); lab(g, "in", 330, 580, 40, "#8fa0bb"); lab(g, "out", 1530, 580, 40, "#8fa0bb")


def cmos(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 1:
        g.back("#2a1512", "#080404", t=t)
        for r in range(3):
            for c in range(7): x, y = 330 + c * 210, 260 + r * 180; g.glow(x, y, 150, "#ff5a2a", .35 + .15 * sin(t * 2 + c + r)); g.can(x, y, .62, "#c9a08a", .5)
        lab(g, "Doing nothing, still using power", CX, 770, 60, "#ffb48a", kind="serif", a=ease((s - 1.6) / .5))
    elif i == 2: solo(g, t); likeness(g, True); g.name("Frank Wanlass", "Fairchild Semiconductor, 1963", s - 1.2, 1130, 420)
    elif i in (3, 4, 5): g.back(t=t); v = {3: s < 2.4, 4: s % 5 < 2.6, 5: s % 3 < 1.5}[i]; pairfet(g, t, v, mark=i == 5); note(g)
    elif i == 6:
        g.back(t=t); q = ease((s - 2.6) / 1); g.hd("about", CX, 180, 44, "#aeb8c9", "body", "c", q); big(g, "1,000,000× less", 250, 150, "#ffd98a", q); g.hd("standby power, compared with common circuits of the day", CX, 480, 42, WH, "body", "c", q)
        g.rr(360, 640, 1200 * ease(s / 1.2), 60, 10, sh=lin((360, 0), (1560, 0), ["#8a2a1a", "#ff8a4a"])); g.rr(360, 740, 5, 60, 2, GOLD); lab(g, "Common circuits", 384, 650, 34, WH, "l"); lab(g, "CMOS (not to scale: the real bar would be invisible)", 384, 750, 34, "#ffd98a", "l")
    elif i == 7: g.back("#0a1a22", dust=False); chip(g, t, L.q(7, 5))
    else: g.back(t=t)
    chap(g, L, 4, "CMOS")


def loop(g, t, v, cx=CX, k=1.0, q=1.0):
    """서로를 붙드는 낫 게이트 둘"""
    X = lambda u: cx + u * k; Y = lambda u: 460 + u * k
    wire(g, [(X(110), Y(-160)), (X(420), Y(-160)), (X(420), Y(160)), (X(110), Y(160))], 1 - v, 9 * k); wire(g, [(X(-110), Y(160)), (X(-420), Y(160)), (X(-420), Y(-160)), (X(-110), Y(-160))], v, 9 * k)
    sym(g, "NOT", X(0), Y(-160), 1.15 * k, 1 - v)
    p = g.c; p.save(); p.translate(2 * X(0), 0); p.scale(-1, 1); sym(g, "NOT", X(0), Y(160), 1.15 * k, v); p.restore()
    P_ = [(-420, 160), (-420, -160), (420, -160), (420, 160), (-420, 160)]; L_ = np.r_[0, np.cumsum([np.hypot(b[0] - a[0], b[1] - a[1]) for a, b in zip(P_, P_[1:])])]
    for n in range(4): u = ((t * .16 + n / 4) % 1) * L_[-1]; g.glow(X(np.interp(u, L_, [a[0] for a in P_])), Y(np.interp(u, L_, [a[1] for a in P_])), 60 * k, "#ffe9b0", .9 * q)
    lab(g, str(v), X(-500), Y(-70), 150 * k, "#ffd98a" if v else "#9fb0cc", kind="sub"); lab(g, str(1 - v), X(500), Y(-70), 150 * k, "#ffd98a" if not v else "#9fb0cc", kind="sub", a=q)


def latch(g, t, L):
    i, s = L.i, L.s(L.i); g.back(t=t)
    if i in (1, 2, 3): loop(g, t, 1, q=1 if i > 1 else ease((s - 2.4) / .6))
    if i == 3: g.glow(CX, 460, 560, GOLD, .12 + .06 * sin(t * 3)); lab(g, "It holds its answer", CX, 760, 66, "#ffd98a", kind="serif", a=ease((s - .4) / .5))
    if i == 4:
        loop(g, t, 1, 620, .72)
        for n in range(6): a = ease((s - 3.2 - n * .14) / .3); (g.can(1310 + n % 3 * 170, 350 + n // 3 * 230, .72, "#8fc4d8", .6) if a > 0 else None)
        lab(g, "6 transistors, 1 bit", 1480, 740, 60, "#ffd98a", kind="serif", a=ease((s - 4) / .4))
    chap(g, L, 5, "Memory")


def bucket(g, x, y, k, q, t=0, leak=False):
    """전하를 담는 양동이. q: 찬 정도"""
    w0, w1, h = 120 * k, 150 * k, 280 * k; X = lambda u, side: x + side * (w0 + (w1 - w0) * u); top = y + h * (1 - .9 * q)
    if q > .02:
        u = .9 * q; g.poly([(X(u, -1), y + h - h * u), (X(u, 1), y + h - h * u), (X(0, 1), y + h), (X(0, -1), y + h)], sh=lin((0, y), (0, y + h), [col(E, .75), col("#1f6fa8", .8)])); g.oval(x, y + h - h * u, w0 + (w1 - w0) * u, 18 * k, "#c8f2ff", a=.8); g.glow(x, y + h * .6, 260 * k, E, .35 * q)
        for j in range(int(12 * q)): g.el(x - 90 * k + (j * 71 % 180) * k, y + h - 26 * k - ((j * 47) % 100) / 100 * (h * u - 40 * k) + 4 * sin(t * 4 + j), 11 * k)
    g.poly([(X(1, -1), y), (X(1, 1), y), (X(0, 1), y + h), (X(0, -1), y + h)], sh=lin((x - w1, 0), (x + w1, 0), [col("#e8f2ff", .4), col("#e8f2ff", .06), col("#e8f2ff", .05), col("#e8f2ff", .3)]), edge="#dfe9f7", ew=5 * k); g.oval(x, y, w1, 20 * k, edge="#eef4ff", ew=5 * k)
    if leak:
        for j in range(5): u = (t * .9 + j / 5) % 1; g.el(x + (-60 + j * 30) * k, y + h + 12 * k + 150 * k * u, 9 * k, 1 - u)


def couch(g, t, s):
    g.back("#3a2c22", "#070504", CX, 380, 1200, False); g.poly([(0, 720), (1920, 720), (1920, 940), (0, 940)], sh=lin((0, 720), (0, 920), ["#4a3222", "#0c0705"])); g.glow(1560, 300, 560, "#ffd08a", .7); g.rr(1553, 340, 14, 420, 4, "#2a2018"); g.poly([(1500, 240), (1620, 240), (1680, 370), (1440, 370)], sh=lin((1440, 0), (1680, 0), ["#c98a4a", "#fff0c4", "#c98a4a"]))
    c = ["#5f7f78", "#2f4a46", "#152522"]; g.rr(360, 420, 1000, 260, 60, sh=lin((0, 420), (0, 680), c)); d = "#0a0d14"
    g.oval(520, 545, 58, 54, d, edge="#ffcf94", ew=3); p = skia.Path(); p.moveTo(575, 520); p.cubicTo(700, 470, 860, 520, 960, 520); p.cubicTo(1010, 430, 1060, 440, 1100, 540); p.lineTo(1240, 590); p.lineTo(1240, 640); p.lineTo(560, 640); p.close(); g.c.drawPath(p, K(AntiAlias=True, Color=col(d))); g.c.drawPath(p, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=3, Color=col("#ffcf94", .8)))
    g.rr(320, 610, 1080, 130, 40, sh=lin((0, 610), (0, 740), c)); [g.rr(x, 500, 130, 250, 50, sh=lin((0, 500), (0, 750), c)) for x in (270, 1320)]; [g.rr(x, 745, 30, 40, 4, "#1a0f08") for x in (330, 1360)]
    q = ease((s - 3) / .6)
    if q > 0: g.bulb(520, 300, 1.1, q)


def dram(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: solo(g, t, 1300); note(g, "Illustration, not an actual likeness"); g.name("Robert Dennard", "Engineer, IBM, 1966", s - 1, 180, 420); return
    if i == 1: couch(g, t, s); note(g, "Illustration"); return
    g.back(t=t)
    if i == 2:
        v = s % 3.4 > 1.4; g.can(620, 330, 1.35, "#8fc4d8", .5); wire(g, [(740, 390), (1240, 390), (1240, 450)], v, 10); bucket(g, 1240, 480, .95, min(.9, ease((s - 1.4) / 2.4) * .9), t)
        if v: [g.el(750 + (k * 80 + t * 260) % 480, 390, 10) for k in range(6)]
        lab(g, "Transistor", 620, 640, 60, kind="serif"); lab(g, "Tiny bucket", 1450, 520, 60, E, "l", ease((s - 1.6) / .4), "serif"); lab(g, "(a capacitor)", 1450, 600, 38, "#aeb8c9", "l", ease((s - 1.6) / .4))
    elif i == 3:
        for k, d in enumerate((.1, 2.0)): a = ease((s - d) / .4); x = 640 + k * 640; bucket(g, x, 280, 1.15, (.95 if k == 0 else 0) * a, t); lab(g, "1" if k == 0 else "0", x, 640, 170, "#ffd98a" if k == 0 else "#9fb0cc", kind="serif", a=a)
    elif i == 4: bucket(g, CX, 230, 1.4, max(.12, .95 - .25 * s), t, True); lab(g, "It leaks", 1330, 420, 84, "#ff9aa9", "l", ease((s - 1) / .4), "serif")
    elif i in (5, 6, 7):
        for r in range(2):
            for c in range(7):
                full = (c * 3 + r * 5) % 4 != 0; ph = ((t * 1.1 - c / 7 - r * .5) % 1) if i < 7 else 0; q = .95 - .55 * ph if i < 7 else max(0, .9 - .42 * max(0, s - .7)); x, y = 300 + c * 220, 190 + r * 320; bucket(g, x, y, .62, q if full else 0, t, True and full and q > .05)
                if i < 7 and ph < .16: g.glow(x, y + 80, 190, GOLD, .8 * (1 - ph / .16))
        if i == 5: lab(g, "Refresh", CX, 812, 52, "#ffd98a", kind="serif")
        if i == 6: g.c.drawPaint(K(Color=col("#05070c", .86 * ease(s / .5)))); big(g, "DRAM", 300, 240, a=ease(s / .5), sub="dynamic random-access memory", ya=0); g.hd("Patent issued 1968", CX, 750, 40, "#aeb8c9", "body", "c", ease((s - 4) / .5))
        if i == 7: lab(g, "Power off", CX, 806, 56, "#ff9aa9", kind="serif", a=ease((s - .5) / .3))
    note(g) if i != 6 else None


def close(g, t, L):
    i, s = L.i, L.s(L.i)
    C = [("Zero and One", "Off and on\nbecome numbers", WH), ("Logic Gates", "Wired switches\nfollow rules", GOLD), ("MOSFET", "A voltage on the gate\nbuilds a bridge", "#9cc8ff"), ("Memory", "A loop or a bucket\nholds the answer", E)]
    if i <= 4:
        g.back(t=t); g.hd("Reviewing the Record", CX, 130, 60, "#ffd98a", "serif", "c", ease(t / .6))
        for k, (a, b, c) in enumerate(C):
            q = ease(L.s(k + 1) / .5) if i > k else 0
            if q <= 0: continue
            x, on = 90 + k * 440, i == k + 1; y = 260 + 30 * (1 - q); cx, cy = x + 210, y + 170
            if on: g.rr(x, y, 420, 580, 24, c, a=.35, soft=20)
            g.rr(x, y, 420, 580, 24, sh=lin((x, y), (x + 300, y + 580), ["#22314a", "#0b1220"]), a=q, edge=c if on else "#33456b", ew=4 if on else 2, ea=q)
            if k == 0: lever(g, cx - 80, cy, 1.0, 0); lever(g, cx + 80, cy, 1.0, 1)
            elif k == 1: sym(g, "AND", cx - 85, cy - 50, .7, 1); sym(g, "OR", cx + 90, cy - 50, .7, 0); sym(g, "NOT", cx, cy + 80, .6, 1)
            elif k == 2: fet(g, t, 1, 1, 1, True, Cam(0, -.36, 38, cx, cy + 10, 5200), 4.6)
            else: bucket(g, cx, cy - 100, .72, .85, t)
            lab(g, a, cx, y + 324, 52, kind="serif", a=q); [lab(g, r, cx, y + 430 + j * 48, 33, "#cdd6e6", a=q) for j, r in enumerate(b.split("\n"))]
    elif i == 5: g.back(t=t); net(g, t)
    elif i == 6:
        g.back("#2a2018", t=t); rng = np.random.default_rng(8); q = L.q(6, 4); pts = [(150 + c * 180, 210 + r * 170) for r in range(4) for c in range(10)]
        for n in range(int(20 + 90 * q)): a, b = pts[rng.integers(40)], pts[rng.integers(40)]; h = 60 + 120 * rng.random(); u = np.linspace(0, 1, 14); g.line(list(zip(a[0] + (b[0] - a[0]) * u, a[1] + 60 + (b[1] - a[1]) * u + h * 4 * u * (1 - u) * .6)), ("#c23a40", "#d9b27a", "#3f7f6a", "#5f7fc0")[n % 4], 4, .8)
        for x, y in pts: g.can(x, y, .42, "#b9c4d4", .5)
        note(g, "Illustration")
    elif i == 7:
        lamp_room(g, t, "#33302c"); g.glow(620, 330, 520, "#ffd9a0", .4); bust(g, 620, 590, 1.25, t, "#ffcf94", 1, 2); g.rr(0, 730, 1920, 34, 4, sh=lin((0, 730), (0, 764), ["#a87a50", "#3a2616"])); g.rr(0, 764, 1920, 200, 2, "#0b0705")
        for k in range(4): x = 1130 + k * 200; g.rr(x - 60, 640, 120, 16, 6, "#59626f"); g.rr(x - 6, 650, 12, 84, 2, "#39414f")
        g.can(880, 660, .5, "#a99bd6", .4); note(g, "Illustration"); g.place("Summer 1958", "Texas Instruments, Dallas", s - .4, 1080, 180)
    else: g.back("#0c2b33", t=t); g.hd("Part 3", CX, 330, 64, "#ffd98a", "serif", "c", ease(s / .5)); g.hd("Everything on One Chip", CX, 440, 110, WH, "serif", "c", ease((s - .3) / .6))


SCENES = {"open": open_, "title": title, "recap": recap, "stibitz": stibitz, "binary": binary, "shannon": shannon, "gates": gates, "adder": adder, "remote": remote, "oxide": oxide, "mosfet": mosfet, "memo": memo, "cmos": cmos, "latch": latch, "dram": dram, "close": close}
MOOD = {"open": [(0, "record"), (2, "suspense"), (5, "dawn")], "title": "drive", "recap": "record", "stibitz": "record", "binary": "record", "shannon": "drive", "gates": "record", "adder": "drive", "remote": [(0, "record"), (1, "drive"), (3, "doubt")], "oxide": [(0, "doubt"), (2, "suspense"), (5, "record"), (7, "drive")], "mosfet": "drive", "memo": "doubt", "cmos": "record", "latch": "record", "dram": [(0, "record"), (4, "suspense"), (6, "drive")], "close": [(0, "dawn"), (6, "suspense")]}
HUSH = []
EVENTS = [("open", 0, 0, "thud"), ("open", 1, .4, "relay"), ("open", 1, 1.5, "stamp"), ("open", 2, 1.0, "lamp"), ("open", 3, .9, "lamp"), ("open", 4, 1.3, "lamp"), ("open", 4, 1.4, "relay"), ("open", 5, 0, "boom"), ("open", 6, 0, "current"), ("title", 0, -.8, "boom"),
          ("recap", 0, 1.9, "whoosh"), ("recap", 1, 2, "relay"), ("recap", 1, 3.2, "relay"), ("stibitz", 1, 1.0, "whoosh"), ("stibitz", 2, .5, "current"), ("stibitz", 2, 1.6, "relay"), ("stibitz", 3, 1.3, "relay"), ("stibitz", 4, 0, "stamp"), ("stibitz", 5, .4, "relays"),
          ("binary", 0, 0, "thud"), ("binary", 2, 2.2, "relay"), ("binary", 2, 3.4, "relay"), ("binary", 3, 2.6, "tick"), ("binary", 4, 1.2, "relays"), ("binary", 4, -.7, "ding"), ("binary", 5, .1, "whoosh"),
          ("shannon", 0, 0, "thud"), ("shannon", 1, 0, "paper"), ("shannon", 2, .2, "relays"), ("shannon", 3, 0, "paper"), ("shannon", 4, 1.8, "relay"), ("shannon", 4, 2.7, "relay"), ("shannon", 5, 2, "ding"),
          ("gates", 0, .3, "relay"), ("gates", 0, -1.2, "lamp"), ("gates", 1, 1.3, "lamp"), ("gates", 2, 1.3, "relay"), ("gates", 3, 1.2, "stamp"), ("gates", 4, .1, "relays"), ("adder", 0, 0, "whoosh"), ("adder", 1, 2, "lamp"), ("adder", 1, 4.2, "lamp"), ("adder", 2, 1.2, "relay"), ("adder", 3, 1.2, "relay"), ("adder", 4, 1.4, "tick"), ("adder", 4, 4.0, "ding"),
          ("remote", 0, 0, "thud"), ("remote", 1, .1, "typing"), ("remote", 2, .1, "relays"), ("remote", 2, -2.2, "typing"), ("remote", 3, 0, "relay"), ("remote", 3, 1.4, "relay"), ("remote", 3, 2.6, "thud"), ("remote", 4, .7, "whoosh"),
          ("oxide", 1, 1.2, "thud"), ("oxide", 2, .1, "rise"), ("oxide", 3, 3.6, "fire"), ("oxide", 4, .1, "steam"), ("oxide", 4, 2.6, "ding"), ("oxide", 5, 0, "stamp"), ("oxide", 6, 2.6, "whoosh"), ("oxide", 7, 0, "boom"),
          ("mosfet", 0, 0, "thud"), ("mosfet", 1, 2.2, "whoosh"), ("mosfet", 2, .8, "stamp"), ("mosfet", 3, .3, "whoosh"), ("mosfet", 4, 1.4, "current"), ("mosfet", 5, 1.2, "lamp"), ("mosfet", 6, .7, "down"), ("mosfet", 7, .2, "current"),
          ("memo", 0, .8, "thud"), ("memo", 2, 0, "paper"), ("memo", 3, -2.1, "rise"), ("cmos", 0, 0, "thud"), ("cmos", 1, .4, "sizzle"), ("cmos", 2, 0, "whoosh"), ("cmos", 3, 2.4, "relay"), ("cmos", 4, 2.6, "relay"), ("cmos", 5, 1.5, "relay"), ("cmos", 6, 2.6, "boom"),
          ("latch", 0, 0, "thud"), ("latch", 1, 2.4, "current"), ("latch", 3, .2, "ding"), ("latch", 4, 3.2, "tick"), ("dram", 1, 3, "lamp"), ("dram", 2, 1.4, "current"), ("dram", 4, 0, "thud"), ("dram", 4, .8, "drip"), ("dram", 5, .2, "tick"), ("dram", 6, 0, "boom"), ("dram", 6, 4, "stamp"), ("dram", 7, .5, "down"),
          ("close", 0, 0, "paper"), ("close", 1, 0, "stamp"), ("close", 2, 0, "stamp"), ("close", 3, 0, "stamp"), ("close", 4, 0, "stamp"), ("close", 5, .1, "relays"), ("close", 7, 0, "thud"), ("close", 7, -2.1, "rise"), ("close", 8, 0, "boom")]


def thumb(g):
    g.back("#3a2a16", "#050403", 1430, 460, 1100, dust=False)
    for x, v in ((1230, 1), (1640, 0)): g.bulb(x, 400, 3.0, v); g.hd(str(v), x, 700, 230, "#ffd34d" if v else "#8fa0bb", "sub", "c")
    g.over.append(("bar", 66, 118, 690, 96, GOLD, 1)); g.hd("SEMICONDUCTORS 2", 90, 130, 64, "#10141c", "sub", shadow=False)
    for k, (s, c) in enumerate((("How Does", WH), ("a Switch", WH), ("Do Math?", "#ffd34d"))): g.hd(s, 80, 290 + k * 230, 200, c, "sub")
