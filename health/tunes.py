"""건강 채널 배경음악. 음원 없이 코드로 연주하므로 저작권 걱정이 없다.

compose(길이, 이름, seed) -> 모노 float32. 여덟 마디마다 악기가 들고 나서 긴 영상에서도 지루하지 않다.
"""
from functools import lru_cache

import numpy as np

SR = 44100
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
T = lambda d: np.arange(int(d * SR)) / SR


@lru_cache(None)
def epiano(m, d=2.4):
    t, f = T(d), hz(m)
    x = np.sin(2 * np.pi * f * t + 1.5 * np.exp(-t * 3.2) * np.sin(2 * np.pi * f * t)) + .10 * np.exp(-t * 14) * np.sin(2 * np.pi * f * 7 * t)
    return x * np.exp(-t * 1.7) * np.minimum(1, t / .004) * np.minimum(1, (d - t) / .1) * (1 + .10 * np.sin(2 * np.pi * 4.6 * t))


@lru_cache(None)
def piano(m, d=3.6):
    t, f = T(d), hz(m)
    x = 0
    for h in range(1, 11):
        fh = f * h * np.sqrt(1 + .0004 * h * h)
        if fh > 9000:
            break
        a = 1 / h ** 1.35 * (.55 if h in (7, 9) else 1)
        x = x + a * np.exp(-t * (.75 + .42 * h) * (f / 260) ** .4) * (np.sin(2 * np.pi * fh * t) + .6 * np.sin(2 * np.pi * fh * 1.0009 * t + h))
    return x * .5 * np.minimum(1, t / .003) * np.minimum(1, (d - t) / .2)


@lru_cache(None)
def guitar(m, d=2.6):
    f = hz(m)
    n = int(SR / f)
    y = np.random.default_rng(m).uniform(-1, 1, n)
    for _ in range(3):
        y = (y + np.roll(y, 1)) / 2                     # 부드러운 손끝 소리
    y -= y.mean()
    out = []
    for _ in range(int(d * SR / n) + 2):
        out.append(y)
        y = (.5 * y + .5 * np.roll(y, 1)) * .998
    x = np.concatenate(out)
    x = np.interp(np.arange(int(d * SR)) * (f * (n + .5) / SR), np.arange(len(x)), x)
    t = T(d)
    return x / np.abs(x).max() * np.minimum(1, (d - t) / .3) * np.exp(-t * .5)


@lru_cache(None)
def marimba(m, d=1.1):
    t, f = T(d), hz(m)
    return (np.sin(2 * np.pi * f * t) * np.exp(-t * 5.5) + .28 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 15) + .08 * np.sin(2 * np.pi * f * 9.2 * t) * np.exp(-t * 40)) * np.minimum(1, t / .002)


@lru_cache(None)
def bell(m, d=2.2):
    t, f = T(d), hz(m)
    return (np.sin(2 * np.pi * f * t + 1.1 * np.exp(-t * 5) * np.sin(2 * np.pi * 2 * f * t)) * np.exp(-t * 2.6)) * np.minimum(1, t / .004)


@lru_cache(256)
def strings(m, d, rise=.9):
    t, f = T(d + 1.4), hz(m)
    vib = 1 + .0022 * np.sin(2 * np.pi * 5.1 * t) * np.minimum(1, t / 1.5)
    x = 0
    for k, det in enumerate((.9965, 1.0, 1.0032)):
        ph = 2 * np.pi * np.cumsum(f * det * vib) / SR + k * 1.7
        for h in range(1, 8):
            if f * h < 5000:
                x = x + np.sin(h * ph) / h ** 1.75
    return x / 4 * np.minimum(1, t / rise) * np.minimum(1, (d + 1.4 - t) / 1.4)


@lru_cache(None)
def bass(m, d):
    t, f = T(d), hz(m)
    return (np.sin(2 * np.pi * f * t) + .3 * np.sin(4 * np.pi * f * t) * np.exp(-t * 4) + .1 * np.sin(6 * np.pi * f * t) * np.exp(-t * 7)) * np.minimum(1, t / .012) * np.minimum(1, (d - t) / .08) * np.exp(-t * .5)


@lru_cache(None)
def kick():
    t = T(.32)
    return np.sin(2 * np.pi * (46 * t + 5.5 * (1 - np.exp(-t * 26)))) * np.exp(-t * 11)


@lru_cache(None)
def noise(kind, seed=0):
    d, k = {"hat": (.06, 75), "shaker": (.11, 40), "snare": (.2, 24), "clap": (.16, 28)}[kind]
    t = T(d)
    x = np.random.default_rng(seed).standard_normal(len(t))
    x = np.diff(x, prepend=0) if kind != "snare" else x - np.convolve(x, np.ones(30) / 30, "same")
    env = np.exp(-t * k) if kind != "shaker" else np.sin(np.pi * np.minimum(1, t / d)) ** 2
    y = x * env * .4
    return y + .35 * np.sin(2 * np.pi * 185 * t) * np.exp(-t * 30) if kind == "snare" else y


@lru_cache(None)
def _room():
    t = T(1.7)
    x = np.random.default_rng(5).standard_normal(len(t)) * np.exp(-t * 3.6)
    x = np.convolve(x, np.ones(9) / 9, "same")
    x[:int(.012 * SR)] = 0
    return x / np.sqrt((x ** 2).sum())


def reverb(x):
    n = 1 << int(np.ceil(np.log2(len(x) + int(1.7 * SR))))
    return np.fft.irfft(np.fft.rfft(x, n) * np.fft.rfft(_room(), n), n)[:len(x)]


# 이름: (빠르기, 화음 네 마디씩, 설명). 화음은 (베이스, 위 음들)
TUNES = {
    "lofi": (78, [(41, 60, 64, 67, 69), (40, 59, 62, 67, 71), (38, 57, 60, 65, 69), (43, 59, 62, 65, 69), (41, 60, 64, 67, 69), (40, 59, 62, 67, 71), (45, 60, 64, 67, 71), (43, 60, 62, 65, 69)]),
    "acoustic": (104, [(43, 59, 62, 67, 71), (38, 57, 62, 66, 69), (40, 59, 64, 67, 71), (36, 60, 64, 67, 71), (43, 59, 62, 67, 71), (38, 57, 62, 66, 69), (36, 60, 64, 67, 72), (38, 57, 62, 66, 74)]),
    "marimba": (108, [(45, 60, 64, 69, 71), (45, 60, 64, 69, 71), (41, 60, 65, 69, 72), (41, 60, 65, 69, 72), (36, 60, 64, 67, 72), (36, 60, 64, 67, 72), (43, 59, 62, 67, 71), (43, 59, 62, 67, 71)]),
    "piano": (70, [(38, 57, 62, 65, 69), (34, 58, 62, 65, 70), (41, 57, 60, 65, 69), (36, 55, 60, 64, 67), (43, 58, 62, 67, 70), (38, 57, 62, 65, 69), (34, 58, 62, 65, 70), (45, 57, 61, 64, 69)]),
    "future": (100, [(36, 60, 63, 67, 70), (36, 60, 63, 67, 70), (44, 60, 63, 68, 72), (44, 60, 63, 68, 72), (39, 58, 63, 67, 70), (39, 58, 63, 67, 70), (46, 58, 62, 65, 70), (46, 58, 62, 65, 70)]),
}


def compose(dur, name, seed=0):
    bpm, prog = TUNES[name]
    rng = np.random.default_rng(seed)
    beat = 60 / bpm
    bar, n = beat * 4, int(dur * SR)
    dry, wet = np.zeros(n + SR * 6), np.zeros(n + SR * 6)

    def play(x, at, vel, space=.3):
        i = max(0, int((at + rng.uniform(0, .006)) * SR))
        if i < n:
            m = min(len(x), len(dry) - i)
            dry[i:i + m] += x[:m] * vel
            wet[i:i + m] += x[:m] * vel * space

    for b in range(int(dur / bar) + 1):
        t0, (low, *ch) = b * bar, prog[b % 8]
        part = b // 8 % 4                       # 여덟 마디마다 구성이 바뀐다
        if name == "lofi":
            sw = beat * .58                      # 살짝 늦는 박자
            for m in ch:
                play(epiano(m), t0 + rng.uniform(0, .018), .16)
                if part != 2:
                    play(epiano(m, 1.4), t0 + beat * 2 + sw, .09)
            play(bass(low, beat * 1.7), t0, .42, 0)
            play(bass(low + (7 if b % 2 else 12), beat * .8), t0 + beat * 2 + sw, .28, 0)
            if b >= 2 and part != 3:
                play(kick(), t0, .50, 0), play(kick(), t0 + beat * 2 + sw, .38, 0)
                play(noise("snare"), t0 + beat, .20, .25), play(noise("snare"), t0 + beat * 3, .20, .25)
                for k in range(4):
                    play(noise("hat", k), t0 + k * beat, .16, 0), play(noise("hat", k + 4), t0 + k * beat + sw, .09, 0)
            if part in (1, 2):
                for k in rng.choice(8, 3, replace=False):
                    play(bell(rng.choice([72, 74, 76, 79, 81])), t0 + k * beat / 2, .07, .8)
        elif name == "acoustic":
            tones = [low + 12, ch[1], ch[2], ch[3], ch[1], ch[2], ch[3], ch[2]]
            for k, m in enumerate(tones):
                play(guitar(m), t0 + k * beat / 2, (.34 if k in (0, 4) else .23) * rng.uniform(.85, 1.1), .3)
            play(bass(low, beat * 1.8), t0, .30, 0), play(bass(low, beat * 1.6), t0 + beat * 2, .22, 0)
            if b >= 2:
                for k in range(8):
                    play(noise("shaker", k % 3), t0 + k * beat / 2, .13 if k % 2 else .20, .1)
            if b >= 4 and part != 2:
                play(kick(), t0, .34, 0), play(kick(), t0 + beat * 2, .26, 0), play(noise("clap"), t0 + beat, .12, .5), play(noise("clap"), t0 + beat * 3, .14, .5)
            if part in (1, 3):
                tune = [(0, 3), (1.5, 2), (2, 3), (3, 1)] if b % 2 == 0 else [(0, 2), (1, 3), (2.5, 1)]
                for at, k in tune:
                    play(bell(ch[k] + 12), t0 + at * beat, .10, .7)
        elif name == "marimba":
            pat = [0, 2, 3, 1, 2, 3, 0, 3, 2, 1, 3, 2, 0, 2, 1, 3]
            for k, i in enumerate(pat):
                if part == 2 and k % 2:
                    continue
                play(marimba(ch[i] + (12 if k % 5 == 3 else 0)), t0 + k * beat / 4, (.26 if k % 4 == 0 else .17) * rng.uniform(.85, 1.1), .45)
            for m in ch[:3]:
                play(strings(m, bar), t0, .05 if b >= 2 else .02, .5)
            play(bass(low, beat * 1.4), t0, .34, 0), play(bass(low, beat * .9), t0 + beat * 2.5, .24, 0)
            if b >= 4 and part != 2:
                for k in range(4):
                    play(kick(), t0 + k * beat, .24, 0), play(noise("shaker", k), t0 + (k + .5) * beat, .13, .1)
        elif name == "piano":
            for k, (at, i) in enumerate([(0, 0), (.5, 1), (1, 2), (1.5, 3), (2, 2), (2.5, 1), (3, 3), (3.5, 2)]):
                if k and rng.random() < .12:
                    continue
                play(piano(ch[i]), t0 + at * beat, .15 * rng.uniform(.8, 1.1), .55)
            play(piano(low + 12), t0, .22, .4), play(piano(low), t0, .16, .3)
            if part in (0, 1, 3):
                top = [ch[3], ch[2] + 12 if b % 2 else ch[3] + 3 if name != "piano" else ch[1] + 12, ch[0] + 12][b % 3]
                play(piano(top + (12 if top < 72 else 0)), t0, .20, .8)
                if b % 2:
                    play(piano(ch[2] + 12), t0 + beat * 2.5, .14, .8)
            for m in ch[:3] if b >= 4 else ():
                play(strings(m, bar, 1.5), t0, .07 + .03 * (part % 2), .6)
            if b >= 4:
                play(strings(low, bar, 1.2), t0, .10, .3)
        else:
            order = [0, 1, 2, 3, 2, 1, 3, 2]
            for k in range(16):
                m = ch[order[k % 8]] + (12 if k // 8 else 0)
                play(bell(m, .7), t0 + k * beat / 4, (.13 if k % 4 == 0 else .085) * (1 if part != 2 else .7), .7)
            for m in ch:
                play(strings(m, bar, 1.4), t0, .055, .7)
            for k in range(8):
                play(bass(low, beat * .42), t0 + k * beat / 2, .30 if k % 2 == 0 else .20, 0)
            if b >= 4 and part != 2:
                for k in (0, 2):
                    play(kick(), t0 + k * beat, .42, 0)
                play(noise("clap"), t0 + beat, .11, .6), play(noise("clap"), t0 + beat * 3, .11, .6)
                for k in range(8):
                    play(noise("hat", k), t0 + k * beat / 2, .07, 0)
    x = (dry + reverb(wet) * 1.3)[:n]
    x = np.tanh(x / max(1e-6, np.percentile(np.abs(x), 99.7)) * .9)
    t = np.arange(n) / SR
    return (x * np.minimum(1, t / .3) * np.clip((dur - t) / 2.2, 0, 1) * .6).astype(np.float32)
