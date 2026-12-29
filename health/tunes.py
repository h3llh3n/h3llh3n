"""건강 채널 배경음악: 경쾌한 마림바 (사용자가 고름). 음원 없이 코드로 연주하므로 저작권 걱정이 없다."""
from functools import lru_cache

import numpy as np

SR = 44100
hz = lambda m: 440 * 2 ** ((m - 69) / 12)
T = lambda d: np.arange(int(d * SR)) / SR


@lru_cache(None)
def marimba(m, d=1.1):
    t, f = T(d), hz(m)
    return (np.sin(2 * np.pi * f * t) * np.exp(-t * 5.5) + .28 * np.sin(2 * np.pi * f * 3.93 * t) * np.exp(-t * 15) + .08 * np.sin(2 * np.pi * f * 9.2 * t) * np.exp(-t * 40)) * np.minimum(1, t / .002)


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
def shaker(seed=0):
    t = T(.11)
    x = np.diff(np.random.default_rng(seed).standard_normal(len(t)), prepend=0)
    return x * np.sin(np.pi * np.minimum(1, t / .11)) ** 2 * .4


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


BPM, LEVEL = 108, .045                  # LEVEL: 목소리 밑에 깔 때의 평균 크기
CHORDS = [(45, 60, 64, 69, 71)] * 2 + [(41, 60, 65, 69, 72)] * 2 + [(36, 60, 64, 67, 72)] * 2 + [(43, 59, 62, 67, 71)] * 2       # (베이스, 위 음들)
PATTERN = [0, 2, 3, 1, 2, 3, 0, 3, 2, 1, 3, 2, 0, 2, 1, 3]


def compose(dur, seed=0):
    rng = np.random.default_rng(seed)
    beat = 60 / BPM
    bar, n = beat * 4, int(dur * SR) + 1
    dry, wet = np.zeros(n), np.zeros(n)

    def play(x, at, vel, space=.3):
        i = int((at + rng.uniform(0, .006)) * SR)
        m = min(len(x), n - i)
        if m > 0:
            dry[i:i + m] += x[:m] * vel
            wet[i:i + m] += x[:m] * vel * space

    for b in range(int(dur / bar) + 1):
        t0, (low, *ch) = b * bar, CHORDS[b % 8]
        thin = b // 8 % 4 == 2                  # 여덟 마디마다 구성이 바뀐다
        for k, i in enumerate(PATTERN):
            if not (thin and k % 2):
                play(marimba(ch[i] + (12 if k % 5 == 3 else 0)), t0 + k * beat / 4, (.26 if k % 4 == 0 else .17) * rng.uniform(.85, 1.1), .45)
        for m in ch[:3]:
            play(strings(m, bar), t0, .05 if b >= 2 else .02, .5)
        play(bass(low, beat * 1.4), t0, .34, 0)
        play(bass(low, beat * .9), t0 + beat * 2.5, .24, 0)
        if b >= 4 and not thin:
            for k in range(4):
                play(kick(), t0 + k * beat, .24, 0)
                play(shaker(k), t0 + (k + .5) * beat, .13, .1)
    x = dry + reverb(wet) * 1.3
    x = np.tanh(x / max(1e-6, np.percentile(np.abs(x), 99.7)) * .9)
    t = np.arange(n) / SR
    x *= np.minimum(1, t / .3) * np.clip((dur - t) / 2.2, 0, 1)
    return (x * LEVEL / max(1e-6, np.sqrt((x ** 2).mean()))).astype(np.float32)


def bed(shots, dur, seed=0):
    """영상 전체의 배경음악. 응급 신호를 알리는 붉은 장면에서는 40% 크기로 낮춘다."""
    x = compose(dur, seed)
    t, v = [0.0], [1.0]
    for s in shots:
        if s.get("bg") == "red":
            a, b = s["start"], s["start"] + s["dur"]
            t += [max(0, a - .5), a + .5, b - .3, b + .7]
            v += [1, .4, .4, 1]
    return x * np.interp(np.arange(len(x)) / SR, t, v).astype(np.float32)
