"""목 무대. 뼈와 근육은 BodyParts3D, 척수와 팔로 가는 신경, 디스크 속은 뼈의 위치에 맞춰 직접 그렸다. 아픈 쪽은 오른쪽(x < 0)."""
import math

import numpy as np
from mathutils import Matrix

from . import anatomy
from .stage import BONE, DISC, GEL, HOT, MUSCLE, NERVE, View, ball, clamp, curve, glass, join, material, mix, nerve, obj, part, put, rgb, smooth, tube

AT = (0, .25, 14.9)
SKULL = "^(Occipital bone|Frontal bone|(Left|Right) (parietal|temporal|zygomatic|nasal) bone|(Left|Right) maxilla|Sphenoid bone|Mandible)$|secondary .* tooth$"
LEVELS = ["Seventh cervical vertebra", "Sixth cervical vertebra", "Fifth cervical vertebra", "Fourth cervical vertebra", "Third cervical vertebra", "Axis", "Atlas"]
# 뼈 사이에서 꺾이는 자리 (y, z): 아래에서 위로
PIVOT = [(.19, 14.61), (.16, 14.76), (.17, 14.92), (.18, 15.08), (.20, 15.22), (.30, 15.44), (.33, 15.60)]
LOW = (.20, .20, .20, .17, .13, .05, .05)            # bend 를 나누는 비율
FWD = (.50, .42, .30, .05, -.25, -.45, -.57)         # 거북목: 아래는 굽고 위는 젖혀져 얼굴은 앞을 본다
CORD = [(0, .36, 16.0), (0, .36, 15.75), (0, .36, 15.5), (0, .33, 15.25), (0, .31, 15.0), (0, .31, 14.8), (0, .345, 14.6), (0, .39, 14.4), (0, .46, 14.15), (0, .55, 13.8)]
# 여섯째와 일곱째 목뼈 사이로 나와 팔 뒤를 지나 가운뎃손가락까지 (C7)
ARM = [(0, .33, 14.70), (-.07, .32, 14.66), (-.16, .27, 14.60), (-.27, .22, 14.52), (-.42, .20, 14.38), (-.68, .14, 14.20), (-1.0, .08, 14.02), (-1.32, .12, 13.80), (-1.55, .22, 13.3), (-1.72, .36, 12.7),
       (-1.92, .42, 12.1), (-2.10, .34, 11.6), (-2.22, .16, 11.1), (-2.34, .02, 10.4), (-2.46, -.10, 9.6), (-2.56, -.20, 8.9), (-2.62, -.33, 8.3), (-2.68, -.50, 7.85), (-2.73, -.68, 7.55), (-2.76, -.84, 7.38)]
SIDES = [(15.14, .30), (14.99, .29), (14.83, .29), (14.66, .32), (14.47, .36)]


def turnx(d):
    a, b = math.cos(math.radians(d)), math.sin(math.radians(d))
    return np.array([[1, 0, 0], [0, a, -b], [0, b, a]])


def chain(bend, fwd):
    """목뼈마다 (회전, 이동). 앞으로 굽으면 +. 마지막은 머리."""
    R, t, out = np.eye(3), np.zeros(3), [(np.eye(3), np.zeros(3))]
    for (y, z), a, b in zip(PIVOT, LOW, FWD):
        p = np.array((0, y, z))
        r = turnx(a * bend + b * fwd)
        t = R @ (p - r @ p) + t
        R = R @ r
        out.append((R, t))
    return out


def follow(p, M):
    """신경처럼 이어진 것은 위아래 뼈의 움직임을 섞어 따라간다."""
    p = np.asarray(p, float)
    zs = [14.5] + [(a[1] + b[1]) / 2 for a, b in zip(PIVOT, PIVOT[1:])] + [15.75]
    u = np.interp(p[:, 2], zs, range(len(zs)))
    i = np.minimum(u.astype(int), len(M) - 2)
    q = [np.einsum("nij,nj->ni", np.array([M[j + k][0] for j in i]), p) + np.array([M[j + k][1] for j in i]) for k in (0, 1)]
    return q[0] + (q[1] - q[0]) * (u - i)[:, None]


def tint(m, col, emit=None):
    b = m.node_tree.nodes["Principled BSDF"].inputs
    b["Base Color"].default_value = b["Emission Color"].default_value = (*col, 1)
    if emit is not None:
        b["Emission Strength"].default_value = emit


class Neck(View):
    """목뼈와 디스크, 척수, 신경뿌리. hl: 아픈 디스크, out: 튀어나온 정도, pain: 신경이 붉어진 정도, cord: 척수가 눌린 정도, skull: 머리뼈 보임,
    bend: 고개 숙인 각도, fwd: 거북목(도), load: 목에 걸리는 무게 화살표, needle: 주사, fuse: 디스크를 빼고 고정한 정도"""
    LIGHT, SIZE = AT, 1.0

    def __init__(self):
        self.bone, self.disc = material("bone", BONE, .5, .12, bump=12), material("disc", DISC, .28, .25, .4)
        self.sick, self.nm = material("sick", DISC, .28, .25, .4), material("nerve", NERVE, .4, attr=True)
        self.fixed = [part(p, self.bone) for p in anatomy.parts("^(First|Second|Third) thoracic vertebra$", "skeletal")]
        self.o = []                                      # (물건, 몇째 뼈를 따라가나)
        for i, n in enumerate(LEVELS):
            self.o.append((part(anatomy.parts(f"^{n}$", "skeletal")[0], self.bone), i))
        for i, n in enumerate(("sixth", "fifth", "fourth", "third")):
            o = part(anatomy.parts(f"^Intervertebral disk of {n} cervical vertebra$", "skeletal")[0], self.sick if n == "sixth" else self.disc)
            self.o.append((o, i + .5))
            if n == "sixth":
                self.six = o
        self.o.append((part(anatomy.parts("^Intervertebral disk of axis$", "skeletal")[0], self.disc), 4.5))
        for p in anatomy.parts("^Intervertebral disk of (seventh cervical|first thoracic|second thoracic) vertebra$", "skeletal"):
            part(p, self.disc)
        self.head = [part(p, self.bone) for p in anatomy.parts(SKULL, "skeletal")]
        self.o += [(o, 7) for o in self.head]
        self.sac = obj("cord", self.nm)
        self.roots = [obj("root", self.nm) for _ in range(9)]
        self.arm = obj("arm", self.nm)
        self.gel = obj("gel", material("gel", HOT, .25, .2, .6, .6))
        self.arrow = obj("arrow", material("arrow", rgb("#ffd36b"), .3, emit=1.4))
        steel = material("steel", (.75, .8, .85), .18, coat=1)
        self.tool, self.drug = obj("tool", steel), obj("drug", material("med", rgb("#58e0b0"), .3, emit=1.2))
        self.plate, self.cage = obj("plate", steel), obj("cage", material("cage", rgb("#f4f7fa"), .3, .2, .3))

    def set(self, hl=0, out=0, pain=0, cord=0, skull=1, bend=0, fwd=0, load=0, needle=0, fuse=0):
        M = chain(bend, fwd)
        for o, i in self.o:
            (R, t), (S, u) = M[int(i)], M[min(int(math.ceil(i)), 7)]
            m = np.eye(4)
            m[:3, :3], m[:3, 3] = (R, t) if i == int(i) else ((R + S) / 2, (t + u) / 2)
            o.matrix_world = Matrix(m.tolist())
        for o in self.head:
            o.hide_render = skull < .5
        tint(self.sick, mix(DISC, HOT, hl), .5 * hl)
        self.six.hide_render = fuse > .25
        nerve(self.sac, follow(curve(CORD, 80), M), np.linspace(.058, .05, 80), lambda s: cord * math.exp(-((s - .635) / .05) ** 2), 16)
        j = 0
        for z, y in SIDES:
            for side in (-1, 1):
                if side < 0 and z == 14.66:
                    continue
                q = [(0, y, z + .04), (side * .07, y - .01, z), (side * .16, y - .06, z - .06), (side * .27, y - .11, z - .15), (side * .40, y - .12, z - .30)]
                nerve(self.roots[j], follow(curve(q, 26), M), .026, lambda s: 0)
                j += 1
        nerve(self.arm, follow(curve(ARM[:7], 60), M), np.linspace(.030, .034, 60), lambda s: smooth((pain * 1.15 - s) * 6) if pain else 0)
        k = max(.001, out * (1 - smooth(fuse * 4)))
        put(self.gel, *ball((-.105, .295, 14.655), np.array((.055, .05, .045)) * k))
        self.arrow.hide_render = load < .02
        if load >= .02:
            c = follow([(0, .05, 16.0)], M)[0]
            a, b = c + (0, 0, 2.02), c + (0, 0, 1.56)
            w = .05 + .07 * load
            put(self.arrow, *join(tube([a, b], w, 20), tube([b, b - (0, 0, .30)], (w * 2.3, .004), 24)))
        self.tool.hide_render = self.drug.hide_render = needle <= 0
        if needle > 0:
            tip, d = np.array((-.17, .24, 14.60)), np.array((-1.0, .15, .25))
            a = tip + d * (1 - needle) * .7
            put(self.tool, *join(tube([a, a + d * .7], .008), tube([a + d * .7, a + d * .78], .026), tube([a + d * .78, a + d * 1.35], .055, 20), tube([a + d * 1.35, a + d * 1.65], .014)))
            put(self.drug, *ball(tip, max(.001, .085 * smooth((needle - .75) * 4))))
        self.plate.hide_render = self.cage.hide_render = fuse <= .3
        if fuse > .3:
            up = np.array((0, -.349, .937))
            c, k = np.array((-.01, .18, 14.61)), 1 - smooth((fuse - .3) / .35)
            put(self.cage, *slab(c + np.array((0, -.6, 0)) * k, (.10, .065, .036), up))
            k = 1 - smooth((fuse - .65) / .35)
            c, n = np.array((-.01, .070, 14.60)) + np.array((0, -.7, 0)) * k, np.array((0, .07, 1.0))
            m = [slab(c, (.085, .010, .140), n)]
            for x in (-.05, .05):
                for z in (-.10, .10):
                    m.append(tube([c + (x, -.022, z), c + (x, .0, z)], .022, 16))
            put(self.plate, *join(*m))
            self.plate.hide_render = fuse < .66


def slab(c, h, up):
    """모서리가 둥근 납작한 덩어리."""
    up = np.asarray(up) / np.linalg.norm(up)
    x = np.array((1.0, 0, 0))
    y = np.cross(up, x)
    v, f = ball((0, 0, 0), 1, 48)
    v = np.sign(v) * np.abs(v) ** .35
    return np.asarray(c) + np.outer(v[:, 0] * h[0], x) + np.outer(v[:, 1] * h[1], y) + np.outer(v[:, 2] * h[2], up), f


class NeckDisc(View):
    """위에서 본 목 디스크 단면. 가운데에 척수가 바로 붙어 있는 것이 허리와 다르다. 아래는 실제 7번 목뼈.
    dry: 수분이 빠짐, leak: 수핵이 옆으로 새어 나온 정도, hot: 염증, eat: 흡수된 정도, mid: 가운데로 밀려 척수를 누름, spur: 뼈 돌기"""
    LIGHT, SIZE = (0, .2, 14.75), .42
    TH = math.radians(139)
    C, N = np.array((-.008, .19, 14.63)), np.array((0, -.349, .937))

    def __init__(self):
        self.bone = material("bone", BONE, .5, .12, bump=14)
        part(anatomy.parts("^Seventh cervical vertebra$", "skeletal")[0], self.bone)
        self.ring = [material(f"ring{i}", DISC, .35, .2, .3, bump=90) for i in range(5)]
        self.rings = [obj(f"ring{i}", m) for i, m in enumerate(self.ring)]
        self.gm = material("nucleus", GEL, .12, .3, .9, .25)
        self.core, self.bulb, self.midb = (obj(k, self.gm) for k in ("core", "bulb", "mid"))
        self.nm = material("nerve", NERVE, .4, attr=True)
        self.cordm = material("cord", rgb("#fff0c0"), .35, .2, .3, attr=True)
        self.cord, self.root = obj("cord", self.cordm), [obj("rR", self.nm), obj("rL", self.nm)]
        self.sac = obj("dura", glass("dura", rgb("#ffe9a8"), .5, 1.7))
        self.spurs = obj("spur", self.bone)

    def w(self, p):
        y = np.cross(self.N, (1.0, 0, 0))
        p = np.asarray(p, float)
        return self.C + np.outer(p[:, 0], (1, 0, 0)) + np.outer(p[:, 1], y) + np.outer(p[:, 2], self.N)

    @staticmethod
    def edge(a):
        return .150 * np.cos(a), .088 * np.sin(a) - .012 * np.exp(-((a - math.pi / 2) / .6) ** 2)

    def set(self, dry=0, leak=0, hot=0, eat=0, mid=0, spur=0):
        W = lambda m: (self.w(m[0]), m[1])
        h = .034 * (1 - .35 * dry)
        a = np.linspace(0, 2 * math.pi, 96, endpoint=False)
        x, y = self.edge(a)
        L, K = clamp(leak), clamp(mid)
        push = 1 + .26 * L * (1 - .8 * eat) * np.exp(-((a - self.TH) / .35) ** 2) + .32 * K * np.exp(-((a - math.pi / 2) / .5) ** 2) + .05 * dry
        for i, o in enumerate(self.rings):
            r1, r0 = 1 - .10 * i, 1 - .10 * (i + 1) + .004
            top, loops = h * (1 + .10 * i / 5), []
            for r, z in ((r1, -h), (r1 * 1.012, 0), (r1, top), (r0, top + .001), (r0, -h)):
                q = 1 + (push - 1) * r ** 2
                loops.append(np.stack([x * r * q, y * r * q, np.full(96, z)], 1))
            f = [(k * 96 + j, k * 96 + (j + 1) % 96, (k + 1) * 96 + (j + 1) % 96, (k + 1) * 96 + j) for k in range(4) for j in range(96)]
            put(o, self.w(np.vstack(loops)), f)
            tint(self.ring[i], mix(mix(DISC, (1, 1, 1), .10 if i % 2 else .42), rgb("#8d7558"), .55 * dry))
        d = np.array((math.cos(self.TH), math.sin(self.TH), 0))
        ex = np.hypot(*self.edge(self.TH))
        put(self.core, *W(ball(d * .012 * L + (0, .006 * K - .004, .006), np.array((.074, .042, h * (1.35 - .3 * dry))), 40)))
        tint(self.gm, mix(mix(GEL, rgb("#a9824f"), .6 * dry), HOT, .55 * hot), .22 + .5 * hot)
        s = np.linspace(.03, .03 + (ex + .010) * L, 24)
        rad = np.interp(np.linspace(0, 1, 24), (0, .5, 1), (.026, .014, .016)) * min(1, L * 3) * (1 - .5 * eat) + 1e-4
        m = [tube(d * s[:, None] + (0, 0, h * .95), rad, 14), ball(d * s[-1] + (0, 0, h * .95), rad[-1], 16)]
        size = .034 * smooth((L - .5) / .5) * (1 - .8 * eat)
        if size > .002:
            m.append(ball(d * (ex + .026) + (0, .002, h * .5), np.array((1.15, .9, .9)) * size, 24))
        put(self.bulb, *W(join(*m)))
        self.bulb.hide_render = leak < .02
        put(self.midb, *W(join(tube(np.outer(np.linspace(.02, .02 + .07 * K, 12), (0, 1, 0)) + (0, 0, h * .9), .015 * min(1, K * 3) + 1e-4, 14), ball((0, .060 + .038 * K, h * .5), np.array((.062, .030, .030)) * max(.001, K), 28))))
        self.midb.hide_render = mid < .02
        # 척수: 가운데의 납작한 기둥. mid 가 커지면 눌려 휘고 붉어진다
        cy, sq = .158 + .012 * K, .034 * (1 - .28 * K)
        p = curve([(0, .158, .16), (0, .158, .10), (0, cy, .02), (0, .158, -.10), (0, .170, -.35)], 40)
        v, f = tube(p, 1.0, 32)
        c = np.repeat(p, 32, 0)
        u = np.repeat(np.linspace(0, 1, 40), 32)
        g = np.exp(-((c[:, 2] - .02) / .05) ** 2)
        v = c + (v - c) * np.c_[np.full(len(v), .060), .034 + (sq - .034) * g, np.full(len(v), .034)]
        put(self.cord, self.w(v), f)
        b = self.cord.data.color_attributes.new("col", "FLOAT_COLOR", "POINT")
        b.data.foreach_set("color", np.array([(*mix(rgb("#ffe9b4"), HOT, K * q), .05 + 1.8 * K * q) for q in g], np.float32).ravel())
        v, f = tube(curve([(0, .158, .13), (0, .158, 0), (0, .17, -.35)], 20), 1.0, 32)
        c = np.repeat(curve([(0, .158, .13), (0, .158, 0), (0, .17, -.35)], 20), 32, 0)
        put(self.sac, self.w(c + (v - c) * (.082, .056, .05)), f)
        press = smooth((L - .5) / .5) * (1 - eat)
        for o, sd in zip(self.root, (-1, 1)):
            q = press if sd < 0 else 0
            heat = hot * q
            path = self.w(curve([(sd * .035, .165, .075), (sd * .072, .150, .045), (sd * (.125 + .006 * q), .118 + .020 * q, .020), (sd * .190, .075, -.015), (sd * .275, .020, -.07), (sd * .37, -.03, -.16)], 60))
            s = np.linspace(0, 1, 60)
            nerve(o, path, .0185 - .006 * q * np.exp(-((s - .38) / .08) ** 2) + .004 * heat * np.exp(-((s - .55) / .12) ** 2), lambda u, k=heat: k * smooth((u - .24) * 6))
        self.spurs.hide_render = spur < .02
        if spur >= .02:
            m = []
            for t, r in ((126, .020), (139, .026), (152, .022), (41, .018), (28, .014)):
                t = math.radians(t)
                e = np.array((*self.edge(t), 0)) * 1.15
                m.append(ball(e + (0, 0, -.006), np.array((r * 1.25, r * 1.05, .030)) * spur, 18))
            put(self.spurs, *W(join(*m)))


class NeckBody(View):
    """투명한 몸 안의 뼈와 목에서 손가락까지 가는 신경. hl: 목 강조, pain: 팔로 번진 정도, both: 척수까지 붉어짐"""
    LIGHT, SIZE = (-.6, 0, 12), 4.0

    def __init__(self):
        from .stage import Body
        Body.__init__(self)
        self.glow = obj("glow", glass("glow", HOT, 1.8, 1.1))

    def set(self, hl=0, pain=0, both=0):
        tint(self.sick, DISC, 0)
        nerve(self.sac, curve(CORD + [(0, .72, 13.0), (0, .62, 12.2)], 90), .06, lambda s: both * smooth((s - .30) * 9))
        nerve(self.sci, curve(ARM, 260), np.linspace(.052, .036, 260), lambda s: smooth((pain * 1.12 - s) * 9) if pain else 0)
        put(self.glow, *ball((0, .25, 14.68), np.array((.50, .45, .42)) * max(.01, hl), 36))
        self.glow.hide_render = hl < .02


class NeckMuscle(View):
    """목을 받치는 근육. trap: 등세모근, lev: 어깨올림근, deep: 목 앞 깊은 근육, blade: 어깨뼈 사이(마름근), show: 보이는 것"""
    LIGHT, SIZE = (0, .1, 14.6), 1.8
    SETS = {"trap": "part of (right|left) trapezius$", "lev": "levator scapulae|splenius (capitis|cervicis)", "deep": "longus (colli|capitis)$", "blade": "rhomboid (major|minor)"}

    def __init__(self):
        self.bone, self.disc = material("bone", BONE, .5, .1, bump=9), material("disc", DISC, .3, .2, .4)
        for p in anatomy.parts("cervical vertebra$|thoracic vertebra$|^Atlas$|^Axis$|(scapula|clavicle|humerus)$|rib$|^Intervertebral disk|^Body of sternum|^Manubrium|" + SKULL, "skeletal"):
            if p["bounds"][1][1] > 1.16:
                part(p, self.disc if "disk" in p["name"] else self.bone)
        self.m = {k: material(k, MUSCLE, .42, .12, .25, bump=24) for k in self.SETS}
        self.o = {k: [part(p, self.m[k]) for p in anatomy.parts(r)] for k, r in self.SETS.items()}
        for p in anatomy.parts("left longus colli$"):    # 모형에는 왼쪽만 있어 거울처럼 오른쪽을 더한다
            v, f = anatomy.mesh(p)
            self.o["deep"].append(obj("mirror", self.m["deep"], np.asarray(v) * (-1, 1, 1), [q[::-1] for q in np.asarray(f).tolist()]))

    def set(self, trap=0, lev=0, deep=0, blade=0, show="trap lev deep blade"):
        for k, g in (("trap", trap), ("lev", lev), ("deep", deep), ("blade", blade)):
            tint(self.m[k], mix(MUSCLE, rgb("#ef7a3a"), g), .22 * g)
            for o in self.o[k]:
                o.hide_render = k not in show.split()


VIEWS = {"neck": Neck, "neckdisc": NeckDisc, "neckbody": NeckBody, "neckmuscle": NeckMuscle}
