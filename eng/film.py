"""다큐멘터리 전용 고화질 그래픽 (도트를 쓰지 않는다). 1920x1080 좌표, 보이는 곳은 y 80~920.

F 는 doc.D 의 글자, 사진, 인용 도구에 Skia 그림을 더한 것. 빛은 glow, 물체는 orb(공), box(입체 상자), crystal(결정)로 그린다.
"""
from functools import lru_cache

import numpy as np
import skia
from PIL import Image

from .doc import D, PH, PW
from .px import ease, mix, rgb

CX, CY = PW / 2, 500
E, HO, SI, GE, N, P, GOLD, METAL = "#6fd8ff", "#ff9a4d", "#2fb8a6", "#a48be0", "#2f6fd0", "#d0465c", "#f2b84b", "#b9c4d4"
sin, cos, pi = np.sin, np.cos, np.pi
K = skia.Paint
PLUS = skia.BlendMode.kPlus


def col(c, a=1.0):
    return skia.Color(*[int(v) for v in rgb(c)], int(255 * max(0, min(1, a))))


def lin(p, q, cs, pos=None):
    return skia.GradientShader.MakeLinear([p, q], [x if isinstance(x, int) else col(x) for x in cs], pos)


def rad(x, y, r, cs, pos=None):
    return skia.GradientShader.MakeRadial((x, y), max(.1, r), [x if isinstance(x, int) else col(x) for x in cs], pos)


def path(pts, close=True):
    p = skia.Path(); p.moveTo(*map(float, pts[0]))
    for q in pts[1:]: p.lineTo(*map(float, q))
    if close: p.close()
    return p


def smooth(pts):
    p = skia.Path(); p.moveTo(*map(float, pts[0]))
    for a, b in zip(pts[1:], pts[2:]): p.quadTo(float(a[0]), float(a[1]), float((a[0] + b[0]) / 2), float((a[1] + b[1]) / 2))
    p.lineTo(*map(float, pts[-1])); return p


@lru_cache(40)
def blur(r):
    return skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r)


class Cam:
    def __init__(self, yaw=0, pitch=0, scale=1, cx=CX, cy=CY, f=2600):
        a, b = yaw, pitch
        self.m = np.array([[1, 0, 0], [0, cos(b), -sin(b)], [0, sin(b), cos(b)]]) @ np.array([[cos(a), 0, sin(a)], [0, 1, 0], [-sin(a), 0, cos(a)]])
        self.s, self.cx, self.cy, self.f = scale, cx, cy, f

    def __call__(self, p):
        """(x, y, z) 배열 → 화면 x, y, 배율, 깊이. y 는 아래가 양수, z 는 멀수록 양수"""
        v = np.atleast_2d(np.asarray(p, float)) @ self.m.T * self.s
        k = self.f / (self.f + v[:, 2])
        return np.stack([self.cx + v[:, 0] * k, self.cy + v[:, 1] * k, k, v[:, 2]], 1)


@lru_cache(8)
def lattice(nx=3, ny=2, nz=2):
    """다이아몬드 결정: (원자 자리, 결합 짝). 한 칸의 길이 1, 가운데가 원점"""
    A = [(i + a, j + b, k + c) for i in range(nx) for j in range(ny) for k in range(nz) for a, b, c in ((0, 0, 0), (0, .5, .5), (.5, 0, .5), (.5, .5, 0))]
    T = [(.25, .25, .25), (.25, -.25, -.25), (-.25, .25, -.25), (-.25, -.25, .25)]
    ps, bonds, idx = list(A), [], {}
    for i, a in enumerate(A):
        for d in T:
            b = tuple(round(u + v, 2) for u, v in zip(a, d))
            if min(b) < 0 or b[0] > nx or b[1] > ny or b[2] > nz: continue
            if b not in idx: idx[b] = len(ps); ps.append(b)
            bonds.append((i, idx[b]))
    p = np.array(ps) - np.array([nx / 2 - .1, ny / 2 - .1, nz / 2 - .1])
    return p, tuple(bonds)


@lru_cache(8)
def walk(n=6, **k):
    """가운데 원자와, 거기서 한쪽으로 이어지는 결합들의 번호"""
    p, b = lattice(**k)
    deg = np.bincount(np.array(b).ravel(), minlength=len(p))
    c = min((i for i in range(len(p)) if deg[i] == 4), key=lambda i: np.abs(p[i] - [-.7, 0, -.45]).sum())
    cur, used, out = c, set(), []
    for _ in range(n):
        o = [(j, (set(x) - {cur}).pop()) for j, x in enumerate(b) if cur in x and j not in used]
        if not o: break
        j, cur = max(o, key=lambda q: p[q[1]][0] - .8 * abs(p[q[1]][1]) - .3 * abs(p[q[1]][2] + .4)); used.add(j); out.append(j)
    return c, tuple(out)


class F(D):
    def __init__(self):
        super().__init__()
        self.surf = skia.Surface(PW, PH); self.c = self.surf.getCanvas(); self.c.clear(0xff05070c)

    def out(self, t):
        return self.surf.toarray(colorType=skia.kRGBA_8888_ColorType)[..., :3]

    # ---- 바탕과 빛
    def back(self, a="#12263a", b="#04060b", x=CX, y=CY, r=1150, dust=True, t=0):
        self.c.drawPaint(K(Shader=rad(x, y, r, [a, mix(a, b, .55), b], [0, .5, 1])))
        if dust:
            rng = np.random.default_rng(5)
            for i in range(46):
                u, v, z, w = rng.random(4); X = (u * PW + t * (6 + 16 * z)) % PW; Y = (v * 900 + 60 - t * 5 * z + 20 * sin(t * .3 + w * 9)) % 940
                self.glow(X, Y, 3 + 20 * z ** 4 + 4, mix(a, "#ffffff", .5), .10 + .14 * w)

    def glow(self, x, y, r, c, a=1.0):
        if a > 0 and r > 0:
            self.c.drawCircle(float(x), float(y), float(r), K(AntiAlias=True, BlendMode=PLUS, Shader=rad(float(x), float(y), float(r), [col(c, a), col(c, a * .32), col(c, 0)], [0, .35, 1])))

    def orb(self, x, y, r, c, a=1.0, fog=0, fc="#070c14"):
        c = mix(c, fc, fog); x, y, r = float(x), float(y), float(r)
        self.c.drawCircle(x, y, r, K(AntiAlias=True, Alphaf=min(1, a), Shader=rad(x - r * .35, y - r * .4, r * 1.5, [mix(c, "#ffffff", .8 * (1 - fog)), mix(c, "#ffffff", .12 * (1 - fog)), mix(c, "#000000", .45), mix(c, "#000000", .82)], [0, .28, .72, 1])))

    def el(self, x, y, r=9, a=1.0):
        """전자"""
        self.glow(x, y, r * 3.4, E, .55 * a); self.c.drawCircle(float(x), float(y), r * .62, K(AntiAlias=True, Color=col("#e8fbff", a)))

    def hole(self, x, y, r=11, a=1.0):
        """정공: 빈자리"""
        self.glow(x, y, r * 3, HO, .32 * a); self.c.drawCircle(float(x), float(y), float(r), K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=max(2, r * .32), Color=col("#ffc08a", a)))

    def line(self, pts, c, w=3, a=1.0, glow=0, sm=False):
        if len(pts) < 2 or a <= 0: return
        p = smooth(pts) if sm and len(pts) > 2 else path(pts, False)
        k = dict(AntiAlias=True, Style=K.kStroke_Style, StrokeCap=K.kRound_Cap, StrokeJoin=K.kRound_Join)
        if glow: self.c.drawPath(p, K(StrokeWidth=w * 3.2, Color=col(c, a * .55 * glow), MaskFilter=blur(9), BlendMode=PLUS, **k))
        self.c.drawPath(p, K(StrokeWidth=float(w), Color=col(c, a), **k))

    def poly(self, pts, c=None, a=1.0, sh=None, edge=None, ew=2, ea=1.0, soft=0):
        p = path(pts)
        if c or sh: self.c.drawPath(p, K(AntiAlias=True, Alphaf=min(1, max(0, a)), **({"Shader": sh} if sh else {"Color4f": skia.Color4f(col(c))}), **({"MaskFilter": blur(soft)} if soft else {})))
        if c and not sh and a < 1: pass
        if edge: self.c.drawPath(p, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=ew, Color=col(edge, ea)))

    def rr(self, x, y, w, h, r, c=None, sh=None, a=1.0, edge=None, ew=2, ea=1.0, soft=0):
        R = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(float(x), float(y), float(w), float(h)), r, r)
        if c or sh:
            k = K(AntiAlias=True, **({"Shader": sh} if sh else {"Color": col(c)}), **({"MaskFilter": blur(soft)} if soft else {})); k.setAlphaf(max(0, min(1, a))); self.c.drawRRect(R, k)
        if edge: self.c.drawRRect(R, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=float(ew), Color=col(edge, ea)))

    def oval(self, x, y, rx, ry, c=None, sh=None, a=1.0, edge=None, ew=2, soft=0):
        R = skia.Rect.MakeLTRB(float(x - rx), float(y - ry), float(x + rx), float(y + ry))
        if c or sh:
            k = K(AntiAlias=True, **({"Shader": sh} if sh else {"Color": col(c)}), **({"MaskFilter": blur(soft)} if soft else {})); k.setAlphaf(max(0, min(1, a))); self.c.drawOval(R, k)
        if edge: self.c.drawOval(R, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=float(ew), Color=col(edge, a)))

    def arrow(self, x0, y0, x1, y1, c=GOLD, w=8, a=1.0):
        d = np.hypot(x1 - x0, y1 - y0)
        if d < 4 or a <= 0: return
        u, v = (x1 - x0) / d, (y1 - y0) / d; h = min(d * .6, w * 3.4)
        self.line([(x0, y0), (x1 - u * h, y1 - v * h)], c, w, a, .6)
        self.c.drawPath(path([(x1, y1), (x1 - u * h - v * h * .62, y1 - v * h + u * h * .62), (x1 - u * h + v * h * .62, y1 - v * h - u * h * .62)]), K(AntiAlias=True, Color=col(c, a)))

    def wave(self, x0, x1, y, amp, t, c=GOLD, w=5, f=.026, a=1.0, sp=9):
        x = np.arange(x0, x1 + 1, 8); k = np.minimum(1, np.minimum(x - x0, x1 - x) / 90)
        self.line(list(zip(x, y + k * amp * np.sin(x * f - t * sp) * (.55 + .45 * np.sin(x * f * .31 + t * 2)))), c, w, a, 1, True)

    def shade(self, side="r", a=.85):
        """글자가 잘 보이도록 한쪽을 어둡게"""
        p, q = ((980, 0), (1480, 0)) if side == "r" else ((0, 620), (0, 820))
        self.c.drawPaint(K(Shader=lin(p, q, [col("#040810", 0), col("#040810", a)])))

    def photo(self, *a, **k):
        super().photo(*a, **k); self.shown = True

    def place(self, a, b, t, x=110, y=690):
        self.veil(); super().place(a, b, t, x, y)

    def veil(self):
        """사진 위 글자 자리를 어둡게"""
        if getattr(self, "shown", False): self.over.append(("bar", 60, 665, 780, 180, "#05070c", .7))

    # ---- 입체
    def box(self, cam, x0, x1, y0, y1, z0, z1, c, a=1.0, edge=.55, front=True, back=True):
        """빛을 받는 상자. a 가 1보다 작으면 비친다. front=False 면 뒤쪽 면만 (속에 알갱이를 그린 뒤 back=False 로 앞을 덮는다)"""
        v = [(x, y, z) for x in (x0, x1) for y in (y0, y1) for z in (z0, z1)]; q = cam(v)
        for idx, nrm in (((0, 1, 3, 2), (-1, 0, 0)), ((4, 6, 7, 5), (1, 0, 0)), ((0, 4, 5, 1), (0, -1, 0)), ((2, 3, 7, 6), (0, 1, 0)), ((0, 2, 6, 4), (0, 0, -1)), ((1, 5, 7, 3), (0, 0, 1))):
            pts = q[list(idx), :2]; ar = sum(pts[i][0] * pts[(i + 1) % 4][1] - pts[(i + 1) % 4][0] * pts[i][1] for i in range(4))
            n = cam.m @ np.array(nrm, float); face = n[2] < 0.02
            if not (front if face else back) or (a >= 1 and not face) or abs(ar) < 1: continue
            l = .32 + .68 * max(0, float(n @ np.array([-.42, -.72, -.55])))
            k = K(AntiAlias=True, Shader=lin(tuple(map(float, pts[0])), tuple(map(float, pts[2])), [mix("#000000", c, min(1, l * 1.15)), mix("#000000", c, l * .78)])); k.setAlphaf(a if face else a * .7)
            self.c.drawPath(path(pts), k)
            if edge: self.c.drawPath(path(pts), K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=2, Color=col(mix(c, "#ffffff", .6), edge * (1 if face else .4))))

    def crystal(self, cam, c=SI, r=.085, jig=0.0, t=0, sub=None, miss=(), hot=(), size=None, ea=1.0, free=()):
        """실리콘 결정. sub: {원자 번호: 색}, miss: 전자가 하나 빠진 결합, hot: 밝힐 결합. 화면 자리(원자, 결합 가운데)를 돌려준다"""
        p, bonds = lattice(**(size or {})); i = np.arange(len(p))
        if jig: p = p + jig * np.stack([sin(t * 21 + i * 5), cos(t * 18 + i * 3), sin(t * 24 + i * 7)], 1)
        q = cam(p); b = np.array(bonds); m = (p[b[:, 0]] + p[b[:, 1]]) / 2; d = p[b[:, 1]] - p[b[:, 0]]; mq = cam(m)
        z = np.concatenate([q[:, 3], mq[:, 3]]); lo, hi = z.min(), z.max(); fog = lambda v: .72 * max(0, min(1, (v - lo) / (hi - lo + 1e-6))) ** 1.1
        e1, e2 = cam(m - d * .13), cam(m + d * .13)
        for o in np.argsort(-z):
            if o < len(p):
                x, y, k, dz = q[o]; h = sub and sub.get(int(o)); R = r * cam.s * k * (1.18 if h else 1)
                if h: self.glow(x, y, R * 3.4, h, .5)
                self.orb(x, y, R, h or c, 1, 0 if h else fog(dz))
            else:
                j = o - len(p); u, v = b[j]; f = fog(mq[j, 3]); on = j in hot
                w = q[v, :2] - q[u, :2]; w = w / (np.hypot(*w) + 1e-6) * r * cam.s * .8
                self.line([q[u, :2] + w * q[u, 2], q[v, :2] - w * q[v, 2]], mix(GOLD if on else mix(c, "#ffffff", .25), "#070c14", 0 if on else .35 + .6 * f), 5 if on else 4)
                for n, w in enumerate((e1[j], e2[j])):
                    if not (n and j in miss): self.c.drawCircle(float(w[0]), float(w[1]), 5.2 * float(w[2]), K(AntiAlias=True, Color=col(mix("#c9f3ff", "#070c14", f), ea)))
                    if not (n and j in miss) and f < .35: self.glow(w[0], w[1], 15, E, .28 * ea)
        return q, mq

    # ---- 물건
    def can(self, x, y, k, c=METAL, lead=1.0):
        """금속 뚜껑과 금 다리 세 개의 트랜지스터"""
        for i in (-1, 0, 1):
            a, b = x + i * 34 * k, x + i * 46 * k
            self.line([(a, y + 60 * k), (b, y + (60 + 170 * lead) * k)], "#7a5a20", 11 * k); self.line([(a - 1.5 * k, y + 60 * k), (b - 1.5 * k, y + (60 + 170 * lead) * k)], "#ffdf94", 4 * k)
        s = [mix(c, "#000000", .62), mix(c, "#ffffff", .75), c, mix(c, "#000000", .35), mix(c, "#000000", .75)]; ps = [0, .22, .42, .74, 1]
        self.oval(x, y + 62 * k, 92 * k, 19 * k, sh=lin((x - 92 * k, 0), (x + 92 * k, 0), [mix(v, "#000000", .3) if not isinstance(v, int) else v for v in s], ps))
        self.oval(x, y + 54 * k, 92 * k, 19 * k, sh=lin((x - 92 * k, 0), (x + 92 * k, 0), s, ps))
        p = skia.Path(); p.moveTo(x - 70 * k, y + 50 * k); p.lineTo(x - 70 * k, y - 52 * k); p.quadTo(x - 70 * k, y - 82 * k, x, y - 82 * k); p.quadTo(x + 70 * k, y - 82 * k, x + 70 * k, y - 52 * k); p.lineTo(x + 70 * k, y + 50 * k); p.quadTo(x, y + 74 * k, x - 70 * k, y + 50 * k); p.close()
        self.c.drawPath(p, K(AntiAlias=True, Shader=lin((x - 70 * k, 0), (x + 70 * k, 0), s, ps)))
        self.oval(x, y - 60 * k, 58 * k, 15 * k, sh=lin((x, y - 76 * k), (x, y - 44 * k), [mix(c, "#ffffff", .7), mix(c, "#ffffff", .05)]), a=.65)

    def bulb(self, x, y, k, on):
        if on > 0: self.glow(x, y, 330 * k, "#ffb648", .5 * on); self.glow(x, y, 130 * k, "#ffe3a0", .75 * on)
        self.rr(x - 26 * k, y + 62 * k, 52 * k, 52 * k, 8 * k, sh=lin((x - 26 * k, 0), (x + 26 * k, 0), ["#3a4250", "#d8dee8", "#5a6372", "#262c36"], [0, .3, .7, 1]))
        for i in range(3): self.line([(x - 26 * k, y + (76 + i * 13) * k), (x + 26 * k, y + (72 + i * 13) * k)], "#1c222c", 3 * k)
        p = skia.Path(); p.addCircle(x, y - 6 * k, 62 * k); p.addPath(path([(x - 44 * k, y + 34 * k), (x + 44 * k, y + 34 * k), (x + 24 * k, y + 66 * k), (x - 24 * k, y + 66 * k)]))
        self.c.drawPath(p, K(AntiAlias=True, Shader=rad(x - 20 * k, y - 28 * k, 100 * k, [col("#fff4d0", .2 + .7 * on), col("#ffcf70" if on > .3 else "#8fa3bb", .16 + .5 * on), col("#6b7f99", .3)], [0, .6, 1])))
        self.line([(x - 17 * k, y + 50 * k), (x - 20 * k, y + 4 * k), (x - 10 * k, y - 12 * k), (x, y + 4 * k), (x + 10 * k, y - 12 * k), (x + 20 * k, y + 4 * k), (x + 17 * k, y + 50 * k)], mix("#5b4a3a", "#fff6d8", on), 3.4 * k, 1, on)
        self.c.drawArc(skia.Rect.MakeLTRB(x - 48 * k, y - 54 * k, x + 48 * k, y + 42 * k), 185, 60, False, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=5 * k, StrokeCap=K.kRound_Cap, Color=col("#ffffff", .5)))

    def player(self, x, y, k, t, on):
        """축음기"""
        c = self.c; self.oval(x, y + 212 * k, 420 * k, 34 * k, "#000000", a=.7, soft=20)
        self.poly([(x - 330 * k, y - 60 * k), (x + 330 * k, y - 60 * k), (x + 390 * k, y + 70 * k), (x - 390 * k, y + 70 * k)], sh=lin((x, y - 60 * k), (x, y + 70 * k), ["#4a2c1a", "#7c5030"]))
        self.rr(x - 390 * k, y + 68 * k, 780 * k, 140 * k, 10 * k, sh=lin((x, y + 68 * k), (x, y + 208 * k), ["#6b4226", "#2b180d"])); self.line([(x - 386 * k, y + 70 * k), (x + 386 * k, y + 70 * k)], "#c08a5a", 3 * k)
        for i in range(24): self.rr(x + (-340 + i * 14) * k, y + 96 * k, 6 * k, 84 * k, 3 * k, "#120a06")
        for i, u in enumerate((150, 240, 320)): self.orb(x + u * k, y + 138 * k, 22 * k, "#cfae7a")
        a = t * 200 if on else 40
        c.save(); c.translate(x - 40 * k, y + 2 * k); c.scale(1, .3)
        c.drawCircle(0, 14 * k, 262 * k, K(AntiAlias=True, Color=col("#0a0a0c"))); c.drawCircle(0, 0, 258 * k, K(AntiAlias=True, Shader=skia.GradientShader.MakeSweep(0, 0, [col(v) for v in ("#15161b", "#6f7786", "#15161b", "#101116", "#535a68", "#15161b", "#15161b")], [0, .12, .24, .5, .62, .74, 1])))
        for i in range(18): c.drawCircle(0, 0, (110 + i * 8) * k, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=1.6, Color=col("#000000", .5)))
        c.rotate(a); c.drawCircle(0, 0, 88 * k, K(AntiAlias=True, Color=col("#a62c34"))); c.drawCircle(0, 0, 88 * k, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=3 * k, Color=col("#f0c27a")))
        for i in range(4): c.drawRect(skia.Rect.MakeXYWH(-52 * k, (-48 + i * 16) * k, (100 - i * 14) * k, 5 * k), K(AntiAlias=True, Color=col("#f3d9a8", .85)))
        c.drawCircle(0, 0, 9 * k, K(AntiAlias=True, Color=col("#e8edf5"))); c.restore()
        w = 3 * sin(t * 7) * on
        self.oval(x + 290 * k, y - 8 * k, 44 * k, 16 * k, sh=lin((x + 246 * k, 0), (x + 334 * k, 0), ["#5a6372", "#eef2f8", "#454d5b"])); self.line([(x + 290 * k, y - 34 * k), (x + 250 * k, y - 44 * k), (x + (112 + w) * k, y - 12 * k)], "#2d333f", 17 * k); self.line([(x + 290 * k, y - 38 * k), (x + 250 * k, y - 48 * k), (x + (112 + w) * k, y - 16 * k)], "#dfe6f0", 7 * k)
        self.rr(x + (86 + w) * k, y - 26 * k, 42 * k, 24 * k, 6 * k, sh=lin((0, y - 26 * k), (0, y - 2 * k), ["#eef2f8", "#59606e"]))

    def beaker(self, x, y, k, t, dip=0, c=METAL):
        """달군 판 위의 뜨거운 기름. dip 0 밖, 1 잠김"""
        self.glow(x, y + 300 * k, 460 * k, "#ff6a1f", .3)
        self.oval(x, y + 318 * k, 250 * k, 44 * k, sh=lin((x - 250 * k, 0), (x + 250 * k, 0), ["#1b1e25", "#59606d", "#22262e", "#0e1015"], [0, .3, .7, 1])); self.oval(x, y + 300 * k, 236 * k, 38 * k, sh=rad(x, y + 300 * k, 236 * k, ["#ffd08a", "#ff6a1f", "#7a1f08", "#22130f"], [0, .4, .75, 1]))
        ty = y + (-300 + 400 * dip) * k
        for i in (-1, 0, 1): self.line([(x + i * 24 * k, 60), (x + i * 24 * k, ty - 60 * k)], ("#c9534f", "#d8dee8", "#4f7fc9")[i + 1], 6 * k)
        self.can(x, ty, .72 * k, c, .5)
        b = skia.Path(); b.moveTo(x - 176 * k, y - 20 * k); b.lineTo(x - 176 * k, y + 262 * k); b.quadTo(x - 176 * k, y + 296 * k, x - 140 * k, y + 296 * k); b.lineTo(x + 140 * k, y + 296 * k); b.quadTo(x + 176 * k, y + 296 * k, x + 176 * k, y + 262 * k); b.lineTo(x + 176 * k, y - 20 * k); b.close()
        self.c.drawPath(b, K(AntiAlias=True, Shader=lin((x, y - 20 * k), (x, y + 296 * k), [col("#ffc65a", .5), col("#d98a1e", .62), col("#ff7a24", .7)])))
        self.oval(x, y - 20 * k, 176 * k, 24 * k, sh=lin((x - 176 * k, 0), (x + 176 * k, 0), [col("#ffdf9a", .55), col("#fff2cc", .8), col("#e0a040", .5)]))
        for i in range(26):
            q = (t * (.35 + (i % 5) * .09) + i * .137) % 1; r = (3 + (i * 7) % 6) * k * (.6 + q)
            X = x + (((i * 61) % 300) - 150) * k + 6 * sin(t * 4 + i); self.oval(X, y + (286 - 296 * q) * k, r, r, None, a=.75, edge="#fff0c8", ew=2)
        p = skia.Path(); p.moveTo(x - 184 * k, y - 130 * k); p.lineTo(x - 178 * k, y + 262 * k); p.quadTo(x - 176 * k, y + 300 * k, x - 140 * k, y + 300 * k); p.lineTo(x + 140 * k, y + 300 * k); p.quadTo(x + 178 * k, y + 300 * k, x + 178 * k, y + 262 * k); p.lineTo(x + 184 * k, y - 130 * k)
        self.c.drawPath(p, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=5 * k, Color=col("#d9ecff", .6))); self.oval(x, y - 130 * k, 186 * k, 25 * k, None, a=.7, edge="#e6f3ff", ew=4 * k)
        self.rr(x - 158 * k, y - 100 * k, 20 * k, 350 * k, 10 * k, sh=lin((0, y - 100 * k), (0, y + 250 * k), [col("#ffffff", .5), col("#ffffff", .04)]))
        for i in range(7):
            q = (t * .22 + i / 7) % 1; self.oval(x + 60 * sin(t * .8 + i * 2) * k, y + (-60 - 330 * q) * k, (40 + 90 * q) * k, (34 + 70 * q) * k, "#dfe8f2", a=.13 * sin(q * pi), soft=28)

    def meter(self, x, y, k, q):
        self.rr(x - 190 * k, y - 170 * k, 380 * k, 300 * k, 26 * k, sh=lin((x, y - 170 * k), (x, y + 130 * k), ["#4a5160", "#15181f"]), edge="#8d99ac")
        self.rr(x - 160 * k, y - 144 * k, 320 * k, 200 * k, 14 * k, sh=rad(x, y - 90 * k, 260 * k, ["#fff8e2", "#e2d2a6", "#a8956a"]))
        for i in range(21):
            a = -.95 + i * .095; r = 150 if i % 5 else 138
            self.line([(x + sin(a) * r * k, y + 34 * k - cos(a) * r * k), (x + sin(a) * 162 * k, y + 34 * k - cos(a) * 162 * k)], "#2a2620", 3 * k if i % 5 else 5 * k)
        a = -.95 + 1.9 * q; self.line([(x + 5, y + 38 * k), (x + 5 + sin(a) * 150 * k, y + 42 * k - cos(a) * 150 * k)], "#000000", 5 * k, .25); self.line([(x, y + 34 * k), (x + sin(a) * 152 * k, y + 34 * k - cos(a) * 152 * k)], "#d3222f", 5 * k)
        self.rr(x - 160 * k, y + 30 * k, 320 * k, 78 * k, 10 * k, "#1b1f28"); self.orb(x, y + 40 * k, 17 * k, "#59606e")
        self.poly([(x - 150 * k, y - 138 * k), (x - 20 * k, y - 138 * k), (x - 120 * k, y + 20 * k), (x - 150 * k, y + 20 * k)], sh=lin((x - 150 * k, 0), (x, 0), [col("#ffffff", .3), col("#ffffff", 0)]))

    def crowd(self, t, y=760, rim="#4c6fae"):
        """객석의 뒷모습"""
        for r in range(3):
            for i in range(12 + r):
                x = -40 + i * (178 - r * 6) + r * 80 + 5 * sin(t * .5 + i * 3 + r); Y = y + r * 66; s = .8 + r * .22; c = mix("#0b111c", "#020306", r / 2.4)
                self.oval(x, Y, 40 * s, 48 * s, c); self.oval(x, Y + 112 * s, 92 * s, 70 * s, c)
                self.c.drawArc(skia.Rect.MakeLTRB(x - 39 * s, Y - 47 * s, x + 39 * s, Y + 47 * s), 200, 140, False, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=3, Color=col(rim, .55 - r * .15)))

    def stage(self, t):
        self.back("#101a30", "#03050a", CX, 420, 1100, False)
        for dx, a in ((0, .2), (-230, .1), (230, .1)):
            self.c.drawPath(path([(CX + dx * .4 - 60, 60), (CX + dx * .4 + 60, 60), (CX + dx + 420, 700), (CX + dx - 420, 700)]), K(AntiAlias=True, BlendMode=PLUS, MaskFilter=blur(24), Shader=lin((CX, 60), (CX, 720), [col("#a9c6ff", a * 1.5), col("#5f86d8", a * .4)])))
        self.poly([(300, 690), (1620, 690), (1860, 800), (60, 800)], sh=lin((0, 690), (0, 800), ["#3a2a22", "#150e0c"])); self.oval(CX, 716, 560, 40, "#b9cdf5", a=.14, soft=18)

    def speaker(self, x, y, k, t):
        """연단 앞의 사람 그림자 (얼굴은 그리지 않는다)"""
        s = 4 * sin(t * 1.1); c = "#05070d"
        self.oval(x + s, y - 190 * k, 44 * k, 56 * k, c); self.rr(x - 20 * k + s * .7, y - 150 * k, 40 * k, 60 * k, 10, c)
        p = skia.Path(); p.moveTo(x - 118 * k, y + 110 * k); p.quadTo(x - 118 * k, y - 88 * k, x - 30 * k + s * .6, y - 108 * k); p.lineTo(x + 30 * k + s * .6, y - 108 * k); p.quadTo(x + 118 * k, y - 88 * k, x + 118 * k, y + 110 * k); p.close()
        self.c.drawPath(p, K(AntiAlias=True, Color=col(c))); self.c.drawPath(p, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=3, Color=col("#8fb0ea", .5)))
        self.c.drawArc(skia.Rect.MakeLTRB(x + s - 44 * k, y - 246 * k, x + s + 44 * k, y - 134 * k), 185, 170, False, K(AntiAlias=True, Style=K.kStroke_Style, StrokeWidth=4, Color=col("#c4d8ff", .8)))
        self.poly([(x - 150 * k, y + 20 * k), (x + 150 * k, y + 20 * k), (x + 126 * k, y + 220 * k), (x - 126 * k, y + 220 * k)], sh=lin((x, y + 20 * k), (x, y + 220 * k), ["#6b4a34", "#22150e"])); self.line([(x - 150 * k, y + 20 * k), (x + 150 * k, y + 20 * k)], "#d3a273", 5)
        self.line([(x + 46 * k, y + 16 * k), (x + 30 * k, y - 78 * k)], "#8d99ac", 5); self.orb(x + 30 * k, y - 84 * k, 13 * k, "#59606e")
