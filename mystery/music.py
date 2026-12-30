"""배경음악과 효과음. 모두 여기서 새로 만든다.
바탕은 아주 낮은 울림과 드문드문한 피아노. '*' 문장 앞에서 바탕을 끊고, 그 문장에서 소름 돋는 불협 현악과 낮은 타격음이 나온다."""
import wave

import numpy as np

from shorts_factory import tts

from . import voice

SR, HUSH = tts.SR, .75
hz = lambda n: 440 * 2 ** ((n - 69) / 12)
# 분위기: (화음 진행, 피아노 세기, 바탕 세기, 시계 소리, 박[초])
MOODS = {
    "sea": ([(33, 45, 52, 57, 60), (29, 45, 53, 57, 60)], .7, 1.0, 0, 1.15),
    "title": ([(33, 45, 52, 57, 59)], .9, 1.2, 0, 1.0),
    "tale": ([(33, 45, 52, 57, 60), (31, 43, 50, 55, 59), (29, 41, 53, 57, 60), (28, 40, 52, 56, 59)], 1.0, .7, 0, .95),
    "case": ([(33, 45, 52, 57, 59), (34, 46, 53, 57, 62), (33, 45, 51, 57, 60), (32, 44, 53, 56, 59)], .65, .9, 1, .9),
    "court": ([(26, 38, 45, 53, 57), (28, 40, 47, 52, 56)], .55, 1.1, 1, 1.0),
}


def lowpass(x, f):
    n = 1 << int(np.ceil(np.log2(x.shape[-1] + SR // 4)))
    w = np.fft.rfftfreq(n, 1 / SR)
    return np.fft.irfft(np.fft.rfft(x, n) / np.sqrt(1 + (w / f) ** 4), n)[..., :x.shape[-1]]


def piano(f, d=3.6):
    t = np.arange(int(d * SR)) / SR
    x = sum(np.sin(2 * np.pi * f * k * (1 + .0004 * k * k) * t) * np.exp(-t * (1.1 + .75 * k)) / k ** 1.5 for k in range(1, 8))
    return x * np.minimum(1, t / .006) * np.minimum(1, (d - t) / .2)


def strings(f, d, seed=0, vib=.004):
    """활로 긋는 듯한 소리: 조금씩 어긋난 톱니파 여러 개"""
    r, t, x = np.random.default_rng(seed), np.arange(int(d * SR)) / SR, 0
    for _ in range(4):
        ph = np.cumsum(f * (1 + r.normal(0, .0035) + vib * np.sin(2 * np.pi * r.uniform(4.6, 6.2) * t + r.uniform(0, 6)))) / SR + r.uniform()
        x = x + sum(np.sin(2 * np.pi * k * ph) / k for k in range(1, 9) if k * f < 9000)
    return x / 4


def room(x, d=2.8, mix=.42, seed=1):
    """넓고 어두운 방의 울림 (스테레오)"""
    r = np.random.default_rng(seed); n = int(d * SR); t = np.arange(n) / SR
    m = 1 << int(np.ceil(np.log2(x.shape[-1] + n)))
    out = np.zeros_like(x)
    for c in (0, 1):
        ir = lowpass(r.normal(0, 1, n) * np.exp(-t * 2.4), 2600); ir /= np.sqrt((ir ** 2).sum())
        out[c] = np.fft.irfft(np.fft.rfft(x[c], m) * np.fft.rfft(ir, m), m)[:x.shape[-1]]
    return x * (1 - mix) + out * mix


def bed(mood, dur, seed):
    prog, pv, dv, tick, beat = MOODS[mood]
    n, r = int(dur * SR), np.random.default_rng(seed)
    x = np.zeros((2, n + 5 * SR), np.float32)

    def put(v, t, vol, pan=0.):
        i = int(t * SR)
        if 0 <= i < n:
            v = v[:x.shape[1] - i]
            x[0, i:i + len(v)] += v * vol * np.sqrt((1 - pan) / 2); x[1, i:i + len(v)] += v * vol * np.sqrt((1 + pan) / 2)
    bar = 8 * beat
    for b in range(int(dur / bar) + 1):
        ch, t0 = prog[b % len(prog)], b * bar
        m = bar + 2.2; e = np.sin(np.pi * np.arange(int(m * SR)) / int(m * SR)) ** .7
        for j, k in enumerate(ch[:4]):
            v = lowpass(strings(hz(k), m, seed * 91 + b * 7 + j, .002), 420 if j < 2 else 700)
            put(v * e, t0, dv * (.20, .15, .07, .05)[j], (0, -.3, .5, -.6)[j])
        for s in range(8):                               # 드문드문 놓이는 피아노. 쉬는 자리가 더 많다
            if s in (0, 3) or r.random() < .22:
                k = ch[0] + 12 if s == 0 else ch[r.integers(2, 5)] + 12
                put(piano(hz(k)), t0 + s * beat + r.uniform(0, .03), pv * (.20 if s == 0 else .15), r.uniform(-.35, .35))
            if tick:
                for u in (0, .5): w = r.normal(0, 1, int(.03 * SR)); put(np.diff(w, prepend=0) * np.exp(-np.arange(len(w)) / SR * 190), t0 + (s + u) * beat, .035 if u else .055, .3 if u else -.3)
    x = room(x)[:, :n]
    f = min(n // 2, int(.9 * SR)); x[:, :f] *= np.linspace(0, 1, f); x[:, -f:] *= np.linspace(1, 0, f)
    return x


def swell(seed):
    """소름 돋는 소리: 침묵 속에서 밀려오는 떨림 → 낮은 타격 → 반음씩 뭉친 높은 현이 미끄러진다. HUSH 초에 터진다."""
    d = 6.2; n = int(d * SR); t = np.arange(n) / SR; r = np.random.default_rng(seed); x = np.zeros((2, n))
    h = int(HUSH * SR); rise = np.concatenate([(np.arange(h) / h) ** 3, np.zeros(n - h)])
    w = lowpass(r.normal(0, 1, n), 1500) * rise * .5; x += w
    after = np.clip(t - HUSH, 0, None); on = t >= HUSH
    x += on * (np.sin(2 * np.pi * (38 * after + 14 * (1 - np.exp(-after * 9)))) * np.exp(-after * 1.5) * .8 + lowpass(r.normal(0, 1, n), 160) * np.exp(-after * 5) * 1.3)
    env = np.minimum(1, after / .5) * np.exp(-after * .62) * on
    for j, k in enumerate((76, 77, 78, 82, 83)):         # 반음으로 뭉친 음
        glide = 1 - .035 * np.minimum(1, after / 4) * (j % 2)
        ph = np.cumsum(hz(k) * glide * (1 + .006 * np.sin(2 * np.pi * (6.3 + j * .4) * t + j))) / SR
        v = sum(np.sin(2 * np.pi * q * ph) / q ** 1.2 for q in range(1, 5)) * (.75 + .25 * np.sin(2 * np.pi * 11.5 * t + j))
        pan = (j - 2) / 2.5; x[0] += v * env * .055 * np.sqrt(1 - pan * .8); x[1] += v * env * .055 * np.sqrt(1 + pan * .8)
    x[:, -SR // 2:] *= np.linspace(1, 0, SR // 2)
    return room(x, 2.2, .35, 5)


def sea_noise(dur, seed):
    """파도와 바람"""
    n = int(dur * SR); r = np.random.default_rng(seed); t = np.arange(n) / SR
    x = np.stack([lowpass(r.normal(0, 1, n), 620) for _ in range(2)])
    x = x * (.55 + .45 * np.sin(2 * np.pi * t / 6.7 + 1) * np.sin(2 * np.pi * t / 4.1))
    f = min(n // 2, SR); x[:, :f] *= np.linspace(0, 1, f); x[:, -f:] *= np.linspace(1, 0, f)
    return x


def wind_noise(dur, seed):
    """산바람: 세졌다 약해지는 낮은 바람과 가끔 우는 소리"""
    n = int(dur * SR); r = np.random.default_rng(seed); t = np.arange(n) / SR; k = np.interp(t, np.arange(0, dur + 3, 1.7), r.uniform(.25, 1, len(np.arange(0, dur + 3, 1.7))))
    x = np.stack([lowpass(r.normal(0, 1, n), 420) for _ in range(2)]) * k
    w = lowpass(r.normal(0, 1, n), 9); w /= np.abs(w).max(); x += np.sin(2 * np.pi * np.cumsum(360 + 90 * w + 60 * k) / SR) * k ** 4 * .05 * np.abs(x).max()
    f = min(n // 2, SR); x[:, :f] *= np.linspace(0, 1, f); x[:, -f:] *= np.linspace(1, 0, f)
    return x


def one(kind, seed=0):
    r = np.random.default_rng(seed)
    if kind == "rip":                                    # 천이 찢어지는 소리
        t = np.arange(int(1.1 * SR)) / SR; w = r.normal(0, 1, len(t)); return np.diff(w, prepend=0) * (.4 + .6 * (np.sin(2 * np.pi * (30 * t + 34 * t * t)) > 0)) * np.sin(np.pi * t / 1.1) ** .6 * .3
    if kind == "rumble":                                 # 눈이 무너지는 울림
        t = np.arange(int(4.5 * SR)) / SR; return lowpass(r.normal(0, 1, len(t)), 130) * np.minimum(1, t / .5) * np.exp(-np.clip(t - 1, 0, None) * 1.1) * 3.2
    if kind == "crack":
        t = np.arange(int(1.6 * SR)) / SR; return lowpass(r.normal(0, 1, len(t)), 2400) * np.exp(-t * 22) * 1.1 + np.sin(2 * np.pi * (48 * t + 8 * (1 - np.exp(-t * 14)))) * np.exp(-t * 3) * .6
    if kind == "creak":                                  # 나무 배가 삐걱
        t = np.arange(int(1.6 * SR)) / SR; f = 95 + 60 * np.sin(t * 2.3) + 25 * np.sin(t * 7)
        return lowpass(np.sign(np.sin(2 * np.pi * np.cumsum(f) / SR)) * np.hanning(len(t)) * (r.random(len(t)) * .5 + .5), 900) * .16
    if kind == "blast":
        t = np.arange(int(2.6 * SR)) / SR
        return lowpass(r.normal(0, 1, len(t)), 700) * np.exp(-t * 2.2) * 1.0 + np.sin(2 * np.pi * (34 * t + 12 * (1 - np.exp(-t * 8)))) * np.exp(-t * 2) * .7
    if kind == "crash":
        t = np.arange(int(2 * SR)) / SR
        return lowpass(r.normal(0, 1, len(t)), 1800) * np.exp(-t * 3) * (.6 + .4 * np.sign(np.sin(2 * np.pi * 17 * t))) * .8
    if kind == "bell":                                   # 먼 배의 종
        t = np.arange(int(3.5 * SR)) / SR
        return sum(np.sin(2 * np.pi * 620 * q * t) * np.exp(-t * (1 + q * .7)) * a for q, a in ((1, .5), (2.01, .3), (2.8, .22), (5.4, .1))) * .22
    if kind == "hit":
        t = np.arange(int(2 * SR)) / SR
        return np.sin(2 * np.pi * (41 * t + 10 * (1 - np.exp(-t * 12)))) * np.exp(-t * 2.2) * .7


def mix(sid, scs, total, path, art=None):
    from .make import art_of
    art = art or art_of(sid)
    n = int(total * SR); v, gate, duck = np.zeros(n), np.zeros(n), np.ones(n); m, a, s2, fx = (np.zeros((2, n)) for _ in range(4))

    def put(b, x, t, vol=1.):
        i = max(0, int(t * SR)); x = x[..., :n - i]; b[..., i:i + x.shape[-1]] += x * vol
    keys = []
    for s in scs:
        for x, at, d in zip(s["lines"], s["at"], s["dur"]):
            w = voice.read(voice.path(x, sid)); w = w * .13 / np.sqrt((w[np.abs(w) > .01] ** 2).mean())
            t = s["start"] + at; put(v, w, t); gate[int((t - .15) * SR):int((t + d + .2) * SR)] = 1
            if x.startswith("*"): keys.append(t)
    blocks = []
    for s in scs:
        k = art.MOOD[s["name"]]
        if blocks and blocks[-1][0] == k: blocks[-1][2] += s["len"]
        else: blocks.append([k, s["start"], s["len"]])
    for i, (k, t, d) in enumerate(blocks): put(m, bed(k, d + .8, i), t)
    for i, s in enumerate(scs):
        if s["name"] in art.SEA: put(a, sea_noise(s["len"] + .5, i), s["start"])
        if s["name"] in getattr(art, "WIND", ()): put(a, wind_noise(s["len"] + .5, i), s["start"])
    for i, t in enumerate(keys):
        put(s2, swell(i), t - HUSH)
        p, q, z, e = (int((t + o) * SR) for o in (-HUSH - .35, -HUSH, 2.6, 5.2))      # 바탕 음악을 끊었다가 천천히 되돌린다
        duck[p:q] = np.minimum(duck[p:q], np.linspace(1, .04, q - p)); duck[q:z] = .04
        duck[z:e] = np.linspace(.04, 1, e - z)[:max(0, n - z)]
    where = {s["name"]: s for s in scs}
    for name, i, off, kind in art.EVENTS: put(fx, np.stack([one(kind, i)] * 2), where[name]["start"] + where[name]["at"][i] + off)
    g = np.convolve(gate[::64], np.ones(260) / 260, "same"); g = np.interp(np.arange(n), np.arange(len(g)) * 64, g)
    m *= .050 / np.sqrt((m ** 2).mean()); a *= .013 / np.sqrt((a[:, np.abs(a[0]) > 0] ** 2).mean())
    s2 *= .075 / np.sqrt((s2[:, np.abs(s2[0]) > .01] ** 2).mean())
    m *= duck * (1 - .45 * g); s2 *= 1 - .38 * g; fx *= .22
    e = int(.11 * SR); wet = np.zeros(n); wet[e:] = v[:-e] * .07
    x = v + wet + m + a + s2 + fx
    x *= .9 / max(.9, np.abs(x).max())
    f = int(1.6 * SR); x[:, -f:] *= np.linspace(1, 0, f)
    with wave.open(path, "wb") as h: h.setparams((2, 2, SR, 0, "NONE", "")); h.writeframes((x.T * 32767).astype(np.int16).tobytes())
    db = lambda q: round(float(20 * np.log10(np.sqrt((q ** 2).mean()) + 1e-9)), 1)
    near = np.zeros(n, bool)
    for t in keys: near[int(t * SR):int((t + 2) * SR)] = 1
    return {"목소리": db(v[gate > 0]), "말할 때 바탕 음악": db(m[:, (gate > 0) & ~near]), "음악만 나올 때": db(m[:, gate == 0]), "핵심 사실의 소름 음악": db(s2[:, near]), "핵심 사실": len(keys)}
