"""무릎 무대. 뼈와 근육은 BodyParts3D, 연골, 반월연골판, 인대, 인공관절은 뼈 모양에 맞춰 직접 만들었다. 오른쪽 무릎(x < 0)."""
import math

import bpy
import numpy as np

from . import anatomy
from .stage import BONE, DISC, HOT, MUSCLE, NERVE, View, Body, ball, clamp, curve, glass, join, material, mix, nerve, obj, part, put, rgb, smooth, tube

AT = (-.80, .14, 4.50)                      # 무릎 가운데
CART, MENI, LIGA, STEEL, POLY = map(rgb, ("#a9dcec", "#4f93b8", "#efe6cf", "#c4ccd4", "#f4f7fa"))
RISE = .05                                  # 모형의 뼈 사이가 좁아서 연골이 들어갈 만큼 띄운다


def dense(pattern, level=3):
    """뼈를 잘게 나눠 매끈하게 한 꼭짓점, 면, 법선."""
    m = bpy.data.materials.new("tmp")
    o = part(anatomy.parts(pattern, "skeletal")[0], m)
    w = o.modifiers.new("w", "WELD")
    w.merge_threshold = 1e-4
    s = o.modifiers.new("s", "SUBSURF")
    s.levels = s.render_levels = level
    e = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
    v, n = np.zeros(len(e.vertices) * 3, np.float32), np.zeros(len(e.vertices) * 3, np.float32)
    e.vertices.foreach_get("co", v)
    e.vertices.foreach_get("normal", n)
    f = np.array([p.vertices[:] for p in e.polygons])
    bpy.data.objects.remove(o)
    return v.reshape(-1, 3).astype(float), f, n.reshape(-1, 3).astype(float)


def step(x, a, b):
    k = np.clip((x - a) / (b - a), 0, 1)
    return k * k * (3 - 2 * k)


def noise(p, k, seed=0):
    """부드러운 무늬 -1~1."""
    r = np.random.default_rng(seed)
    out = np.zeros(len(p))
    for i in range(5):
        d = r.normal(size=p.shape[1])
        out += np.sin(p @ (d / np.linalg.norm(d)) * k * (1 + .35 * i) + r.uniform(0, 6.3)) / (1 + .4 * i)
    return out / 2.6


def color(o, c, emit=0):
    b = o.data.color_attributes.new("col", "FLOAT_COLOR", "POINT")
    b.data.foreach_set("color", np.c_[c, np.broadcast_to(emit, len(c))].astype(np.float32).ravel())


def ribbon(path, w, t, side):
    """납작한 띠 (인대, 힘줄). w 폭, t 두께, side 폭 방향."""
    p = np.asarray(path, float)
    d = np.gradient(p, axis=0)
    d /= np.linalg.norm(d, axis=1)[:, None]
    a = np.asarray(side, float) - d * (d @ np.asarray(side, float))[:, None]
    a /= np.linalg.norm(a, axis=1)[:, None]
    b = np.cross(d, a)
    k = np.arange(16) * 2 * math.pi / 16
    w = np.broadcast_to(w, len(p))
    v = np.concatenate([p[i] + np.outer(np.cos(k), a[i]) * w[i] + np.outer(np.sin(k), b[i]) * t for i in range(len(p))])
    f = [(i * 16 + j, i * 16 + (j + 1) % 16, (i + 1) * 16 + (j + 1) % 16, (i + 1) * 16 + j) for i in range(len(p) - 1) for j in range(16)]
    return v, f + [tuple(range(16))[::-1], tuple(range((len(p) - 1) * 16, len(p) * 16))]


class Knee(View):
    """실제 뼈 위의 무릎. wear: 연골이 닳음(안쪽부터), spur: 뼈 돌기, swell: 붓고 뜨거운 관절막, lift: 넙다리뼈를 들어 속을 보여 줌,
    cap: 무릎뼈 보임, lig: 인대 보임, men: 반월연골판 강조, cart: 연골 강조, hot: 뼈의 통증, implant: 인공관절, needle: 주사"""
    LIGHT, SIZE = AT, .85

    def __init__(self):
        self.bone = material("bone", BONE, .5, .12, attr=True, bump=9)
        self.carm = material("cartilage", CART, .16, .3, .8, attr=True)
        self.menm, self.ligm = material("meniscus", MENI, .3, .25, .4), material("ligament", LIGA, .42, .15, .2, bump=40)
        self.F, self.T, self.P = dense("^Right femur$"), dense("^Right tibia$"), dense("^Right patella$")
        self.f, self.t, self.p, self.b = (obj(k, self.bone) for k in ("femur", "tibia", "patella", "fibula"))
        v, f, _ = dense("^Right fibula$", 2)
        put(self.b, v, f.tolist())
        color(self.b, np.tile(BONE, (len(v), 1)))
        self.fc, self.tc, self.pc = (obj(k, self.carm) for k in ("fc", "tc", "pc"))
        v, _, n = self.F
        x, y, z = v.T
        # 넙다리뼈 끝의 연골 자리: 아래와 뒤, 앞쪽 도르래. 가운데 홈은 뺀다
        cond = step(-n[:, 2], -.42, -.05) * step(4.98 - z, 0, .06)
        front = step(-n[:, 1], .35, .6) * step(4.98 - z, 0, .10) * step(.27 - np.abs(x + .82), 0, .08)
        notch = step(np.abs(x + .79), .055, .10) + step(.05 - y, 0, .05)
        self.fw = np.clip(np.maximum(cond, front), 0, 1) * np.clip(notch, 0, 1)
        self.fw *= step(z, 4.3, 4.4)
        v, _, n = self.T
        x, y, z = v.T
        self.tw = step(n[:, 2], .72, .9) * step(z, 4.30, 4.36) * step(np.abs(x + .79), .055, .09)
        v, _, n = self.P
        self.pw = step(n[:, 1], .35, .65) * step(v[:, 2], 4.47, 4.53)
        self.menisci = [obj("medial", self.menm), obj("lateral", self.menm)]
        self.ligs = [obj(k, self.ligm) for k in ("acl", "pcl", "mcl", "lcl", "pat", "quad")]
        self.sac = obj("sac", glass("sac", HOT, 1.4, 1.5))
        self.metal, self.poly = material("metal", STEEL, .16, coat=1), material("poly", POLY, .3, .2, .3)
        self.metal.node_tree.nodes["Principled BSDF"].inputs["Metallic"].default_value = .85
        self.fi, self.ti, self.pi_ = obj("fi", self.metal), obj("ti", self.metal), obj("poly", self.poly)
        self.tool, self.drug = obj("tool", material("steel", (.75, .8, .85), .18, coat=1)), obj("drug", material("med", rgb("#58e0b0"), .3, emit=1.2))

    @staticmethod
    def patch(v):
        """먼저 닳는 자리: 안쪽 관절면의 가운데."""
        return np.exp(-((v[:, 0] + .60) / .15) ** 2 - ((v[:, 1] - .12) / .20) ** 2)

    def plateau(self, x, y):
        """정강뼈 윗면의 높이."""
        v = self.T[0]
        i = (np.hypot(v[:, 0] - x, v[:, 1] - y) < .035) & (v[:, 2] > 4.2)
        return v[i, 2].max() if i.any() else 4.42

    def cover(self, o, mesh, w, wear, up, glow, thick=.036):
        v, f, n = mesh
        k = self.patch(v) if o is not self.pc else np.full(len(v), .35)
        lost = np.clip(wear * (.35 + 1.25 * k) + wear * k * .28 * noise(v, 38, 3), 0, 1.25)
        t = thick * w * (1 - lost) - .0035
        t += .0035 * wear * w * noise(v, 120, 5) * (lost < .95)          # 거칠어진 겉
        q = v + n * t[:, None] + (0, 0, up)
        put(o, q, f[(w[f] > .02).any(1)].tolist())
        c = np.array(CART)[None] * (1 - .0 * k[:, None])
        sick = np.clip(wear * (.3 + k), 0, 1)[:, None]
        c = c + (np.array(rgb("#d9c48a")) - c) * sick * .75
        color(o, c, .05 + .45 * glow)

    def ossa(self, o, mesh, w, spur, hot, up, sign):
        v, f, n = mesh
        q = v.copy()
        if spur > 0:                                                     # 연골 가장자리를 따라 자라는 돌기
            edge = np.exp(-((v[:, 2] - (4.60 if sign > 0 else 4.39)) / .05) ** 2) * step(np.hypot(n[:, 0], n[:, 1]), .45, .8)
            side = .35 + .65 * step(v[:, 0], -.75, -.55) if o is not self.p else .6
            q += n * (spur * .075 * edge * side * np.clip(.55 + .8 * noise(v, 22, 9), 0, 1.4))[:, None] * (1, 1, .5)
        k = (self.patch(v) * step(.32 - np.abs(v[:, 2] - 4.47), 0, .2) * hot)[:, None]
        put(o, q + (0, 0, up), f.tolist())
        color(o, np.array(BONE) + (np.array(HOT) - BONE) * k, .02 + 1.5 * k[:, 0])

    def meniscus(self, o, cx, cy, rx, ry, gap, wear, up):
        """C 자 모양 쐐기."""
        a = np.radians(np.linspace(gap, 360 - gap, 70)) + (math.pi if cx > -.8 else 0)
        thin = np.clip(np.sin(np.linspace(0, math.pi, 70)) * 3, .35, 1)
        loops = []
        for i, (r, h) in enumerate(((1, 0), (1.02, .55), (1, 1), (.80, .62), (.60, .16), (.58, 0))):
            hh = .088 * h * thin * (1 - .45 * wear)
            rr = 1 + (r - 1) * thin
            x, y = cx + rx * np.cos(a) * rr, cy + ry * np.sin(a) * rr
            loops.append(np.stack([x, y, self.level(cx) + .030 + hh], 1))
        v = np.concatenate(loops)
        m = 70
        f = [(i * m + j, i * m + j + 1, ((i + 1) % 6) * m + j + 1, ((i + 1) % 6) * m + j) for i in range(6) for j in range(m - 1)]
        f += [tuple(i * m for i in range(6)), tuple(i * m + m - 1 for i in range(6))[::-1]]
        put(o, v + (0, 0, up), f)

    def level(self, cx):
        if not hasattr(self, "lv"):
            self.lv = {}
        if cx not in self.lv:
            self.lv[cx] = float(np.mean([self.plateau(cx + dx, .13 + dy) for dx in (-.08, 0, .08) for dy in (-.1, 0, .1)]))
        return self.lv[cx]

    def set(self, wear=0, spur=0, swell=0, lift=0, cap=1, lig=1, men=0, cart=0, hot=0, implant=0, needle=0):
        up = RISE * (1 - .75 * wear) + lift
        self.ossa(self.f, self.F, self.fw, spur, hot, up, 1)
        self.ossa(self.t, self.T, self.tw, spur, hot, 0, -1)
        self.ossa(self.p, self.P, self.pw, spur * .5, 0, up, 1)
        self.cover(self.fc, self.F, self.fw, wear, up, cart)
        self.cover(self.tc, self.T, self.tw, wear, 0, cart)
        self.cover(self.pc, self.P, self.pw, wear, up, cart)
        for o in (self.p, self.pc):
            o.hide_render = cap < .5
        for o in (self.fc, self.tc):
            o.hide_render = implant > .02
        b = self.menm.node_tree.nodes["Principled BSDF"].inputs
        b["Base Color"].default_value = b["Emission Color"].default_value = (*mix(MENI, rgb("#58c4f2"), men), 1)
        b["Emission Strength"].default_value = .5 * men
        self.meniscus(self.menisci[0], -.60, .135, .185, .235, 38, wear, 0)
        self.meniscus(self.menisci[1], -.985, .135, .165, .195, 26, 0, 0)
        for o in self.menisci:
            o.hide_render = implant > .02
        L = [ribbon(curve([(-.74, -.02, 4.47), (-.79, .08, 4.55 + up * .4), (-.86, .22, 4.68 + up)], 24), .035, .022, (0, 1, .4)),
             ribbon(curve([(-.80, .36, 4.42), (-.77, .24, 4.53 + up * .4), (-.71, .10, 4.64 + up)], 24), .035, .024, (1, 0, 0)),
             ribbon(curve([(-.455, .13, 4.80 + up), (-.425, .13, 4.62 + up * .7), (-.42, .11, 4.42), (-.50, .06, 4.12)], 40), np.linspace(.06, .075, 40), .012, (0, 1, 0)),
             ribbon(curve([(-1.135, .18, 4.78 + up), (-1.17, .24, 4.58 + up * .5), (-1.165, .34, 4.34)], 30), .028, .02, (0, 1, 0)),
             ribbon(curve([(-.82, -.17, 4.48 + up), (-.80, -.17, 4.32), (-.785, -.125, 4.05)], 30), np.linspace(.11, .075, 30), .034, (1, 0, 0)),
             ribbon(curve([(-.83, -.20, 4.72 + up), (-.86, -.19, 4.95 + up), (-.98, -.16, 6.4 + up)], 30), np.linspace(.13, .10, 30), .036, (1, 0, 0))]
        for i, (o, m) in enumerate(zip(self.ligs, L)):
            put(o, *m)
            o.hide_render = lig < .5 or (i > 3 and cap < .5) or (i < 2 and implant > .02)
        if swell > .01:
            v, f = ball((-.80, .10, 4.56), 1, 48)
            d = v - (-.80, .10, 4.56)
            r = np.array((.52, .44, .50)) * (.86 + .22 * swell)
            r = r * (1 + .10 * swell * np.exp(-((d[:, 2] - .5) / .35) ** 2 - ((d[:, 1] + .6) / .5) ** 2))[:, None]
            put(self.sac, np.array((-.80, .10, 4.56)) + d * r + (0, 0, up), f)
        self.sac.hide_render = swell <= .01
        self.sac.data.materials[0].node_tree.nodes["Emission"].inputs[1].default_value = .4 + 1.1 * swell
        self.sac.data.materials[0].node_tree.nodes["Math"].inputs[1].default_value = 1.5 + 5 * (1 - min(1, swell)) ** 2
        self.prosthesis(implant, up)
        if needle > 0:
            tip, d = np.array((-1.08, -.17, 4.70 + up)), np.array((-.75, -.85, .30))
            a = tip + d * (1 - needle) * .7
            put(self.tool, *join(tube([a, a + d * .45], .008), tube([a + d * .45, a + d * .5], .026), tube([a + d * .5, a + d * 1.0], .06, 24), tube([a + d * 1.0, a + d * 1.25], .016)))
            put(self.drug, *ball(tip - d * .10, max(.001, .10 * smooth((needle - .75) * 4)) * np.ones(3)))
        self.tool.hide_render = self.drug.hide_render = needle <= 0

    def prosthesis(self, k, up):
        for o in (self.fi, self.ti, self.pi_):
            o.hide_render = k <= .02
        if k <= .02:
            return
        far = (1 - k) * .55                                              # 제자리로 다가간다
        v, f, n = self.F
        q = v + n * (.040 * self.fw - .004)[:, None] + (0, 0, up - far * .35 * 0) - (0, 0, far * .30)
        put(self.fi, q, f[(self.fw[f] > .06).any(1)].tolist())
        a = np.linspace(0, 2 * math.pi, 80, endpoint=False)
        ex = np.sign(np.cos(a)) * np.abs(np.cos(a)) ** .8
        ey = np.sin(a) - .22 * np.exp(-((a - math.pi / 2) / .4) ** 2)
        def slab(rx, ry, z0, z1):
            p = np.stack([-.795 + rx * ex, .15 + ry * ey], 1)
            e = [np.c_[p * 1, np.full(80, z)] for z in (z0, z1)]
            ff = [(j, (j + 1) % 80, 80 + (j + 1) % 80, 80 + j) for j in range(80)] + [tuple(range(80))[::-1], tuple(range(80, 160))]
            return np.vstack(e), ff
        z = self.level(-.60) - .005
        v, f = slab(.335, .265, z - .02, z + .012)
        s = tube([(-.795, .17, z), (-.795, .17, z - .45)], (.055, .035), 20)
        put(self.ti, *join((v - (0, 0, 0) + (0, 0, far * .30), f), (s[0] + (0, 0, far * .30), s[1])))
        v, f = slab(.325, .255, z + .012, z + .05)
        put(self.pi_, v + (0, 0, far * .30), f)


class Joint(View):
    """관절면을 잘라 크게 본 모습(설명용 그림). wear: 연골이 얇아짐, rough: 겉이 갈라짐, spur: 가장자리 뼈 돌기, load: 눌림, hot: 뼈의 통증, wire: 신경, juice: 윤활액"""
    LIGHT, SIZE = (0, 0, 0), 1.0
    X, Y = 110, 34

    def __init__(self):
        self.bone = material("bone", BONE, .55, .1, attr=True, bump=14)
        self.car = material("cart", CART, .15, .35, .8, attr=True, bump=0)
        self.o = {k: obj(k, m) for k, m in (("ub", self.bone), ("uc", self.car), ("lb", self.bone), ("lc", self.car))}
        self.nm = material("nerve", NERVE, .4, attr=True)
        self.wires = [obj("wire", self.nm) for _ in range(10)]
        self.juice = obj("juice", material("juice", rgb("#39b7ff"), .3, emit=.9, alpha=.75))
        self.chips = obj("chips", self.car)
        x, y = np.meshgrid(np.linspace(-1, 1, self.X), np.linspace(-.32, .32, self.Y))
        self.x, self.y = x.ravel(), y.ravel()
        r = np.random.default_rng(4)
        self.pit = np.zeros(len(self.x))                                 # 갈라지고 파인 자리
        for _ in range(34):
            a, b, w, h = r.uniform(-.7, .7), r.uniform(-.34, .34), r.uniform(.012, .035), r.uniform(.35, 1)
            t = r.uniform(-.5, .5)
            self.pit = np.maximum(self.pit, h * np.exp(-(((self.x - a) + t * (self.y - b)) / w) ** 2 - ((self.y - b) / .16) ** 2))

    def solid(self, o, top, bot, col, emit):
        """두 높이 사이를 채운 덩어리."""
        X, Y, n = self.X, self.Y, self.X * self.Y
        v = np.vstack([np.c_[self.x, self.y, top], np.c_[self.x, self.y, bot]])
        i = np.arange(n).reshape(Y, X)
        q = lambda a, b, c, d: np.stack([a.ravel(), b.ravel(), c.ravel(), d.ravel()], 1)
        f = [q(i[:-1, :-1], i[:-1, 1:], i[1:, 1:], i[1:, :-1]), q(i[:-1, :-1], i[1:, :-1], i[1:, 1:], i[:-1, 1:]) + n]
        for e in (i[0], i[-1][::-1], i[:, 0][::-1], i[:, -1]):
            f.append(np.stack([e[:-1], e[:-1] + n, e[1:] + n, e[1:]], 1))
        # 모서리가 뭉개지지 않게 옆면은 꼭짓점을 따로 쓴다
        side = np.concatenate(f[2:])
        k = len(v)
        v = np.vstack([v, v[side.ravel()]])
        f = np.concatenate(f[:2]).tolist() + (np.arange(len(side) * 4).reshape(-1, 4) + k).tolist()
        put(o, v, f)
        color(o, np.vstack([col, col, np.vstack([col, col])[side.ravel()]]), np.concatenate([emit, emit, np.concatenate([emit, emit])[side.ravel()]]))

    def set(self, wear=0, rough=0, spur=0, load=0, hot=0, wire=0, juice=0, chip=0):
        x, y = self.x, self.y
        mid = np.exp(-(x / .55) ** 2)
        lost = np.clip(wear * (.45 + .85 * mid) + wear * .16 * noise(np.c_[x, y], 9, 2), 0, 1)
        crack = rough * (self.pit * .75 + .10 * (noise(np.c_[x, y], 46, 7) + 1) * mid)
        T = .20
        tu = T * (1 - lost) * (1 - crack * .8) * (1 - .22 * load * mid)
        tl = T * (1 - lost) * (1 - .8 * rough * (np.roll(self.pit, 17) * .7 + .1 * mid)) * (1 - .22 * load * mid)
        bump = lambda s: spur * (.17 * np.exp(-((np.abs(x) - .86) / .085) ** 2) * (1 + .35 * noise(np.c_[x, y], 14, s)))
        lb = -.02 - .20 + .05 * x ** 2                                    # 아래 뼈의 윗면
        lift = .045 + .10 * (1 - load) * (1 - .8 * wear) * .6
        lc = lb + tl
        shape = .26 * x ** 2
        gap = lift + (0 if wear < .01 else 0)
        base = np.max(lc - (shape - tu) ) + gap                            # 맞닿지 않게 위 뼈를 놓는다
        ub = base + shape
        uc = ub - tu
        pain = hot * mid
        bc = np.array(BONE) + (np.array(HOT) - BONE) * (pain * .85)[:, None]
        sick = np.clip(.8 * lost + .5 * crack, 0, 1)[:, None]
        cc = np.array(CART) + (np.array(rgb("#d8c186")) - CART) * sick
        z = np.zeros(len(x))
        self.solid(self.o["ub"], np.full(len(x), base + .72), ub - bump(1), bc, .02 + 1.2 * pain)
        self.solid(self.o["lb"], lb + bump(3), np.full(len(x), -.95), bc, .02 + 1.2 * pain)
        self.solid(self.o["uc"], ub + .004, np.where(lost > .97, ub + .003, uc), cc, z + .06)
        self.solid(self.o["lc"], np.where(lost > .97, lb - .003, lc), lb - .004, cc, z + .06)
        for i, o in enumerate(self.wires):                               # 신경은 뼈에만 있다
            o.hide_render = wire < .02
            if wire < .02:
                continue
            s, a = (1 if i % 2 else -1), -.72 + .16 * i
            end = np.interp(a, x[:self.X], (ub if s > 0 else lb)[:self.X])
            z0 = base + .70 if s > 0 else -.93
            p = [(a - .05, -.335, z0), (a + .03, -.335, z0 + (end - z0) * .35), (a - .03, -.335, z0 + (end - z0) * .7), (a + .02, -.335, end + s * .035)]
            nerve(o, curve(p, 40), .0105 * wire, lambda u, k=float(np.exp(-(a / .55) ** 2)) * hot: k * smooth(u * 2))
        self.juice.hide_render = juice < .02
        if juice >= .02:
            self.solid(self.juice, uc - .003, np.maximum(lc + .003, uc - .30), np.tile(CART, (len(x), 1)), z)
        self.chips.hide_render = chip < .02
        if chip >= .02:
            r = np.random.default_rng(8)
            put(self.chips, *join(*[ball((r.uniform(-.85, .85), -.34 - r.uniform(0, .05), float(np.mean(lc)) + r.uniform(.0, .12)), np.array((r.uniform(.012, .03), .012, r.uniform(.008, .018))) * chip, 8) for _ in range(16)]))
            color(self.chips, np.tile(rgb("#e6d9a8"), (len(self.chips.data.vertices), 1)), .1)


class KneeBody(View):
    """투명한 몸 안의 뼈와 두 무릎. hl: 무릎 강조, load: 위에서 내려오는 몸무게"""
    LIGHT, SIZE = (0, 0, 6), 4.5

    def __init__(self):
        Body.__init__(self)
        self.sac.hide_render = self.sci.hide_render = True
        self.glow = [obj("glow", glass("glow", HOT, 2.0, 1.1)) for _ in range(2)]
        self.arrow = obj("arrow", material("arrow", rgb("#ffd36b"), .3, emit=1.4))

    def set(self, hl=0, both=0, load=0):
        for o, s in zip(self.glow, (-1, 1)):
            k = hl if s < 0 else hl * both
            put(o, *ball((.80 * s, .12, 4.52), np.array((.52, .52, .60)) * max(.01, k), 36))
            o.hide_render = k < .02
        self.arrow.hide_render = load < .02
        if load >= .02:
            m = []
            for s in (-1, 1):
                a, b = np.array((.80 * s, -.75, 8.6)), np.array((.80 * s, -.75, 8.6 - 3.3 * load))
                m += [tube([a, b], .10, 16), tube([b, b - (0, 0, .55)], (.30, .01), 20)]
            put(self.arrow, *join(*m))


class Leg(View):
    """무릎을 받치는 허벅지와 종아리 근육. quad, ham, calf: 강조 정도"""
    LIGHT, SIZE = (-.8, .1, 6), 2.6
    SETS = {"quad": "^Right (rectus femoris|vastus)", "ham": "^(Long head of right biceps femoris|Short head of right biceps femoris|Right semitendinosus|Right semimembranosus)", "calf": "head of right gastrocnemius"}

    def __init__(self):
        self.bone = material("bone", BONE, .5, .1, bump=7)
        for p in anatomy.parts("^Right (femur|tibia|fibula|patella|hip bone)$", "skeletal"):
            q = part(p, self.bone).modifiers.new("s", "SUBSURF")
            q.render_levels = 2
        self.m = {k: material(k, MUSCLE, .42, .12, .25, bump=22) for k in self.SETS}
        for k, r in self.SETS.items():
            for p in anatomy.parts(r, "muscular"):
                part(p, self.m[k]).modifiers.new("s", "SUBSURF").render_levels = 1
        lig = material("ligament", LIGA, .42, .15, .2, bump=40)
        obj("pat", lig, *ribbon(curve([(-.82, -.19, 4.50), (-.80, -.18, 4.32), (-.785, -.15, 4.05)], 30), np.linspace(.12, .085, 30), .025, (1, 0, 0)))
        obj("quad", lig, *ribbon(curve([(-.83, -.21, 4.70), (-.85, -.22, 4.9), (-.88, -.22, 5.15)], 30), np.linspace(.16, .12, 30), .03, (1, 0, 0)))

    def set(self, quad=0, ham=0, calf=0):
        for k, g in (("quad", quad), ("ham", ham), ("calf", calf)):
            b = self.m[k].node_tree.nodes["Principled BSDF"].inputs
            b["Base Color"].default_value = b["Emission Color"].default_value = (*mix(MUSCLE, rgb("#ff7a45"), g), 1)
            b["Emission Strength"].default_value = .22 * g


VIEWS = {"knee": Knee, "joint": Joint, "kneebody": KneeBody, "leg": Leg}
