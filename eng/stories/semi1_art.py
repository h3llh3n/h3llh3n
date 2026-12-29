"""반도체 1부의 장면 (다큐멘터리, 도트 없음). 그림 도구는 eng/film.py, 사진은 eng/photos.
색 약속: 전자 하늘색 빛, 정공 주황 고리, 실리콘 청록, 게르마늄 보라, 엔형 파랑, 피형 붉은색. 원자와 전하의 크기, 개수, 움직임은 개략 그림이다."""
from ..film import *
from ..film import F as CANVAS

DOC = True
WH = "#f4f7fb"


def note(g, s="Not to scale"):
    g.hd(s, 44, 868, 24, "#8f9bb0")


def lab(g, s, x, y, size=40, c=WH, at="c", a=1.0, kind="body"):
    g.hd(s, x, y, size, c, kind, at, a)


def chap(g, L, n, s):
    """단서 제목: 크게 나왔다가 왼쪽 위에 남는다"""
    if L.i == 0:
        k = min(1, (L.at[1] - L.t) / .4); a = L.t - L.at[0]
        g.hd(f"Clue {n}", CX, 360, 40, GOLD, "body", "c", min(ease(a / .5), k)); g.hd(s, CX, 430, 122, WH, "serif", "c", min(ease((a - .15) / .7), k))
        w = 460 * ease(a / 1); g.bar(CX - w / 2, 620, w, 3, GOLD, k)
    else:
        g.bar(44, 118, 5, 40, GOLD); g.hd(f"Clue {n}  {s}", 64, 114, 32, "#dfe6f2", "body")


def big(g, s, y=390, size=150, c=WH, a=1.0, sub="", ya=0):
    g.hd(s, CX, y, size, c, "serif", "c", a); g.hd(sub, CX, y + size * 1.45 + ya, 38, "#ffd98a", "body", "c", a)


def shot(g, name, q, a, b, dim, draw, *args):
    """기록 사진이 있으면 쓰고, 없으면 새로 그린 장면을 쓴다"""
    from ..doc import PHOTOS
    if (PHOTOS / f"{name}.jpg").exists(): g.photo(name, q, a, b, dim)
    else: draw(g, *args); note(g, "Illustration")


def bust(g, x, y, k, t, rim="#8fb0ea", a=1.0, seed=0, turn=0):
    """빛을 등진 사람 그림자. 누구의 얼굴도 그리지 않는다"""
    s = 4 * sin(t * .9 + seed) * k; c = mix("#05070d", "#101a2c", 1 - a)
    h = skia.Path(); h.addOval(skia.Rect.MakeLTRB(x - 62 * k + s, y - 330 * k, x + 62 * k + s, y - 170 * k))
    p = skia.Path(); p.moveTo(x - 215 * k, y + 330 * k); p.cubicTo(x - 215 * k, y - 10 * k, x - 190 * k, y - 80 * k, x - 44 * k + s * .5, y - 118 * k); p.lineTo(x - 36 * k + s * .6, y - 190 * k); p.lineTo(x + 36 * k + s * .6, y - 190 * k); p.lineTo(x + 44 * k + s * .5, y - 118 * k); p.cubicTo(x + 190 * k, y - 80 * k, x + 215 * k, y - 10 * k, x + 215 * k, y + 330 * k); p.close()
    u = skia.Op(p, h, skia.PathOp.kUnion_PathOp)
    if turn: e = skia.Path(); e.addOval(skia.Rect.MakeLTRB(x + turn * 50 * k + s - 16 * k, y - 262 * k, x + turn * 50 * k + s + 22 * k * abs(turn), y - 232 * k)); u = skia.Op(u, e, skia.PathOp.kUnion_PathOp)
    g.c.drawPath(u, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=20 * k, Color=col(rim, .5 * a), MaskFilter=blur(14), BlendMode=PLUS))
    g.c.drawPath(u, K(AntiAlias=True, Shader=lin((x, y - 330 * k), (x, y + 330 * k), [mix(c, rim, .16), c, "#020306"], [0, .4, 1])))
    g.c.drawPath(u, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=3.5 * k, Color=col(mix(rim, "#ffffff", .35), .75 * a)))
    g.poly([(x - 36 * k + s * .5, y - 112 * k), (x + s * .4, y + 10 * k), (x + 36 * k + s * .5, y - 112 * k)], mix("#1a2436", rim, .25)); g.poly([(x - 9 * k + s * .4, y - 84 * k), (x + 9 * k + s * .4, y - 84 * k), (x + 13 * k, y + 60 * k), (x, y + 84 * k), (x - 13 * k, y + 60 * k)], "#070a12")


def lamp_room(g, t, a="#2b3a55", warm=True):
    g.back(a, "#04060a", CX, 330, 1150, t=t); g.glow(CX, 250, 900, "#ffd9a0" if warm else "#9fc4ff", .22)
    for k in range(9): g.c.drawPath(path([(180 + k * 190, 80), (250 + k * 190, 80), (250 + k * 190 + 90, 900), (180 + k * 190 + 20, 900)]), K(AntiAlias=True, BlendMode=PLUS, MaskFilter=blur(18), Color=col("#9fb8e0", .035)))


def trio3(g, t, focus=None, z=1.0):
    """세 사람. focus: 밝힐 사람 0 바딘, 1 쇼클리, 2 브래튼"""
    lamp_room(g, t)
    for n in sorted(range(3), key=lambda n: n == (1 if focus is None else focus)):
        on = focus is None or n == focus; x = CX + (n - 1) * 470 * z; g.glow(x, 330, 420, "#ffdca8", .32 if on else .05); bust(g, x, 610 if n != 1 else 640, (1.18 if n != 1 else 1.26) * z, t, "#ffcf94" if on else "#4a5f86", 1 if on else .5, n * 2, (.8, 0, -.8)[n])


def solo(g, t, x=620, rim="#ffcf94", back="#2b3a55"):
    lamp_room(g, t, back); g.glow(x, 330, 560, "#ffdca8", .35); bust(g, x, 620, 1.5, t, rim)


def pair(g, t):
    """실험대에 마주 앉은 두 사람"""
    lamp_room(g, t); g.glow(CX, 520, 520, "#ffd9a0", .5); wedge_(g, CX, 470, .55); g.rr(560, 715, 800, 26, 6, sh=lin((0, 715), (0, 741), ["#a87a50", "#3a2616"])); bust(g, 420, 690, 1.45, t, "#ffcf94", 1, 0, .8); bust(g, 1500, 690, 1.45, t, "#ffcf94", 1, 3, -.8)


def alone(g, t):
    """멀리 밝은 곳의 두 사람과 어두운 곳의 한 사람"""
    lamp_room(g, t, "#1f2a40"); g.glow(1420, 330, 520, "#ffdca8", .5); bust(g, 1290, 520, .7, t, "#ffcf94", 1, 0, .8); bust(g, 1560, 520, .7, t, "#ffcf94", 1, 3, -.8); wedge_(g, 1425, 560, .25); g.rr(1090, 650, 670, 300, 8, sh=lin((0, 650), (0, 860), ["#7a5638", "#0b0705"])); bust(g, 520, 650, 1.6, t, "#4f6ea8", 1, 5)


def shelf(g, t, dead=None, dx=0):
    """줄지어 선 진공관"""
    g.back("#33201a", "#050304", CX, 620, 1200, False)
    for r, (y, k, n) in enumerate(((330, .42, 13), (480, .62, 9), (640, .92, 6))):
        f = (.35, .65, 1)[r]; g.rr(-20, y + 360 * k, 1960, 26 * k, 2, sh=lin((0, y + 360 * k), (0, y + 386 * k), [mix("#0a0706", "#8a6a4e", f), "#0a0706"]))
        for i in range(n):
            x = (i + .5) * 1960 / n - 20 + dx * (r + 1); off = dead == (r, i); fl = 1 if not off else max(0, sin(t * 31) * sin(t * 7)) * (t % 5 < 2.2)
            tubelet(g, x, y, k, fl * f * (.9 + .1 * sin(t * 3 + i * 5 + r)), f)
        g.c.drawRect(skia.Rect.MakeLTRB(0, 80, 1920, y + 390 * k), K(Color=col("#0a0505", .20 if r < 2 else 0)))


def tubelet(g, x, y, k, on, f=1):
    g.glow(x, y + 120 * k, 300 * k, "#ff7a2a", .55 * on); g.rr(x - 92 * k, y + 250 * k, 184 * k, 112 * k, 10 * k, sh=lin((x - 92 * k, 0), (x + 92 * k, 0), ["#0c0908", mix("#0c0908", "#8a7462", f), "#0c0908"], [0, .32, 1]))
    g.rr(x - 58 * k, y - 60 * k, 116 * k, 270 * k, 12 * k, sh=lin((x - 58 * k, 0), (x + 58 * k, 0), ["#14161b", mix("#14161b", "#7d8796", f), "#0c0e12"], [0, .35, 1])); g.oval(x, y - 60 * k, 76 * k, 13 * k, mix("#14161b", "#aab4c4", f))
    if on > .02: g.rr(x - 9 * k, y - 40 * k, 18 * k, 250 * k, 8 * k, "#ffcf8a", a=on); g.line([(x, y - 78 * k), (x, y - 30 * k)], "#ffe9c0", 8 * k, on, 1)
    p = skia.Path(); p.moveTo(x - 100 * k, y + 256 * k); p.lineTo(x - 100 * k, y - 90 * k); p.cubicTo(x - 100 * k, y - 220 * k, x + 100 * k, y - 220 * k, x + 100 * k, y - 90 * k); p.lineTo(x + 100 * k, y + 256 * k)
    g.c.drawPath(p, K(AntiAlias=True, Shader=lin((x - 100 * k, 0), (x + 100 * k, 0), [col("#e8f2ff", .3 * f), col("#e8f2ff", .02), col("#e8f2ff", .16 * f)], [0, .4, 1]))); g.c.drawPath(p, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=3.5 * k, Color=col("#f0f6ff", .55 * f))); g.rr(x - 80 * k, y - 80 * k, 13 * k, 290 * k, 7 * k, "#ffffff", a=.3 * f)


def phone(g, t):
    g.back("#2a2430", "#060509", CX, 640, 1100, False); g.glow(CX, 560, 620, "#ffdca8", .16); g.oval(CX, 850, 430, 40, "#000000", a=.7, soft=20); booth(g, t)


def board(g, t):
    """전화 교환대: 줄을 꽂아 두 사람을 잇는다"""
    g.back("#3a2619", "#0a0604", CX, 420, 1300, False); g.rr(110, 110, 1700, 620, 14, sh=lin((0, 110), (0, 730), ["#4a3020", "#1c110a"]), edge="#8a6242")
    for r in range(8):
        for i in range(30):
            x, y = 165 + i * 55, 165 + r * 72; on = (i * 7 + r * 13 + int(t * .7 + i * .1)) % 17 == 0; g.oval(x, y, 15, 15, sh=rad(x, y, 15, ["#030303", "#030303", "#d9b27a"], [0, .55, 1])); g.oval(x, y - 24, 6, 6, "#ffd98a" if on else "#4a3a2a")
            if on: g.glow(x, y - 24, 46, "#ffcf6a", .9)
    for n, (a, r, b, q) in enumerate(((3, 2, 0, 4), (7, 5, 11, 3), (14, 1, 10, 6), (18, 4, 24, 2), (27, 5, 21, 6), (16, 6, 28, 1))):
        x0, y0, x1, y1 = 165 + a * 55, 165 + r * 72, 165 + b * 55, 165 + q * 72; e = ease((t * .5 - n * .35) / .6) if n > 2 else 1; c = ("#c23a40", "#d9b27a", "#3f7f6a")[n % 3]
        x1, y1 = x0 + (x1 - x0) * e, 860 + (y1 - 860) * e; p = skia.Path(); p.moveTo(x0, y0); p.cubicTo(x0, y0 + 420, x1, y1 + 420, x1, y1)
        for w, k, a_ in ((18, "#000000", .5), (13, c, 1), (4, mix(c, "#ffffff", .5), .6)): g.c.drawPath(p, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=w, Color=col(k, a_)))
        for x, y in ((x0, y0), (x1, y1)): g.rr(x - 11, y - 8, 22, 58, 8, sh=lin((x - 11, 0), (x + 11, 0), ["#5a4320", "#ffe6a8", "#6b4f22"]))
    g.rr(0, 800, 1920, 140, 4, sh=lin((0, 800), (0, 900), ["#7a5236", "#1c110a"]))


def campus(g, t):
    """밤의 연구소"""
    g.c.drawPaint(K(Shader=lin((0, 80), (0, 820), ["#050a18", "#152a52", "#5a5a80"]))); rng = np.random.default_rng(4)
    for a, b, c in rng.random((120, 3)): g.oval(a * 1920, 80 + b * 420, 1 + 1.4 * c, 1 + 1.4 * c, "#dfe9ff", a=.3 + .6 * c * abs(sin(t + a * 30)))
    g.poly([(0, 700), (300, 640), (800, 690), (1300, 630), (1920, 690), (1920, 940), (0, 940)], "#060a12"); cam = Cam(.42 + t * .006, -.16, 100, CX, 700, 3600)
    for x0, x1, h, z0, z1 in ((-7.5, -3.4, 3.0, 1.5, 4), (3.2, 7.6, 2.7, 1.5, 4), (-3.6, 3.6, 4.1, 0, 3)):
        g.box(cam, x0, x1, -h, 0, z0, z1, "#6d5a4e", edge=.2)
        for r in range(int(h / .72)):
            for i in range(int((x1 - x0) / .52)):
                x, y = x0 + .2 + i * .52, -h + .28 + r * .72; q = cam([(x, y, z0), (x + .3, y, z0), (x + .3, y + .4, z0), (x, y + .4, z0)])[:, :2]; on = (i * 7 + r * 5 + int(x0 * 3)) % 5 != 0; g.poly(q, "#ffd890" if on else "#1a2030")
                if on: g.glow(*q.mean(0), 40, "#ffb84a", .22)
    g.poly([(0, 760), (1920, 740), (1920, 940), (0, 940)], sh=lin((0, 740), (0, 920), ["#0c1420", "#020306"]))


def bench(g, t, z=1.0):
    """책상 위의 첫 트랜지스터"""
    g.back("#33291f", "#050404", CX, 380, 1100, False); g.poly([(0, 690), (1920, 690), (1920, 940), (0, 940)], sh=lin((0, 690), (0, 900), ["#4a3524", "#0f0906"])); g.glow(CX, 420, 760, "#ffd9a0", .34); g.oval(CX, 780, 560, 46, "#000000", a=.6, soft=20)
    ty = wedge_(g, CX, 440, z); x0 = CX + 30 * z
    pts = [(x0 + (26 if n % 2 else -26) * z, ty - 590 * z + n * 12 * z) for n in range(18)]; g.line(pts, "#5a6372", 12 * z, sm=True); g.line(pts, "#e8eef7", 4 * z, sm=True)
    for d in (-1, 1): q = [(CX + d * 205 * z, ty - 360 * z), (CX + d * 330 * z, ty - 420 * z), (CX + d * 470 * z, ty - 250 * z), (CX + d * 620 * z, ty + 60 * z)]; g.line(q, "#6b3a1c", 8, sm=True); g.line(q, "#f0a868", 3, sm=True)


def demo(g, t):
    """A demonstration for the executives"""
    lamp_room(g, t, "#33302c"); g.glow(CX, 430, 620, "#ffd9a0", .4); g.rr(620, 560, 680, 34, 6, sh=lin((0, 560), (0, 594), ["#a87a50", "#3a2616"])); wedge_(g, 830, 380, .5)
    g.rr(1000, 300, 240, 250, 16, sh=lin((1000, 300), (1240, 550), ["#59626f", "#1b2028"]), edge="#8d99ac"); g.oval(1120, 400, 84, 84, "#06140f", edge="#aab4c4", ew=5); u = np.linspace(-74, 74, 40); g.line(list(zip(1120 + u, 400 + 44 * np.sin(u * .09 + t * 9) * np.sqrt(1 - (u / 80) ** 2))), "#7dffb0", 4, 1, 1)
    for n, (x, k) in enumerate(((190, 1.35), (520, 1.1), (1420, 1.1), (1740, 1.38))): bust(g, x, 760, k, t, "#ffcf94", 1, n * 1.7)


def chalk(g, t, s):
    """칠판에 그리는 새 구조"""
    g.back("#1b2a26", "#050807", CX, 460, 1200, False); g.rr(170, 110, 1580, 740, 10, sh=lin((170, 110), (1750, 850), ["#8a6242", "#4a3020"])); g.rr(194, 134, 1532, 692, 4, sh=rad(CX, 460, 900, ["#27443b", "#152722"])); rng = np.random.default_rng(7)
    for a, b, c in rng.random((16, 3)): g.oval(260 + a * 1400, 180 + b * 600, 120 + 120 * c, 34, "#cfe6dc", a=.035, soft=20)
    def st(pts, d, c="#f2f6ee", w=8):
        q = ease((s - d) / .7)
        if q <= 0: return
        P_ = np.array(pts, float); L_ = np.r_[0, np.cumsum(np.hypot(*np.diff(P_, axis=0).T))]; u = np.linspace(0, L_[-1] * q, max(2, int(L_[-1] * q / 9))); jx = np.interp(u, L_, P_[:, 0]) + 1.6 * np.sin(u * .31 + d * 9); jy = np.interp(u, L_, P_[:, 1]) + 1.6 * np.cos(u * .27 + d * 5); g.line(list(zip(jx, jy)), c, w, .88); g.line(list(zip(jx + 2, jy + 2)), c, w * .5, .3)
    st([(560, 330), (1360, 330), (1360, 560), (560, 560), (560, 330)], .2); st([(880, 330), (880, 560)], 1.0); st([(1030, 330), (1030, 560)], 1.3); st([(400, 445), (560, 445)], 1.6); st([(1360, 445), (1520, 445)], 1.8); st([(955, 560), (955, 700)], 2.1, "#ffd98a")
    for m, x, d in (("N", 720, 1.6), ("P", 955, 1.9), ("N", 1195, 2.2)): g.hd(m, x, 385, 100, "#f2f6ee" if m == "N" else "#ffb9c5", "serif", "c", ease((s - d) / .4))


def reveal(g, t):
    g.stage(t); g.glow(CX, 400, 420, "#ffe6b0", .5); g.box(Cam(.5 + t * .1, -.3, 100, CX, 640), -.75, .75, -.2, 1.6, -.75, .75, "#5a4636"); g.can(CX, 400, .95, GOLD); g.crowd(t)


def pocket(g, t, x=CX, y=250, k=1.0):
    """주머니 라디오"""
    c = g.c; c.save(); c.translate(x, y); c.scale(k, k); g.rr(-146, 26, 320, 480, 30, "#000000", a=.5, soft=20); g.rr(-160, 0, 320, 480, 30, sh=lin((-160, 0), (160, 480), ["#f7efdc", "#d8c8a4", "#9c8a66"]), edge="#fff8e6")
    for r in range(9):
        for q in range(9): g.oval(-104 + q * 26, 226 + r * 26, 7, 7, "#3a3022")
    g.oval(54, 112, 74, 74, sh=lin((-20, 38), (128, 186), ["#ffe6a8", "#b98a3a", "#5a3f14"])); g.oval(54, 112, 48, 48, sh=lin((10, 70), (100, 160), ["#8a6420", "#ffe0a0"])); g.orb(-94, 62, 24, GOLD); g.line([(54, 112), (90, 78)], "#3a2a10", 7); c.restore()


def still(g, t):
    g.back("#3a2c1c", "#070504", CX, 420, 1100, t=t); g.glow(CX, 420, 640, "#ffd9a0", .35); g.oval(CX + 10, 770, 230, 24, "#000000", a=.7, soft=18); pocket(g, t, CX, 250 - 6 * sin(t * .8), 1.05)


def prize(g, t, s):
    g.back("#3a2c10", "#080602", CX, 360, 1100, t=t); g.glow(CX, 260, 620, GOLD, .3)
    for k, n in enumerate(("William Shockley", "John Bardeen", "Walter Brattain")): a = ease((s - k * .5) / .6); x = CX + (k - 1) * 520; bust(g, x, 480, .95, t, "#ffcf6a", max(.2, a), k * 2); g.hd(n, x, 655, 46, WH, "serif", "c", a)


# ---------------------------------------------------------------- 장면
def open_(g, t, L):
    i = L.i
    if i <= 1:
        g.stage(t); q = L.q(0, 9); g.player(CX, 500, .8 + .06 * q, t, i == 1)
        if i == 1: g.wave(260, 1660, 250, 60 * ease(L.q(1, 1.5)), t)
        g.crowd(t)
        if i == 0: g.place("May 10, 1954", "Dayton, Ohio", t - .5, y=150)
    elif i <= 5:
        s4 = L.s(4); q = {2: ease((L.s(2) - 1.4) / 1.6), 3: 1, 4: 1 - ease(s4 / .8) if s4 < 1.3 else ease((s4 - 1.6) / 1.2), 5: 1}[i]
        ge = i < 4 or i == 4 and s4 < 1.05; play = i in (2, 5) or i == 4 and s4 > 1.2
        g.back("#1c2436" if play else "#141824", t=t); g.player(560, 560, .92, t, play); g.beaker(1420, 470, .98, t, q, "#a99bd6" if ge else "#7fc9c0")
        amp = 62 if play else 62 * max(0, 1 - L.s(3) / .4) if i == 3 else 0
        g.wave(180, 960, 290, amp, t, GOLD if play else "#6b7688")
        if i == 3: g.hd("Silence", 560, 190, 72, "#c4ccda", "serif", "c", ease((L.s(3) - .5) / .5))
        if i == 5: g.hd("The music plays on", 560, 140, 60, "#ffd98a", "serif", "c", ease((L.s(5) - .8) / .6))
    elif i == 6:
        g.back("#2a2144", t=t); g.glow(CX, 380, 520, GE, .35); g.can(CX, 350, 2.0, "#a99bd6", .5); lab(g, "Germanium  Ge", CX, 770, 84, "#e0d6fb", a=ease(L.s(6) / .8), kind="serif")
    elif i == 7:
        g.back("#2c2114", "#090604", CX, 700, 1200, False); sand(g, t)
    else:
        g.back("#0f3a3a", t=t); g.glow(CX, 380, 560, SI, .4 + .4 * max(0, 1 - L.s(8) / .6)); g.can(CX, 350, 2.0, "#7fc9c0", .5); lab(g, "Silicon  Si", CX, 760, 100, "#cdf6ef", a=ease(L.s(8) / .7), kind="serif")


def sand(g, t):
    rng = np.random.default_rng(3)
    for k in range(5):
        x = np.linspace(-20, 1940, 40); y = 640 + k * 62 + 46 * np.sin(x * .0032 + k * 1.9) + 14 * np.sin(x * .011 + k)
        g.poly(list(zip(x, y)) + [(1940, 960), (-20, 960)], sh=lin((0, 600 + k * 60), (0, 800 + k * 60), [mix("#5b4222", "#e3b56a", k / 4), mix("#1b120a", "#6b4a22", k / 4)]))
    u, v, z = rng.random(900), rng.random(900), rng.random(900)
    for a, b, d in zip(u, v, z):
        y = (b * 900 + t * (170 + 330 * d)) % 900; x = 960 + (a - .5) * (150 + y * .5) + 10 * sin(t * 2 + a * 60); r = 1 + 2.6 * d
        g.c.drawCircle(x, y, r, K(AntiAlias=True, Color=col(mix("#a87a3a", "#ffeec4", d), .35 + .6 * d)))
    for a, b in zip(u[:26], v[:26]): g.glow(a * 1920, 660 + b * 240, 16, "#fff2c8", .5 * max(0, sin(t * 2 + a * 40)))


def title(g, t, L):
    cam = Cam(.5 + t * .12, .32, 520 + 24 * t, CX, 500); g.back("#0c2b33", t=t); g.crystal(cam); g.c.drawPaint(K(Color=col("#03060b", .66)))
    g.hd("Semiconductor", CX, 270, 190, WH, "serif", "c", ease((t - .4) / .9)); w = 760 * ease((t - .9) / 1); g.bar(CX - w / 2, 560, w, 3, GOLD)
    g.hd("Part 1   How Sand Became a Switch", CX, 600, 58, "#ffd98a", "serif", "c", ease((t - 1.4) / .8))


def chip(g, t, q, dim=1):
    """끝없이 이어지는 트랜지스터 들판 위를 난다"""
    cam = Cam(.5, -.62, 150 + 60 * q, CX, 560, 1500); y0 = t * 1.1
    for j in range(16, -10, -1):
        for i in range(-13, 14):
            x, z = i * 1.0, j - y0 % 1; r = (i * 31 + (j + int(y0)) * 17) % 7
            p = cam([(x, 0, z)])[0]
            if not (-150 < p[0] < 2070 and 40 < p[1] < 1000): continue
            f = max(0, min(1, (p[3] + 900) / 3200)); c = mix(("#1d5f66", "#23767a", "#2a5c86")[r % 3], "#050a10", f * .85 + (1 - dim) * .5); h = .1 + .05 * (r % 4)
            g.box(cam, x - .36, x + .36, -h, 0, z - .36, z + .36, c, edge=.35 * (1 - f))
            if sin(t * 5 + r * 2 + i) > .3: a = cam([(x, -h, z)])[0]; g.glow(a[0], a[1], 60 * a[2], "#6ff0e0", .5 * (1 - f) * dim)


def today(g, t, L):
    i = L.i
    if i == 0:
        g.back("#13263c", t=t); k = 1 + .1 * L.q(0, 5); w, h = 1060 * k, 520 * k; x, y = CX - w / 2, 490 - h / 2
        g.rr(x - 6, y + 40, w + 12, h, 60, "#000000", a=.6, soft=20); g.rr(x, y, w, h, 58, sh=lin((x, y), (x + w, y + h), ["#8d98a8", "#20252e", "#59626f"])); g.rr(x + 9, y + 9, w - 18, h - 18, 50, "#030406")
        g.c.save(); g.c.clipRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x + 22, y + 22, w - 44, h - 44), 38, 38), True); g.c.drawPaint(K(Shader=rad(CX, 480, 640, ["#2a4468", "#0c1522"]))); g.player(CX, 540 * 1.0, .72 * k, t, True); g.wave(x + 60, x + w - 60, 330, 40, t); g.poly([(x, y), (x + w * .45, y), (x + w * .2, y + h), (x, y + h)], sh=lin((x, y), (x + w * .4, y), [col("#ffffff", .10), col("#ffffff", .02)])); g.c.restore()
    elif i == 1:
        g.back("#0a1a22", dust=False); chip(g, t, L.q(1, 5), 1 - .55 * ease((L.s(1) - 1.2) / .6)); a = ease((L.s(1) - 1.4) / .7); big(g, "Over 10 billion", 360, 140, a=a, sub="transistors in the main chip of a recent smartphone")
    elif i == 2:
        g.back("#0f3a3a", t=t); g.glow(CX, 330, 520, SI, .35); g.can(CX, 310, 1.75, "#a9b8c6", .5); lab(g, "Transistor", CX, 660, 116, a=ease(L.s(2) / .6), kind="serif"); lab(g, "transistor", CX, 822, 36, "#9aa6bb", a=ease((L.s(2) - .5) / .6))
    elif i == 3:
        g.back(t=t); on = L.s(3) > 2 and int((L.s(3) - 2) / 1.1) % 2 == 0; circuit(g, t, on); lab(g, "On" if on else "Off", CX, 660, 84, "#ffd98a" if on else "#aeb8c9", kind="serif")
    else: shot(g, "trio", L.q(4, 6), (.5, .45, 1.0), (.5, .4, 1.15), .2, trio3, t)


def circuit(g, t, on, y=430):
    c = GOLD if on else "#566074"; g.line([(330, y), (800, y)], c, 9, glow=1 if on else 0); g.line([(1110, y), (1440, y)], c, 9, glow=1 if on else 0)
    a = 0 if on else -.55; g.line([(810, y), (810 + 300 * cos(a), y + 300 * sin(a))], "#20262f", 26); g.line([(810, y - 3), (810 + 300 * cos(a), y - 3 + 300 * sin(a))], "#dfe6f0", 13)
    for x in (806, 1112): g.orb(x, y, 24, "#cfa65a")
    if on:
        for k in range(12): g.el(340 + (k * 92 + t * 320) % 1090, y, 9)
    g.bulb(1510, y - 40, 1.25, 1.0 if on else 0)


def valve(g, x, y, k, t, grid):
    """진공관 속: 뜨거운 음극에서 위쪽 금속판으로 전자가 난다"""
    g.glow(x, y + 170 * k, 330 * k, "#ff7a2a", .45); gate = .5 + .5 * sin(t * 2.2) if grid else 1
    g.rr(x - 120 * k, y + 280 * k, 240 * k, 80 * k, 14, sh=lin((x - 120 * k, 0), (x + 120 * k, 0), ["#14100e", "#6b5a4e", "#2a2320", "#0c0a09"]))
    for u in (-70, -25, 25, 70): g.line([(x + u * k, y + 360 * k), (x + u * k, y + 400 * k)], "#c9b27a", 9 * k)
    for u in (-1, 1): g.line([(x + u * 84 * k, y + 280 * k), (x + u * 84 * k, y - 186 * k)], "#6b7688", 5 * k)
    g.rr(x - 100 * k, y - 216 * k, 200 * k, 46 * k, 8, sh=lin((x - 100 * k, 0), (x + 100 * k, 0), ["#3f4754", "#e8edf5", "#8d98a8", "#30363f"]))
    if grid:
        for j in range(9): g.orb(x + (-88 + j * 22) * k, y + 30 * k, 6.5 * k, GOLD)
    g.line([(x + u * k, y + (196 + (14 if n % 2 else -14)) * k) for n, u in enumerate(range(-66, 67, 12))], "#ffdca0", 7 * k, 1, 1.4)
    for j in range(26):
        q = (t * .7 + j / 26) % 1
        if q < .4 or j / 26 < gate: g.el(x + (((j * 53) % 150) - 75) * k, y + (170 - 330 * q) * k, 7 * k, min(1, q * 6))
    p = skia.Path(); p.moveTo(x - 140 * k, y + 290 * k); p.lineTo(x - 140 * k, y - 200 * k); p.cubicTo(x - 140 * k, y - 340 * k, x + 140 * k, y - 340 * k, x + 140 * k, y - 200 * k); p.lineTo(x + 140 * k, y + 290 * k)
    g.c.drawPath(p, K(AntiAlias=True, Shader=lin((x - 140 * k, 0), (x + 140 * k, 0), [col("#cfe6ff", .34), col("#cfe6ff", .02), col("#cfe6ff", .02), col("#cfe6ff", .22)], [0, .2, .8, 1]))); g.c.drawPath(p, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=4 * k, Color=col("#e3f1ff", .65)))
    g.rr(x - 112 * k, y - 190 * k, 20 * k, 400 * k, 10 * k, "#ffffff", a=.22)


def tube(g, t, L):
    i = L.i
    if i == 0: shot(g, "tubes", L.q(0, 6), (.5, .5, 1), (.45, .5, 1.18), 0, shelf, t, None, -t * 6); g.place("The 1940s", "The age of vacuum tubes", t - .5, 110, 150)
    elif i <= 2:
        g.back("#2a1a14", t=t); valve(g, 640 if i == 2 else CX, 480, 1.0, t, i == 2)
        if i == 1:
            for s, y, c, d in (("Glass tube, no air", 200, "#d9ecff", 0), ("Electrons", 430, E, 2.6), ("Red-hot metal", 650, "#ffb48a", 1.4)):
                a = ease((L.s(1) - d) / .5); lab(g, s, 1230, y, 42, c, "l", a); g.line([(1120, y + 28), (1210, y + 28)], c, 2, a * .7)
        else:
            k = ease(L.q(2, 2)); g.wave(120, 480, 510, 16, t); g.wave(820, 1800, 320, 130 * (.4 + .6 * k), t, E, 8, .016); lab(g, "Small signal", 300, 560, 40, "#ffd98a"); lab(g, "Large current", 1310, 540, 50, E)
    elif i == 3: g.photo("eniac1", L.q(3, 7), (.5, .5, 1), (.42, .45, 1.2)); g.place("Completed in 1945", "ENIAC · about 18,000 vacuum tubes", L.s(3) - .3)
    elif i == 4:
        g.photo("eniac1", L.q(4, 6), (.7, .5, 1.5), (.5, .5, 1.5), .5)
        for k, (a, b) in enumerate((("27 metric tons", "weight"), ("150 kW", "power"))): e = ease((L.s(4) - k * 1.6) / .6); g.hd(a, 620 + k * 680, 400, 124, WH, "serif", "c", e); g.hd(b, 620 + k * 680, 570, 38, "#ffd98a", "body", "c", e)
    else: shot(g, "eniac_tube", L.q(5, 6), (.5, .4, 1), (.5, .45, 1.22), 0, shelf, t, (2, 3)); g.name("Hunting for the dead tube", "About one every two days, even after improvements", L.s(5) - .4, 110, 150)


def bell(g, t, L):
    i = L.i
    if i == 0: shot(g, "call", L.q(0, 6), (.5, .5, 1), (.55, .45, 1.15), 0, phone, t); g.name("AT&T, the phone company", "Parent company of Bell Labs", L.s(0) - 1.6)
    elif i == 1:
        g.back("#2b2438", "#07070d", CX, 760, 1300, False); g.poly([(0, 760), (500, 730), (1100, 770), (1920, 735), (1920, 940), (0, 940)], "#05060a"); X = (120, 540, 960, 1380, 1800)
        for a, b in zip(X, X[1:]): u = np.linspace(0, 1, 20); g.line(list(zip(a + (b - a) * u, 470 + 60 * 4 * u * (1 - u) * .5)), "#59627a", 3)
        for x in X: g.rr(x - 8, 440, 16, 340, 3, "#0b0d14", edge="#3a4260", ew=1); g.rr(x - 70, 466, 140, 11, 2, "#0b0d14", edge="#3a4260", ew=1); [g.orb(x + d, 460, 8, "#5f8fa8") for d in (-58, 58)]
        for a, b in zip(X, X[1:]):
            x = np.arange(a, b, 6); g.line(list(zip(x, 320 + np.sin(x * .085 - t * 10) * 78 * (1 - (x - a) / 500))), E, 5, 1, 1)
            if a > 120: g.glow(a, 320, 110, GOLD, .7); g.orb(a, 320, 24, GOLD)
        lab(g, "Boosted", CX, 170, 48, "#ffd98a", a=ease((L.s(1) - 2.2) / .5), kind="serif")
    elif i == 2:
        if L.s(2) < 2: shot(g, "tubes", L.q(2, 4), (.7, .5, 1.5), (.65, .5, 1.6), 0, shelf, t, None, t * 6)
        else: shot(g, "board2", (L.s(2) - 2) / 5, (.45, .5, 1), (.55, .5, 1.15), 0, board, L.s(2))
    elif i == 3: solo(g, t); note(g, "Illustration, not an actual likeness"); g.name("Mervin Kelly", "Physicist who led research at Bell Labs", L.s(3) - .3, 1130, 420)
    elif i == 4:
        g.back(t=t)
        for k, s in enumerate(("Not hot", "No moving parts", "Solid")):
            a = ease((L.s(4) - k * 1.0) / .5); x = 460 + k * 500; y = 440 + 24 * (1 - a)
            if a <= 0: continue
            if k == 0:
                g.glow(x, y, 260, "#ff7a2a", .5 * a); g.line([(x - 90 + n * 18, y + (34 if n % 2 else -34)) for n in range(11)], "#ffdca0", 9, a, 1.3)
            elif k == 1:
                th = t * .9; pts = [(x + (150 if n % 4 in (1, 2) else 116) * cos(th + n * pi / 20), y + (150 if n % 4 in (1, 2) else 116) * sin(th + n * pi / 20)) for n in range(40)]
                g.poly(pts, sh=lin((x - 150, y - 150), (x + 150, y + 150), ["#eef2f8", "#7c8798", "#2f3642"]), a=a); g.oval(x, y, 46, 46, "#0c121c", a=a)
            else: g.glow(x, y, 300, SI, .45 * a); g.box(Cam(t * .5, -.42, 150, x, y), -.7, .7, -.7, .7, -.7, .7, SI, a)
            if k < 2: g.line([(x - 150, y - 150), (x + 150, y + 150)], "#ff4d5e", 13, a, .8)
            lab(g, s, x, 680, 48, a=a)
    else: g.back("#0c3338", t=t); g.crystal(Cam(t * .15, .3, 460, CX, 500)); g.c.drawPaint(K(Color=col("#03060b", .6))); big(g, "Semiconductor", 350, 190, a=ease(L.s(5) / .8), sub="semiconductor", ya=20)


def bar(g, t, y, kind, n, x0=180, x1=1600, k=1.0):
    """전자가 흐르거나 흐르지 않는 막대"""
    c = {"cu": "#c8743a", "glass": "#8fb9d6", "semi": SI}[kind]; s = 100 * k; cam = Cam(0, -.28, s, (x0 + x1) / 2, y, 9000); h = (x1 - x0) / 2 / s; a = {"cu": .5, "glass": .22, "semi": .36}[kind]
    g.box(cam, -h, h, -.75, .75, -.8, .8, c, a, front=False)
    for j in range(int(n)):
        u = ((j * 397.3) % 1000 / 1000 + t * .11) % 1; v = ((j * 71) % 100 / 100 - .5) * 1.15; q = cam([(-h + .2 + u * (2 * h - .4), v + .08 * sin(t * 5 + j), ((j * 37) % 10 - 5) / 9)])[0]; g.el(q[0], q[1], 9 * k, min(1, u * 14, (1 - u) * 14))
    g.box(cam, -h, h, -.75, .75, -.8, .8, c, a * .55, back=False)


def what(g, t, L):
    i = L.i; g.back(t=t); s = L.s(i)
    if i == 1: bar(g, t, 470, "cu", 60); g.bulb(1740, 430, .95, 1); lab(g, "Conductor   Copper", 890, 190, 84, "#ffc79a", kind="serif"); lab(g, "Free-moving electrons", 890, 640, 42, E, a=ease((s - 1.5) / .5))
    elif i == 2: bar(g, t, 470, "glass", 0); g.bulb(1740, 430, .95, 0); lab(g, "Insulator   Glass", 890, 190, 84, "#cfe6f7", kind="serif"); lab(g, "Almost no free electrons", 890, 640, 42, "#aeb8c9", a=ease((s - 1.2) / .5))
    elif i == 3:
        for y, (k, n, m, c, d) in enumerate((("glass", 0, "Insulator", "#cfe6f7", 0), ("semi", 9, "Semiconductor", "#a9f0e6", .8), ("cu", 52, "Conductor", "#ffc79a", .2))): bar(g, t, 270 + y * 240, k, n, 640, 1720, .82); lab(g, m, 380, 225 + y * 240, 72, c, kind="serif", a=ease((s - d) / .5))
    elif i >= 4:
        q = .12 if i == 4 else .5 - .5 * cos(s * 1.7); bar(g, t, 350, "semi", 4 + 58 * q); g.bulb(1740, 310, .95, q); x, y = CX, 700
        g.oval(x, y + 14, 128, 128, "#000000", a=.6, soft=20); g.oval(x, y, 124, 124, sh=lin((x - 90, y - 90), (x + 90, y + 90), ["#eef2f8", "#59626f", "#1c2129"])); g.oval(x, y, 98, 98, sh=lin((x - 70, y - 70), (x + 70, y + 70), ["#3d4552", "#a9b4c4"]))
        for n in range(11): a = -2.35 + n * .47; on = n <= q * 10; g.line([(x + sin(a) * 142, y - cos(a) * 142), (x + sin(a) * 164, y - cos(a) * 164)], GOLD if on else "#3f4858", 7, 1, 1 if on else 0)
        a = -2.35 + 4.7 * q; g.line([(x + sin(a) * 40, y - cos(a) * 40), (x + sin(a) * 88, y - cos(a) * 88)], "#ffcf5a", 11, 1, 1)
        if i == 5: lab(g, "We can change it", 1430, 672, 56, "#ffd98a", kind="serif", a=ease((s - .8) / .6))
    chap(g, L, 1, "What Is a Semiconductor?")


def fly(g, u, q0, k=0, a=1.0):
    """결합에서 빠져나온 전자"""
    g.el(q0[0] + u * (110 + k * 34) * (1 if k % 2 else -1), q0[1] - 60 * sin(u * 1.6 + k) - 14 * u, 13, a * max(0, 1 - u / 6))


def silicon(g, t, L):
    i, s = L.i, L.s(L.i); g.back("#0e2a35", t=t); cam = Cam(.42 + t * .05, .26, 390, CX if i < 4 else 760, 500)
    if i == 1:
        q = ease(L.q(1, 1.6)); X = 220
        for w, c, m, tc in ((46, "#4d86c6", "Oxygen", "#06101c"), (28, SI, "Silicon", "#04211d"), (26, "#7a6650", "Others", WH)):
            W1 = 1480 * w / 100; v = max(0, min(W1, 1480 * q - (X - 220))); g.rr(X, 410, max(1, v - 6), 170, 10, sh=lin((0, 410), (0, 580), [mix(c, "#ffffff", .3), c, mix(c, "#000000", .45)])); lab(g, m, X + W1 / 2, 460, 52, tc, a=ease((s - 1.2) / .5), kind="sub"); X += W1
        lab(g, "Elements in Earth's crust (approx., by weight)", CX, 300, 42); lab(g, "about 28%", 220 + 1480 * .6, 610, 80, "#a9f0e6", a=ease((s - 1.8) / .5), kind="serif")
    elif i == 2:
        g.glow(CX, 490, 420, SI, .35)
        for th in (0, 1.05, 2.1): g.c.save(); g.c.translate(CX, 490); g.c.rotate(th * 57.3); g.oval(0, 0, 330, 118, None, a=.35, edge="#9fdcff", ew=2); g.c.restore()
        g.orb(CX, 490, 104, SI); lab(g, "Si", CX, 432, 92, "#04211d", kind="sub")
        for k in range(4):
            if s > .7 + k * .3: th, a = (0, 1.05, 2.1, 0)[k], t * 1.3 + k * 1.7 + (pi if k == 3 else 0); x, y = 330 * cos(a), 118 * sin(a); g.el(CX + x * cos(th) - y * sin(th), 490 + x * sin(th) + y * cos(th), 18)
        lab(g, "4 outer electrons", 1390, 460, 54, E, "l", ease((s - 1.6) / .5), "serif"); note(g)
    elif i in (3, 4, 5):
        c0, w = walk(); h = ease(s / 1.5) if i == 5 else 0; miss = (w[1], w[3], w[4]) if h > .9 else (); bonds = lattice()[1]
        near = tuple(j for j, b in enumerate(bonds) if c0 in b) if i == 3 and s > .5 else ()
        if h: g.glow(CX, 500, 900, "#ff5a2a", .16 * h)
        q, mq = g.crystal(cam, jig=.022 * h, t=t, miss=miss, hot=near)
        if near: g.glow(q[c0][0], q[c0][1], 150, GOLD, .5)
        for k, j in enumerate(miss): fly(g, s - 1.4, mq[j], k)
        if i > 3: g.shade(); g.hd("All locked in" if i == 4 else "Turn up the heat", 1540, 450, 80, "#ffb48a" if i == 5 else "#dfe8f2", "serif", "c", ease((s - .8) / .5))
        note(g)
    elif i >= 6:
        hot = 0 if i == 6 else ease(s / 1.6)
        for x, c, m, a1, a2 in ((520, GE, "Germanium", "Holds on loosely", "Current leaks out"), (1400, SI, "Silicon", "Holds on tighter", "Holds firm")):
            z = dict(nx=2, ny=2, nz=1); n = len(lattice(**z)[1]); ms = tuple(range(2, n, 5))[:7] if c == GE else (7,); ms = ms if hot > .5 else ()
            if hot: g.glow(x, 500, 520, "#ff5a2a", .14 * hot)
            _, mq = g.crystal(Cam(.4 + t * .06, .24, 205, x, 520), c, .1, .035 * hot * (1 if c == GE else .5), t, miss=ms, size=z)
            for k, j in enumerate(ms): fly(g, (s - .9 + k * .37) % 3.2, mq[j], k)
            lab(g, m, x, 170, 66, mix(c, "#ffffff", .55), kind="serif"); lab(g, a2 if i == 7 else a1, x, 800, 44, "#ffb48a" if i == 7 and c == GE else "#cdeee8", a=ease((s - (1 if c == GE else 1.5)) / .5))
    chap(g, L, 2, "The Silicon Crystal")


def doping(g, t, L):
    i, s = L.i, L.s(L.i); g.back("#0e2a35", t=t); cam = Cam(.42 + t * .04, .26, 400, 740, 500); c0, w = walk(); A, B = GOLD, "#ff7f96"
    side = lambda a, b, c: (g.shade(), g.hd(a, 1560, 400, 100, c, "serif", "c", ease((s - .2) / .5)), g.hd(b, 1560, 555, 38, WH, "body", "c", ease((s - .7) / .5)))
    if 1 <= i <= 3:
        on = i > 1 or s > 1.2; q, mq = g.crystal(cam, t=t, sub={c0: A} if on else None); x, y = q[c0][:2]
        if i == 1 and s > 1.2: g.glow(x, y, 500 * min(1, (s - 1.2) * 2), "#fff0c0", max(0, .8 - (s - 1.2)))
        if i == 2: a = t * 2; g.oval(x, y, 92, 40, None, a=.4, edge=E); g.el(x + 92 * cos(a), y + 40 * sin(a), 17); side("Phosphorus  P", "5 outer electrons: one to spare", "#ffd98a")
        if i == 3: u = (s * .3) % 1; g.el(x + u * 620, y - 60 - 40 * sin(u * 9), 18, min(1, (1 - u) * 5)); side("N-type", "The spare electron carries current", "#9cc8ff")
        note(g)
    elif 4 <= i <= 6:
        k = 0 if i == 4 else min(len(w) - 1, int(max(0, s) / .8)) if i == 5 else int(max(0, s) / .55) % len(w)
        q, mq = g.crystal(cam, t=t, sub={c0: B}, miss=(w[k],)); f = max(0, s) / (.8 if i == 5 else .55) % 1; a, b = mq[w[k]][:2], mq[w[max(0, k - 1)]][:2]
        z = a if i == 4 else b + (a - b) * ease(f / .5); g.hole(z[0], z[1], 20)
        if i == 4: side("Boron  B", "3 outer electrons: one short", "#ffb9c5"); g.hd("empty spot", z[0], z[1] + 40, 38, "#ffc08a", "sub", "c", ease((s - 2) / .4))
        if i == 5: side("Hole", "The empty spot moves over", "#ffbf8f")
        if i == 6: side("P-type", "Holes carry current", "#ff9aa9")
        note(g)
    elif i == 7:
        cm = Cam(.55, -.6, 62, 620, 470, 2200)
        for z in range(9, -10, -1):
            P1 = cm([(x * .62, 0, z * .62) for x in range(-10, 11)])
            for n, p in enumerate(P1): h = z == 1 and n == 12; (g.glow(p[0], p[1], 90, GOLD, .9) if h else None); g.orb(p[0], p[1], (17 if h else 13) * p[2], GOLD if h else SI, 1, 0 if h else .1 + .5 * (z + 9) / 18)
        lab(g, "1 in a million", 620, 790, 48, "#ffd98a", a=ease((s - .8) / .5), kind="serif"); q = ease((s - 3) / 1.2)
        for x, h, c, m in ((1320, 10, "#8d99ac", "Pure"), (1560, 10 + 460 * q, GOLD, "Doping")): g.rr(x - 60, 750 - h, 120, h, 6, sh=lin((x - 60, 0), (x + 60, 0), [mix(c, "#ffffff", .4), c, mix(c, "#000000", .55)])); lab(g, m, x, 770, 42)
        if q > .1: g.glow(1560, 750 - 460 * q, 160, GOLD, .5)
        lab(g, "~1,000,000×", 1400, 160, 76, a=ease((s - 3.6) / .5), kind="serif"); note(g, "Calculated at room temperature; bars not to scale")
    chap(g, L, 3, "Doping")


def rock(g, x, y, k, tint=0):
    """금이 간 실리콘 막대"""
    a = [(-380, -60), (-300, -96), (-20, -92), (-44, -20), (-8, 34), (-30, 92), (-340, 84), (-392, 20)]; b = [(6, -94), (310, -88), (386, -40), (372, 52), (300, 90), (-4, 94), (16, 34), (-20, -20)]
    g.oval(x, y + 110 * k, 420 * k, 30 * k, "#000000", a=.7, soft=20)
    for pts, c in ((a, P), (b, N)):
        q = [(x + u * k, y + v * k) for u, v in pts]; c = mix("#6d7788", c, tint); g.poly(q, sh=lin((x, y - 96 * k), (x, y + 96 * k), [mix(c, "#ffffff", .5), c, mix(c, "#000000", .7)], [0, .35, 1]), edge=mix(c, "#ffffff", .5), ea=.6)
    for u, v, w, h in ((-330, -40, 130, 50), (-190, -70, 90, 66), (-280, 24, 150, 36), (70, -66, 120, 60), (210, -44, 110, 70), (90, 16, 170, 44)):
        g.poly([(x + u * k, y + v * k), (x + (u + w) * k, y + (v - 10) * k), (x + (u + w * .8) * k, y + (v + h) * k), (x + (u + w * .2) * k, y + (v + h * .8) * k)], sh=lin((x + u * k, y + v * k), (x + (u + w) * k, y + (v + h) * k), [col("#ffffff", .2), col("#ffffff", .01)]))


def ohl(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: g.back(t=t); d = 2.2 * (1 - ease(L.q(0, 2.6))); slab(g, t, 440, -3.4 - d, -d, P, "p"); slab(g, t, 440, d, 3.4 + d, N, "n"); lab(g, "P-type", 640 - d * 125, 640, 80, "#ff9aa9", kind="serif"); lab(g, "N-type", 1280 + d * 125, 640, 80, "#9cc8ff", kind="serif"); return
    if i == 5: g.back("#1a2030", t=t); g.quote(["I even thought my leg was being pulled."], "Walter Brattain, 1964 interview (quoted by PBS)", s, 420, 76); return
    g.back("#161c28", "#040508", 800, 700, 1100, False); g.poly([(0, 700), (1920, 700), (1920, 940), (0, 940)], sh=lin((0, 700), (0, 900), ["#2b221c", "#0c0907"]))
    lit = i == 2 and s > 1.2 or i == 3 and s > 2.2 or i == 4; q = {1: 0, 2: .55 * ease((s - 1.3) / .4), 3: 0, 4: .95 * ease(s / .45) - .06 * sin(s * 14) * np.exp(-s * 2.2), 6: 0}[i]
    if i != 6: g.line([(500, 660), (470, 800), (1000, 830), (1440, 820), (1490, 640)], "#a8532e", 8, sm=True); g.line([(1120, 660), (1180, 780), (1400, 780), (1530, 640)], "#2f3a4c", 8, sm=True); g.meter(1510, 480, 1.0, max(0, q))
    rock(g, 800, 620, 1.05, ease(s / 1.5) if i == 6 else 0)
    if i in (2, 3, 4):
        if lit: g.c.drawPath(path([(395, 330), (420, 296), (1010, 540), (640, 580)]), K(AntiAlias=True, BlendMode=PLUS, MaskFilter=blur(18), Shader=lin((400, 310), (850, 570), [col("#fff0c0", .85), col("#ffdf90", .3)]))); g.glow(800, 560, 330, "#ffe6a0", .6); g.glow(410, 312, 130, "#fff6d8", .9)
        g.c.save(); g.c.translate(400, 306); g.c.rotate(33); g.rr(-330, -34, 270, 68, 14, sh=lin((0, -34), (0, 34), ["#7c8798", "#d8dfe9", "#3a4250", "#171b22"], [0, .25, .7, 1])); g.poly([(-64, -34), (0, -58), (0, 58), (-64, 34)], sh=lin((0, -58), (0, 58), ["#98a4b5", "#eef2f8", "#4a5260", "#1b2028"], [0, .25, .7, 1])); g.oval(0, 0, 14, 58, "#fff6d8" if lit else "#59626f"); g.rr(-210, -42, 44, 14, 6, "#c23a40"); g.c.restore()
    if i == 1: g.name("Russell Ohl", "Bell Labs, 1940", s - .4, 110, 160); g.hd("crack", 800, 420, 52, "#ffd98a", "serif", "c", ease((s - 2.4) / .5)); g.arrow(800, 495, 800, 530, GOLD, 5, ease((s - 2.4) / .5))
    if i == 3: g.place("March 6, 1940", "Kelly's office, Bell Labs", s - .2, 800, 150)
    if i == 4: g.hd("about 0.5 V", 1510, 150, 100, WH, "serif", "c", ease((s - .5) / .4))
    if i == 6: lab(g, "P-type", 560, 420, 80, "#ff9aa9", kind="serif", a=ease((s - .5) / .5)); lab(g, "N-type", 1040, 420, 80, "#9cc8ff", kind="serif", a=ease((s - 1.4) / .5)); a = ease((s - 2.6) / .5); g.line([(796, 300), (796, 520)], GOLD, 4, a, 1); lab(g, "An accidental border", 800, 210, 58, "#ffd98a", a=a, kind="serif")


SC = Cam(.0, -.34, 125, CX, 440, 5200)


def slab(g, t, cy, x0, x1, c, kind, n=16, flow=0, cam=None, h=.95, d=1.1, seed=0):
    """비치는 반도체 토막과 그 속의 전하. flow: 초마다 옮겨 가는 칸(오른쪽이 양수)"""
    cam = cam or Cam(0, -.34, 125, CX, cy, 5200); L0 = x1 - x0; a = .62
    if L0 < .06: return
    g.box(cam, x0, x1, -h, h, -d, d, c, a, front=False)
    for k in range(n):
        u = ((k * 61 + seed * 13) % 97 / 97 + t * flow / max(L0, .5)) % 1; y = ((k * 43 + 7) % 89 / 89 - .5) * 1.6 * h; z = ((k * 29) % 71 / 71 - .5) * 1.6 * d
        q = cam([(x0 + .12 + u * (L0 - .24) + (0 if flow else .05 * sin(t * 2 + k)), y + .04 * cos(t * 2.4 + k), z)])[0]; A = min(1, u * 9, (1 - u) * 9) if flow else 1
        (g.hole if kind == "p" else g.el)(q[0], q[1], 11 if kind == "p" else 10, A)
    g.box(cam, x0, x1, -h, h, -d, d, c, .26, back=False)


def pn(g, t, L):
    i, s = L.i, L.s(L.i); g.back(t=t)
    if 1 <= i <= 3:
        w = {1: .75 * ease((s - .8) / 1.6), 2: .75 - .68 * ease(s / 1.6), 3: .75 + 1.1 * ease(s / 1.4)}[i]; fl = i == 2 and s > 1.5; cy = 400; r = 4.2
        if i > 1:
            c = GOLD if fl else "#59627a"; g.line([(440, cy), (200, cy), (200, 790), (820, 790)], c, 7, 1, .7 * fl); g.line([(1100, 790), (1720, 790), (1720, cy), (1480, cy)], c, 7, 1, .7 * fl); g.bulb(1720, 560, .8, 1 if fl else 0)
            g.rr(820, 745, 280, 90, 14, sh=lin((820, 0), (1100, 0), ["#c98a2e", "#ffd98a", "#8a5a1a"] if i == 2 else ["#2a3240", "#8d99ac", "#1b2028"])); a, b = ("+", "−") if i == 2 else ("−", "+"); lab(g, a, 865, 742, 70, "#10141c", kind="sub"); lab(g, b, 1055, 742, 70, "#10141c", kind="sub")
        slab(g, t, cy, -r, -w, P, "p", 20, .8 if fl else 0); slab(g, t, cy, -w, w, "#5a6678", "x", 0); slab(g, t, cy, w, r, N, "n", 20, -.8 if fl else 0)
        if fl: g.glow(CX, cy, 170 + 30 * sin(t * 14), "#ffe9b0", .55)
        lab(g, "P-type", 560, 128, 66, "#ff9aa9", kind="serif"); lab(g, "N-type", 1360, 128, 66, "#9cc8ff", kind="serif")
        if i == 1: lab(g, "Nothing here to carry current", CX, 640, 52, "#ffd98a", a=ease((s - 2.2) / .5), kind="serif"); g.arrow(CX, 635, CX, 570, GOLD, 6, ease((s - 2.2) / .5))
        else: lab(g, "Flowing" if i == 2 else "Blocked", CX, 600, 84, "#ffd98a" if i == 2 else "#c4ccda", kind="serif", a=ease((s - 1.5) / .4))
        note(g)
    elif i == 4:
        f = s % 3.2 < 1.7; a = ease((s % 3.2) / .4) if f else 1 - ease((s % 3.2 - 1.7) / .3)
        for y in (290, 650): g.rr(200, y - 9, 1520, 18, 9, sh=lin((0, y - 9), (0, y + 9), ["#dfe6f0", "#59626f", "#20262f"]))
        g.line([(CX, 300), (CX + 340 * sin(a * 1.2), 300 + 340 * cos(a * 1.2))], "#6b4a16", 26); g.line([(CX - 4, 300), (CX - 4 + 340 * sin(a * 1.2), 298 + 340 * cos(a * 1.2))], GOLD, 14, 1, .6); g.orb(CX, 300, 24, METAL)
        for k in range(12): q = (s * .42 + k / 12) % 1; g.el(230 + (1420 if f else 660) * q, 400 + (k * 73) % 200, 13, min(1, q * 8, (1 - q) * 8 if f else 1))
        lab(g, "Diode", CX, 725, 90, "#ffd98a", kind="serif", a=ease((s - 1.4) / .5))
    elif i == 5: solar(g, t); lab(g, "Solar cell", 1480, 640, 80, kind="serif", a=ease((s - 1.4) / .5))
    elif i == 6: circuit(g, t, False); lab(g, "?", CX, 560, 190, GOLD, kind="serif", a=ease((s - 1) / .5))
    chap(g, L, 4, "P-N Junction")


def solar(g, t):
    g.c.drawPaint(K(Shader=lin((0, 80), (0, 900), ["#16305c", "#5f86b8", "#f0b58a", "#ffd9a0"], [0, .45, .72, .85]))); g.glow(1430, 330, 520, "#fff0c0", .8); g.glow(1430, 330, 150, "#ffffff", 1)
    g.poly([(0, 760), (700, 730), (1920, 770), (1920, 940), (0, 940)], sh=lin((0, 730), (0, 920), ["#26382c", "#0a100c"]))
    for k in range(3):
        q = lambda u, v: (130 + k * 370 + 330 * u + 150 * (1 - v), 330 + k * 26 + 330 * v + 14 * u); g.line([q(.5, 1), (q(.5, 1)[0], 800)], "#4a5260", 16)
        g.poly([q(0, 0), q(1, 0), q(1, 1), q(0, 1)], sh=lin(q(0, 0), q(1, 1), ["#3f78d8", "#12306e", "#0a1a40"]), edge="#dfe8f4", ew=5)
        for n in range(1, 6): g.line([q(n / 6, 0), q(n / 6, 1)], "#a9c4ea", 2, .7)
        for n in range(1, 5): g.line([q(0, n / 5), q(1, n / 5)], "#a9c4ea", 2, .7)
        w = (t * .25 + k * .2) % 1.6 - .3; a, b = max(0, w), min(1, w + .22)
        if b > a: g.poly([q(a, 0), q(b, 0), q(b, 1), q(a, 1)], "#ffffff", .18) if 0 else g.poly([q(a, 0), q(b, 0), q(b, 1), q(a, 1)], sh=lin(q(a, 0), q(b, 0), [col("#ffffff", 0), col("#ffffff", .28), col("#ffffff", 0)]))


def gate(g, t, mode):
    """바깥에서 전기의 힘을 거는 첫 구상. mode 0 기대, 1 안 됨, 2 표면 전자"""
    cam = Cam(.0, -.38, 130, CX, 590, 4800); slab(g, t, 590, -4.6, 4.6, SI, "n", 22, .0, cam, .55, 1.3); top = cam([(0, -.55, 0)])[0][1]
    if mode == 2:
        for z in (.8, .1, -.6):
            for k in range(15): q = cam([(-4.2 + k * .6 + (.15 if z == .1 else 0), -.6, z)])[0]; g.el(q[0], q[1], 13)
    n = 1 if mode == 0 else .32
    for k in range(9): x = CX - 420 + k * 105; g.arrow(x, 345, x, 345 + (top - 355) * n + 6 * sin(t * 5 + k), "#ffd98a", 7)
    g.box(Cam(0, -.38, 130, CX, 290, 4800), -4, 4, -.16, .16, -1, 1, GOLD); lab(g, "Metal plate with a voltage", CX, 150, 42, "#ffd98a"); lab(g, "Semiconductor", CX, 770, 44, "#a9f0e6")


def team(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: shot(g, "murray", L.q(0, 6), (.5, .5, 1), (.5, .45, 1.15), 0, campus, t); g.place("After 1945", "Bell Labs, Murray Hill, New Jersey", s - .3, 110, 150)
    elif i == 1: shot(g, "trio", L.q(1, 5), (.5, .62, 1.5), (.5, .6, 1.65), 0, trio3, t, 1); g.name("William Shockley", "Theoretical physicist, team leader", s - .3, 90, 150)
    elif i == 2:
        a = s < L.d(2) * .5; shot(g, "trio", L.q(2, 6), (.72, .34, 1.7) if a else (.3, .34, 1.7), (.72, .33, 1.8) if a else (.3, .33, 1.8), 0, trio3, t, 2 if a else 0); g.name(*(("Walter Brattain", "The hands of the experiment") if a else ("John Bardeen", "The mind behind the theory")), s - (0 if a else L.d(2) * .5), 90, 150)
    elif i <= 5:
        g.back(t=t); gate(g, t, i - 3); note(g)
        if i == 4: lab(g, "No effect", 1710, 270, 48, "#ff9aa9", kind="serif", a=ease((s - 1) / .5))
        if i == 5: lab(g, "Trapped electrons", 1710, 270, 42, E, kind="serif", a=ease((s - 1.4) / .5))
    else: shot(g, "bench", 0, (.5, .5, 1), (.5, .5, 1), 0, pair, t)


def wedge_(g, x, y, k, gap=1):
    """금박을 두른 플라스틱 쐐기와 게르마늄"""
    cam = Cam(.0, -.3, 100 * k, x, y + 250 * k, 5000); g.box(cam, -4.4, 4.4, .55, .75, -1.7, 1.7, "#b98a4a"); g.box(cam, -3.4, 3.4, -.5, .55, -1.3, 1.3, GE); ty = cam([(0, -.5, 0)])[0][1]
    top, w = y - 270 * k, 210 * k
    g.poly([(x - w, top), (x + w, top), (x + w + 60 * k, top - 40 * k), (x - w + 60 * k, top - 40 * k)], sh=lin((x - w, 0), (x + w, 0), [col("#f4faff", .8), col("#a9c8de", .6)])); g.poly([(x + w, top), (x + w + 60 * k, top - 40 * k), (x + 60 * k, ty - 40 * k), (x, ty)], sh=lin((x, 0), (x + w, 0), [col("#7fa3bb", .5), col("#cfe3f0", .6)]))
    g.poly([(x - w, top), (x + w, top), (x, ty)], sh=lin((x - w, top), (x + w * .6, ty), [col("#f4faff", .75), col("#9fc3da", .38), col("#dff0fb", .6)]))
    for s in (-1, 1): g.line([(x + s * w, top), (x + s * 5 * k * gap, ty - 3)], "#7a5416", 17 * k); g.line([(x + s * (w - 3), top), (x + s * 5 * k * gap, ty - 5)], "#ffd876", 9 * k, 1, .35)
    if gap < 1: g.oval(x, ty - 4, 11 * k, 7 * k, "#ffd876")
    return ty


def wedge(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: shot(g, "first", L.q(0, 4), (.5, .5, 1), (.5, .5, 1.1), 0, bench, t, 1 + .03 * t); g.place("December 16, 1947", "벨 연구소, 뉴저지주 머리힐", s - .3, 110, 150); return
    if i == 5: shot(g, "bell51", L.q(5, 6), (.5, .4, 1.2), (.5, .5, 1.05), 0, demo, t); g.place("December 23, 1947", "A demonstration for the executives", s - .3, 110, 130); return
    if i == 6: g.back("#2a1f18", t=t); g.quote(["A magnificent Christmas present"], "William Shockley", s, 410, 96); return
    if i == 2 and s > 3.2: shot(g, "first", (s - 3.2) / 4, (.5, .55, 1.5), (.5, .6, 1.8), 0, bench, t, 1.12 + .05 * (s - 3.2)); return
    g.back("#1c2030", t=t); z = 1 + .35 * ease(L.q(1, 5)) if i == 1 else 1.35 if i == 2 else 1; ty = wedge_(g, CX, 440 if i > 2 else 470 - 60 * (z - 1), z, ease((s - 3) / .3) if i == 1 else 1); 
    if i == 1:
        for m, y, c, d in (("Plastic wedge", 190, "#dcecf8", 0), ("Gold foil", 290, "#ffd98a", 1.2)): lab(g, m, 1400, y, 46, c, "l", ease((s - d) / .5))
        bx = CX + 260 * (1 - ease((s - 2.2) / .9)); a = ease((s - 1.8) / .4); g.poly([(bx, ty - 8), (bx + 60, ty - 42), (bx + 420, ty - 42), (bx + 420, ty + 18), (bx + 60, ty + 4)], sh=lin((0, ty - 42), (0, ty + 18), ["#f7faff", "#7c8798", "#343b47"]), a=a)
        if s > 2.9: g.glow(CX, ty, 170, "#ffffff", max(0, .9 - (s - 2.9)))
    if i == 2: g.oval(CX, ty, 58, 58, None, edge="#ff5a6a", ew=6); g.line([(CX + 58, ty), (1350, 600)], "#ff5a6a", 3); lab(g, "Two contacts, very close", 1370, 570, 48, "#ffd98a", "l", ease((s - .5) / .5), "serif")
    if i >= 3:
        k = 130 if i == 4 else 110 * ease((s - 1.6) / 1); g.wave(60, 660, 400, 20, t); g.wave(1260, 1860, 400, k, t, E, 9); lab(g, "Small signal", 360, 470, 46, "#ffd98a"); lab(g, "Large signal", 1560, 570, 60, E, a=ease((s - 1.8) / .5) if i == 3 else 1, kind="serif")
        for a in range(6): u = (t * 1.2 + a / 6) % 1; g.hole(CX - 30 + 60 * u, ty + 12 + 34 * sin(u * pi), 9)
        if i == 4: g.glow(1560, 400, 420, E, .3)
    lab(g, "Germanium", CX, min(840, ty + 105 * z), 40, "#efe8ff", kind="sub") if i > 2 else None; note(g)


def npn(g, t, on, cx=CX, cy=440, k=1.0):
    cam = Cam(0, -.34, 125 * k, cx, cy, 5200)
    slab(g, t, cy, -4, -.55, N, "n", 15, .0 if not on else 1.6, cam); slab(g, t, cy, -.55, .55, P, "p", 5, 0, cam); slab(g, t, cy, .55, 4, N, "n", 15, .0 if not on else 1.6, cam, seed=3)
    if on:
        for j in range(5): u = (t * 1.4 + j / 5) % 1; q = cam([(-.6 + 1.2 * u, -.6 + .3 * j, 0)])[0]; g.el(q[0], q[1], 11 * k)


def junction(g, t, L):
    i, s = L.i, L.s(L.i)
    if i <= 1: shot(g, "shock51" if i else "trio", L.q(i, 5), (.5, .4, 1.1) if i else (.5, .62, 1.9), (.5, .38, 1.25) if i else (.5, .6, 2.1), .12, alone if i else solo, t); return
    if i == 2: shot(g, "shockbb", L.q(2, 6), (.45, .5, 1.0), (.55, .5, 1.2), .1, chalk, t, s); g.place("January 23, 1948", "Shockley's new idea", s - .3, 260, 660); return
    g.back(t=t)
    if i == 6: wedge_(g, 480, 430, .68); npn(g, t, True, 1390, 480, .78); lab(g, "Point contact", 480, 750, 60, "#aeb8c9", kind="serif"); lab(g, "Junction transistor", 1390, 750, 66, "#ffd98a", kind="serif", a=ease((s - 2) / .5)); g.arrow(850, 480, 970, 480, GOLD, 12); return
    if i == 5: tap(g, t, .5 + .5 * sin(t * 1.8)); lab(g, "Middle layer = handle", 1440, 440, 64, "#ffd98a", kind="serif", a=ease((s - .6) / .5)); return
    on = i == 4 and s > 1.4; npn(g, t, on)
    for m, x, c in (("N", 680, "#9cc8ff"), ("P", CX, "#ff9aa9"), ("N", 1240, "#9cc8ff")): lab(g, m, x, 160, 100, c, kind="serif", a=ease((s - .3) / .5) if i == 3 else 1)
    if i == 4:
        g.arrow(CX, 760, CX, 620, GOLD, 12); lab(g, "Small current", CX, 780, 46, "#ffd98a"); g.bulb(1690, 400, 1.0, 1 if on else 0); lab(g, "Large current", 260, 330, 52, E, a=1 if on else 0)
        if on: g.arrow(130, 440, 400, 440, E, 13)
    note(g)


def tap(g, t, q):
    """수도꼭지"""
    m = ["#5a6372", "#f2f6fb", "#8d98a8", "#2a303a"]; ps = [0, .28, .62, 1]
    w = 62 * q
    if w > 3: g.rr(820 - w / 2, 560, w, 380, 10, sh=lin((820 - w / 2, 0), (820 + w / 2, 0), [col("#d8f2ff", .9), col("#5fb4e8", .65), col("#e8f8ff", .85)])); g.oval(820, 900, 170 * q, 24 * q, "#cfeeff", a=.45, soft=9)
    g.rr(200, 350, 560, 110, 20, sh=lin((0, 350), (0, 460), m, ps)); g.rr(160, 310, 60, 190, 14, sh=lin((0, 310), (0, 500), m, ps))
    p = skia.Path(); p.moveTo(700, 350); p.lineTo(760, 350); p.quadTo(890, 350, 890, 480); p.lineTo(890, 570); p.lineTo(750, 570); p.lineTo(750, 490); p.quadTo(750, 460, 720, 460); p.lineTo(700, 460); p.close(); g.c.drawPath(p, K(AntiAlias=True, Shader=rad(700, 520, 200, ["#2a303a", "#8d98a8", "#f2f6fb", "#5a6372"], [0, .35, .68, 1]))); g.rr(740, 556, 160, 30, 8, sh=lin((740, 0), (900, 0), m, ps))
    g.rr(486, 250, 44, 110, 6, sh=lin((486, 0), (530, 0), m, ps)); a = cos(q * pi / 2); r = 150 * abs(a) + 26
    g.oval(508, 240, r, 30, sh=lin((508 - r, 0), (508 + r, 0), ["#7a1720", "#ff6a74", "#d0303c", "#5a0f16"], ps)); g.oval(508, 230, r * .8, 17, sh=lin((0, 214), (0, 246), ["#ff9aa2", "#c22a36"]))


def paper(g, z):
    """신문 (새로 그린 모양)"""
    g.back("#33271c", "#080605", CX, 500, 1200, False); c = g.c; c.save(); c.translate(CX, 500); c.scale(1 + 1.25 * z, 1 + 1.25 * z); c.rotate(-3 + 2 * z); c.translate(-CX - 215 * z, -500 - 175 * z)
    g.rr(560, 70, 800, 1000, 4, "#000000", a=.6, soft=20); g.rr(560, 60, 800, 1000, 3, sh=lin((560, 60), (1360, 1060), ["#efe6cf", "#d8caa6"])); ink = "#4a4234"
    g.line([(600, 130), (1320, 130)], ink, 5); g.line([(600, 142), (1320, 142)], ink, 2); g.line([(600, 200), (1320, 200)], ink, 2)
    for k in range(4):
        x = 600 + k * 184; g.rr(x, 222, 150, 12, 2, ink); g.rr(x, 242, 110, 12, 2, ink)
        for r in range(52):
            if k == 3 and 26 <= r <= 45: continue
            g.rr(x, 268 + r * 14, 164 - ((r * 37 + k * 11) % 70 if r % 7 == 6 else (r * 5) % 7), 5, 1, ink, a=.62)
    g.glow(1234, 780, 260, "#ffcf6a", .25); g.rr(1144, 626, 180, 286, 4, "#ffe08a", a=.55); g.rr(1154, 636, 130, 13, 2, "#2a241a")
    for p in range(4):
        for r in range(4): g.rr(1154, 664 + p * 62 + r * 14, 160 - (60 if r == 3 else (r * 9) % 8), 6, 1, "#2a241a", a=.85)
    c.restore()


def news(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: shot(g, "point", L.q(0, 6), (.5, .45, 1), (.5, .5, 1.15), 0, reveal, t); g.place("June 30, 1948", "New York, the transistor announcement", s - .3, 110, 150)
    elif i == 1: g.back("#1a2030", t=t); g.quote(["...just about everything", "a vacuum tube can do."], "Ralph Bown, research director, Bell Labs, 1948", s, 340, 80)
    elif i == 2: paper(g, 0); lab(g, "The New York Times, July 1, 1948", 1640, 300, 34, "#e8dcc0", a=ease(s / .5)); lab(g, "Page 46", 1640, 360, 140, a=ease((s - 1.4) / .5), kind="serif"); note(g, "Newspaper layout is an illustration")
    elif i == 3: paper(g, ease(s / 1.8)); lab(g, "4 paragraphs", 1660, 420, 100, a=ease((s - 1.4) / .5), kind="serif"); note(g, "Newspaper layout is an illustration")
    else:
        g.back("#1b2740", CX and "#04060b", CX, 380, 900, False); g.glow(CX, 330, 420, "#ffe2a8", .5); g.box(Cam(.5, -.3, 110, CX, 560), -.8, .8, -.2, 2.6, -.8, .8, "#5a4636"); g.can(CX, 390, .8)
        for k in range(9):
            x = (k * 310 + t * (60 + k * 9)) % 2500 - 280; d = k % 3; f = 1.1 + d * .28; c = mix("#0a0f1a", "#1d2740", .5 - d * .24); y = 520 + d * 40; g.oval(x, y - 60 * f, 44 * f, 54 * f, c, soft=2); g.oval(x, y + 180 * f, 98 * f, 190 * f, c, soft=2)


US = [(-124.7, 48.4), (-123, 49), (-95.2, 49), (-94.6, 48.7), (-89.6, 48), (-88.4, 47.4), (-84.8, 46.8), (-83.5, 45.9), (-86.5, 44), (-87.6, 41.8), (-86.3, 42.2), (-85.5, 45), (-83.4, 45), (-82.5, 43), (-83.3, 41.8), (-81.5, 41.7), (-79, 42.8), (-79, 43.3), (-76.3, 43.6), (-75, 45), (-71.4, 45.1), (-70.3, 46.2), (-69.2, 47.4), (-67.8, 47), (-67, 44.8), (-70, 43.8), (-70.8, 42.6), (-70, 41.8), (-71.5, 41.4), (-74, 40.6), (-74.2, 39.6), (-75.5, 38.6), (-76, 37), (-75.7, 35.3), (-77.9, 33.9), (-80.9, 32), (-81.4, 30.5), (-80.1, 26.8), (-80.5, 25.2), (-81.8, 26.1), (-82.8, 28), (-83.8, 30), (-85.3, 29.7), (-88, 30.3), (-89.4, 29.2), (-91.5, 29.5), (-94, 29.6), (-97.2, 27.7), (-97.3, 25.9), (-99.2, 26.5), (-101.4, 29.8), (-103.2, 29), (-104.7, 30.1), (-106.5, 31.8), (-111, 31.3), (-114.8, 32.5), (-117.1, 32.5), (-118.5, 34), (-120.6, 34.6), (-122, 36.8), (-123.8, 39.3), (-124.2, 42), (-124, 46.2)]
XY = lambda lo, la: (CX + (lo + 96) * cos(np.radians(la)) / cos(np.radians(39)) * 23.5, 500 - (la - 38.6) * 29)


@lru_cache(1)
def dots():
    p = path([XY(*q) for q in US]); return [(x, y) for x in range(200, 1760, 15) for y in range(120, 900, 15) if p.contains(x, y)]


def teal(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: g.back("#2a2144", t=t); g.glow(CX, 400, 560, GE, .35); [g.can(CX + d * 430, 380 + 20 * sin(t + d), 1.15 if d else 1.5, "#a99bd6", .6) for d in (-1, 1, 0)]; lab(g, "Germanium transistors", CX, 775, 72, "#e0d6fb", a=ease((s - .6) / .6), kind="serif")
    elif i == 1:
        g.back("#241c3c", t=t); h = ease(s / 2); g.glow(CX, 500, 900, "#ff5a2a", .24 * h); ms = tuple(range(8, 130, 13)) if h > .5 else (); _, mq = g.crystal(Cam(.4 + t * .05, .26, 390, CX, 500), GE, jig=.028 * h, t=t, miss=ms)
        for k, j in enumerate(ms):
            if j < len(mq): fly(g, (s - 1 + k * .31) % 3, mq[j], k)
        g.shade("b"); lab(g, "Heat makes it leak", CX, 790, 64, "#ffb48a", a=ease((s - 1.4) / .5), kind="serif")
    elif i in (2, 3):
        g.back("#10233c", t=t, dust=False)
        for x, y in dots(): g.c.drawCircle(x, y, 4.2, K(AntiAlias=True, Color=col("#4a76b4", .75)))
        q = ease((s - 1.4) / 2) if i == 2 else 1; a, b = XY(-74.4, 40.7), XY(-96.8, 32.8); u = np.linspace(0, q, 40); pts = list(zip(a[0] + (b[0] - a[0]) * u, a[1] + (b[1] - a[1]) * u - 150 * np.sin(pi * u)))
        if q > .02: g.line(pts, GOLD, 6, 1, 1); g.glow(*pts[-1], 60, "#fff0c0", .9)
        g.glow(*a, 90, E, .8); g.orb(*a, 14, E); lab(g, "New Jersey", a[0] + 34, a[1] - 26, 42, E, "l")
        if q > .95: g.glow(*b, 100, GOLD, .9); g.orb(*b, 15, GOLD); lab(g, "Texas", b[0], b[1] + 30, 42, "#ffd98a")
        if i == 2: g.name("Gordon Teal", "Chemist who grew crystals", s - .2, 110, 740)
        else: lab(g, "Texas Instruments", CX, 180, 116, kind="serif", a=ease(s / .6))
    elif i == 4: g.stage(t); g.speaker(CX, 520, 1.15, t); g.crowd(t); g.place("May 1954", "The conference in Dayton", s - .2, 110, 150)
    elif i == 5: g.back("#0f3a3a", t=t); g.quote(["I happen to have", "a few of them here in my pocket."], "Gordon Teal, May 10, 1954 (quoted by PBS)", s, 340, 88)
    elif i == 6: g.back("#1c2436", t=t); g.player(560, 560, .92, t, True); g.beaker(1420, 470, .98, t, ease((s - .5) / 1.2), "#7fc9c0"); g.wave(180, 960, 290, 62, t)
    else:
        g.back("#2a2430", "#060509", CX, 640, 1100, False); g.oval(CX, 850, 430, 40, "#000000", a=.7, soft=20); booth(g, t); g.quote(["They've got the silicon transistor down in Texas!"], "Reportedly overheard in the lobby (IEEE Spectrum)", s - 1.2, 250, 62)


def booth(g, t):
    """옛 전화기"""
    x, y = CX, 700; b = ["#0a0b0f", "#59606e", "#1b1e26", "#050608"]
    p = skia.Path(); p.moveTo(x - 230, y + 150); p.quadTo(x - 170, y - 20, x - 110, y - 60); p.lineTo(x + 110, y - 60); p.quadTo(x + 170, y - 20, x + 230, y + 150); p.close(); g.c.drawPath(p, K(AntiAlias=True, Shader=lin((x - 230, 0), (x + 230, 0), b, [0, .3, .6, 1])))
    g.oval(x, y + 52, 92, 74, sh=lin((x, y - 20), (x, y + 126), ["#e8ddc0", "#8a7d5e"])); 
    for k in range(10): a = .6 + k * .52; g.oval(x + 66 * cos(a), y + 52 + 52 * sin(a), 12, 10, "#14161c")
    g.oval(x, y + 52, 30, 24, "#c23a40"); r = 7 * sin(t * 40) * (sin(t * 3) > 0)
    g.rr(x - 190, y - 106 + r * .3, 380, 44, 22, sh=lin((0, y - 106), (0, y - 62), ["#79818f", "#1b1e26", "#050608"]))
    for d in (-1, 1): g.oval(x + d * 180, y - 66 + r * .3, 62, 38, sh=lin((0, y - 104), (0, y - 28), ["#6b7380", "#0c0e13"]))
    for d in (-1, 1):
        for k in range(3): R = 270 + k * 46 + (t * 70) % 46; g.c.drawArc(skia.Rect.MakeLTRB(x - R, y - 40 - R * .6, x + R, y - 40 + R * .6), -22 if d > 0 else 158, 44, False, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=6, StrokeCap=K.kRound_Cap, Color=col("#ffd98a", .6 * (1 - (R - 270) / 150))))


def radio(g, t, L):
    i, s = L.i, L.s(L.i)
    if i == 0: shot(g, "tr1", L.q(0, 6), (.5, .5, 1), (.5, .5, 1.15), 0, still, t); g.place("Fall 1954", "Regency TR-1", s - .3)
    elif i == 1:
        shot(g, "tr1", L.q(1, 6), (.5, .5, 1.15), (.5, .55, 1.3), .6, still, t); g.c.drawPaint(K(Color=col("#050404", .62)))
        for k, (a, b) in enumerate((("4", "Transistor"), ("$49.95", "price"))): e = ease((s - k * 1.7) / .6); g.hd(a, 460 + k * 1010, 390, 120, WH, "serif", "c", e); g.hd(b, 460 + k * 1010, 560, 38, "#ffd98a", "body", "c", e)
    elif i == 2:
        g.c.drawPaint(K(Shader=lin((0, 80), (0, 900), ["#101a36", "#4a3a62", "#c8705a", "#2a1a24"], [0, .45, .72, 1]))); rng = np.random.default_rng(2)
        for k in range(70):
            a, b, z, w = rng.random(4); g.oval((a * 2100 - t * 26 * (.5 + z)) % 2100 - 90, 340 + b * 460, 16 + 40 * z, 16 + 40 * z, ("#ffcf7a", "#ff9a5a", "#ffe9b8", "#8fc4ff")[k % 4], a=.10 + .3 * w, soft=2)
        pocket(g, t, CX, 270 - 7 * abs(sin(t * 4.4)))
        g.wave(1180, 1820, 470, 70, t); g.wave(100, 740, 470, 70, -t)
    else:
        prize(g, t, s); g.shade("b", 1)
        g.hd("Nobel Prize in Physics, 1956", CX, 755, 72, "#ffd98a", "serif", "c", ease((s - 1.8) / .6))


def close(g, t, L):
    i, s = L.i, L.s(L.i)
    C = [("Semiconductor", "We can change\nhow well it conducts", SI), ("Doping", "Add a few atoms to\ncreate charge carriers", GOLD), ("P-N Junction", "A one-way\ndoor", "#ff7f96"), ("Transistor", "A small signal controls\na large current", E)]
    if i <= 4:
        g.back(t=t); g.hd("Reviewing the Record", CX, 130, 60, "#ffd98a", "serif", "c", ease(t / .6))
        for k, (a, b, c) in enumerate(C):
            q = ease(L.s(k + 1) / .5) if i > k else 0
            if q <= 0: continue
            x, on = 90 + k * 440, i == k + 1; y = 260 + 30 * (1 - q); cx, cy = x + 210, y + 170
            if on: g.rr(x, y, 420, 580, 24, c, a=.35, soft=20)
            g.rr(x, y, 420, 580, 24, sh=lin((x, y), (x + 300, y + 580), ["#22314a", "#0b1220"]), a=q, edge=c if on else "#33456b", ew=4 if on else 2, ea=q)
            if k == 0: bar(g, t, cy, "semi", 9, x + 60, x + 360, .7)
            elif k == 1: g.orb(cx - 78, cy, 46, SI); g.orb(cx + 30, cy, 52, GOLD); g.el(cx + 30 + 96 * cos(t * 2), cy + 40 * sin(t * 2), 15)
            elif k == 2: cam = Cam(0, -.34, 52, cx, cy, 4000); slab(g, t, cy, -2.8, 0, P, "p", 7, .5, cam); slab(g, t, cy, 0, 2.8, N, "n", 7, -.5, cam)
            else: g.can(cx, cy - 46, .74, "#8fc4d8")
            lab(g, a, cx, y + 320, 58, kind="serif", a=q); [lab(g, r, cx, y + 430 + j * 48, 33, "#cdd6e6", a=q) for j, r in enumerate(b.split("\n"))]
    elif i == 5: sand(g, t) if s < 1.6 else shot(g, "first", L.q(5, 5), (.5, .5, 1.3), (.5, .5, 1.05), .1, bench, t % 9, 1.0 + .03 * s); g.back("#2c2114", "#090604", CX, 700, 1200, False) if 0 else None
    elif i == 6:
        g.back("#0a1a22", dust=False); chip(g, t, .3, .55)
        for a in range(8):
            for b in range(4): v = (a * 7 + b * 5 + int(s * 3) * 3) % 4 < 2; lab(g, "1" if v else "0", 290 + a * 192, 150 + b * 180, 110, "#ffd98a" if v else "#5f86b8", kind="sub", a=ease((s - .8 - a * .08) / .5))
    else: g.back("#0c2b33", t=t); g.hd("Part 2", CX, 330, 64, "#ffd98a", "serif", "c", ease(s / .5)); g.hd("How Does a Switch Do Math?", CX, 440, 100, WH, "serif", "c", ease((s - .3) / .6))


SCENES = {"open": open_, "title": title, "today": today, "tube": tube, "bell": bell, "what": what, "silicon": silicon, "doping": doping, "ohl": ohl, "pn": pn, "team": team, "wedge": wedge, "junction": junction, "news": news, "teal": teal, "radio": radio, "close": close}
MOOD = {"open": "doubt", "title": "drive", "today": "record", "tube": "record", "bell": "record", "what": "record", "silicon": "record", "doping": "drive", "ohl": "doubt", "pn": "record", "team": "doubt", "wedge": "drive", "junction": "doubt", "news": "record", "teal": "drive", "radio": "dawn", "close": "dawn"}
HUSH = [("open", 3)]
EVENTS = [("open", 0, 0, "boom"), ("open", 3, .3, "snap"), ("open", 8, 0, "boom"), ("title", 0, -.8, "boom"), ("today", 3, 2, "snap"), ("tube", 3, .2, "boom"), ("tube", 5, .3, "snap"), ("bell", 5, 0, "boom"),
          ("what", 0, 0, "boom"), ("silicon", 0, 0, "boom"), ("doping", 0, 0, "boom"), ("doping", 1, 1, "ding"), ("doping", 7, 3.4, "boom"), ("ohl", 2, 1.2, "snap"), ("ohl", 3, 2.2, "snap"), ("ohl", 4, .1, "ding"), ("pn", 0, 0, "boom"), ("pn", 2, 1.5, "ding"), ("pn", 3, 1.2, "snap"),
          ("wedge", 0, 0, "boom"), ("wedge", 1, 3, "snap"), ("wedge", 4, 0, "ding"), ("junction", 2, 0, "boom"), ("junction", 4, 1.4, "ding"), ("news", 0, 0, "boom"), ("teal", 5, .3, "boom"), ("radio", 0, 0, "ding"), ("radio", 3, 1.8, "boom"),
          ("close", 1, 0, "ding"), ("close", 2, 0, "ding"), ("close", 3, 0, "ding"), ("close", 4, 0, "ding"), ("close", 7, 0, "boom")]


def thumb(g):
    g.back("#0f3f44", dust=False); g.crystal(Cam(.5, .3, 470, 1420, 520)); g.glow(1420, 520, 620, SI, .3)
    for k in range(48): g.bar(k * 26, 0, 26, 1080, "#04070c", .9 * (1 - k / 48))
    g.over.append(("bar", 66, 118, 470, 96, GOLD, 1)); g.hd("SEMICONDUCTORS 1", 90, 130, 64, "#10141c", "sub", shadow=False)
    for k, (s, c) in enumerate((("How Sand", WH), ("Became", "#ffd34d"), ("a Switch", WH))): g.hd(s, 80, 290 + k * 230, 200, c, "sub")
