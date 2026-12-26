"""저작권 걱정이 없도록 배경음악을 직접 합성한다 (패드 + 피아노풍 아르페지오)."""
import wave

import numpy as np

SR = 44100
MOODS = {   # MIDI 화음, 한 화음 길이(초)
    "warm": ([(48, 55, 64, 67, 71), (45, 52, 60, 64, 67), (41, 53, 57, 60, 64), (43, 50, 59, 62, 67)], 3.6),
    "night": ([(45, 52, 60, 64, 71), (41, 48, 57, 60, 67), (48, 55, 64, 67, 71), (43, 50, 59, 62, 69)], 4.2),
    "hope": ([(50, 57, 66, 69, 73), (47, 54, 62, 66, 69), (43, 50, 59, 62, 66), (45, 52, 61, 64, 69)], 3.2),
}
hz = lambda m: 440 * 2 ** ((m - 69) / 12)


def _add(buf, x, at):
    i = int(at * SR)
    n = min(len(x), len(buf) - i)
    if n > 0:
        buf[i:i + n] += x[:n]


def _pad(m, dur):
    t = np.arange(int((dur + 1.6) * SR)) / SR
    env = np.minimum(1, t / 1.3) * np.minimum(1, np.maximum(0, (dur + 1.6 - t) / 1.6))
    f = hz(m)
    return env * sum(np.sin(2 * np.pi * f * d * t + p) + .28 * np.sin(4 * np.pi * f * d * t)
                     for d, p in ((.9975, 0), (1, 1.1), (1.0026, 2.3))) / 3


def _key(m, vel):
    t = np.arange(int(2.6 * SR)) / SR
    f = hz(m)
    x = sum(a * np.sin(2 * np.pi * f * h * t) * np.exp(-t * (1.5 + h * 1.1))
            for h, a in ((1, 1), (2, .42), (3, .16), (4.02, .07)))
    return vel * x * np.minimum(1, t / .006)


def compose(dur, mood, seed=0):
    chords, step = MOODS[mood]
    rng = np.random.default_rng(seed)
    n = int(dur * SR)
    pad, keys = np.zeros(n), np.zeros(n)
    for i in range(int(dur / step) + 1):
        ch, at = chords[i % len(chords)], i * step
        for m in ch[:4]:
            _add(pad, _pad(m, step) * .10, at)
        order = [0, 2, 3, 4, 3, 2, 4, 3]
        for j, k in enumerate(order):
            if j and rng.random() < .22:
                continue
            _add(keys, _key(ch[k] + 12, rng.uniform(.10, .17)), at + j * step / 8 + rng.uniform(0, .012))
    wet = keys.copy()                   # 간단한 공간감
    for d, g in ((.113, .34), (.197, .27), (.311, .20), (.467, .13), (.701, .08)):
        s = int(d * SR)
        if s < n:
            wet[s:] += keys[:-s] * g
    x = pad + wet
    t = np.arange(n) / SR
    x *= np.minimum(1, t / .4) * np.clip((dur - t) / 1.6, 0, 1)
    return (x / max(1e-6, np.abs(x).max()) * .6).astype(np.float32)


def mixdown(path, dur, mood, voices, seed=0):
    """voices: [(시작초, float32 배열)]. 목소리가 나올 때 음악을 줄인다."""
    bed = compose(dur, mood, seed)
    if voices:
        voice = np.zeros(len(bed), np.float32)
        gate = np.zeros(len(bed), np.float32)
        for at, v in voices:
            _add(voice, v / max(1e-6, np.abs(v).max()) * .85, at)
            gate[int(max(0, at - .15) * SR):int((at + len(v) / SR + .25) * SR)] = 1
        k = int(.25 * SR)
        smooth = np.convolve(gate[::64], np.ones(k // 64) / (k // 64), "same")
        duck = 1 - .72 * np.interp(np.arange(len(bed)), np.arange(len(smooth)) * 64, smooth)
        bed = bed * duck + voice
    bed = np.clip(bed, -1, 1)
    with wave.open(str(path), "wb") as w:
        w.setparams((1, 2, SR, 0, "NONE", ""))
        w.writeframes((bed * 32767).astype(np.int16).tobytes())
