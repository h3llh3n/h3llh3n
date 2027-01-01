"""키 180cm 남성 모형의 관절 움직임 (numpy 만 쓴다). 모양은 models/man.npz: MakeHuman(CC0) 재료로 만들었다.

좌표: 15 단위 = 180cm, 앞은 -y, 위는 +z, 왼쪽 몸은 +x. 각도는 도, + 는 앞으로 굽힘.
"""
import math
from functools import lru_cache
from pathlib import Path

import numpy as np

FILE = Path(__file__).parent / "models" / "man.npz"
FINGER = {1: (6, 10, 14), 2: (16, 24, 16), 3: (20, 28, 18), 4: (24, 30, 20), 5: (28, 30, 20)}     # 힘을 뺀 손의 굽힘


def turn(axis, d):
    """axis 를 축으로 d 도 돌린다."""
    x, y, z = np.asarray(axis, float) / np.linalg.norm(axis)
    a, b = math.cos(math.radians(d)), math.sin(math.radians(d))
    k = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    return np.eye(3) + b * k + (1 - a) * k @ k


X = lambda d: turn((1, 0, 0), d)


def toward(a, b, part=1.0):
    """a 방향을 b 방향으로 가장 짧게 돌린다. part: 그중 얼마만큼."""
    a, b = a / np.linalg.norm(a), np.asarray(b, float) / np.linalg.norm(b)
    ax = np.cross(a, b)
    return turn(ax, math.degrees(math.atan2(np.linalg.norm(ax), a @ b)) * part) if np.linalg.norm(ax) > 1e-9 else np.eye(3)


@lru_cache(None)
def data():
    return dict(np.load(FILE))


def bones(q):
    """자세 q 에서 뼈마다 (회전, 자리)."""
    d = data()
    P = {s: d["joint"][i].astype(float) for i, s in enumerate(d["seg"])}
    G, H = {"pelvis": X(q["pitch"])}, {"pelvis": np.zeros(3)}

    def put(s, parent, g):
        H[s] = H[parent] + G[parent] @ (P[s] - P[parent])
        G[s] = g
    a, last = q["pitch"], "pelvis"
    for s, more in (("sp5", q["waist"] * .34), ("sp4", q["waist"] * .33), ("sp3", q["waist"] * .33), ("sp2", q["chest"] * .5), ("sp1", q["chest"] * .5),
                    ("nk1", q["neck"] * .25), ("nk2", q["neck"] * .25), ("nk3", q["neck"] * .25), ("head", q["neck"] * .25 + q.get("head", 0))):
        a += more
        put(s, last, X(a))
        last = s
    body = G["sp1"]
    for s, k in (("L", 1), ("R", -1)):
        up, lo = P["lo" + s] - P["up" + s], P["ha" + s] - P["lo" + s]
        arm, elb, out = q["arm" + s], q["elb" + s], q["out"]
        down = (k * (.13 + out), .02, -1)
        lift = max(0, arm) / 90
        put("cla" + s, "sp1", body @ toward(up, down, .10) @ X(-6 * lift))
        put("sho" + s, "cla" + s, body @ X(-arm * .22) @ toward(up, down, .45))
        put("up" + s, "sho" + s, body @ X(-arm) @ toward(up, down))
        fore = body @ X(-arm) @ X(-elb) @ turn((0, 1, 0), k * q["in"] * min(1, elb / 40)) @ toward(lo, (k * .05, -.05, -1))
        put("lo" + s, "up" + s, fore)
        put("ha" + s, "lo" + s, fore)
        side = P["f21" + s] - P["f51" + s]
        for n, bend in FINGER.items():
            g, prev = fore, "ha" + s
            ax = side if n > 1 else np.cross(P["f13" + s] - P["f11" + s], side)
            for j, b in enumerate(bend, 1):
                g = g @ turn(ax, -k * b * q["curl"])
                put(f"f{n}{j}{s}", prev, g)
                prev = f"f{n}{j}{s}"
        close = turn((0, 1, 0), k * 5.5)                 # 다리를 어깨너비 안으로
        hip = G["pelvis"] @ X(-q["hip" + s])
        put("th" + s, "pelvis", hip @ close)
        put("sh" + s, "th" + s, hip @ X(q["knee" + s]) @ close)
        put("ft" + s, "sh" + s, hip @ X(q["knee" + s]) @ X(-q["ank" + s]))
    names = list(d["seg"])
    return np.array([G[s] for s in names]), np.array([H[s] for s in names]), names


def skin(v, i, w, R, H):
    """꼭짓점마다 뼈 네 개의 움직임을 섞는다."""
    P, w = data()["joint"].astype(float), w.astype(float)
    out = np.zeros((len(v), 3))
    for j in range(i.shape[1]):
        b = i[:, j]
        out += w[:, j:j + 1] * (H[b] + np.einsum("nij,nj->ni", R[b], v - P[b]))
    return out


def shape(q):
    """자세 q 의 모든 모양 {이름: 꼭짓점}. 발바닥이 바닥(z=0)에 닿게 놓는다."""
    d = data()
    R, H, names = bones(q)
    n = {s: k for k, s in enumerate(names)}
    P = d["joint"].astype(float)
    fixed = lambda v, s: H[n[s]] + (v.reshape(-1, 3).astype(float) - P[n[s]]) @ R[n[s]].T
    out = {k: skin(d[k].astype(float), d[k + "_i"], d[k + "_w"], R, H) for k in ("skin", "shirt", "shorts", "spine")}
    for s, k in (("L", 1), ("R", -1)):
        out["shoe" + s] = fixed(d["shoe"] * (k, 1, 1), "ft" + s)
        out["eye" + s] = fixed(d["eye"][:3] * (k, 1, 1), "head")
        out["hand" + s] = H[n["f31" + s]][None]
        out["knee" + s] = H[n["sh" + s]][None]
    out["neck"] = (H[n["nk2"]] + H[n["nk3"]])[None] / 2
    out["hair"], out["brow"] = fixed(d["hair"], "head"), fixed(d["brow"], "head")
    out["gaze"] = (R[n["head"]] @ (0, -1, 0))[None]
    if q["bed"] > .5:
        z = out["shirt"][:, 2].min() - 1.42                # 침대 위
    else:
        z = min(out["shoeL"][:, 2].min(), out["shoeR"][:, 2].min())
    y = 0.0
    if q["bed"] < .5:                                    # 발을 제자리에 두고 몸이 움직인다
        y = (H[n["ftL"]][1] + H[n["ftR"]][1]) / 2 - P[n["ftL"]][1] if q["plant"] else 0.0
    for k in out:
        if k != "gaze":
            out[k] = out[k] - (0, y, z)
    return out
