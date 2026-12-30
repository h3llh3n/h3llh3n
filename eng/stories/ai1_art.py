"""AI 1부의 장면 (다큐멘터리, 도트 없음). 공용 그림은 semi1_art, semi2_art, 도구는 eng/film.py.
색 약속: 예와 켜짐은 금색, 아니요와 꺼짐은 파란색, 가중치는 청록(더하기)과 분홍(빼기). 신경세포와 기계는 개략 그림이다."""
from ..film import *
from ..film import F as CANVAS
from .semi1_art import WH, bust, chalk, lab, lamp_room, note, paper, big, solo, trio3
from .semi2_art import hall, lever, likeness, rack

DOC = True
YES, NO_, PLUS_, MINUS = GOLD, "#6aa8ff", "#4fd8c0", "#ff8fa3"


def chap(g, L, n, s):
    from .semi1_art import chap as c
    c(g, L, n, s)


def card(g, x, y, k, side, a=1.0, tilt=0.0):
    """왼쪽이나 오른쪽에 표시가 찍힌 카드"""
    c = g.c; c.save(); c.translate(x, y); c.rotate(tilt); c.scale(k, k)
    g.rr(-206, -96, 420, 204, 10, "#000000", a=.5 * a, soft=14)
    g.poly([(-180, -100), (210, -100), (210, 100), (-210, 100), (-210, -68)], sh=lin((-210, -100), (210, 100), [col("#fbf1d4", a), col("#d9c695", a)]), edge="#8a7850", ew=2)
    for r in range(6):
        for q in range(20): g.rr(-188 + q * 19, -72 + r * 28, 9, 17, 2, "#a8966a", a=.38 * a)
    if side is not None: g.rr(-172 if side == 0 else 92, -44, 80, 88, 6, "#1a1712", a=a)
    c.restore()


def cabinet(g, x, y, w, h, t, kind=0):
    g.rr(x, y, w, h, 8, sh=lin((x, y), (x + w, y + h), ["#7d8a9c", "#3a4452", "#1b212b"]), edge="#9aa6b8", ew=2)
    if kind == 0:                                           # 테이프 장치
        for j, yy in enumerate((y + h * .22, y + h * .52)):
            r = w * .30; cx = x + w / 2; g.oval(cx, yy, r, r, sh=rad(cx, yy, r, ["#59626f", "#cfd8e6", "#7d8798"], [0, .3, 1]), edge="#1b212b")
            for n in range(3): a = t * (2 + j) + n * 2.094; g.oval(cx + r * .55 * cos(a), yy + r * .55 * sin(a), r * .22, r * .22, "#1b212b")
        g.rr(x + w * .2, y + h * .74, w * .6, h * .14, 4, "#12161d")
    else:                                                   # 불빛 판
        rows_, n = 7, int(w / 26)
        g.rr(x + 14, y + 16, w - 28, h * .52, 6, "#0c1017")
        for r in range(rows_):
            for c in range(n - 1):
                v = (c * 7 + r * 5 + int(t * 5 + r * 1.7)) % 5 < 2; px, py = x + 32 + c * 26, y + 38 + r * h * .52 / rows_ * .92; g.oval(px, py, 6, 6, "#ffcf70" if v else "#3a3224")
                if v and (c + r) % 2: g.glow(px, py, 24, "#ffb648", .5)
        for r in range(4): g.rr(x + 20, y + h * (.64 + r * .08), w - 40, 6, 3, "#1b212b")


def room(g, t, crowd=True):
    """1958년의 컴퓨터실"""
    lamp_room(g, t, "#33425c", False); g.poly([(0, 700), (1920, 700), (1920, 940), (0, 940)], sh=lin((0, 700), (0, 920), ["#232c3b", "#06080d"]))
    for k in range(3): cabinet(g, 110 + k * 200, 230, 180, 480, t + k)
    cabinet(g, 740, 270, 560, 440, t, 1)
    for k in range(3): cabinet(g, 1340 + k * 200, 230, 180, 480, t * 1.1 + k * 2)
    if crowd:
        for k, x in enumerate((240, 560, 900, 1280, 1640)): bust(g, x, 830 + 20 * (k % 2), .82, t, "#9fc4ff", 1, k * 2)


def verdict(g, t, s, side, say, ok, d1=1.0, d2=2.0):
    """카드 한 장과 기계의 답"""
    g.back(t=t); card(g, 560 - 700 * (1 - ease(s / .6)), 420, 1.5, side, 1, -4); a = ease((s - d1) / .3)
    g.arrow(920, 420, 1080, 420, "#59627a", 9); g.rr(1130, 300, 560, 240, 26, sh=lin((1130, 300), (1690, 540), ["#22314a", "#0b1220"]), edge=(YES if ok else MINUS) if s > d2 else "#33456b", ew=5)
    lab(g, say if s > d1 else "?", 1410, 340, 110, WH, kind="serif", a=max(a, .5))
    if s > d2: lab(g, "Right" if ok else "Wrong", 1410, 590, 84, YES if ok else MINUS, kind="serif", a=ease((s - d2) / .3))


def open_(g, t, L):
    i, s = L.i, L.s(L.i)
    if i <= 1: room(g, t, i == 1); note(g, "Illustration"); g.place("July 1958", "Washington, D.C.", s - .3, 110, 730) if i == 0 else None
    elif i == 2:
        g.back(t=t); card(g, CX, 380, 1.9, 0, 1, 3 * sin(t * .8)); [lab(g, m, 560 + k * 800, 690, 80, "#ffd98a", kind="serif", a=ease((s - L.d(2) * d) / .4)) for k, (m, d) in enumerate((("Left?", .55), ("Right?", .78)))]
    elif i == 3: verdict(g, t, s + .6, 0, "Right", False, .9, 1.9)
    elif i == 4:
        n = int(s / 1.5); u = s % 1.5; sd = (1, 0, 1, 1, 0, 0, 1, 0)[n % 8]; ok = n % 3 == 2; verdict(g, t, u + .35, sd, ("Left", "Right")[sd if ok else 1 - sd], ok, .5, .85)
    elif i == 5:
        g.back(t=t); q = min(1, s / 1.8); n = int(50 * q)
        for k in range(n + 1 if n < 50 else 50): card(g, 300 + (k % 10) * 146, 230 + k // 10 * 110, .3, (k * 7 % 5) % 2, 1); g.glow(300 + (k % 10) * 146, 230 + k // 10 * 110, 60, YES, .28) if k >= 34 or (k * 13) % 50 < k else None
        lab(g, f"{n} cards", CX, 780, 76, "#ffd98a", kind="serif")
    else:
        g.back("#33291a", t=t); card(g, 560, 380, 1.35, 0, 1, -3); card(g, 1360, 380, 1.35, 1, 1, 3); [lab(g, m, x, 600, 110, "#ffd98a", kind="serif", a=ease((s - d) / .4)) for m, x, d in (("Left", 560, .4), ("Right", 1360, 1.1))]


def net(g, t, cols, x0=260, x1=1660, y=480, gap=110, r=22, dim=1.0, pulse=True, w=1.0):
    """여러 층의 신경망"""
    X = np.linspace(x0, x1, len(cols)); P_ = [[(X[c], y + (k - (n - 1) / 2) * gap) for k in range(n)] for c, n in enumerate(cols)]
    for c in range(len(cols) - 1):
        for a, p in enumerate(P_[c]):
            for b, q in enumerate(P_[c + 1]):
                v = sin(a * 2.3 + b * 3.7 + c * 1.9); f = .5 + .5 * sin(t * 1.6 - c * 1.1 + a * .9 + b * .6); g.line([p, q], PLUS_ if v > 0 else MINUS, (.8 + 3 * abs(v)) * w, (.16 + .5 * f * abs(v)) * dim)
    for c, ps in enumerate(P_):
        for k, p in enumerate(ps):
            f = max(0, sin(t * 1.6 - c * 1.1 + k * 1.3)) if pulse else .4
            if f > .3: g.glow(p[0], p[1], r * 3.4, GOLD, .6 * f * dim)
            g.orb(p[0], p[1], r, mix("#3a4d72", GOLD, f))
    return P_


def today(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0:
        g.back("#13263f", t=t)
        for k, (m, x, w, d, c) in enumerate((("Why is the sky blue?", 1010, 560, .2, "#2f6fd0"), ("Because air scatters blue light", 350, 850, 1.6, "#22314a"), ("more than red light.", 350, 560, 2.6, "#22314a"))):
            a = ease((s - d) / .4); g.rr(x, 220 + k * 150, w, 110, 34, sh=lin((x, 0), (x + w, 0), [c, mix(c, "#000000", .2)]), a=a); g.hd(m, x + 40, 246 + k * 150, 46, WH, a=a)
    elif i == 1:
        g.back(t=t)
        for k, d in enumerate((.1, 1.0, 2.0)):
            a = ease((s - d) / .4); x = 390 + k * 570
            if a <= 0: continue
            g.rr(x - 220, 230, 440, 430, 24, sh=lin((x - 220, 230), (x + 220, 660), ["#22314a", "#0b1220"]), a=a, edge="#33456b")
            if k == 0:
                for r in range(7): w = (360, 330, 350, 240, 360, 340, 180)[r]; q = min(1, max(0, s * 2.4 - r * .5)); g.rr(x - 180, 280 + r * 50, w * q, 16, 8, "#cfe0f7", a=a)
            elif k == 1: g.rr(x - 180, 270, 360, 350, 6, sh=lin((0, 270), (0, 620), ["#2b4f86", "#e09a6a", "#ffd9a0"]), a=a); g.glow(x + 70, 420, 130, "#fff0c0", .8 * a); g.poly([(x - 180, 620), (x - 180, 520), (x - 70, 420), (x + 20, 520), (x + 90, 470), (x + 180, 560), (x + 180, 620)], "#1f3d3a", a)
            else:
                g.rr(x - 180, 270, 360, 350, 6, "#0a0f16", a=a)
                for sd in (-1, 1):
                    g.oval(x + sd * 76, 440, 66, 130, "#5f7f9c", a=.45 * a, soft=14)
                    for r in range(6): g.line([(x + sd * 14, 340 + r * 40), (x + sd * 80, 326 + r * 40), (x + sd * 142, 372 + r * 40)], "#cfe0f0", 7, .35 * a)
                g.line([(x, 290), (x, 610)], "#dfe9f5", 16, .5 * a); q = ease((s - 2.8) / .4); g.glow(x + 84, 470, 60, "#fff0c4", .6 * q); g.oval(x + 84, 470, 42, 42, None, edge=GOLD, ew=5, a=q) if q > 0 else None
            lab(g, ("Writes", "Draws", "Helps doctors")[k], x, 700, 52, a=a, kind="serif")
    elif i == 2: g.back(t=t); net(g, t, (6, 8, 8, 8, 4), gap=84, r=18); g.c.drawPaint(K(Color=col("#05070c", .55))); big(g, "Not magic", 370, 170, a=ease((s - 1.2) / .5))
    elif i == 3: room(g, t, True); note(g, "Illustration")
    else: g.back(t=t); lab(g, "?", CX, 250, 420, GOLD, kind="serif", a=ease(s / .6))


def turing(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0:
        if s < L.d(0) * .62: solo(g, t); likeness(g, True); g.name("Alan Turing", "Mathematician, 1950", s - .6, 1130, 420)
        else: g.back("#2a2118", t=t); g.quote(["Can machines think?"], "Alan Turing, Mind, 1950", s - L.d(0) * .62, 370, 120)
    elif i == 1: g.back("#2a2118", t=t); big(g, "think", 350, 220, a=ease(s / .4)); q = ease((s - 1.0) / .5); g.line([(690, 540), (690 + 540 * q, 520)], MINUS, 14, 1, .4) if q > 0 else None; lab(g, "?", 1330, 330, 220, GOLD, kind="serif", a=ease((s - 2) / .5))
    elif i <= 3:
        lamp_room(g, t); bust(g, 380, 640, 1.25, t, "#ffcf94", 1, 1, .8); g.rr(850, 100, 34, 800, 4, sh=lin((850, 0), (884, 0), ["#6b7688", "#2a303a"]))
        lit = sin(t * 1.1) > 0 if i == 3 else None
        bust(g, 1190, 640, 1.0, t, "#9fc4ff" if lit is not False else "#33456b", 1 if lit is not False else .5, 3, -.8); cabinet(g, 1450, 370, 330, 430, t, 1)
        if lit is False: g.glow(1615, 520, 330, "#ffcf8a", .35)
        q = (s * .5) % 1; sd = int(s * .5) % 2; x = 560 + 540 * (q if sd == 0 else 1 - q); g.rr(x - 60, 236, 120, 76, 8, sh=lin((0, 236), (0, 312), ["#fffaf0", "#d8caa6"])); [g.rr(x - 42, 254 + r * 18, 84 - r * 22, 6, 2, "#4a4234") for r in range(3)]
        lab(g, "Person", 1190, 190, 48, "#cfe0f7"); lab(g, "Machine", 1615, 190, 48, "#cfe0f7")
        if i == 3: lab(g, "Which one?", 610, 116, 70, "#ffd98a", kind="serif", a=ease((s - .6) / .5))
        note(g, "Illustration")
    elif i == 4: solo(g, t, 1300); likeness(g)
    else:
        g.back("#33291a", t=t)
        for k, (m, x, n) in enumerate((("Adult mind", 560, (5, 7, 7, 5)), ("Child's mind", 1360, (3, 4, 3)))):
            a = ease((s - (.2 if k == 0 else 2.0)) / .5)
            if a <= 0: continue
            dim = (.35 if s > 2 else 1) if k == 0 else a; net(g, t, n, x - 230, x + 230, 400, 74, 14 if k == 0 else 20, dim, k == 1); lab(g, m, x, 700, 74, "#8fa0bb" if k == 0 and s > 2 else "#ffd98a", kind="serif", a=a)
            if k == 0 and s > 1.7: g.line([(x - 220, 190), (x + 220, 610)], MINUS, 12, .9, .3)


def name(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0:
        lamp_room(g, t); [bust(g, 420 + k * 360, 640 + 20 * (k % 2), 1.0, t, "#ffcf94", 1, k * 2) for k in range(4)]; g.place("1955", "McCarthy, Minsky, Rochester, Shannon", s - .3, 110, 120); likeness(g, True)
    elif i == 1: rack(g, t, dim=.35); g.name("Claude Shannon", "He turned logic into switches", s - .4, 700, 420)
    elif i == 2: g.back("#0c2b33", t=t); g.hd("Artificial Intelligence", CX, 360, 160, WH, "serif", "c", ease((s - L.d(2) * .6) / .6)); g.name("John McCarthy", "He needed a name", s - .4, 110, 160)
    else:
        hall(g, t); note(g, "Illustration")
        if i == 3: g.place("Summer 1956", "Dartmouth College, New Hampshire", s - .3, 110, 130)
        else: g.c.drawPaint(K(Color=col("#05070c", .62 * ease(s / .6)))); [lab(g, m, x, 420, 120, c, kind="serif", a=ease((s - d) / .5)) for m, x, d, c in (("One summer", 520, .6, "#ffd98a"), ("Decades", 1400, L.d(4) * .66, WH))]


def cat(g, x, y, k, ears=0, fur=True, c="#d99a5b", a=1.0, t=0):
    """앉은 고양이. ears 1: 접힌 귀, fur False: 털 없는 고양이"""
    c = c if fur else "#d9a9a0"; d = mix(c, "#000000", .45); S = lambda p: g.c.drawPath(p, K(AntiAlias=True, Shader=lin((x - 120 * k, y - 200 * k), (x + 130 * k, y + 260 * k), [col(mix(c, "#ffffff", .25), a), col(c, a), col(d, a)])))
    q = skia.Path(); q.moveTo(x + 90 * k, y + 220 * k); q.cubicTo(x + 260 * k, y + 230 * k, x + 250 * k, y + 60 * k, x + (190 + 14 * sin(t * 2)) * k, y + 30 * k); g.c.drawPath(q, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=34 * k if fur else 18 * k, StrokeCap=K.kRound_Cap, Color=col(d, a)))
    p = skia.Path(); p.moveTo(x - 60 * k, y - 20 * k); p.cubicTo(x - 150 * k, y + 80 * k, x - 140 * k, y + 250 * k, x - 100 * k, y + 250 * k); p.lineTo(x + 110 * k, y + 250 * k); p.cubicTo(x + 170 * k, y + 220 * k, x + 130 * k, y + 40 * k, x + 60 * k, y - 20 * k); p.close(); S(p)
    for sd in (-1, 1):
        p = skia.Path()
        if ears: p.moveTo(x + sd * 84 * k, y - 110 * k); p.quadTo(x + sd * 70 * k, y - 182 * k, x + sd * 22 * k, y - 158 * k); p.quadTo(x + sd * 50 * k, y - 120 * k, x + sd * 84 * k, y - 104 * k)
        else: p.moveTo(x + sd * 92 * k, y - 80 * k); p.lineTo(x + sd * 88 * k, y - 220 * k); p.lineTo(x + sd * 14 * k, y - 150 * k)
        p.close(); S(p)
    p = skia.Path(); p.addOval(skia.Rect.MakeLTRB(x - 104 * k, y - 170 * k, x + 104 * k, y + 14 * k)); S(p)
    for sd in (-1, 1):
        bl = 1 if t % 4.2 > .16 else .1; g.oval(x + sd * 42 * k, y - 88 * k, 21 * k, 21 * k * bl, "#dff0a0", a=a); g.oval(x + sd * 42 * k, y - 88 * k, 6 * k, 19 * k * bl, "#10141c", a=a)
        for r in (-1, 0, 1): g.line([(x + sd * 34 * k, y - 44 * k), (x + sd * 140 * k, y + (-46 + r * 22) * k)], "#fff4e0", 2.4 * k, .7 * a)
        g.oval(x + sd * 44 * k, y + 244 * k, 36 * k, 17 * k, mix(c, "#ffffff", .2), a=a)
    g.poly([(x - 11 * k, y - 58 * k), (x + 11 * k, y - 58 * k), (x, y - 44 * k)], "#7a3a3a", a)


def table(g, x, y, k):
    g.rr(x - 200 * k, y, 400 * k, 34 * k, 6 * k, sh=lin((0, y), (0, y + 34 * k), ["#c08a5a", "#6b4226"])); [g.rr(x + u * k, y + 34 * k, 26 * k, (230 - 40 * abs(j)) * k, 3, sh=lin((x + u * k, 0), (x + (u + 26) * k, 0), ["#9a6a42", "#4a2c1a"])) for u, j in ((-190, 0), (164, 0), (-120, 1), (94, 1))]


def rules(g, t, L):
    i, s = L.i, L.s(L.i); g.back(t=t)
    if i == 1:
        for k in range(5): a = ease((s - .5 - k * .5) / .4); g.rr(560, 190 + k * 120, 800, 92, 16, sh=lin((560, 0), (1360, 0), ["#22314a", "#0f192b"]), a=a, edge="#33456b"); g.hd(f"Rule {k + 1}", 600, 208 + k * 120, 44, "#ffd98a", a=a); g.rr(800, 226 + k * 120, (420, 480, 360, 500, 300)[k], 16, 8, "#59709a", a=a)
    elif i == 2:
        for k, (m, d, c) in enumerate((("If this", .1, WH), ("then that", .8, "#ffd98a"))): lab(g, m, 600 + k * 720, 220, 120, c, kind="serif", a=ease((s - d) / .4))
        g.arrow(850, 300, 1010, 300, "#59627a", 10, ease((s - .6) / .3)); lab(g, "12 × 12 = 144", CX, 540, 150, "#a9f0e6", kind="serif", a=ease((s - 1.8) / .4))
    elif i == 3: cat(g, CX, 400, 1.45, t=t)
    elif i == 4:
        n = min(2, int(s / (L.d(4) / 3)))
        u = s - n * L.d(4) / 3
        if n == 0: cat(g, 560, 420, 1.1, t=t); table(g, 1360, 400, 1.25); m = "Four legs?"
        elif n == 1: cat(g, 560, 420, 1.1, t=t); cat(g, 1360, 420, 1.1, 1, c="#aab4c4", t=t + 1); m = "Pointed ears?"
        else: cat(g, 560, 420, 1.1, t=t); cat(g, 1360, 420, 1.1, 0, False, t=t + 2); m = "Fur?"
        lab(g, m, CX, 130, 96, "#ffd98a", kind="serif", a=ease(u / .3)); q = ease((u - 1.2) / .3); lab(g, "Rule broken", CX, 770, 64, MINUS, kind="serif", a=q)
    elif i == 5:
        for k in range(8): a = ease((s - k * .22) / .4); cat(g, 300 + k % 4 * 440, 300 + k // 4 * 330, .58, k in (2, 5), k != 6, ("#d99a5b", "#6b7688", "#e8dcc4", "#8a5a3a", "#aab4c4", "#3f4654", "#d9a9a0", "#c98a4a")[k], a, t + k) if a > 0 else None
    elif i == 6: cat(g, 480, 420, 1.0, t=t); g.arrow(780, 430, 920, 430, "#59627a", 9); cabinet(g, 960, 240, 620, 460, t, 1); lab(g, "?", 1740, 330, 220, GOLD, kind="serif", a=ease((s - .8) / .4))
    chap(g, L, 1, "Rules or Examples")


def board(g, t, n, sh=1.0):
    """체커 판"""
    cam = Cam(.55, -.78, 92, CX, 440, 5200); g.box(cam, -4.4, 4.4, 0, .5, -4.4, 4.4, "#7a4a2a")
    for r in range(8):
        for c in range(8): p = cam([(c - 4, -.01, r - 4), (c - 3, -.01, r - 4), (c - 3, -.01, r - 3), (c - 4, -.01, r - 3)])[:, :2]; g.poly(p, "#e8d6ae" if (r + c) % 2 else "#5a2f22")
    M = [(1, 0, 0), (3, 0, 0), (0, 1, 0), (6, 1, 0), (5, 2, 0), (2, 5, 1), (4, 5, 1), (7, 6, 1), (1, 6, 1), (6, 7, 1), (3, 4, 1)]
    for j, (c, r, w) in sorted(enumerate(M), key=lambda v: v[1][1]):
        dx = dz = 0
        if j == n % len(M): q = ease((t * .8) % 1 * 1.6); dx, dz = q * (1 if c < 7 else -1), q * (1 if w == 0 else -1)
        if (r + c) % 2 == 0: c = min(7, c + 1)
        x, y = cam([(c - 3.5 + dx, -.12, r - 3.5 + dz)])[0][:2]; k = 1; g.oval(x, y + 9, 36, 24, "#14100c", a=.9); g.oval(x, y, 36, 24, sh=lin((x - 36, y - 24), (x + 36, y + 24), ["#fff6e0", "#c8b48a"] if w else ["#d8545c", "#5a1018"]), edge="#ffffff" if w else "#ff9aa2", ew=2)


def samuel(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: solo(g, t); likeness(g, True); g.name("Arthur Samuel", "Engineer, IBM", s - .4, 1130, 420); return
    g.back("#2a2018" if i < 3 else "#0c2b33", t=t)
    if i == 1:
        board(g, t, int(t * .8)); [lab(g, m, x, 200, 60, c, kind="serif", a=ease((s - L.d(1) * d) / .4)) for m, x, d, c in (("Win", 300, .7, PLUS_), ("Loss", 1620, .86, MINUS))]
    elif i == 2:
        q = ease(s / 1.8); g.line([(420, 200), (420, 700), (1500, 700)], "#59627a", 6); u = np.linspace(0, q, 60); g.line(list(zip(460 + 980 * u, 660 - 400 * (1 - np.exp(-3 * u)) - 14 * np.sin(u * 40) * (1 - u))), GOLD, 10, 1, .6); lab(g, "Games played", CX, 720, 40, "#aeb8c9"); lab(g, "Skill", 330, 420, 40, "#aeb8c9"); note(g, "Schematic")
    else: big(g, "Machine learning", 350, 170, a=ease((s - L.d(3) * .6) / .5)); g.hd("Arthur Samuel, 1959", CX, 220, 42, "#aeb8c9", "body", "c", ease(s / .5))


def cell(g, x, y, k, fire, t, seed=0):
    """신경세포 (개략)"""
    rng = np.random.default_rng(seed); c = mix("#4a6fa8", "#ffd98a", fire)
    for n in range(9):
        a = n * .7 + rng.uniform(-.2, .2)
        if abs(((a + pi) % (2 * pi)) - pi) < .35: continue
        r = rng.uniform(150, 230) * k; b = a + rng.uniform(-.3, .3); m = (x + r * .55 * cos(a), y + r * .55 * sin(a)); e = (x + r * cos(b), y + r * sin(b)); g.line([(x, y), m], c, 13 * k, .9); g.line([m, e], c, 7 * k, .9)
        for d in (-.4, .4): g.line([m, (m[0] + r * .42 * cos(b + d), m[1] + r * .42 * sin(b + d))], c, 4.5 * k, .85)
    if fire > .05: g.glow(x, y, 260 * k, "#ffcf70", .8 * fire)
    g.orb(x, y, 56 * k, c); g.orb(x, y, 20 * k, mix("#22314a", "#fff6d8", fire))


def percep(g, t, X, W, lbl=(), thr=0.0, x=940, y=440, a=1.0, sigma=True, bulb=True):
    """입력 X 와 가중치 W 를 더해 답하는 뉴런 하나"""
    tot = sum(p * q for p, q in zip(X, W)); on = tot > thr; n = len(X)
    for j, (p, w) in enumerate(zip(X, W)):
        yy = y + (j - (n - 1) / 2) * min(210, 560 / n); c = PLUS_ if w >= 0 else MINUS; g.line([(430, yy), (x - 96, y)], c, 3 + 22 * min(1.2, abs(w)), .25 + .65 * p, .35 * p)
        if p > .05:
            for m in range(3): u = (t * .6 + m / 3 + j * .13) % 1; g.glow(430 + (x - 526) * u, yy + (y - yy) * u, 36, "#ffffff", .7)
        g.glow(400, yy, 100, GOLD, .5 * p); g.orb(400, yy, 40, mix("#33456b", GOLD, p)); lab(g, lbl[j], 330, yy - 28, 46, WH, "r") if lbl else None
    if on: g.glow(x, y, 260, GOLD, .5)
    g.oval(x, y, 100, 100, sh=rad(x - 30, y - 30, 150, ["#5f7fb8", "#1c2a44"]), edge=GOLD if on else "#6f86ad", ew=6)
    if sigma: lab(g, "+", x, y - 84, 120, WH, kind="serif")
    g.line([(x + 104, y), (1380, y)], GOLD if on else "#4a5a7a", 10, 1, .7 if on else 0)
    if bulb: g.bulb(1460, y - 20, 1.35, 1 if on else 0); lab(g, "Yes" if on else "No", 1460, y + 170, 90, YES if on else NO_, kind="serif")
    return on


def neuron(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 1: solo(g, t, 1300); likeness(g); g.name("Frank Rosenblatt", "Psychologist, Cornell", s - .4, 180, 420); chap(g, L, 2, "The Neuron"); return
    g.back("#101f3a", t=t)
    if i == 2:
        f = max(0, 1 - abs(((s / L.d(2)) - .86) * 6)); cs = [(330, 230), (300, 520), (560, 720), (700, 190)]
        for k, (x, y) in enumerate(cs):
            u = (t * .5 + k * .23) % 1; cell(g, x, y, .55, max(0, 1 - u * 4), t, k + 3); g.line([(x + 30, y), (1080, 450)], "#4a6fa8", 6, .6); g.glow(x + (1080 - x) * u, y + (450 - y) * u, 50, "#ffe9b0", .9)
        g.line([(1130, 450), (1800, 450)], mix("#4a6fa8", "#ffd98a", f), 14, 1, f); cell(g, 1100, 450, 1.1, f, t, 1); note(g, "Schematic")
    elif i == 3: cell(g, 480, 440, 1.2, .5 + .5 * sin(t * 2), t, 1); g.arrow(800, 440, 960, 440, "#59627a", 10); g.oval(1360, 440, 150, 150, sh=rad(1320, 400, 220, ["#5f7fb8", "#1c2a44"]), edge=GOLD, ew=7); lab(g, "+", 1360, 330, 170, kind="serif"); [g.line([(1080, 440 + d), (1214, 440 + d * .4)], PLUS_, 8) for d in (-160, 0, 160)]; g.line([(1512, 440), (1700, 440)], GOLD, 10, 1, .5)
    elif i == 4: percep(g, t, (1, 1, .0), (.9, .35, -.6), thr=99, bulb=False); [lab(g, m, 660, y, 50, c, kind="sub", a=ease((s - 1.2 - k * .4) / .3)) for k, (m, y, c) in enumerate((("× 0.9", 210, PLUS_), ("× 0.3", 464, PLUS_), ("× −0.6", 600, MINUS)))]
    elif i == 5: v = s % 3.4 < 1.8; percep(g, t, (1, 1, 0) if v else (0, 1, 1), (.9, .35, -.6))
    elif i == 6:
        q = s > L.d(6) * .42; percep(g, t, (1, 1, 0), (.9, .35, -.6)); g.c.drawPaint(K(Color=col("#05070c", .7))) if q else None
        lab(g, "Weights", 660, 730, 80, PLUS_, kind="serif", a=0 if q else ease((s - .5) / .4)); big(g, "Perceptron", 340, 200, a=ease((s - L.d(6) * .5) / .5))
    chap(g, L, 2, "The Neuron")


def beach(g, t, sun, wind):
    g.c.drawPaint(K(Shader=lin((0, 80), (0, 900), [mix("#5a6a80", "#3f9be0", sun), mix("#9aa6b4", "#bfe6ff", sun), "#e8d2a0"], [0, .55, .62]))); g.glow(1500, 260, 420, "#fff0b0", .9 * sun); g.glow(1500, 260, 120, "#ffffff", sun)
    g.poly([(0, 520), (1920, 520), (1920, 680), (0, 680)], sh=lin((0, 520), (0, 680), ["#1f6fa8", "#5fc4d8"])); g.poly([(0, 660), (500, 640), (1100, 675), (1920, 645), (1920, 940), (0, 940)], sh=lin((0, 640), (0, 920), ["#f0dca8", "#b8935a"]))
    for r in range(4): g.line([(u, 560 + r * 26 + 6 * sin(u * .02 + t * 2 + r * 2)) for u in range(0, 1921, 40)], "#dff6ff", 3, .5)
    for r in range(6):
        x = (t * 500 + r * 420) % 2400 - 300; g.line([(x + u, 210 + r * 62 + 14 * sin(u * .02)) for u in range(0, 260, 20)], "#ffffff", 5, .6 * wind)
    a = .25 * wind * sin(t * 5); g.line([(470, 760), (470 + 260 * sin(a + .1 * wind), 760 - 260)], "#f7f2e4", 10); tx = 470 + 260 * sin(a + .1 * wind)
    for k in range(6): p = skia.Path(); u = [pi + k * pi / 6, pi + (k + 1) * pi / 6]; g.poly([(tx, 460)] + [(tx + 200 * cos(v), 510 + 90 * sin(v)) for v in np.linspace(*u, 6)], ("#e8505a", "#fff4e0")[k % 2])


def slider(g, x, y, v, m, c):
    g.rr(x - 230, y - 8, 460, 16, 8, "#1c2638"); g.rr(x - 230, y - 8, 460 * v, 16, 8, c); g.glow(x - 230 + 460 * v, y, 60, c, .6); g.orb(x - 230 + 460 * v, y, 28, c); lab(g, m, x, y - 96, 48)


def weights(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 1: d = L.d(1); beach(g, t, 1 if s < d * .72 else .55, 0 if s < d * .72 else 1); [lab(g, m, x, 150, 90, c, kind="serif", a=ease((s - d * q) / .4)) for m, x, q, c in (("Sunshine +", 560, .45, "#ffe08a"), ("Wind −", 1330, .75, "#ffd6dc"))]
    else:
        g.back(t=t)
        if i in (2, 3, 4):
            q = ease((s - .8) / 1.4); u = .5 + .5 * sin(t * 1.3); a, b = {2: (.3 + .6 * q, .5), 3: (.55, .3 + .6 * q), 4: (.25 + .7 * u, .85 - .5 * u)}[i]
            percep(g, t, (1, 1), (a, -b), y=360, x=900); lab(g, "Sunshine", 480, 136, 44); lab(g, "Wind", 400, 520, 44); slider(g, 560, 780, a, "Weight: sunshine", PLUS_); slider(g, 1260, 780, b, "Weight: wind", MINUS)
        elif i == 5: q = min(1, s / 2.6); [knob(g, 420 + k * 270, 400, 1.1, -2.2 + 3.6 * ((k * .37) % 1) + (1 - ease(q * 1.3 - k * .06)) * 3 * sin(k * 2 + 1), k) for k in range(5)]; lab(g, "Learning = finding the right weights", CX, 660, 68, "#ffd98a", kind="serif", a=ease((s - .8) / .5))
    chap(g, L, 3, "Weights")


def knob(g, x, y, k, a, n=0, hot=0):
    """가중치 손잡이"""
    for m in range(21): b = -2.4 + m * .24; g.line([(x + 98 * k * sin(b), y - 98 * k * cos(b)), (x + 112 * k * sin(b), y - 112 * k * cos(b))], "#8fa0bb" if m % 5 else "#ffd98a", 3 * k)
    if hot > 0: g.glow(x, y, 190 * k, GOLD, .7 * hot)
    g.oval(x, y + 8 * k, 84 * k, 84 * k, "#000000", a=.5, soft=8); g.oval(x, y, 82 * k, 82 * k, sh=lin((x - 80 * k, y - 80 * k), (x + 80 * k, y + 80 * k), ["#aab4c4", "#39414f", "#12161d"]), edge="#c4ccda", ew=2 * k); g.oval(x, y, 58 * k, 58 * k, sh=lin((x - 50 * k, y - 50 * k), (x + 50 * k, y + 50 * k), ["#59626f", "#1b212b"]))
    g.line([(x + 22 * k * sin(a), y - 22 * k * cos(a)), (x + 72 * k * sin(a), y - 72 * k * cos(a))], GOLD, 9 * k, 1, .4)


def learn(g, t, L):
    i, s = L.i, L.s(L.i); g.back(t=t)
    if 1 <= i <= 6:
        n = {1: 0, 2: 1, 3: 2, 4: 3 + int(s / .55), 5: 14, 6: 14}[i]; q = 1 if i > 3 else 0
        for k in range(8):                                  # 왼쪽 네 칸과 오른쪽 네 칸을 보는 여덟 가중치
            good = -1.5 if k % 4 < 2 else 1.5; bad = 2.1 * sin(k * 2.4 + 1); m = min(1, n / 12); st = m if i != 3 else ease((s - 1.4) / 1.2) * .2
            knob(g, 1040 + k % 4 * 210, 300 + k // 4 * 250, .82, bad + (good - bad) * st, k, max(0, 1 - abs(s - 1.9) * 1.2) if i == 3 else max(0, .7 - (s % .55) * 2) if i == 4 and n < 14 else 0)
        sd = (0, 1, 0, 1, 1, 0, 1, 0, 0, 1)[n % 10]; card(g, 480, 330, 1.35, sd, 1, -3)
        if i in (2, 3) or i == 4: ok = i == 2 or i == 4 and n % 3 != 0; lab(g, "Right" if ok else "Wrong", 480, 540, 96, YES if ok else MINUS, kind="serif", a=ease((s - (L.d(2) * .5 if i == 2 else .1)) / .25))
        if i == 1: lab(g, "Random weights", 1355, 720, 56, "#aeb8c9", kind="serif", a=ease((s - .3) / .4))
        if i == 3: lab(g, "Nudge", 1355, 720, 72, "#ffd98a", kind="serif", a=ease((s - 1.4) / .3))
        if i == 5: lab(g, "The rule is in here", 1355, 720, 72, "#ffd98a", kind="serif", a=ease((s - 1.6) / .4)); lab(g, "Left  or  Right", 480, 540, 70, kind="serif")
        if i == 6: lab(g, "50 cards", 480, 540, 96, "#ffd98a", kind="serif")
        note(g, "Schematic")
    chap(g, L, 4, "Learning from Mistakes")


def mark(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0:
        lamp_room(g, t, "#33302c"); g.rr(980, 130, 760, 720, 10, sh=lin((980, 130), (1740, 850), ["#6b7688", "#2a313d", "#12161d"]), edge="#9aa6b8")
        for r in range(6):
            for c in range(7): knob(g, 1060 + c * 100, 200 + r * 112, .36, 2 * sin(c * 2 + r * 3 + t * .5 * ((c + r) % 3 == 0)), 0)
        bust(g, 640, 680, 1.25, t, "#ffcf94", 1, 2, .8); note(g, "Illustration"); g.name("Mark I Perceptron", "Cornell Aeronautical Laboratory", s - 1.4, 90, 140)
    elif i == 1:
        g.back(t=t); lt = [(8, 3), (9, 3), (10, 3), (11, 3)]
        for r in range(20):
            for c in range(20):
                v = abs(c - 9.5) + abs(r - 9.5) * .55 < 6.4 and (r > 13 and 13 <= r <= 14 or abs(abs(c - 9.5) - (r - 3) * .42) < 1) ; x, y = 340 + c * 34, 150 + r * 34; f = 1 if v else .0
                if v: g.glow(x, y, 36, "#ffe9b0", .7)
                g.oval(x, y, 12, 12, mix("#2a3448", "#fff0c4", f))
        lab(g, "400 light sensors", 1420, 340, 76, "#ffd98a", kind="serif", a=ease((s - 1) / .4)); lab(g, "20 × 20", 1420, 460, 100, kind="serif", a=ease((s - L.d(1) * .65) / .4))
    else:
        g.back("#2a2018", t=t); mv = 1
        for r in range(2):
            for c in range(4): x, y = 480 + c * 320, 310 + r * 310; tg = 2.2 * sin(c * 2.1 + r * 3.3); a = tg * ease(((s if i == 3 else s * .6) - .3 - (c + r) * .18) / 1.4) + .06 * sin(t * 9) * mv * (s < 2.4); knob(g, x, y, 1.15, a, 0, .6 * (.5 + .5 * sin(t * 4 + c + r)))
        note(g, "Illustration")


def hype(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: paper(g, .15 + .25 * L.q(0, 3)); note(g, "Illustration")
    elif i == 1:
        g.back("#2a2118", t=t); d = L.d(1)
        for k, (m, q) in enumerate((("walk", .42), ("talk", .5), ("see", .58), ("write", .66))): lab(g, m, 420 + k * 360, 240, 110, kind="serif", a=ease((s - d * q) / .25))
        lab(g, "be conscious of its existence", CX, 460, 110, "#ffd98a", kind="serif", a=ease((s - d * .76) / .4)); lab(g, "The New York Times, July 8, 1958, on the Navy's expectations", CX, 700, 34, "#aeb8c9", a=ease((s - .4) / .5))
    elif i == 2: g.back(t=t); card(g, 560, 400, 1.35, 0, 1, -3); card(g, 1360, 400, 1.35, 1, 1, 3); lab(g, "Left", 560, 620, 80, kind="serif"); lab(g, "Right", 1360, 620, 80, kind="serif")
    else: g.back("#1a1016", t=t); [lever(g, 760 + k * 400, 420, 1.9, k == int(s * .8) % 2) for k in range(2)]; lab(g, "?", CX, 330, 170, MINUS, kind="serif", a=ease((s - 1.6) / .5))


def plane(g, x0=560, y0=160, w=800, h=600):
    g.rr(x0 - 20, y0 - 20, w + 40, h + 40, 20, sh=lin((x0, y0), (x0 + w, y0 + h), ["#182842", "#0a1120"]), edge="#33456b")


def dot(g, x, y, yes, r=20, a=1.0):
    c = YES if yes else NO_; g.glow(x, y, r * 3.2, c, .5 * a); g.oval(x, y, r, r, sh=rad(x - r * .3, y - r * .3, r * 1.5, [mix(c, "#ffffff", .5), c, mix(c, "#000000", .3)]), a=a)


def line(g, t, L):
    i, s = L.i, L.s(L.i); g.back("#1a1016" if i >= 5 else "#12263f", t=t)
    if 1 <= i <= 3:
        plane(g); rng = np.random.default_rng(4)
        for k in range(26):
            yes = k % 2 == 0; u, v = rng.normal(.27 if yes else .73, .09), rng.uniform(.12, .88); u += (v - .5) * .22; a = ease((s - k * .07) / .3) if i == 1 else 1; dot(g, 560 + 800 * u, 160 + 600 * v, yes, 18, a) if a > 0 else None
        if i > 1: q = ease((s - 1.2) / 1) if i == 2 else 1; g.line([(872, 180), (872 + 176 * q, 180 + 560 * q)], WH, 8, 1, .7)
        if i == 1: lab(g, "Yes", 400, 380, 70, YES, kind="serif"); lab(g, "No", 1520, 380, 70, NO_, kind="serif")
        if i == 3: card(g, 330, 440, .85, 0, 1, -3); card(g, 1590, 440, .85, 1, 1, 3)
    elif i == 4:
        n = int(max(0, s - .8) / max(.8, (L.d(4) - 1) / 4)) % 4; a, b = ((0, 0), (1, 0), (0, 1), (1, 1))[n]; [lever(g, 560 + k * 300, 400, 1.7, v) for k, v in enumerate((a, b))]; v = a != b; g.arrow(1050, 400, 1200, 400, "#59627a", 9); lab(g, "Yes" if v else "No", 1440, 320, 150, YES if v else NO_, kind="serif")
    elif i >= 5:
        plane(g, 660, 170, 600, 560); P_ = [(760, 640, 0), (760, 260, 1), (1160, 640, 1), (1160, 260, 0)]
        for x, y, v in P_: dot(g, x, y, v, 34)
        for m, x, y in (("0", 760, 750), ("1", 1160, 750), ("0", 600, 600), ("1", 600, 220)): lab(g, m, x, y, 50, "#8fa0bb", kind="sub")
        lab(g, "Switch A", CX, 800, 36, "#8fa0bb"); lab(g, "Switch B", 460, 420, 36, "#8fa0bb")
        if i == 5 and s > 2 or i == 6:
            a = t * .9 if i == 5 else .75 + .12 * sin(t * 2); o = 60 * sin(t * .7); c, d = cos(a), sin(a); g.line([(CX - 330 * c - o * d, 450 - 270 * d + o * c), (CX + 330 * c - o * d, 450 + 270 * d + o * c)], WH if i == 5 else MINUS, 9, 1, .7)
        if i == 6: lab(g, "Impossible", 1590, 390, 76, MINUS, kind="serif", a=ease((s - .1) / .3))
        if i == 7: g.c.drawPaint(K(Color=col("#05070c", .6))); lab(g, "Exactly one", CX, 360, 150, kind="serif", a=ease((s - .5) / .4))
    chap(g, L, 5, "The Line")


def snow(g, t, q=1.0):
    for k in range(int(170 * q)):
        d = .35 + .65 * ((k * .618) % 1); x = (k * 197 + t * 40 * d + 30 * sin(t * .9 + k)) % 1960 - 20; y = 80 + (k * 131 + t * 105 * d) % 840; g.oval(x, y, 5.5 * d, 5.5 * d, "#f4f9ff", a=.75 * d)


def lab_winter(g, t, q=1.0):
    """눈 덮인 연구소와 하나 남은 불빛"""
    g.c.drawPaint(K(Shader=lin((0, 80), (0, 900), ["#0b1524", "#2a3a54", "#5a6a84"]))); g.poly([(0, 760), (600, 735), (1200, 765), (1920, 740), (1920, 940), (0, 940)], sh=lin((0, 735), (0, 900), ["#dfe9f5", "#6f7f9a"]))
    g.rr(420, 380, 1080, 380, 2, sh=lin((420, 380), (1500, 760), ["#3a4456", "#1a212d"])); g.rr(400, 360, 1120, 34, 14, "#eef4fc")
    for r in range(3):
        for c in range(9): x, y = 466 + c * 114, 430 + r * 106; o = (c, r) == (6, 1); g.rr(x, y, 74, 66, 3, "#ffdf9a" if o else "#0c121c"); g.rr(x - 4, y + 64, 82, 9, 4, "#e4edf8"); g.glow(x + 37, y + 33, 190, "#ffcf70", .75) if o else None
    snow(g, t, q)


def winter(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0:
        g.back("#2a2118", t=t); g.rr(1160, 190, 440, 580, 8, "#000000", a=.6, soft=18); g.rr(1150, 180, 440, 580, 6, sh=lin((1150, 180), (1590, 760), ["#8a2a3a", "#4a121c"])); g.rr(1150, 180, 34, 580, 4, "#2a0a10"); g.hd("Perceptrons", 1386, 270, 58, "#fff0d8", "serif", "c"); g.hd("1969", 1386, 660, 40, "#e8c8a0", "body", "c")
        for r in range(4): g.line([(1240 + (u % 2) * 0 + 280 * u / 24, 450 + r * 34 + 12 * sin(u * .8 + r)) for u in range(25)], "#e8c8a0", 4, .7)
        g.name("Marvin Minsky", "MIT", s - .8, 200, 300); g.name("Seymour Papert", "MIT", s - 1.8, 200, 480); note(g, "Illustration, not the actual cover")
    elif i == 1:
        g.back(t=t); net(g, t, (2, 3, 1), 420, 1200, 420, 190, 44, w=2.2); d = ease((s - L.d(1) * .55) / .5); lab(g, "More layers", 810, 750, 60, "#ffd98a", kind="serif"); lab(g, "How do you", 1560, 330, 66, WH, kind="serif", a=d); lab(g, "train it?", 1560, 420, 66, WH, kind="serif", a=d)
    elif i == 2: q = ease(s / max(1, L.d(2))); room(g, t * (1 - .5 * q), False); g.c.drawPaint(K(Color=col("#05070c", .25 + .6 * q))); note(g, "Illustration")
    elif i == 3: g.back("#1c2836", t=t); g.place("1973", "Science Research Council, Britain", s - .2, 110, 130); g.rr(800, 200, 480, 620, 4, sh=lin((800, 200), (1280, 820), ["#f4efe2", "#cfc4a8"])); [g.rr(850, 330 + r * 38, 380 - (r * 53) % 120, 10, 3, "#5a5040", a=.7) for r in range(12)]; g.rr(850, 256, 300, 26, 3, "#2a241a"); a = ease((s - L.d(3) * .72) / .25); g.rr(960, 600, 270, 100, 8, None, edge="#c22a36", ew=8, a=a) if a > 0 else None; lab(g, "FAILED", 1095, 612, 62, "#c22a36", kind="sub", a=a); note(g, "Illustration")
    else: lab_winter(g, t, min(1, .3 + s / 3)); lab(g, "The AI Winter", CX, 180, 130, kind="serif", a=ease((s - L.d(4) * .6) / .6)); note(g, "Illustration")


def close(g, t, L):
    i, s = L.i, L.s(L.i)
    C = [("Learning", "Show examples,\nnot rules", WH), ("The Neuron", "Weigh, add,\ndecide", PLUS_), ("Mistakes", "Every error\nnudges the weights", GOLD), ("The Line", "One neuron\ndraws only one", NO_)]
    if i <= 4:
        g.back(t=t); g.hd("Reviewing the Record", CX, 130, 60, "#ffd98a", "serif", "c", ease(t / .6))
        for k, (a, b, c) in enumerate(C):
            q = ease(L.s(k + 1) / .5) if i > k else 0
            if q <= 0: continue
            x, on = 90 + k * 440, i == k + 1; y = 260 + 30 * (1 - q); cx, cy = x + 210, y + 170
            if on: g.rr(x, y, 420, 580, 24, c, a=.35, soft=20)
            g.rr(x, y, 420, 580, 24, sh=lin((x, y), (x + 300, y + 580), ["#22314a", "#0b1220"]), a=q, edge=c if on else "#33456b", ew=4 if on else 2, ea=q)
            if k == 0: card(g, cx, cy - 60, .55, 0, 1, -3); card(g, cx, cy + 74, .55, 1, 1, 3)
            elif k == 1: [g.line([(cx - 130, cy + d), (cx - 10, cy)], PLUS_ if d < 60 else MINUS, 9) for d in (-90, 0, 90)]; [g.orb(cx - 135, cy + d, 18, "#6f86ad") for d in (-90, 0, 90)]; g.oval(cx + 20, cy, 48, 48, sh=rad(cx, cy - 20, 70, ["#5f7fb8", "#1c2a44"]), edge=GOLD, ew=4); g.line([(cx + 70, cy), (cx + 150, cy)], GOLD, 8, 1, .6)
            elif k == 2: knob(g, cx, cy, 1.0, 1.4 * sin(t * 1.2), 0, .4)
            else: [dot(g, cx + u, cy + v, y_, 14) for u, v, y_ in ((-110, -60, 1), (-80, 30, 1), (-120, 80, 1), (80, -70, 0), (110, 20, 0), (70, 90, 0))]; g.line([(cx - 20, cy - 120), (cx + 10, cy + 120)], WH, 6, 1, .6)
            lab(g, a, cx, y + 324, 52, kind="serif", a=q); [lab(g, r, cx, y + 430 + j * 48, 33, "#cdd6e6", a=q) for j, r in enumerate(b.split("\n"))]
    elif i == 5: g.back("#0f2236", t=t); net(g, t, (8, 10, 10, 10, 10, 10, 6), 160, 1760, 440, 70, 13, w=.8); lab(g, "Billions of weights", CX, 812, 60, "#ffd98a", kind="serif", a=ease((s - 1) / .5))
    elif i == 6:
        g.back("#1a1016", t=t); net(g, t, (4, 6, 6, 6, 3), 260, 1560, 430, 110, 20, .8); g.glow(1560, 430, 200, MINUS, .9); lab(g, "Wrong", 1740, 400, 62, MINUS, kind="serif"); k = int(s * 2.2); x, y = (585, 910, 1235)[k % 3], 155 + 110 * ((k * 5) % 6); g.oval(x, y, 44, 44, None, edge=GOLD, ew=6); lab(g, "Which one is to blame?", CX, 780, 70, "#ffd98a", kind="serif", a=ease((s - L.d(6) * .5) / .5))
    elif i == 7: lab_winter(g, t); note(g, "Illustration")
    else: g.back("#0c2b33", t=t); g.hd("Part 2", CX, 330, 64, "#ffd98a", "serif", "c", ease(s / .5)); g.hd("Who Is to Blame?", CX, 440, 120, WH, "serif", "c", ease((s - .3) / .6))


def title(g, t, L):
    g.back("#0c2b33", t=t); net(g, t, (7, 9, 9, 9, 7), 60, 1860, 490, 96, 20, .9); g.c.drawPaint(K(Color=col("#03060b", .66)))
    g.hd("Artificial Intelligence", CX, 270, 170, WH, "serif", "c", ease((t - .4) / .9)); w = 760 * ease((t - .9) / 1); g.bar(CX - w / 2, 560, w, 3, GOLD); g.hd("Part 1   The Machine That Learned", CX, 600, 58, "#ffd98a", "serif", "c", ease((t - 1.4) / .8))


SCENES = {"open": open_, "title": title, "today": today, "turing": turing, "name": name, "rules": rules, "samuel": samuel, "neuron": neuron, "weights": weights, "learn": learn, "mark": mark, "hype": hype, "line": line, "winter": winter, "close": close}
MOOD = {"open": [(0, "doubt"), (2, "suspense"), (5, "drive")], "title": "drive", "today": "record", "turing": "record", "name": "dawn", "rules": "record", "samuel": "record", "neuron": "record", "weights": "record", "learn": "drive", "mark": "drive", "hype": [(0, "drive"), (3, "suspense")], "line": [(0, "record"), (4, "suspense")],
        "winter": [(0, "doubt"), (2, "suspense"), (4, "doubt")], "close": [(0, "dawn"), (6, "suspense"), (8, "dawn")]}
HUSH = []
EVENTS = [("open", 0, 0, "thud"), ("open", 1, .2, "relays"), ("open", 2, .1, "paper"), ("open", 3, 1.3, "stamp"), ("open", 4, 0, "paper"), ("open", 4, .5, "relay"), ("open", 4, 1.6, "paper"), ("open", 4, 2.1, "relay"), ("open", 5, 0, "typing"), ("open", 5, 1.8, "ding"), ("open", 6, .4, "relay"), ("open", 6, 1.1, "relay"), ("title", 0, -.8, "boom"),
          ("today", 0, .2, "whoosh"), ("today", 0, 1.6, "typing"), ("today", 1, 1, "whoosh"), ("today", 2, 1.2, "stamp"), ("today", 3, .3, "relays"), ("today", 4, 0, "thud"), ("turing", 0, 0, "paper"), ("turing", 0, -2, "thud"), ("turing", 1, 1, "whoosh"), ("turing", 2, .4, "typing"), ("turing", 3, .6, "rise"), ("turing", 4, 0, "paper"), ("turing", 5, 2, "ding"),
          ("name", 0, 0, "paper"), ("name", 1, .2, "relays"), ("name", 2, -2, "boom"), ("name", 3, 0, "thud"), ("rules", 0, 0, "thud"), ("rules", 1, .4, "typing"), ("rules", 2, 1.8, "ding"), ("rules", 3, .1, "whoosh"), ("rules", 4, 1.2, "stamp"), ("rules", 4, -1, "stamp"), ("rules", 5, 0, "whoosh"), ("rules", 6, .2, "relays"),
          ("samuel", 0, .2, "relay"), ("samuel", 1, .6, "relay"), ("samuel", 1, 2, "relay"), ("samuel", 2, 0, "rise"), ("samuel", 3, -2, "boom"), ("neuron", 0, 0, "thud"), ("neuron", 2, -1.2, "current"), ("neuron", 4, 1.2, "tick"), ("neuron", 5, .2, "lamp"), ("neuron", 6, -2, "boom"),
          ("weights", 0, 0, "thud"), ("weights", 1, -1.6, "steam"), ("weights", 2, .8, "tick"), ("weights", 3, .8, "tick"), ("weights", 4, .3, "whoosh"), ("weights", 5, .2, "tick"), ("learn", 0, 0, "thud"), ("learn", 1, .2, "relays"), ("learn", 2, .1, "paper"), ("learn", 2, 1.4, "ding"), ("learn", 3, .1, "stamp"), ("learn", 3, 1.4, "tick"), ("learn", 4, 0, "relays"), ("learn", 5, 1.6, "ding"), ("learn", 6, 0, "typing"),
          ("mark", 0, .5, "current"), ("mark", 1, .2, "lamp"), ("mark", 2, .3, "relays"), ("mark", 3, .3, "current"), ("hype", 0, 0, "paper"), ("hype", 0, .4, "stamp"), ("hype", 1, -1.6, "boom"), ("hype", 2, .2, "paper"), ("hype", 3, .4, "thud"), ("line", 0, 0, "thud"), ("line", 1, .1, "tick"), ("line", 2, 1.2, "whoosh"), ("line", 4, .8, "relay"), ("line", 4, 2.2, "relay"), ("line", 5, 2, "rise"), ("line", 6, 0, "stamp"), ("line", 7, .4, "thud"),
          ("winter", 0, 0, "paper"), ("winter", 1, .3, "current"), ("winter", 2, .3, "down"), ("winter", 3, 0, "paper"), ("winter", 3, lambda d: (d - .3) * .72, "stamp"), ("winter", 4, 0, "steam"), ("winter", 4, 2.4, "thud"), ("close", 0, 0, "paper"), ("close", 1, 0, "stamp"), ("close", 2, 0, "stamp"), ("close", 3, 0, "stamp"), ("close", 4, 0, "stamp"), ("close", 5, .2, "current"), ("close", 6, .2, "tick"), ("close", 7, 0, "steam"), ("close", 8, 0, "boom")]


def thumb(g):
    g.back("#10263a", "#030507", 1400, 450, 1100, dust=False); knob(g, 1530, 400, 2.4, .9, 0, .8)
    g.over.append(("bar", 66, 118, 760, 96, GOLD, 1)); g.hd("THE STORY OF AI  1", 96, 130, 64, "#10141c", "sub", shadow=False)
    for k, (s, c) in enumerate((("The Machine", WH), ("That", WH), ("Learned", "#ffd34d"))): g.hd(s, 80, 290 + k * 220, 190, c, "sub")
