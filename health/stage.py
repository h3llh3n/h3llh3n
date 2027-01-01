"""Blender 무대. 몸의 부위를 놓고, 값(params)에 따라 병이 진행되는 모습을 만든다."""
import math

import bpy
import numpy as np
from mathutils import Matrix, Vector

from . import anatomy, camera, man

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


def skin():
    """가장자리만 보이는 투명한 피부. 사타구니 앞쪽은 그리지 않는다."""
    v, f = anatomy.mesh(anatomy.parts("^Skin$")[0])
    m = v[f].mean(1)
    front = (np.abs(m[:, 0]) < .62) & (m[:, 2] > 7.6) & (m[:, 2] < 9.25) & (m[:, 1] < .1)
    return obj("skin", glass("skin", rgb("#7fc8ff"), .75, 2.2), v, f[~front])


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
        skin()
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


# ---- 자세를 보여 주는 사람 (man.py: 180cm 남성). 각도는 도, + 는 앞으로 굽힘
STAND = dict(pitch=0, waist=0, chest=0, neck=0, hipL=0, hipR=0, kneeL=0, kneeR=0, armL=2, armR=2, elbL=9, elbR=9, ankL=0, ankR=0, out=0, curl=1.25, plant=1, box=0, chair=0, bed=0, head=0, phone=0, desk=0, screen=0)
STAND["in"] = 0
POSES = {
    "stand": {},
    "slump": dict(chair=1, pitch=-16, waist=34, chest=24, neck=-8, hipL=74, hipR=74, kneeL=90, kneeR=90, armL=38, armR=38, elbL=52, elbR=52),
    "sit": dict(chair=1, pitch=0, waist=0, chest=0, neck=2, hipL=90, hipR=90, kneeL=90, kneeR=90, armL=26, armR=26, elbL=62, elbR=62),
    "badlift": dict(pitch=58, waist=36, chest=22, neck=-18, hipL=56, hipR=56, kneeL=6, kneeR=6, ankL=8, ankR=8, armL=104, armR=104, elbL=6, elbR=6, box=1),
    "goodlift": dict(pitch=36, waist=4, chest=2, neck=-14, hipL=112, hipR=112, kneeL=108, kneeR=108, ankL=32, ankR=32, armL=52, armR=52, elbL=22, elbR=22, out=.05, box=1),
    "lift2": dict(armL=14, armR=14, elbL=82, elbR=82, box=1),
    "flat": dict(bed=1, plant=0, pitch=-90, hipL=48, hipR=2, kneeL=92, kneeR=0, armL=2, armR=2, elbL=8, elbR=8, ankL=-40, ankR=8),
    "raise": dict(bed=1, plant=0, pitch=-90, hipL=48, hipR=44, kneeL=92, kneeR=0, armL=2, armR=2, elbL=8, elbR=8, ankL=-40, ankR=12),
    "cane": dict(armL=24, elbL=26),
    # 목: neck 은 목 전체, head 는 머리만. 거북목은 목이 앞으로 가고 얼굴은 앞을 본다
    "phone": dict(pitch=2, chest=10, neck=34, head=6, armL=24, armR=24, elbL=92, elbR=92, phone=1) | {"in": 26},
    "phoneup": dict(neck=8, head=2, armL=50, armR=50, elbL=98, elbR=98, phone=1) | {"in": 24},
    "poke": dict(chair=1, pitch=-4, waist=14, chest=16, neck=26, head=-34, hipL=86, hipR=86, kneeL=90, kneeR=90, armL=44, armR=44, elbL=74, elbR=74, desk=1, screen=0),
    "tall": dict(chair=1, neck=2, hipL=90, hipR=90, kneeL=90, kneeR=90, armL=30, armR=30, elbL=78, elbR=78, desk=1, screen=1),
    "ahead": dict(neck=18, head=-20),
    "tuck": dict(neck=-9, head=13),
    "elbows": dict(armL=8, armR=8, elbL=92, elbR=92),
    "squeeze": dict(chest=-5, armL=-24, armR=-24, elbL=96, elbR=96, out=.10),
    "lie": dict(bed=1, plant=0, pitch=-90, hipL=48, hipR=48, kneeL=92, kneeR=92, armL=2, armR=2, elbL=8, elbR=8, ankL=-40, ankR=-40),
}


def pose(name):
    """walk0.25: 한 걸음 주기(두 걸음)의 1/4 지점"""
    if not name.startswith("walk"):
        return STAND | POSES[name]
    u, q = float(name[4:]), dict(STAND, plant=0, pitch=3, chest=-1)
    for L, o in (("L", 0.0), ("R", .5)):
        w = (u + o) % 1
        for n, k in (("hip", HIP), ("knee", KNEE), ("ank", ANKLE)):
            q[n + L] = wave(k, w)
        q["arm" + L] = -17 * math.cos(2 * math.pi * w)
        q["elb" + L] = 19 - 9 * math.cos(2 * math.pi * w)
    return q


CHAIR = [((0, 3.2, 3.42), (1.6, 1.8, .2)), ((0, 5.1, 6.0), (1.5, .16, 1.9))] + [((x, y, 1.65), (.12, .12, 1.65)) for x in (-1.3, 1.3) for y in (1.7, 4.8)]
BED = [((0, 1.0, .85), (2.6, 9.2, .55)), ((0, 6.6, 1.62), (1.3, .9, .26))]
# 사람이 걸을 때의 관절 각도 (한 주기를 10 등분, 0 = 뒤꿈치가 닿는 때)
HIP = (28, 23, 14, 4, -6, -11, 1, 18, 28, 30)
KNEE = (4, 15, 13, 7, 6, 14, 42, 58, 40, 10)
ANKLE = (0, -4, 5, 9, 11, 4, -16, -4, 1, 1)


def wave(k, u):
    """한 바퀴를 부드럽게 잇는다."""
    n = len(k)
    i, t = int(u * n) % n, u * n % 1
    a, b, c, d = (k[(i + j) % n] for j in (-1, 0, 1, 2))
    return .5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3)


def strands(p, r):
    """털: (가닥, 4점, 3) 을 끝이 가늘어지는 세모기둥으로."""
    n, m = p.shape[:2]
    d = np.gradient(p, axis=1)
    a = np.cross(d, (.3, .5, .81))
    a /= np.linalg.norm(a, axis=2)[..., None] + 1e-9
    b = np.cross(d, a)
    b /= np.linalg.norm(b, axis=2)[..., None] + 1e-9
    w = (r * np.linspace(1, .25, m))[None, :, None]
    v = np.stack([p + w * (a * math.cos(k) + b * math.sin(k)) for k in (0, 2.094, 4.189)], 2).reshape(-1, 3)
    return v


def strand_faces(n, m):
    q = np.array([(i * 3 + j, i * 3 + (j + 1) % 3, i * 3 + 3 + (j + 1) % 3, i * 3 + 3 + j) for i in range(m - 1) for j in range(3)])
    return (q[None] + np.arange(n)[:, None, None] * m * 3).reshape(-1, 4)


class Figure(View):
    """a 자세에서 b 자세로 k 만큼 움직인 사람. ache: 허리 통증 표시, ok: 허리를 초록으로"""
    LIGHT, SIZE = (0, 0, 8), 5.0

    def __init__(self):
        d = man.data()
        cloth = lambda n, c: material(n, rgb(c), .82, bump=9)
        self.spine = material("spine", HOT, .4, emit=2)
        self.glassy = material("glassy", rgb("#18242e"), .25, coat=.5)
        self.wood, self.pad = material("wood", rgb("#b98a55"), .6), material("pad", rgb("#54708a"), .8)
        face = material("skin", (.5, .3, .2), .46, .16, .06, bump=30)
        n = face.node_tree
        a = n.nodes.new("ShaderNodeAttribute")
        a.attribute_name = "col"
        n.links.new(a.outputs["Color"], n.nodes["Principled BSDF"].inputs["Base Color"])
        hair, shoe = material("hair", rgb("#1d1512"), .38, coat=.15), material("shoe", rgb("#e9edf0"), .6, attr=True)
        eye = material("eye", (1, 1, 1), .08, coat=1, attr=True)
        self.o, self.f = {}, {}
        for k, m, thick in (("skin", face, 0), ("shirt", cloth("shirt", "#2f86ad"), .05), ("shorts", cloth("shorts", "#26384a"), .06)):
            self.make(k, m, d[k], d[k + "_f"])
            if thick:                                    # 옷감 두께
                t = self.o[k].modifiers.new("t", "SOLIDIFY")
                t.thickness, t.offset = thick, -1
            u = self.o[k].modifiers.new("s", "SUBSURF")
            u.levels = u.render_levels = 1
        c = self.o["skin"].data.color_attributes.new("col", "FLOAT_COLOR", "POINT")
        c.data.foreach_set("color", np.c_[d["skin_col"], np.ones(len(d["skin_col"]))].astype(np.float32).ravel())
        for s in "LR":
            self.make("shoe" + s, shoe, d["shoe"], d["shoe_f"] if s == "L" else d["shoe_f"][:, ::-1])
            z, y = d["shoe"][:, 2], d["shoe"][:, 1]
            sole, lace = np.clip((.20 - z) / .07, 0, 1), (z > .42) & (y > -1.05) & (y < -.15) & (np.abs(d["shoe"][:, 0] - 1.62 - .10 * (y + .6)) < .17) & (np.sin(y * 30) > .1)
            k = np.array((.045, .065, .095)) + np.maximum(sole, lace)[:, None] * (.70, .70, .68)
            self.o["shoe" + s].data.color_attributes.new("col", "FLOAT_COLOR", "POINT").data.foreach_set("color", np.c_[k, np.zeros(len(z))].astype(np.float32).ravel())
            v, f = ball((0, 0, 0), 1, 44)                 # 눈: 앞(+z)을 보는 공에 동자를 칠한다
            o = self.make("eye" + s, eye, v, f)
            t = np.degrees(np.arccos(np.clip(v[:, 2], -1, 1)))
            k = np.where(t[:, None] < 13, (.004, .003, .003), np.where(t[:, None] < 29, (.075, .035, .017), (.62, .60, .57)))
            o.data.color_attributes.new("col", "FLOAT_COLOR", "POINT").data.foreach_set("color", np.c_[k, np.zeros(len(v))].astype(np.float32).ravel())
        self.ball = v
        for k in ("hair", "brow"):
            self.make(k, hair, strands(d[k].astype(float), .008), strand_faces(*d[k].shape[:2]))

    def make(self, k, mat, v, f):
        """모양은 한 번만 만들고 그림마다 꼭짓점만 옮긴다."""
        o = self.o[k] = bpy.data.objects.new(k, bpy.data.meshes.new(k))
        bpy.context.scene.collection.objects.link(o)
        f = [q[:3] if len(q) == 4 and q[3] == q[2] else q for q in np.asarray(f).tolist()] if k in ("skin", "shirt", "shorts") else np.asarray(f).tolist() if not isinstance(f, list) else f
        return put(o, v, f, mat)

    def move(self, k, v):
        me = self.o[k].data
        me.vertices.foreach_set("co", np.asarray(v, np.float32).ravel())
        me.update()

    def set(self, a="stand", b="stand", k=0, ache=0, ok=0, part="spine", cane=0):
        A, B = pose(a), pose(b)
        q = {n: A[n] + (B[n] - A[n]) * k for n in A}
        g = man.shape(q)
        for n in ("skin", "shirt", "shorts", "shoeL", "shoeR"):
            self.move(n, g[n])
        d = man.data()
        for n, r in (("hair", .0085), ("brow", .0055)):
            self.move(n, strands(g[n].reshape(d[n].shape), r))
        z = g["gaze"][0]
        x = np.cross((0, 0, 1) if abs(z[2]) < .9 else (0, 1, 0), z)
        x /= np.linalg.norm(x)
        for s in "LR":
            self.move("eye" + s, g["eye" + s] + self.ball @ np.array([x, np.cross(z, x), z]) * float(d["eye"][3]))
        # 등에 드러나 보이는 척추
        p = g["spine"]
        if "sp" not in self.o:
            self.o["sp"], self.o["hot"] = obj("sp", material("bone", BONE, .4, emit=.25)), obj("hot", self.spine)
        put(self.o["sp"], *join(*[ball(x, (.13, .13, .11), 12) for x in p]))
        self.o["sp"].hide_render = part != "spine"
        if part == "knee":                                   # 무릎에 빛나는 공
            if "halo" not in self.o:
                self.o["halo"] = obj("halo", glass("halo", HOT, 1.6, 1.2))
            put(self.o["halo"], *join(*[ball(g["knee" + s][0], .72 * max(.001, ache, ok), 28) for s in ("R" if ache > ok else "LR")]))
            self.o["halo"].data.materials[0].node_tree.nodes["Emission"].inputs[0].default_value = (*(rgb("#3fe08f") if ok > ache else HOT), 1)
            self.o["halo"].hide_render = max(ache, ok) < .02
        else:
            put(self.o["hot"], *join(*[ball(x, .20 * max(.001, ache, ok), 14) for x in p[1:5]]))
        b_ = self.spine.node_tree.nodes["Principled BSDF"].inputs
        b_["Base Color"].default_value = b_["Emission Color"].default_value = (*(rgb("#3fe08f") if ok > ache else HOT), 1)
        self.o["hot"].hide_render = max(ache, ok) < .02 or part != "spine"
        if part == "neck":                                   # 목에 빛나는 공
            if "halo" not in self.o:
                self.o["halo"] = obj("halo", glass("halo", HOT, 1.6, 1.2))
            put(self.o["halo"], *ball(g["neck"][0], .92 * max(.001, ache, ok), 32))
            self.o["halo"].data.materials[0].node_tree.nodes["Emission"].inputs[0].default_value = (*(rgb("#3fe08f") if ok > ache else HOT), 1)
            self.o["halo"].hide_render = max(ache, ok) < .02
        L, R = g["handL"][0], g["handR"][0]
        self.thing("phone", q["phone"], self.glassy, [((L + R) / 2 + (0, .04, .16), (.36, .05, .62))])
        up = 1.75 * q["screen"]
        self.thing("desk", q["desk"], self.wood, [((0, -4.0, 5.55), (3.4, 1.7, .09))] + [((x, y, 2.73), (.1, .1, 2.73)) for x in (-3.2, 3.2) for y in (-5.5, -2.5)])
        self.thing("screen", q["desk"], self.glassy, [((0, -5.1, 7.1 + up), (1.9, .07, 1.15)), ((0, -5.15, 5.8 + up / 2), (.14, .07, .25 + up / 2)), ((0, -5.1, 5.68), (.6, .4, .04))])
        self.thing("box", q["box"], self.wood, [((L + R) / 2 + (0, -.05, -.25), (max(.3, abs(L[0] - R[0]) / 2 - .16), .62, .62))])
        if cane > .5 or "cane" in self.o:                    # 아픈 무릎의 반대쪽 손에 짚은 지팡이
            if "cane" not in self.o:
                self.o["cane"] = obj("cane", self.wood)
            put(self.o["cane"], *join(tube([L + (0, .02, -.03), (L[0] + .10, L[1] - .15, .04)], .10, 16), tube([L + (0, -.55, 0), L + (0, .55, 0)], .13, 16)))
            self.o["cane"].hide_render = cane < .5
        self.thing("chair", q["chair"], self.pad, CHAIR)
        self.thing("bed", q["bed"], self.pad, BED)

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


from . import knee, liver, neck  # noqa: E402  (위의 도구를 쓰는 부위별 무대)

VIEWS |= knee.VIEWS | neck.VIEWS | liver.VIEWS
