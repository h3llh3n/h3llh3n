"""분위기에 맞춘 배경음악과 효과음. 모두 여기서 새로 만든다."""
import importlib
import wave

import numpy as np

from shorts_factory import tts

from . import voice

SR = tts.SR
BPM = 84
BEAT = 60 / BPM
hz = lambda n: 440 * 2 ** ((n - 69) / 12)
# 분위기: (화음 진행[한 마디씩], 층)
MOODS = {
    "dread": ([(38, 45, 53), (38, 45, 53), (34, 46, 53), (33, 45, 52)], {"drone", "heart", "bell"}),
    "title": ([(38, 50, 57), (34, 50, 58)], {"drone", "bass", "hit"}),
    "mystery": ([(38, 53, 57), (36, 52, 55), (34, 50, 58), (33, 49, 57)], {"drone", "bass", "keys", "hat"}),
    "pulse": ([(38, 50, 57), (38, 53, 57), (41, 53, 60), (36, 52, 60)], {"bass", "arp", "kick", "hat", "drone"}),
    "tense": ([(38, 50, 53), (39, 51, 55), (38, 50, 53), (37, 49, 52)], {"bass8", "kick", "hat", "drone", "bell"}),
    # 다큐멘터리: 현과 피아노 위주
    "record": ([(38, 50, 57, 65), (34, 50, 58, 65), (41, 53, 60, 69), (36, 52, 60, 67)], {"strings", "piano"}),
    "doubt": ([(38, 45, 53, 57), (34, 46, 53, 58), (31, 46, 50, 58), (33, 45, 52, 61)], {"strings", "low", "piano"}),
    "drive": ([(38, 50, 57, 65), (36, 52, 55, 64), (34, 50, 58, 65), (36, 52, 60, 64)], {"strings", "ostinato", "low"}),
    "dawn": ([(41, 53, 60, 69), (36, 52, 60, 67), (38, 53, 57, 65), (34, 53, 58, 65)], {"strings", "ostinato", "piano", "low"}),
    "hope": ([(34, 50, 58, 65), (41, 53, 60, 65), (36, 52, 60, 64), (38, 53, 57, 62)], {"drone", "bass", "arp", "keys", "hat"}),
}


def env(n, a, d):
    t = np.arange(n) / SR
    return np.minimum(1, t / a) * np.exp(-t * d)


def osc(f, n, kind):
    p = np.arange(n) * f / SR
    if kind == "sq":                                    # 게임기 느낌의 네모파를 부드럽게
        return sum(np.sin(2 * np.pi * k * p) / k for k in (1, 3, 5, 7)) * .8
    if kind == "tri":
        return sum((-1) ** i * np.sin(2 * np.pi * k * p) / k ** 2 for i, k in enumerate((1, 3, 5)))
    if kind == "bell":
        return np.sin(2 * np.pi * p + 1.6 * np.exp(-np.arange(n) / SR * 5) * np.sin(2 * np.pi * p * 2.76))
    return np.sin(2 * np.pi * p)


def bed(mood, dur, seed):
    """(2, n) 스테레오"""
    n, rng = int(dur * SR), np.random.default_rng(seed)
    x = np.zeros((2, n + SR * 3), np.float32)
    prog, lay = MOODS[mood]

    def put(v, t, vol, pan=0):
        i = int(t * SR)
        if i < n:
            v = v[:x.shape[1] - i]
            x[0, i:i + len(v)] += v * vol * (1 - pan) ** .5; x[1, i:i + len(v)] += v * vol * (1 + pan) ** .5
    bar = 4 * BEAT
    for b in range(int(dur / bar) + 1):
        ch, t = prog[b % len(prog)], b * bar
        if "drone" in lay:
            m = int((bar + .8) * SR)
            e = np.sin(np.pi * np.arange(m) / m) ** .6
            for j, k in enumerate(ch):
                trem = 1 + .25 * np.sin(2 * np.pi * (.4 + j * .13) * np.arange(m) / SR)
                put((osc(hz(k), m, "tri") + osc(hz(k) * 1.004, m, "tri")) * e * trem, t, .05, (-.5, 0, .5, .2)[j])
        for s in range(8):
            u = t + s * BEAT / 2
            if "bass" in lay and s in (0, 3, 6): put(osc(hz(ch[0]), int(.7 * SR), "sq") * env(int(.7 * SR), .005, 5), u, .10)
            if "bass8" in lay: put(osc(hz(ch[0] + (12 if s % 4 == 3 else 0)), int(.3 * SR), "sq") * env(int(.3 * SR), .004, 11), u, .10)
            if "kick" in lay and s in (0, 4) or "heart" in lay and s in (0, 1):
                m = int(.3 * SR); q = np.arange(m) / SR
                put(np.sin(2 * np.pi * (45 * q + 9 * (1 - np.exp(-q * 30)))) * np.exp(-q * 13), u, .26 if s != 1 else .16)
            if "hat" in lay and s % 2:
                m = int(.05 * SR); w = rng.normal(0, 1, m); put(np.diff(w, prepend=0) * env(m, .001, 90), u, .028, .4)
            if "arp" in lay:
                for h in (0, 1):
                    k = ch[1:][(s * 2 + h + b) % (len(ch) - 1)] + 12 * (1 + (s * 2 + h) % 3 // 2)
                    v = osc(hz(k), int(.22 * SR), "sq") * env(int(.22 * SR), .003, 16)
                    put(v, u + h * BEAT / 4, .035, .5 * np.sin(s)); put(v, u + h * BEAT / 4 + BEAT * .75, .014, -.5 * np.sin(s))
        if "keys" in lay and b % 2 == 0:                   # 드문드문 놓이는 낮은 건반 선율
            for u, k in ((0, ch[-1] + 12), (1.5, ch[1] + 12), (2.5, ch[-1] + 7 + (0 if mood == "hope" else 3))):
                k = min((c + 12 * o for c in ch for o in (0, 1, 2)), key=lambda c: abs(c - k))
                put(osc(hz(k), int(1.6 * SR), "bell") * env(int(1.6 * SR), .004, 2.6), t + u * BEAT, .06, rng.uniform(-.4, .4))
        if "strings" in lay:                                # 살짝 어긋난 소리를 겹쳐 현악처럼
            m = int((bar + 1.4) * SR); q = np.arange(m) / SR
            e = np.minimum(1, q / 1.1) * np.minimum(1, (bar + 1.4 - q) / 1.4)
            for j, k in enumerate(ch):
                v = sum(np.sin(2 * np.pi * h * hz(k) * det * q + .5 * np.sin(2 * np.pi * 4.6 * q + j)) / h ** 1.6 for h in (1, 2, 3, 4) for det in (.998, 1.002))
                put(v * e, t, .034, (-.3, .4, -.5, .5)[j])
        if "piano" in lay:
            for u, k in ((0, ch[-1] + 12), (1.5, ch[-2] + 12), (3, ch[-1] + 12 - (0 if b % 2 else 2))) if b % 2 == 0 else ((2, ch[-2] + 12),):
                k = min((c + 12 * o for c in ch for o in (1, 2)), key=lambda c: abs(c - k)); m = int(2.6 * SR); q = np.arange(m) / SR
                put(sum(np.sin(2 * np.pi * hz(k) * h * (1 + .0004 * h * h) * q) * np.exp(-q * (1.3 + h * .9)) / h ** 1.3 for h in range(1, 7)) * np.minimum(1, q / .004), t + u * BEAT, .075, rng.uniform(-.25, .25))
        if "ostinato" in lay:
            for s in range(8):
                k = (ch[1:] + ch[2:3])[(s + s // 4) % 4]; m = int(.5 * SR); q = np.arange(m) / SR
                put(sum(np.sin(2 * np.pi * hz(k) * h * q) / h ** 1.5 for h in range(1, 5)) * np.minimum(1, q / .02) * np.exp(-q * 7), t + s * BEAT / 2, .05, .45 * (-1) ** s)
        if "low" in lay:
            m = int(2.4 * SR); q = np.arange(m) / SR; put(np.sin(2 * np.pi * 46 * q) * np.exp(-q * 2.2) * np.minimum(1, q / .02), t, .11)
        if "bell" in lay and b % 2:
            put(osc(hz(ch[1] + 24), int(2.6 * SR), "bell") * env(int(2.6 * SR), .01, 1.6), t + BEAT * 2, .035, -.4)
        if "hit" in lay and b == 0:
            m = int(2 * SR); put((rng.normal(0, .4, m) * np.exp(-np.arange(m) / SR * 7) + osc(55, m, "sin") * np.exp(-np.arange(m) / SR * 2)), t, .3)
    x = x[:, :n]
    f = int(.35 * SR)
    x[:, :f] *= np.linspace(0, 1, f); x[:, -f:] *= np.linspace(1, 0, f)
    return x


def noise(d, decay, smooth, seed=0):
    m = int(d * SR)
    w = np.random.default_rng(seed).normal(0, 1, m)
    return np.convolve(w, np.ones(smooth) / smooth ** .5, "same") * np.exp(-np.arange(m) / SR * decay)


FX = {
    "boom": lambda: noise(1.4, 4, 60) * .16 + np.sin(2 * np.pi * 48 * np.arange(int(1.4 * SR)) / SR) * env(int(1.4 * SR), .003, 4) * .5,
    "snap": lambda: noise(.25, 28, 3) * .35,
    "ding": lambda: osc(1175, int(.9 * SR), "bell") * env(int(.9 * SR), .003, 5) * .16,
    "static": lambda: noise(.9, 2.5, 2) * .10,
    "sweep": lambda: noise(.34, 0, 12, 3) * np.hanning(int(.34 * SR)) * .10,
    "creak": lambda: np.sign(np.sin(2 * np.pi * np.cumsum(70 + 40 * np.sin(np.arange(int(1.1 * SR)) / SR * 5)) / SR)) * np.hanning(int(1.1 * SR)) * .05,
}


def cues(scs, events, sweep=True):
    """(시각, 효과음). events: (장면, 문장 번호, 지난 초, 효과음). 초가 음수면 문장 끝에서 거꾸로, 함수면 문장 길이로 계산"""
    out = []
    for s in scs:
        at, d, t0 = s["at"], s["dur"], s["start"]
        if t0 and sweep: out.append((t0 - .17, "sweep"))
        gap = lambda i: (at[i + 1] - at[i]) if i + 1 < len(at) else d[i] + .3
        for name, i, off, fx in events:
            if name == s["name"]:
                off = off(gap(i)) if callable(off) else off
                out.append((t0 + at[i] + (off if off >= 0 else gap(i) + off), fx))
    return out


def mix(sid, scs, total, path, lang="ko"):
    art = importlib.import_module(f"eng.stories.{sid}_art")
    n = int(total * SR)
    v, fx, gate, m = np.zeros(n, np.float32), np.zeros(n, np.float32), np.zeros(n, np.float32), np.zeros((2, n), np.float32)

    def put(b, x, t):
        i = max(0, int(t * SR)); x = x[..., :n - i]; b[..., i:i + x.shape[-1]] += x
    for k, s in enumerate(scs):
        for (x, d, r), a in zip(s["say"][lang], s["at"]):
            w = voice.tempo(voice.read(voice.path(x, sid, lang)), r); w = w * .13 / np.sqrt((w[np.abs(w) > .01] ** 2).mean())
            put(v, w, s["start"] + a); gate[int((s["start"] + a - .1) * SR):int((s["start"] + a + d + .2) * SR)] = 1
    blocks = []
    for s in scs:
        k = art.MOOD[s["name"]]
        if blocks and blocks[-1][0] == k: blocks[-1][2] += s["len"]
        else: blocks.append([k, s["start"], s["len"]])
    for i, (k, a, d) in enumerate(blocks):
        put(m, bed(k, d + .3, i), a)
    m *= .055 / np.sqrt((m ** 2).mean())
    for t, k in cues(scs, art.EVENTS, not getattr(art, "DOC", False)): put(fx, FX[k]().astype(np.float32), t)
    # 목소리에 아주 옅은 울림
    e = int(.09 * SR); wet = np.zeros_like(v); wet[e:] = v[:-e] * .10; wet[2 * e:] += v[:-2 * e] * .05
    g = np.convolve(gate[::64], np.ones(180) / 180, "same")
    m *= 1 - .5 * np.interp(np.arange(n), np.arange(len(g)) * 64, g)
    for s in scs:                                           # 음악이 끊기는 문장. (장면, 문장 번호)
        for name, i in getattr(art, "HUSH", []):
            if name == s["name"]:
                p, q = (int((s["start"] + s["at"][j] + o) * SR) for j, o in ((i, .3), (i + 1, .6))); r = int(.05 * SR); f = SR
                m[:, p:p + r] *= np.linspace(1, 0, r); m[:, p + r:q] = 0; m[:, q:q + f] *= np.linspace(0, 1, f)
    x = v + wet + fx * .8 + m
    x *= min(1.6, .88 / np.abs(x).max())
    with wave.open(path, "wb") as f:
        f.setparams((2, 2, SR, 0, "NONE", "")); f.writeframes((x.T * 32767).astype(np.int16).tobytes())
    db = lambda q: round(float(20 * np.log10(np.sqrt((q ** 2).mean()) + 1e-9)), 1)
    return {"목소리": db(v[gate > 0]), "말할 때 음악": db(m[:, gate > 0]), "음악만": db(m[:, gate == 0])}
