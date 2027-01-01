"""간 무대. 간과 위, 심장은 BodyParts3D, 간세포와 잔은 직접 그렸다. 몸의 오른쪽이 x < 0."""
import math

import bpy
import numpy as np

from . import anatomy
from .stage import BONE, HOT, View, ball, clamp, curve, glass, join, material, mix, obj, part, put, rgb, skin, smooth, tube

AT = np.array((-.25, -.25, 11.9))
SOUND, FATTY, SCAR = map(rgb, ("#8a3022", "#e2b04e", "#a98a6c"))
LIVER = "^Hepatovenous segment (I|V)|^Caudate lobe of liver$"
HEART = "^Wall of (ventricle|left atrium|right atrium)$|^(Arch of|Ascending) aorta$"


def tint(m, col, emit=None):
    b = m.node_tree.nodes["Principled BSDF"].inputs
    b["Base Color"].default_value = b["Emission Color"].default_value = (*col, 1)
    if emit is not None:
        b["Emission Strength"].default_value = emit


class Organ:
    """fat: 지방이 찬 정도(노래지고 커진다), scar: 흉터(울퉁불퉁해지고 줄어든다), hot: 염증"""
    def __init__(self):
        self.mat = material("liver", SOUND, .32, .08, .45, bump=9)
        seen, ms = set(), []
        for p in anatomy.parts(LIVER):
            k = (p["name"], p["vertexCount"])
            if k not in seen:
                seen.add(k)
                v, f = anatomy.mesh(p)
                n = np.zeros_like(v)
                for i in range(3):
                    np.add.at(n, f[:, i], np.cross(v[f[:, 1]] - v[f[:, 0]], v[f[:, 2]] - v[f[:, 0]]))
                ms.append((v + .014 * n / (np.linalg.norm(n, axis=1)[:, None] + 1e-12), f))
        self.raw = [self.weld(ms)]
        r = np.random.default_rng(3)
        v, self.knots = self.raw[0][1], []                # 겉면에 촘촘히 놓인 멍울의 가운데
        for p in v[r.permutation(len(v))]:
            if not self.knots or np.linalg.norm(np.array(self.knots) - p, axis=1).min() > .125:
                self.knots.append(p)
        self.near = [np.min([np.linalg.norm(v - k, axis=1) for k in self.knots], 0) for _, v, _ in self.raw]
        self.last = None

    def weld(self, ms):
        """여러 구역으로 나뉜 간을 이음매 없는 한 덩어리로."""
        o = obj("liver", self.mat, *join(*ms))
        m = o.modifiers.new("r", "REMESH")
        m.mode, m.voxel_size = "VOXEL", .022
        m = o.modifiers.new("s", "SMOOTH")
        m.factor, m.iterations = .5, 10
        me = o.evaluated_get(bpy.context.evaluated_depsgraph_get()).to_mesh()
        v, f = np.array([tuple(p.co) for p in me.vertices]), [tuple(p.vertices) for p in me.polygons]
        o.modifiers.clear()
        put(o, v, f)
        return o, v, f

    def set(self, fat=0, scar=0, hot=0):
        tint(self.mat, mix(mix(mix(SOUND, FATTY, .85 * fat), SCAR, scar), HOT, .45 * hot), .35 * hot)
        if self.last == (fat, scar):
            return
        self.last = (fat, scar)
        for (o, v, f), d in zip(self.raw, self.near):
            r = v - AT
            n = r / (np.linalg.norm(r, axis=1)[:, None] + 1e-9)
            w = AT + r * (1 + .10 * fat * (1 - scar) - .12 * scar)
            put(o, w + n * (scar * .055 * (1 - np.clip(d / .095, 0, 1) ** 2))[:, None], f)


class Liver(View):
    """간을 가까이. near: 둘레 장기를 보일지"""
    LIGHT, SIZE = tuple(AT), 1.1

    def __init__(self):
        self.organ = Organ()
        self.side = [part(p, material("gall", rgb("#4f8a4a"), .3, .1, .5)) for p in anatomy.parts("^Gallbladder$")]
        pale = material("stomach", rgb("#d98f86"), .4, .12, .3)
        self.side += [part(p, pale) for p in anatomy.parts("^(Stomach|Esophagus)$", "digestive")]
        vein = material("vein", rgb("#4a63a8"), .4, .05, .2)
        self.side += [part(p, vein) for p in anatomy.parts("^Inferior vena cava$|^Pre-hepatic portal vein$")]

    def set(self, near=1, **k):
        self.organ.set(**k)
        for o in self.side:
            o.hide_render = near < .5


class LiverBody(View):
    """투명한 몸 안의 간. heart: 심장을 보이고 밝히는 정도, hl: 간 강조"""
    LIGHT, SIZE = (0, 0, 12), 3.2

    def __init__(self):
        g = glass("bones", BONE, .55, 1.5)
        for p in anatomy.parts(".", "skeletal"):
            if not any(k in p["name"] for k in ("tooth", "Gingiva", "cartilage")):
                part(p, g)
        skin()
        self.organ = Organ()
        st = glass("stomach", rgb("#ffb0a6"), .7, 1.4)
        for p in anatomy.parts("^Stomach$", "digestive"):
            part(p, st)
        self.red = material("heart", rgb("#b8352c"), .35, .1, .4)
        self.heart = [part(p, self.red) for p in anatomy.parts(HEART)]
        self.glow = obj("glow", glass("glow", rgb("#ffb347"), .9, 2.2))

    def set(self, heart=0, hl=0, **k):
        self.organ.set(**k)
        for o in self.heart:
            o.hide_render = heart < .02
        tint(self.red, mix(rgb("#7c2a25"), HOT, heart), .5 * heart)
        put(self.glow, *ball(AT + (0, -.05, 0), np.array((1.15, .95, .85)) * max(.01, hl), 40))
        self.glow.hide_render = hl < .02


def hexa(c, r, h=.30):
    """모서리가 둥근 육각 세포."""
    n = 48
    w = np.arange(n) * 2 * math.pi / n
    u = (w + math.pi / 6) % (math.pi / 3) - math.pi / 6
    e = np.minimum(.87 / np.cos(u), .955)
    v, f = [], []
    for s, z in ((1, -h), (1, -.05), (.985, .01), (.94, .055), (.84, .085), (.55, .105), (.001, .11)):
        v += [(c[0] + r * s * k * math.cos(a), c[1] + r * s * k * math.sin(a), z) for a, k in zip(w, e)]
    for i in range(6):
        f += [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for j in range(n)]
    return np.array(v), f


class Cells(View):
    """간세포. fat: 세포 안의 기름방울, hot: 염증과 몰려온 면역세포, scar: 세포 사이의 흉터, flow: 혈액을 타고 들어오는 연료(0~1)"""
    LIGHT, SIZE = (0, 0, 0), 1.35

    def __init__(self):
        r = np.random.default_rng(5)
        self.cell = material("cell", rgb("#d98b7c"), .42, .15, .25, bump=14)
        self.c = np.array([(x + .5 * (y % 2), y * .866, 0) for y in range(-4, 5) for x in range(-5, 5)], float) * 1.06 + (0, 0, 0)
        put(obj("cells", self.cell), *join(*[hexa(c, .53) for c in self.c]))
        floor = [(-9, -7, -.3), (9, -7, -.3), (9, 7, -.3), (-9, 7, -.3)]
        obj("blood", material("blood", rgb("#6d1a18"), .5), floor, [(0, 1, 2, 3)])
        self.nuc, self.oil = obj("nuc", material("nuc", rgb("#6a4aa0"), .35, .1, .5)), obj("oil", material("oil", rgb("#ffc94a"), .15, .25, .9, .12))
        self.drop = []
        for c in self.c:
            got = []
            while len(got) < 9:
                a, d = r.uniform(0, 2 * math.pi), .37 * math.sqrt(r.uniform())
                q, m = np.array((d * math.cos(a), d * math.sin(a))), r.uniform(.07, .17) if got else .21
                if all(np.hypot(*(q - g[0])) > (m + g[1]) * .78 for g in got) or r.uniform() < .004:
                    got.append((q, min(m, .47 - d), r.uniform(0, .5)))
            self.drop.append(got)
        self.turn = r.uniform(0, 2 * math.pi, len(self.c))
        for i, a in enumerate(self.turn):                # 핵이 밀려날 자리는 비워 둔다
            self.drop[i] = [g for g in self.drop[i] if np.hypot(*(g[0] - np.array((math.cos(a), math.sin(a))) * .37)) > g[1] + .09]
        self.white, self.fib = obj("white", material("white", rgb("#a9dcff"), .35, .2, .4, .25)), obj("fib", material("fib", rgb("#efe0bd"), .55, .1))
        self.gap = [(c + (.53 * 1.13 * math.cos(w), .53 * 1.13 * math.sin(w), 0), r.uniform()) for c in self.c for w in (math.pi / 2, math.pi / 6) if r.uniform() < .55]
        self.edge = []
        for c in self.c:
            for w in (0, math.pi / 3, 2 * math.pi / 3):
                m, t = c + (.53 * math.cos(w), .53 * math.sin(w), 0), np.array((-math.sin(w), math.cos(w), 0))
                for _ in range(3):
                    z = r.uniform(-.02, .11)
                    self.edge.append((curve([m + t * s + (*r.normal(0, .035, 2), z + r.normal(0, .02)) for s in (-.42, -.2, 0, .2, .42)], 14), r.uniform(.016, .034)))
        self.sugar, self.fuel = obj("sugar", material("sugar", (1, 1, 1), .3, .2, .3, .25)), obj("fuel", self.oil.data.materials[0])
        seen = [i for i, c in enumerate(self.c) if abs(c[0]) < 2.5 and abs(c[1]) < 1.5]
        self.go = [(r.choice(seen), r.uniform(0, .62), i % 2, r.uniform(-.5, .5)) for i in range(90)]

    def set(self, fat=0, hot=0, scar=0, flow=0):
        tint(self.cell, mix(mix(rgb("#d98b7c"), rgb("#e8b183"), fat * .7), rgb("#d9402c"), .55 * hot), .10 * hot)
        nuc, oil = [], []
        for c, d, a in zip(self.c, self.drop, self.turn):
            p = c + np.array((math.cos(a), math.sin(a), 0)) * (.06 + .31 * smooth(fat))
            nuc.append(ball(p + (0, 0, .09), (.13 - .03 * fat, .13 - .03 * fat, .09), 16))
            for q, m, w in d:
                k = smooth((fat * 1.5 - w) * 1.0)
                if k > .03:
                    oil.append(ball((c[0] + q[0], c[1] + q[1], .095), np.array((1, 1, .8)) * m * k, 16))
        put(self.nuc, *join(*nuc))
        self.oil.hide_render = not oil
        if oil:
            put(self.oil, *join(*oil))
        w = [join(*[ball(p + (0, 0, .03 + .10 * k) + np.array(e) * .07 * k, .062 * k, 10) for e in ((0, 0, .3), (1, 0, 0), (-1, 0, 0), (0, 1, 0), (0, -1, 0), (.6, .6, .5), (-.6, -.6, .5))])
             for p, s in self.gap for k in [smooth((hot * 1.6 - s * .6) * 1.0)] if k > .03]
        self.white.hide_render = not w
        if w:
            put(self.white, *join(*w))
        self.fib.hide_render = scar < .02
        if scar >= .02:
            put(self.fib, *join(*[tube(e + (0, 0, .05 * scar), g * (.25 + 1.15 * scar), 6) for e, g in self.edge[:max(3, int(len(self.edge) * clamp(.35 + scar)))]]))
        for o, kind in ((self.sugar, 0), (self.fuel, 1)):
            m = []
            for i, s, k, y in self.go:
                u = (flow - s) / .36
                if k != kind or not 0 < u < 1:
                    continue
                b = self.c[i] + (0, 0, .12)
                a = np.array((b[0] - 2.6, b[1] + y, .75))
                p, z = a + (b - a) * smooth(u) + (0, 0, .25 * math.sin(math.pi * u)), .095 * min(1, u * 8, (1 - u) * 6)
                m.append(ball(p, z, 12) if kind else (np.array([(x, y_, h) for x in (-1, 1) for y_ in (-1, 1) for h in (-1, 1)], float) * z * .8 + p,
                                                      [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)]))
            o.hide_render = not m
            if m:
                put(o, *join(*m))
                if not kind:
                    o.data.polygons.foreach_set("use_smooth", [False] * len(o.data.polygons))


def lathe(prof, n=48):
    """(반지름, 높이) 목록을 돌려 만든다."""
    w = np.arange(n) * 2 * math.pi / n
    v = [(r * math.cos(a), r * math.sin(a), z) for r, z in prof for a in w]
    return np.array(v), [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(len(prof) - 1) for j in range(n)]


class Cup(View):
    """마실 것. water: 콜라가 물로 바뀌는 정도, coffee: 1이면 커피잔"""
    LIGHT, SIZE = (0, 0, .8), 1.0

    def __init__(self):
        self.glass = obj("glass", glass("glass", rgb("#d8f0ff"), .8, 4), *lathe([(.001, .03), (.40, .03), (.43, .08), (.52, 1.6), (.49, 1.6), (.40, .12), (.001, .10)]))
        self.liq = material("liq", rgb("#3a1408"), .08, 0, .8, .25)
        self.drink = obj("drink", self.liq, *lathe([(.001, .12), (.385, .12), (.395, .16), (.465, 1.28), (.455, 1.31), (.01, 1.31)]))
        c = material("cube", (.95, .95, .95), .5, .3, emit=.08)
        self.cubes = []
        for i, (x, y, z) in enumerate([(.85, -.2, 0), (1.13, -.12, 0), (.98, .14, 0), (1.27, .17, 0), (1.42, -.14, 0), (1.0, -.06, 1), (1.24, .0, 1), (1.12, -.04, 2)]):
            b = np.array([(a, b, h) for a in (-1, 1) for b in (-1, 1) for h in (0, 2)], float) * .11
            a = i * .7
            b = b @ np.array([[math.cos(a), math.sin(a), 0], [-math.sin(a), math.cos(a), 0], [0, 0, 1]]) + (x, y, z * .222)
            o = obj("cube", c, b, [(0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3)])
            o.data.polygons.foreach_set("use_smooth", [False] * 6)
            self.cubes.append(o)
        white = material("mug", rgb("#e9eef2"), .25, .1, .6)
        self.mug = [obj("mug", white, *lathe([(.01, 0), (.40, 0), (.44, .05), (.47, .9), (.44, .92), (.41, .9), (.39, .1), (.001, .1)])),
                    obj("ear", white, *tube(curve([(.44, 0, .74), (.66, 0, .76), (.78, 0, .52), (.68, 0, .28), (.43, 0, .22)], 30), .055, 14)),
                    obj("coffee", material("coffee", rgb("#4a230e"), .9, 0, 0, .9), *lathe([(.001, .80), (.425, .80)]))]

    def set(self, water=0, coffee=0):
        on = coffee > .5
        for o in self.mug:
            o.hide_render = not on
        self.glass.hide_render = self.drink.hide_render = on
        tint(self.liq, mix(rgb("#6a2408"), rgb("#8fd6f5"), water), .25)
        self.liq.node_tree.nodes["Principled BSDF"].inputs["Alpha"].default_value = 1 - .2 * water
        for i, o in enumerate(self.cubes):
            o.hide_render = on or water * 9 > 8 - i


VIEWS = {"liver": Liver, "liverbody": LiverBody, "livercell": Cells, "cup": Cup}
