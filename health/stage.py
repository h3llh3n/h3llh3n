"""Blender 무대. 몸의 부위를 놓고, 값(params)에 따라 병이 진행되는 모습을 만든다."""
import math

import bpy
import numpy as np
from mathutils import Matrix, Vector

from . import anatomy, camera

lin = lambda c: c / 12.92 if c <= .04045 else ((c + .055) / 1.055) ** 2.4
rgb = lambda h: tuple(lin(int(h[i:i + 2], 16) / 255) for i in (1, 3, 5))
mix = lambda a, b, k: tuple(x + (y - x) * k for x, y in zip(a, b))
clamp = lambda x, a=0.0, b=1.0: max(a, min(b, x))
smooth = lambda x: (lambda k: k * k * (3 - 2 * k))(clamp(x))

BONE, DISC, GEL, NERVE, HOT, MUSCLE = map(rgb, ("#e6d6b4", "#6fb1cf", "#ffb347", "#ffe27a", "#ff3b28", "#b5463c"))


# ---- 재질과 모양
def material(name, col, rough=.45, sss=0.0, coat=0.0, emit=0.0, alpha=1.0, bump=0.0, attr=False):
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    n, b = m.node_tree, m.node_tree.nodes["Principled BSDF"]
    i = b.inputs
    i["Base Color"].default_value = i["Emission Color"].default_value = (*col, 1)
    i["Roughness"].default_value, i["Coat Weight"].default_value = rough, coat
    i["Subsurface Weight"].default_value, i["Subsurface Scale"].default_value = sss, .03
    i["Emission Strength"].default_value, i["Alpha"].default_value = emit, alpha
    if bump:
        t, u, co = (n.nodes.new(k) for k in ("ShaderNodeTexNoise", "ShaderNodeBump", "ShaderNodeTexCoord"))
        t.inputs["Scale"].default_value, t.inputs["Detail"].default_value = bump, 5
        u.inputs["Strength"].default_value, u.inputs["Distance"].default_value = .22, .015
        n.links.new(co.outputs["Object"], t.inputs["Vector"])
        n.links.new(t.outputs[0], u.inputs["Height"])
        n.links.new(u.outputs[0], i["Normal"])
    if attr:                                         # 꼭짓점 색: 신경을 따라 번지는 통증
        a = n.nodes.new("ShaderNodeAttribute")
        a.attribute_name = "col"
        n.links.new(a.outputs["Color"], i["Base Color"])
        n.links.new(a.outputs["Color"], i["Emission Color"])
        n.links.new(a.outputs["Alpha"], i["Emission Strength"])
    return m


def glass(name, col, strength=.5, power=2.6):
    """가장자리만 빛나는 투명한 피부."""
    m = bpy.data.materials.new(name)
    m.use_nodes = True
    n = m.node_tree
    n.nodes.clear()
    o, x, tr, em, lw, pw = (n.nodes.new(k) for k in ("ShaderNodeOutputMaterial", "ShaderNodeMixShader", "ShaderNodeBsdfTransparent", "ShaderNodeEmission", "ShaderNodeLayerWeight", "ShaderNodeMath"))
    pw.operation = "POWER"
    pw.inputs[1].default_value = power
    lw.inputs[0].default_value = .5
    em.inputs[0].default_value, em.inputs[1].default_value = (*col, 1), strength
    for a, b in ((lw.outputs["Facing"], pw.inputs[0]), (pw.outputs[0], x.inputs[0]), (tr.outputs[0], x.inputs[1]), (em.outputs[0], x.inputs[2]), (x.outputs[0], o.inputs[0])):
        n.links.new(a, b)
    return m


def put(o, v, f, mat=None):
    me = bpy.data.meshes.new("m")
    me.from_pydata([tuple(p) for p in v], [], [tuple(int(j) for j in q) for q in f])
    me.polygons.foreach_set("use_smooth", [True] * len(me.polygons))
    old = o.data
    me.materials.append(mat or old.materials[0])
    o.data = me
    if old and old.users == 0:
        bpy.data.meshes.remove(old)
    return o


def obj(name, mat, v=((0, 0, 0),), f=()):
    o = bpy.data.objects.new(name, bpy.data.meshes.new(name))
    bpy.context.scene.collection.objects.link(o)
    return put(o, v, f, mat)


def curve(pts, n=60):
    """점들을 부드럽게 잇는다 (Catmull-Rom)."""
    p = np.asarray(pts, float)
    p = np.vstack([2 * p[0] - p[1], p, 2 * p[-1] - p[-2]])
    out = []
    for u in np.linspace(0, len(p) - 3 - 1e-6, n):
        i, t = int(u), u - int(u)
        a, b, c, d = p[i:i + 4]
        out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out)


def tube(path, r, sides=12):
    """r: 굵기 하나 또는 점마다."""
    p = np.asarray(path, float)
    r = np.broadcast_to(r, len(p))
    t = np.gradient(p, axis=0)
    t /= np.linalg.norm(t, axis=1)[:, None] + 1e-9
    up = np.array([1.0, 0, 0]) if abs(t[0][0]) < .8 else np.array([0, 1.0, 0])
    v = []
    for q, d, k in zip(p, t, r):
        a = np.cross(d, up)
        a /= np.linalg.norm(a) + 1e-9
        b = np.cross(d, a)
        up = np.cross(a, d)
        v += [q + k * (a * math.cos(w) + b * math.sin(w)) for w in np.arange(sides) * 2 * math.pi / sides]
    m = len(p)
    f = [(i * sides + j, i * sides + (j + 1) % sides, (i + 1) * sides + (j + 1) % sides, (i + 1) * sides + j) for i in range(m - 1) for j in range(sides)]
    f += [tuple(range(sides))[::-1], tuple(range((m - 1) * sides, m * sides))]
    return np.array(v), f


def ball(c, r, n=20):
    """r: 반지름 하나 또는 (x, y, z)."""
    r = np.broadcast_to(r, 3)
    v = [(math.sin(a) * math.cos(b), math.sin(a) * math.sin(b), math.cos(a)) for a in np.linspace(0, math.pi, n // 2 + 1) for b in np.arange(n) * 2 * math.pi / n]
    f = [(i * n + j, (i + 1) * n + j, (i + 1) * n + (j + 1) % n, i * n + (j + 1) % n) for i in range(n // 2) for j in range(n)]
    return np.array(v) * r + np.asarray(c), f


def join(*ms):
    v, f, k = [], [], 0
    for a, b in ms:
        v.append(np.asarray(a))
        f += [tuple(int(j) + k for j in q) for q in b]
        k += len(a)
    return np.vstack(v), f


def part(p, mat):
    v, f = anatomy.mesh(p)
    return obj(p["name"], mat, v, f)


# ---- 신경 길 (몸의 오른쪽이 x < 0). 모형에 없어서 뼈의 위치에 맞춰 직접 그렸다
CANAL = [(0, .30, 11.9), (0, .28, 11.4), (0, .29, 11.0), (0, .30, 10.66), (0, .37, 10.36), (0, .44, 10.12), (0, .55, 9.86), (0, .68, 9.6)]
SCIATIC = [(0, .37, 10.38), (-.10, .37, 10.24), (-.17, .40, 10.10), (-.27, .36, 9.95), (-.40, .38, 9.75), (-.52, .55, 9.45), (-.68, .68, 9.15), (-.80, .62, 8.7), (-.80, .50, 8.0),
           (-.78, .46, 7.0), (-.76, .50, 6.0), (-.76, .56, 5.1), (-.84, .55, 4.6), (-1.02, .46, 4.15), (-1.24, .20, 3.5), (-1.24, .06, 2.6), (-1.12, .02, 1.6), (-.98, -.16, .95), (-.90, -.55, .6), (-.88, -1.0, .38)]
ROOTS = [(11.36, .24), (11.0, .20), (10.70, .18), (10.36, .25), (10.02, .36)]


def nerve(o, path, r, heat, sides=10, base=NERVE):
    """heat(s): 0~1 위치마다 붉어지는 정도."""
    v, f = tube(path, r, sides)
    put(o, v, f)
    at = o.data.color_attributes.new("col", "FLOAT_COLOR", "POINT")
    s = np.repeat(np.linspace(0, 1, len(path)), sides)
    h = np.array([heat(x) for x in s])
    c = np.array([(*mix(base, HOT, k), .06 + 2.6 * k) for k in h], np.float32)
    at.data.foreach_set("color", c.ravel())


class View:
    """장면 하나의 물건들. set(params) 로 모양을 바꾼다."""
    LIGHT, SIZE = (0, .4, 10.2), 1.0

    def set(self, **k):
        pass


class Spine(View):
    """허리뼈와 디스크, 신경. hl: 아픈 디스크 강조, out: 튀어나온 정도, pain: 신경을 따라 번진 정도, needle: 주사, pelvis"""
    LIGHT = (0, .4, 10.2)

    def __init__(self):
        self.bone, self.disc = material("bone", BONE, .5, .12, bump=9), material("disc", DISC, .28, .25, .4)
        self.sick, self.nm = material("sick", DISC, .28, .25, .4), material("nerve", NERVE, .4, attr=True)
        for p in anatomy.parts("lumbar vertebra$|^Sacrum$|^(Twelfth|Eleventh|Tenth) thoracic vertebra$", "skeletal"):
            if not p["name"].startswith("Inter"):
                part(p, self.bone)
        self.hips = [part(p, self.bone) for p in anatomy.parts("hip bone$", "skeletal")]
        for p in anatomy.parts("^Intervertebral disk( of (first|second|third|fourth|fifth) lumbar| of (tenth|eleventh))?", "skeletal"):
            z = p["bounds"][0][1] * 10
            if 9.5 < z < 12.3:
                part(p, self.sick if "fourth lumbar" in p["name"] else self.disc)
        self.sac = obj("sac", self.nm)
        self.roots = [obj("root", self.nm) for _ in range(9)]
        self.sci = obj("sciatic", self.nm)
        self.gel = obj("gel", material("gel", HOT, .25, .2, .6, .5))
        self.steel, self.med = material("steel", (.75, .8, .85), .18, coat=1), material("med", rgb("#58e0b0"), .3, emit=1.2)
        self.tool, self.drug = obj("tool", self.steel), obj("drug", self.med)

    def set(self, hl=0, out=0, pain=0, needle=0, pelvis=1, relief=0):
        for i, k in (("Base Color", 1), ("Emission Color", 1)):
            self.sick.node_tree.nodes["Principled BSDF"].inputs[i].default_value = (*mix(DISC, HOT, hl * (1 - relief)), 1)
        self.sick.node_tree.nodes["Principled BSDF"].inputs["Emission Strength"].default_value = .5 * hl * (1 - relief)
        for o in self.hips:
            o.hide_render = pelvis < .5
        nerve(self.sac, curve(CANAL, 70), np.linspace(.075, .05, 70), lambda s: 0, 14)
        j = 0
        for z, y in ROOTS:
            for side in (-1, 1):
                if side < 0 and z == 10.36:
                    continue
                q = [(0, y + .08, z + .16), (side * .10, y + .07, z + .03), (side * .24, y + .04, z - .10), (side * .42, y - .08, z - .34), (side * .52, y - .14, z - .62)]
                nerve(self.roots[j], curve(q, 26), .026, lambda s: 0)
                j += 1
        hot = pain * (1 - relief)
        nerve(self.sci, curve(SCIATIC, 220), np.interp(np.linspace(0, 1, 220), (0, .12, .3, .6, 1), (.032, .034, .055, .045, .022)), lambda s: smooth((hot * 1.12 - s) * 9) if hot else 0)
        k = max(.001, out * (1 - .75 * relief))
        put(self.gel, *ball((-.13, .335 + .045 * k, 10.19), np.array((.085, .075, .06)) * k))
        if needle > 0:
            tip = np.array((-.17, .47, 10.13))
            d = np.array((-.25, 1.1, .35))
            a = tip + d * (1 - needle) * 1.1
            put(self.tool, *join(tube([a, a + d * .8], .011), tube([a + d * .8, a + d * .9], .035), tube([a + d * .9, a + d * 1.7], .075, 20), tube([a + d * 1.7, a + d * 2.1], .02)))
            put(self.drug, *ball(tip, max(.001, .13 * smooth((needle - .75) * 4) * 1.0) * np.ones(3)))
        self.tool.hide_render = self.drug.hide_render = needle <= 0


class Disc(View):
    """위에서 본 디스크 단면. 아래는 실제 5번 허리뼈 모형, 디스크는 층과 수핵이 보이게 직접 만들었다.
    dry: 수분이 빠짐, bulge: 밀려 나옴, leak: 수핵이 새어 나온 정도, frag: 떨어져 나온 조각, hot: 염증, eat: 흡수된 정도, tool: 수술 기구"""
    LIGHT, SIZE = (0, .3, 10.4), .55
    TH = math.radians(128)                               # 뒤쪽 바깥(오른쪽 다리 쪽)

    def __init__(self):
        self.bone = material("bone", BONE, .5, .12, bump=9)
        part(anatomy.parts("^Fifth lumbar vertebra$", "skeletal")[0], self.bone)
        part(anatomy.parts("^Sacrum$", "skeletal")[0], self.bone)
        self.ring = [material(f"ring{i}", DISC, .35, .2, .3, bump=60) for i in range(6)]
        self.rings = [obj(f"ring{i}", m) for i, m in enumerate(self.ring)]
        self.gm = material("nucleus", GEL, .12, .3, .9, .25)
        self.core, self.bulb, self.frag = (obj(k, self.gm) for k in ("core", "bulb", "frag"))
        self.nm = material("nerve", NERVE, .4, attr=True)
        self.cauda = [obj("cauda", self.nm) for _ in range(9)]
        self.root = [obj("rootR", self.nm), obj("rootL", self.nm)]
        self.sac = obj("dura", glass("dura", rgb("#ffe9a8"), .55, 1.6))
        self.tool = obj("tool", material("steel", (.75, .8, .85), .18, coat=1))

    w = staticmethod(anatomy.disc_point)

    @staticmethod
    def edge(a):
        """디스크 가장자리 (강낭콩 모양). a: 0 은 왼쪽 몸, 90도는 뒤."""
        x, y = .245 * np.cos(a), .185 * np.sin(a)
        return x, y - .035 * np.exp(-((a - math.pi / 2) / .55) ** 2)

    def set(self, dry=0, bulge=0, leak=0, frag=0, hot=0, eat=0, tool=0):
        h = .062 * (1 - .38 * dry)
        a = np.linspace(0, 2 * math.pi, 96, endpoint=False)
        x, y = self.edge(a)
        g = np.exp(-((a - self.TH) / .42) ** 2)
        push = 1 + .20 * bulge * (1 - .8 * eat) * g + .05 * dry
        for i, o in enumerate(self.rings):
            r1, r0 = 1 - .085 * i, 1 - .085 * (i + 1) + .004
            top = h * (1 + .10 * i / 6)
            loops = []
            for r, z in ((r1, -h), (r1 * 1.012, 0), (r1, top), (r0, top + .002), (r0, -h)):
                q = 1 + (push - 1) * r ** 2
                loops.append(np.stack([x * r * q, y * r * q, np.full(96, z)], 1))
            f = [(k * 96 + j, k * 96 + (j + 1) % 96, (k + 1) * 96 + (j + 1) % 96, (k + 1) * 96 + j) for k in range(4) for j in range(96)]
            put(o, self.w(np.vstack(loops)), f)
            col = mix(mix(DISC, (1, 1, 1), .10 if i % 2 else .42), rgb("#8d7558"), .55 * dry)
            b = self.ring[i].node_tree.nodes["Principled BSDF"].inputs
            b["Base Color"].default_value = (*col, 1)
        d = np.array((math.cos(self.TH), math.sin(self.TH), 0))
        ex = np.hypot(*self.edge(self.TH))
        r = np.array((.118, .085, h * (1.32 - .3 * dry))) * (1 - .10 * min(leak, 1))
        put(self.core, *(lambda v, f: (self.w(v), f))(*ball(d * .02 * leak + (0, -.012, .012), r, 40)))
        gel = mix(mix(GEL, rgb("#a9824f"), .6 * dry), HOT, .55 * hot)
        b = self.gm.node_tree.nodes["Principled BSDF"].inputs
        b["Base Color"].default_value = b["Emission Color"].default_value = (*gel, 1)
        b["Emission Strength"].default_value = .22 + .5 * hot
        L = clamp(leak)
        far = .05 + (ex + .035 - .05) * L                # 새어 나온 끝의 위치
        size = .058 * smooth((leak - .55) / .5) * (1 - .82 * eat) if frag < .02 else 0
        s = np.linspace(.04, far, 24)
        rad = np.interp(np.linspace(0, 1, 24), (0, .5, 1), (.05, .024, .026)) * min(1, L * 3) * (1 - .5 * eat) + 1e-4
        path = d * s[:, None] + (0, 0, h * .95) + np.stack([np.sin(s * 40) * .006, np.zeros(24), np.zeros(24)], 1)
        m = [tube(path if frag < .5 else path[:14], rad if frag < .5 else rad[:14], 14)]
        if size > .002:
            m.append(ball(d * (ex + .045) + (0, .01, h * .35), np.array((1.15, .9, .9)) * size, 24))
        v, f = join(*m)
        put(self.bulb, self.w(v), f)
        self.bulb.hide_render = leak < .02
        fr = max(1e-3, .052 * (1 - eat))
        v, f = join(ball(d * (ex + .055 + .02 * frag) + (.004, .012, h * .4 - .05 * frag), np.array((1.1, .85, 1.0)) * fr, 24),
                    ball(d * (ex + .055 + .02 * frag) + (-.04, .02, h * .4 - .06 * frag), np.array((.6, .6, .55)) * fr, 18))
        put(self.frag, self.w(v), f)
        self.frag.hide_render = frag < .02 or eat > .97 or tool > .8
        press = smooth((max(leak, frag) - .55) / .5) * (1 - eat) * (tool < .8) + .25 * bulge * (1 - eat)
        # 신경: 가운데 주머니(경막)와 말총, 양옆으로 갈라지는 신경뿌리
        cy = .275
        v, f = tube(curve([(0, cy - .01, .17), (0, cy, .08), (0, cy + .02, -.1), (0, cy + .10, -.5)], 30), .088, 28)
        put(self.sac, self.w(v), f)
        for i, o in enumerate(self.cauda):
            t = i * 2 * math.pi / 8
            q = (0, 0) if i == 8 else (.05 * math.cos(t), .045 * math.sin(t))
            nerve(o, self.w(curve([(q[0], cy - .01 + q[1], .19 + .02 * (i % 3)), (q[0] * 1.05, cy + q[1], .08), (q[0], cy + .02 + q[1], -.1), (q[0], cy + .1 + q[1], -.5)], 24)), .0145, lambda s: 0, 8)
        for o, sd in zip(self.root, (-1, 1)):
            p = press if sd < 0 else 0
            heat = hot * p if sd < 0 else 0
            q = [(sd * .105, cy - .04, .20), (sd * .112, cy - .04, .12), (sd * (.120 - .008 * p), cy - .045 + .055 * p, .03), (sd * .125, cy + .01 * p, -.10), (sd * .135, cy + .03, -.27), (sd * .22, cy + .03, -.45)]
            path = self.w(curve(q, 60))
            s = np.linspace(0, 1, 60)
            nerve(o, path, .027 - .009 * p * np.exp(-((s - .5) / .10) ** 2) + .006 * heat * np.exp(-((s - .66) / .12) ** 2), lambda u, k=heat: k * smooth((u - .36) * 6))
        if tool > 0:
            tip = d * (ex + .10) + (-.0, .03, .06)
            a = self.w(tip + np.array((-.18, .30, .55)) * (1 - min(1, tool * 1.6)))
            e = self.w(tip + np.array((-.55, .85, 1.7)))
            put(self.tool, *join(tube([a, a + (e - a) * .06], (.006, .020), 14), tube([a + (e - a) * .06, e], .022, 16)))
        self.tool.hide_render = tool <= 0


class Body(View):
    """투명한 몸 안의 뼈와 다리로 내려가는 신경. hl: 허리 강조, pain: 다리로 번진 정도"""
    LIGHT, SIZE = (0, 0, 10), 4.5

    def __init__(self):
        self.bone, self.disc = material("bone", BONE, .5, 0, bump=5), material("disc", DISC, .3)
        self.sick, self.nm = material("sick", DISC, .3), material("nerve", NERVE, .4, attr=True)
        for p in anatomy.parts(".", "skeletal"):
            if any(k in p["name"] for k in ("tooth", "Gingiva", "cartilage")):
                continue
            n = p["name"]
            part(p, self.sick if n == "Intervertebral disk of fourth lumbar vertebra" else self.disc if "disk" in n else self.bone)
        v, f = anatomy.mesh(anatomy.parts("^Skin$")[0])
        m = v[f].mean(1)
        front = (np.abs(m[:, 0]) < .62) & (m[:, 2] > 7.6) & (m[:, 2] < 9.25) & (m[:, 1] < .1)      # 사타구니 앞쪽은 그리지 않는다
        obj("skin", glass("skin", rgb("#7fc8ff"), .75, 2.2), v, f[~front])
        self.sac, self.sci = obj("sac", self.nm), obj("sci", self.nm)

    def set(self, hl=0, pain=0):
        b = self.sick.node_tree.nodes["Principled BSDF"].inputs
        b["Base Color"].default_value = b["Emission Color"].default_value = (*mix(DISC, HOT, hl), 1)
        b["Emission Strength"].default_value = 6 * hl
        nerve(self.sac, curve([(0, .55, 14.9), (0, .75, 13.6), (0, .6, 12.4)] + CANAL, 90), .06, lambda s: 0)
        nerve(self.sci, curve(SCIATIC, 260), .062, lambda s: smooth((pain * 1.12 - s) * 9) if pain else 0)


class Muscle(View):
    """허리를 받치는 근육. back, core, hip: 강조 정도, on: 보이는 정도"""
    LIGHT, SIZE = (0, .3, 10.5), 2.4
    SETS = {"back": "iliocostalis lumborum|longissimus thoracis|iliocostalis thoracis|spinalis thoracis", "core": "external oblique|psoas major", "hip": "gluteus (maximus|medius)"}

    def __init__(self):
        self.bone, self.disc = material("bone", BONE, .5, .1, bump=7), material("disc", DISC, .3, .2, .4)
        for p in anatomy.parts("vertebra$|hip bone|^Sacrum|rib$|femur$|disk", "skeletal"):
            if p["bounds"][1][1] < 1.46:
                part(p, self.disc if "disk" in p["name"] else self.bone)
        self.m = {k: material(k, MUSCLE, .42, .12, .25, bump=22) for k in self.SETS}
        self.o = {k: [part(p, self.m[k]) for p in anatomy.parts(r, "muscular")] for k, r in self.SETS.items()}

    def set(self, back=0, core=0, hip=0, show="back core hip"):
        for k, g in (("back", back), ("core", core), ("hip", hip)):
            b = self.m[k].node_tree.nodes["Principled BSDF"].inputs
            b["Base Color"].default_value = b["Emission Color"].default_value = (*mix(MUSCLE, rgb("#e2603f"), g), 1)
            b["Emission Strength"].default_value = .16 * g
            for o in self.o[k]:
                o.hide_render = k not in show.split()


# ---- 자세를 보여 주는 인형 (직접 만든 것). 각도는 도, + 는 앞으로 굽힘
STAND = dict(x=0, z=0, pitch=0, waist=0, chest=0, neck=0, hipL=0, hipR=0, kneeL=0, kneeR=0, armL=8, armR=8, elbL=12, elbR=12, ankL=0, ankR=0, box=0, chair=0, bed=0)
POSES = {
    "stand": {},
    "walk1": dict(hipL=28, hipR=-20, kneeL=8, kneeR=22, armL=-24, armR=30, elbL=22, elbR=40, z=-.22, ankR=-18, ankL=10),
    "walk2": dict(hipL=2, hipR=14, kneeL=2, kneeR=52, armL=2, armR=6, elbL=22, elbR=26, z=0),
    "walk3": dict(hipL=-20, hipR=28, kneeL=22, kneeR=8, armL=30, armR=-24, elbL=40, elbR=22, z=-.22, ankL=-18, ankR=10),
    "walk4": dict(hipL=14, hipR=2, kneeL=52, kneeR=2, armL=6, armR=2, elbL=26, elbR=22, z=0),
    "slump": dict(chair=1, z=-4.05, pitch=-14, waist=30, chest=26, neck=-16, hipL=76, hipR=76, kneeL=90, kneeR=90, armL=42, armR=42, elbL=60, elbR=60),
    "sit": dict(chair=1, z=-4.05, pitch=0, waist=0, chest=2, neck=0, hipL=90, hipR=90, kneeL=90, kneeR=90, armL=30, armR=30, elbL=62, elbR=62),
    "badlift": dict(pitch=52, waist=34, chest=24, neck=-20, hipL=50, hipR=50, kneeL=8, kneeR=8, armL=92, armR=92, elbL=6, elbR=6, box=1, z=-.05),
    "goodlift": dict(z=-3.0, x=0, pitch=38, waist=2, chest=2, neck=-18, hipL=118, hipR=118, kneeL=112, kneeR=112, armL=62, armR=62, elbL=14, elbR=14, ankL=32, ankR=32, box=1),
    "lift2": dict(pitch=0, waist=0, armL=22, armR=22, elbL=72, elbR=72, box=1),
    "lie": dict(bed=1, pitch=-90, z=-6.55, hipL=38, hipR=38, kneeL=62, kneeR=62, armL=6, armR=6, elbL=8, elbR=8),
    "bend": dict(pitch=-3, waist=4, hipL=0, hipR=0, armL=-28, armR=8, elbL=70, elbR=12, kneeR=14, hipR_=0),
}


def pose(name):
    return STAND | {k: v for k, v in POSES[name].items() if k in STAND}


class Figure(View):
    """a 자세에서 b 자세로 k 만큼 움직인 인형. ache: 허리 통증 표시, ok: 허리를 초록으로"""
    LIGHT, SIZE = (0, 0, 8), 5.0

    def __init__(self):
        self.skin, self.joint = material("fig", rgb("#dfe8ee"), .55, .05, .15), material("joint", rgb("#8fa6b5"), .5)
        self.shirt, self.pants = material("shirt", rgb("#3f8fb0"), .7), material("pants", rgb("#33485c"), .75)
        self.spine = material("spine", HOT, .4, emit=2)
        self.wood, self.pad = material("wood", rgb("#b98a55"), .6), material("pad", rgb("#54708a"), .8)
        self.o = {}

    def cap(self, key, mat, a, b, r0, r1, sq=1.0):
        s = np.linspace(0, 1, 9)
        path = np.array(a) + (np.array(b) - np.array(a)) * s[:, None]
        v, f = join(tube(path, r0 + (r1 - r0) * s, 20), ball(a, r0, 20), ball(b, r1, 20))
        if key not in self.o:
            self.o[key] = obj(key, mat)
        put(self.o[key], v, f)

    def set(self, a="stand", b="stand", k=0, ache=0, ok=0):
        A, B = pose(a), pose(b)
        q = {n: A[n] + (B[n] - A[n]) * k for n in A}
        rot = lambda d: np.array(Matrix.Rotation(math.radians(d), 3, "X"))
        base = np.array((0, q["x"], 9.0 + q["z"]))
        R = rot(q["pitch"])
        at = lambda R, o, v: o + R @ np.array(v, float)
        W = at(R, base, (0, 0, .9))
        R1 = R @ rot(q["waist"])
        C = at(R1, W, (0, 0, 1.35))
        R2 = R1 @ rot(q["chest"])
        N = at(R2, C, (0, 0, 1.75))
        R3 = R2 @ rot(q["neck"])
        H = at(R3, N, (0, -.12, .95))
        self.cap("pelvis", self.pants, at(R, base, (-.42, 0, .1)), at(R, base, (.42, 0, .1)), .78, .78)
        self.cap("waist", self.shirt, at(R, base, (0, 0, .55)), W, .92, .86)
        self.cap("belly", self.shirt, W, C, .86, 1.0)
        self.cap("chest", self.shirt, at(R2, C, (-.35, 0, .55)), at(R2, C, (.35, 0, .55)), 1.02, 1.02)
        self.cap("shoulder", self.shirt, at(R2, C, (-1.12, 0, 1.25)), at(R2, C, (1.12, 0, 1.25)), .52, .52)
        self.cap("neck", self.skin, at(R2, C, (0, 0, 1.4)), N, .42, .36)
        self.cap("head", self.skin, at(R3, N, (0, -.05, .55)), H, .62, .72)
        hands = []
        for s, L in ((-1, "R"), (1, "L")):
            hip = at(R, base, (s * .55, 0, -.1))
            T = R @ rot(-q["hip" + L])
            kn = at(T, hip, (0, 0, -4.1))
            S = T @ rot(q["knee" + L])
            an = at(S, kn, (0, 0, -3.95))
            F = S @ rot(-q["ank" + L])
            self.cap("thigh" + L, self.pants, hip, kn, .66, .46)
            self.cap("shin" + L, self.pants, kn, an, .45, .27)
            self.cap("foot" + L, self.joint, at(F, an, (0, .15, -.28)), at(F, an, (0, -1.15, -.42)), .30, .22)
            sh = at(R2, C, (s * 1.42, 0, 1.2))
            U = R2 @ rot(-q["arm" + L])
            el = at(U, sh, (s * .12, 0, -2.5))
            D = U @ rot(-q["elb" + L])
            ha = at(D, el, (0, 0, -2.3))
            self.cap("up" + L, self.shirt, sh, el, .40, .31)
            self.cap("low" + L, self.skin, el, ha, .30, .21)
            self.cap("hand" + L, self.skin, ha, at(D, ha, (0, 0, -.42)), .25, .2)
            hands.append(at(D, ha, (0, 0, -.5)))
        # 등에 드러나 보이는 척추
        pts = [at(R, base, (0, .80, .15)), at(R, base, (0, .93, .7)), at(R1, W, (0, .92, .6)), at(R2, C, (0, 1.03, .3)), at(R2, C, (0, .95, 1.0)), at(R2, C, (0, .55, 1.7))]
        p = curve(pts, 17)
        m = [ball(x, (.15, .15, .13), 12) for x in p]
        if "sp" not in self.o:
            self.o["sp"], self.o["hot"] = obj("sp", material("bone", BONE, .4, emit=.25)), obj("hot", self.spine)
        put(self.o["sp"], *join(*m))
        put(self.o["hot"], *join(*[ball(x, .23 * max(.001, ache, ok), 14) for x in p[2:6]]))
        b_ = self.spine.node_tree.nodes["Principled BSDF"].inputs
        b_["Base Color"].default_value = b_["Emission Color"].default_value = (*(rgb("#3fe08f") if ok > ache else HOT), 1)
        self.o["hot"].hide_render = max(ache, ok) < .02
        self.thing("box", q["box"], self.wood, [(np.mean(hands, 0) + (0, -.55, -.35), (.95, .62, .62))])
        self.thing("chair", q["chair"], self.pad, [((0, -.3, 3.9), (1.5, 1.7, .22)), ((0, 1.55, 6.3), (1.4, .16, 1.7)), ((-1.2, -1.6, 1.9), (.12, .12, 1.9)), ((1.2, -1.6, 1.9), (.12, .12, 1.9)), ((-1.2, 1.3, 1.9), (.12, .12, 1.9)), ((1.2, 1.3, 1.9), (.12, .12, 1.9))])
        self.thing("bed", q["bed"], self.pad, [((0, 1.0, .85), (2.6, 8.6, .55)), ((0, 5.9, 1.65), (1.2, .8, .28))])

    def thing(self, key, k, mat, boxes):
        if key not in self.o:
            self.o[key] = obj(key, mat)
        v, f = [], []
        for c, h in boxes:
            n = len(v)
            v += [np.array(c) + np.array(h) * (x, y, z) for x in (-1, 1) for y in (-1, 1) for z in (-1, 1)]
            f += [tuple(n + j for j in t) for t in ((0, 1, 3, 2), (4, 6, 7, 5), (0, 4, 5, 1), (2, 3, 7, 6), (0, 2, 6, 4), (1, 5, 7, 3))]
        put(self.o[key], v, f)
        self.o[key].data.polygons.foreach_set("use_smooth", [False] * len(f))
        self.o[key].hide_render = k < .5


VIEWS = {"spine": Spine, "disc": Disc, "body": Body, "muscle": Muscle, "figure": Figure}


def light(loc, target, energy, size, col):
    d = bpy.data.lights.new("l", "AREA")
    d.energy, d.size, d.color = energy, size, col
    o = bpy.data.objects.new("l", d)
    o.location = loc
    o.rotation_euler = (Vector(target) - Vector(loc)).to_track_quat("-Z", "Y").to_euler()
    bpy.context.scene.collection.objects.link(o)
    return o


class Stage:
    def __init__(self, view, size, samples=8):
        bpy.ops.wm.read_factory_settings(use_empty=True)
        sc = self.sc = bpy.context.scene
        sc.render.engine = "CYCLES"
        c = sc.cycles
        c.device, c.samples, c.use_denoising, c.use_adaptive_sampling = "CPU", samples, True, True
        c.max_bounces, c.transparent_max_bounces, c.diffuse_bounces, c.glossy_bounces = 4, 12, 2, 2
        sc.render.use_persistent_data = sc.render.film_transparent = True
        sc.view_settings.view_transform, sc.view_settings.look = "AgX", "AgX - Medium High Contrast"
        sc.render.resolution_x, sc.render.resolution_y = size
        sc.render.image_settings.file_format, sc.render.image_settings.color_mode, sc.render.image_settings.quality = "WEBP", "RGBA", 92
        w = bpy.data.worlds.new("w")
        sc.world, w.use_nodes = w, True
        w.node_tree.nodes["Background"].inputs[0].default_value = (.10, .16, .22, 1)
        self.view = VIEWS[view]()
        k = self.view.SIZE * 2.2
        self.lights = [((-2.2, 2.4, 1.8), 95, 1.4, (1, .93, .84)), ((2.6, 1.2, .5), 40, 1.8, (.65, .84, 1)), ((.8, -2.6, 1.6), 70, 1.2, (.5, .8, 1))]
        self.lamps = [light((0, 0, 0), (0, 0, 1), e * k * k, s * k, col) for _, e, s, col in self.lights]
        self.k = k
        d = bpy.data.cameras.new("c")
        d.sensor_width, d.clip_start = camera.SENSOR, .01
        self.cam = bpy.data.objects.new("c", d)
        sc.collection.objects.link(self.cam)
        sc.camera = self.cam

    def render(self, cam, params, out):
        self.view.set(**params)
        e, r, u, f = camera.axes(cam)
        self.cam.data.lens = cam[6]
        self.cam.matrix_world = Matrix(((r[0], u[0], -f[0], e[0]), (r[1], u[1], -f[1], e[1]), (r[2], u[2], -f[2], e[2]), (0, 0, 0, 1)))
        T = Vector(self.view.LIGHT)                      # 조명은 카메라와 함께 돈다
        a = -math.radians(cam[0])
        for o, (p, *_) in zip(self.lamps, self.lights):
            o.location = T + Matrix.Rotation(a, 3, "Z") @ Vector(p) * self.k
            o.rotation_euler = (T - o.location).to_track_quat("-Z", "Y").to_euler()
        self.sc.render.filepath = str(out)
        bpy.ops.render.render(write_still=True)
