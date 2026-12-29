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
    # 긴박한 대목: 째깍이는 시계, 심장 박동, 낮게 달리는 현, 끝으로 갈수록 차오르는 소리
    "suspense": ([(38, 45, 50, 53), (38, 45, 51, 53), (34, 46, 50, 53), (33, 45, 49, 52)], {"tension", "spicc", "clock", "heart2", "rise"}),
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
        if "tension" in lay:                                # 높은 음 둘이 부딪치며 떨린다
            m = int((bar + 1) * SR); q = np.arange(m) / SR; e = np.minimum(1, q / 1.2) * np.minimum(1, (bar + 1 - q) / 1)
            for k, pan in ((ch[-1] + 24, -.6), (ch[-1] + 25, .6)): put(sum(np.sin(2 * np.pi * hz(k) * h * q + .4 * np.sin(2 * np.pi * 6.3 * q + h)) / h ** 2 for h in (1, 2, 3)) * e * (1 + .35 * np.sin(2 * np.pi * 7 * q)), t, .013, pan)
            put(sum(np.sin(2 * np.pi * hz(ch[0]) * h * d * q) / h ** 1.4 for h in (1, 2, 3, 4) for d in (.997, 1.003)) * e, t, .05)
        for s in range(16):
            u = t + s * BEAT / 4
            if "spicc" in lay:
                k = ch[0] + 12 + (0, 0, 7, 0, 0, 12, 0, 7)[s % 8] if s % 8 not in (5,) else ch[-1]; m = int(.24 * SR); q = np.arange(m) / SR
                put(sum(np.sin(2 * np.pi * hz(k) * h * q) / h ** 1.2 for h in range(1, 7)) * np.minimum(1, q / .008) * np.exp(-q * 15), u, .062 if s % 4 == 0 else .040, .3 * (-1) ** s)
            if "clock" in lay and s % 4 == 0:
                m = int(.06 * SR); q = np.arange(m) / SR; put(np.sin(2 * np.pi * (2300 if s % 8 == 0 else 1750) * q) * np.exp(-q * 95), u, .075, .25)
            if "heart2" in lay and s in (0, 2, 8, 10):
                m = int(.34 * SR); q = np.arange(m) / SR; put(np.sin(2 * np.pi * (44 * q + 8 * (1 - np.exp(-q * 28)))) * np.exp(-q * 11), u, .24 if s % 8 == 0 else .15)
    if "rise" in lay and dur > 5:
        d = min(5, dur * .5); m = int(d * SR); q = np.arange(m) / m; w = np.convolve(rng.normal(0, 1, m), np.ones(9) / 3, "same")
        put((w * .5 + np.sin(2 * np.pi * np.cumsum(110 * 2 ** (2 * q)) / SR) * .5) * q ** 2.6, dur - d - .05, .085)
    x = x[:, :n]
    f = int(.35 * SR)
    x[:, :f] *= np.linspace(0, 1, f); x[:, -f:] *= np.linspace(1, 0, f)
    return x


def noise(d, decay, smooth, seed=0):
    m = int(d * SR)
    w = np.random.default_rng(seed).normal(0, 1, m)
    return np.convolve(w, np.ones(smooth) / smooth ** .5, "same") * np.exp(-np.arange(m) / SR * decay)


def tone(f, d, decay, a=.003):
    """f: 주파수 또는 (처음, 끝)"""
    m = int(d * SR); w = np.linspace(*f, m) if isinstance(f, tuple) else np.full(m, f, float)
    return np.sin(2 * np.pi * np.cumsum(w) / SR) * env(m, a, decay)


def seq(d, items):
    """여러 소리를 시각에 맞춰 이어 붙인다"""
    x = np.zeros(int(d * SR))
    for t, v in items: i = int(t * SR); v = v[:max(0, len(x) - i)]; x[i:i + len(v)] += v
    return x


click = lambda k=1.0: seq(.16, [(0, noise(.05, 120, 2, 1) * .30), (.0, tone(2100 * k, .06, 90) * .20), (.035, noise(.05, 100, 4, 2) * .22), (.035, tone(420 * k, .1, 45) * .26)])
key = lambda s: seq(.1, [(0, noise(.06, 90, 3, s) * .22), (0, tone(1500 + 90 * (s % 5), .05, 110) * .10), (.02, tone(190, .07, 50) * .16)])
swell = lambda d, p=2.5: np.linspace(0, 1, int(d * SR)) ** p
# 장면 소리: relay 릴레이, relays 릴레이 여럿, lamp 전구, typing 타자, fire 불길, steam 수증기, current 전류, drip 물방울,
# down 전원 꺼짐, stamp 도장, paper 종이, rise 차오름, whoosh 스침, tick 시계, sizzle 과열, thud 낮은 충격
FX = {
    "relay": lambda: click(),
    "relays": lambda: seq(2.6, [(t, click(k) * v) for t, k, v in zip(np.cumsum(np.random.default_rng(5).uniform(.05, .17, 20)), np.random.default_rng(6).uniform(.7, 1.3, 20), np.random.default_rng(7).uniform(.3, .8, 20))]),
    "lamp": lambda: seq(1.1, [(0, click(1.3) * .7), (.03, (tone(120, 1, 3.2, .05) + .5 * tone(240, 1, 3.6, .05)) * .10), (.03, tone(1760, .9, 5, .02) * .05)]),
    "typing": lambda: seq(2.3, [(t, key(i)) for i, t in enumerate(np.cumsum(np.random.default_rng(3).uniform(.09, .2, 13)))] + [(2.05, osc(2093, int(.2 * SR), "bell") * env(int(.2 * SR), .002, 14) * .10)]),
    "fire": lambda: seq(3.2, [(0, noise(3.2, 0, 40, 4) * np.interp(np.arange(int(3.2 * SR)) / SR, [0, .12, .6, 2.2, 3.2], [0, 1, .6, .4, 0]) * .30), (0, tone((90, 42), .9, 3.5) * .40)] + [(t, noise(.03, 160, 2, int(t * 100)) * .20) for t in np.random.default_rng(2).uniform(.1, 2.8, 26)]),
    "steam": lambda: noise(2, 0, 2, 8) * np.hanning(int(2 * SR)) * .055,
    "current": lambda: (tone(100, 1.5, 0, .3) + .6 * tone(200, 1.5, 0, .3) + .35 * tone(400, 1.5, 0, .3)) * np.hanning(int(1.5 * SR)) * .13 + noise(1.5, 0, 3, 9) * np.hanning(int(1.5 * SR)) * .018,
    "drip": lambda: seq(2.4, [(t, tone((620 * k, 1500 * k), .10, 32) * .24) for t, k in ((0, 1), (.62, .86), (1.18, 1.12), (1.7, .94))]),
    "down": lambda: (tone((330, 38), 1.7, 1.2) + .4 * tone((660, 76), 1.7, 1.6)) * .28,
    "stamp": lambda: seq(.5, [(0, noise(.3, 26, 20, 5) * .32), (0, tone((130, 60), .4, 12) * .5)]),
    "paper": lambda: noise(.6, 0, 2, 6) * np.hanning(int(.6 * SR)) * (1 + .7 * np.sin(np.arange(int(.6 * SR)) / SR * 90)) * .07,
    "rise": lambda: (noise(2, 0, 7, 7) * .10 + tone((90, 420), 2, 0, .1) * .13) * swell(2),
    "whoosh": lambda: noise(.8, 0, 16, 11) * np.hanning(int(.8 * SR)) ** 2 * .22,
    "tick": lambda: seq(2.2, [(i * .5, tone(2300 if i % 2 == 0 else 1750, .06, 90) * .22) for i in range(4)]),
    "sizzle": lambda: noise(1.8, 0, 2, 12) * np.hanning(int(1.8 * SR)) * (1 + .5 * np.sign(np.sin(np.arange(int(1.8 * SR)) / SR * 700))) * .035,
    "thud": lambda: tone((85, 36), 1.1, 5) * .55 + noise(1.1, 12, 60, 13) * .10,
    "boom": lambda: noise(1.4, 4, 60) * .16 + np.sin(2 * np.pi * 48 * np.arange(int(1.4 * SR)) / SR) * env(int(1.4 * SR), .003, 4) * .5,
    "snap": lambda: noise(.25, 28, 3) * .35,
    "ding": lambda: osc(1175, int(.9 * SR), "bell") * env(int(.9 * SR), .003, 5) * .16,
    "static": lambda: noise(.9, 2.5, 2) * .10,
    "sweep": lambda: noise(.34, 0, 12, 3) * np.hanning(int(.34 * SR)) * .10,
    "creak": lambda: np.sign(np.sin(2 * np.pi * np.cumsum(70 + 40 * np.sin(np.arange(int(1.1 * SR)) / SR * 5)) / SR)) * np.hanning(int(1.1 * SR)) * .05,
}


PEAK = {"relay": .36, "relays": .28, "lamp": .34, "typing": .30, "fire": .55, "steam": .20, "current": .18, "drip": .24, "down": .32, "stamp": .42, "paper": .22, "rise": .34, "whoosh": .32, "tick": .16, "sizzle": .18, "thud": .55}


def effect(k):
    """새 효과음은 정해 둔 크기로 맞춘다. 말을 덮지 않게 하려는 것"""
    x = FX[k]().astype(np.float32)
    return x * PEAK[k] / np.abs(x).max() if k in PEAK else x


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
        k = art.MOOD[s["name"]]                              # 이름 하나, 또는 [(문장 번호, 이름), …] 로 장면 안에서 바뀐다
        cut = [(0, k)] if isinstance(k, str) else k; T = [0] + [s["at"][i] - .25 for i, _ in cut[1:]] + [s["len"]]
        for (_, k), a, b in zip(cut, T, T[1:]):
            if blocks and blocks[-1][0] == k: blocks[-1][2] += b - a
            else: blocks.append([k, s["start"] + a, b - a])
    for i, (k, a, d) in enumerate(blocks):
        put(m, bed(k, d + .3, i), a)
    m *= .055 / np.sqrt((m ** 2).mean())
    for t, k in cues(scs, art.EVENTS, not getattr(art, "DOC", False)): put(fx, effect(k), t)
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
