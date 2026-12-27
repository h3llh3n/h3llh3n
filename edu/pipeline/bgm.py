"""배경음악 후보. 선율과 소리를 모두 코드로 만든다 (외부 음원, 샘플 없음).

python -m edu.pipeline.bgm   ->  edu/samples/*.mp3 (음악만 10초 + 내레이션과 함께)
"""
import subprocess

import numpy as np

from shorts_factory import tts

SR = tts.SR
hz = lambda m: 440 * 2 ** ((m - 69) / 12)

# 이름, bpm, 박자, 코드(근음, 장·단) 8마디, 스윙
STYLES = {
    "marimba": ("통통 마림바", 112, 4, [(48, "M"), (45, "m"), (41, "M"), (43, "M"), (48, "M"), (52, "m"), (41, "M"), (43, "M")], 0),
    "ukulele": ("우쿨렐레 산책", 100, 4, [(43, "M"), (47, "m"), (48, "M"), (50, "M"), (40, "m"), (48, "M"), (45, "m"), (50, "M")], .12),
    "musicbox": ("포근한 오르골", 92, 3, [(41, "M"), (48, "M"), (50, "m"), (46, "M"), (41, "M"), (43, "m"), (48, "M"), (41, "M")], 0),
    "detective": ("꼬마 탐정", 108, 4, [(45, "m"), (45, "m"), (50, "m"), (45, "m"), (41, "M"), (50, "m"), (40, "M"), (45, "m")], .33),
}


def env(n, decay, attack=.003):
    t = np.arange(n) / SR
    return np.minimum(1, t / attack) * np.exp(-t * decay) * np.minimum(1, (n - np.arange(n)) / (SR * .01))


def mallet(f, d=.7, decay=7, tone=(1, .28, .1), ratio=(1, 3.93, 9.2)):
    n = int(d * SR)
    t = np.arange(n) / SR
    return sum(a * np.sin(2 * np.pi * f * r * t) * np.exp(-t * decay * (.5 + r / 2)) for a, r in zip(tone, ratio) if f * r < 16000) * env(n, .5)


def bell(f, d=1.8):
    return mallet(f, d, 2.6, (1, .35, .18, .06), (1, 2.0, 3.01, 5.4))


def vibes(f, d=1.3):
    n = int(d * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + .22 * np.sin(2 * np.pi * f * 4 * t) * np.exp(-t * 9)) * (1 + .18 * np.sin(2 * np.pi * 5 * t)) * env(n, 2.4)


def pluck(f, d=1.0, damp=.4, seed=0):
    """줄을 튕기는 소리 (Karplus-Strong). 한 주기씩 계산해 빠르다."""
    p = max(2, int(round(SR / f)))
    x = np.random.default_rng(seed + p).uniform(-1, 1, p)
    x = np.convolve(np.r_[x, x[:6]], np.ones(6) / 6, "valid")[:p]
    x -= x.mean()
    out = []
    for _ in range(int(d * SR / p) + 1):
        out.append(x)
        x = .995 * ((1 - damp / 2) * x + damp / 2 * np.roll(x, 1))
    y = np.concatenate(out)[:int(d * SR)]
    return y / (np.abs(y).max() + 1e-9) * env(len(y), 1.2)


def bass(f, d=.45):
    n = int(d * SR)
    t = np.arange(n) / SR
    return (np.sin(2 * np.pi * f * t) + .35 * np.sin(4 * np.pi * f * t) + .12 * np.sin(6 * np.pi * f * t)) * env(n, 4.5, .006)


def whistle(f, d):
    n = int(d * SR)
    t = np.arange(n) / SR
    ph = 2 * np.pi * np.cumsum(f * (1 + .006 * np.sin(2 * np.pi * 5.5 * t) * np.minimum(1, t / .2))) / SR
    return (np.sin(ph) + .08 * np.sin(2 * ph)) * np.minimum(1, np.minimum(t / .04, (d - t) / .06).clip(0))


def noise(d, decay, lo, hi, seed=1):
    n = int(d * SR)
    s = np.fft.rfft(np.random.default_rng(seed).normal(0, 1, n))
    q = np.fft.rfftfreq(n, 1 / SR)
    x = np.fft.irfft(s * ((q > lo) & (q < hi)), n)
    return x / np.abs(x).max() * env(n, decay, .001)


# 직접 쓴 선율. 음:박자, '-' 는 쉼표. 스타일마다 8마디 두 벌
TUNES = {
    "marimba": ("G5:.5 E5:.5 C5:1 D5:.5 E5:.5 G5:1 | A5:1 E5:.5 C5:.5 -:1 E5:1 | F5:.5 A5:.5 C6:1 A5:.5 G5:.5 F5:1 | D5:1 G5:1 B4:1 -:1 | "
                "E5:.5 G5:.5 C6:1 B5:.5 G5:.5 E5:1 | B5:1 G5:.5 E5:.5 -:1 G5:1 | A5:.5 G5:.5 F5:.5 E5:.5 F5:1 A5:1 | G5:1 D5:.5 F5:.5 B4:1 -:1",
                "C6:1 -:.5 G5:.5 E5:1 G5:1 | C6:.5 B5:.5 A5:1 -:1 E5:1 | A5:1 -:.5 F5:.5 C5:1 F5:1 | B5:.5 A5:.5 G5:1 -:2 | "
                "C6:.5 D6:.5 E6:1 C6:1 G5:1 | G5:.5 B5:.5 E5:1 -:1 B5:1 | A5:1 C6:1 F5:.5 G5:.5 A5:1 | G5:.5 F5:.5 D5:1 G5:1 -:1"),
    "ukulele": ("B4:1 D5:.5 G5:1.5 -:1 | F#5:1 D5:.5 B4:1.5 -:1 | E5:1 G5:1 C5:1.5 D5:.5 | A4:2 -:2 | "
                "G5:1 F#5:.5 E5:1.5 B4:1 | C5:1 E5:.5 G5:1.5 -:1 | E5:1 C5:1 A4:1 C5:1 | D5:2.5 -:1.5",
                "D5:.5 E5:.5 G5:2 -:1 | A5:1 F#5:1 D5:2 | E5:.5 G5:.5 E5:1 C5:2 | D5:1 F#5:1 A5:1 -:1 | "
                "B5:1.5 G5:.5 E5:2 | G5:1 E5:1 C5:1 -:1 | A4:.5 C5:.5 E5:1 A5:1 G5:1 | F#5:1 E5:1 D5:1 -:1"),
    "musicbox": ("A5:1 C6:1 F5:1 | G5:1.5 E5:.5 C5:1 | F5:1 A5:1 D6:1 | D6:1 Bb5:2 | C6:1 A5:.5 G5:.5 F5:1 | G5:1 Bb5:1 D5:1 | E5:1 G5:1 Bb5:1 | A5:2 -:1",
                 "C6:2 A5:1 | G5:1 C6:1 E6:1 | D6:1.5 C6:.5 A5:1 | Bb5:2 F5:1 | A5:1 F5:1 C6:1 | Bb5:1 G5:1 D5:1 | G5:1 E5:1 C5:1 | F5:2 -:1"),
    "detective": ("A4:.5 C5:.5 E5:1 -:1 D#5:.5 E5:.5 | -:1 C5:.5 A4:1.5 -:1 | D5:.5 F5:.5 A5:1 -:1 G5:.5 F5:.5 | E5:1 C5:1 -:2 | "
                  "F5:.5 A5:.5 C5:1 -:1 A4:1 | D5:1 F5:.5 D5:1.5 -:1 | G#4:.5 B4:.5 E5:1 D5:.5 B4:.5 G#4:1 | A4:1.5 -:2.5",
                  "E5:1 -:.5 E5:.5 G5:.5 E5:.5 C5:1 | A5:1.5 E5:.5 -:2 | F5:1 -:.5 F5:.5 A5:.5 F5:.5 D5:1 | C5:.5 D5:.5 E5:1 -:2 | "
                  "C5:.5 F5:.5 A5:1 G5:.5 F5:.5 -:1 | A5:1 F5:1 D5:1 -:1 | B4:.5 D5:.5 G#5:1 E5:2 | A5:1 -:.5 E5:.5 A4:1 -:1"),
}
NOTE = {"C": 0, "D": 2, "E": 4, "F": 5, "G": 7, "A": 9, "B": 11}


def melody(text, beats):
    out = []
    for bar, cell in enumerate(text.split("|")):
        at = 0.0
        for w in cell.split():
            name, d = w.split(":")
            if name != "-":
                out.append((bar, at, 12 * (int(name[-1]) + 1) + NOTE[name[0]] + name.count("#") - name.count("b"), float(d)))
            at += float(d)
        assert at == beats, (bar, at)
    assert bar == 7
    return out


def compose(style, dur):
    _, bpm, beats, chords, swing = STYLES[style]
    beat = 60 / bpm
    n = int(dur * SR)
    buf = np.zeros((2, n + SR * 4))

    def put(x, bar, b, vol, pan=0.0):
        if swing and abs(b % 1 - .5) < .01:
            b += swing / 2
        i = int((bar * beats + b) * beat * SR)
        if i < n:
            buf[0, i:i + len(x)] += x * vol * (1 - max(0, pan))
            buf[1, i:i + len(x)] += x * vol * (1 + min(0, pan))
    mel = [melody(x, beats) for x in TUNES[style]]
    tri = lambda c: [c[0], c[0] + (4 if c[1] == "M" else 3), c[0] + 7]
    shaker, snap = noise(.07, 60, 5000, 14000), noise(.12, 45, 1300, 4200, 2)
    for bar in range(int(dur / beat / beats) + 1):
        c, part, k = chords[bar % 8], bar // 8, bar % 8
        root, notes = c[0], tri(c)
        play = part % 4 != 2                        # 세 번째 묶음은 선율을 쉬어 목소리에 자리를 준다
        tune = [x for x in mel[part % 4 % 2] if x[0] == k] if play else []
        if style == "marimba":
            for b, m in ((0, root), (2, root + 7)):
                put(pluck(hz(m), .5, .7), bar, b, .42)
            for b, j in ((.5, 1), (1, 2), (1.5, 1), (2.5, 2), (3, 1), (3.5, 2)):
                put(mallet(hz(notes[j] + 12)), bar, b, .17, -.35)
            for _, b, m, d in tune:
                put(mallet(hz(m), .9, 5), bar, b, .36, .2)
            for b in (1, 3):
                put(shaker, bar, b, .10, .4)
        elif style == "ukulele":
            put(bass(hz(root), .6), bar, 0, .30)
            put(bass(hz(root + 7), .5), bar, 2, .22)
            for b, v, down in ((0, .9, 1), (1, .7, 1), (1.5, .5, 0), (2.5, .5, 0), (3, .8, 1), (3.5, .45, 0)):
                ch = [m + 12 + (12 if m + 12 < 60 else 0) for m in notes] + [root + 24]
                for j, m in enumerate(sorted(ch) if down else sorted(ch)[::-1]):
                    x = np.r_[np.zeros(int(j * .012 * SR)), pluck(hz(m), .55, .3, j)]
                    put(x, bar, b, .13 * v, -.25)
            for _, b, m, d in tune:
                put(whistle(hz(m), min(d * beat * .92, 1.2)), bar, b, .10, .2)
            for b in (.5, 1.5, 2.5, 3.5):
                put(shaker, bar, b, .07, .45)
        elif style == "musicbox":
            put(bell(hz(root + 12), 2.2), bar, 0, .20, -.2)
            for b, j in ((1, 1), (2, 2)):
                put(bell(hz(notes[j] + 12), 1.6), bar, b, .13, -.3)
            for _, b, m, d in tune:
                put(bell(hz(m), 2.2), bar, b, .24, .2)
        else:
            nxt = chords[(bar + 1) % 8][0]
            for b, m in enumerate((root, notes[1], notes[2], nxt + (1 if nxt <= root else -1))):
                put(bass(hz(m - (12 if m > 50 else 0)), beat * .95), bar, b, .38)
            for b in (1, 3):
                put(snap, bar, b, .16, .3)
            put(noise(.05, 70, 6000, 15000, 3), bar, 1.5, .06, -.4)
            put(noise(.05, 70, 6000, 15000, 3), bar, 3.5, .06, -.4)
            if bar % 2:
                for j in range(3):
                    put(vibes(hz(notes[j] + 12), .8), bar, 1.5, .08, -.3)
            for _, b, m, d in tune:
                put(vibes(hz(m)), bar, b, .20, .15)
    # 짧은 울림
    x = buf.copy()
    for d, g in ((.031, .20), (.053, .15), (.089, .10), (.137, .07)):
        i = int(d * SR)
        x[:, i:] += buf[::-1, :-i] * g
    x = x[:, :n]
    t = np.arange(n) / SR
    x *= np.minimum(1, np.minimum(t / .05, (dur - t) / 1.5))
    return (x / np.sqrt((x ** 2).mean()) * .1).astype(np.float32)


def main():
    from .common import ROOT, load
    from .voice import cached
    s = load("scenes.json")[2]
    lead = 10.0
    dur = lead + s["duration_sec"] + 2
    n = int(dur * SR)
    v, duck = np.zeros(n, np.float32), np.ones(n)
    for ln in s["lines"]:
        x = cached(ln["text"])
        i = int((lead + ln["at"]) * SR)
        v[i:i + len(x)] += x
        duck[i - SR // 5:i + len(x) + SR // 3] = .42
    duck = np.convolve(duck[::64], np.ones(150) / 150, "same")
    duck = np.interp(np.arange(n), np.arange(len(duck)) * 64, duck)
    v *= .13 / np.sqrt((v[np.abs(v) > .01] ** 2).mean())
    (ROOT / "samples").mkdir(exist_ok=True)
    for i, (k, st) in enumerate(STYLES.items(), 1):
        x = np.clip(compose(k, dur) * .62 * duck + v, -1, 1)
        out = ROOT / "samples" / f"{i}_{k}.mp3"
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(SR), "-ac", "2", "-i", "-", "-af", "loudnorm=I=-16:TP=-1.5:LRA=11",
                        "-ar", "44100", "-b:a", "160k", str(out)], input=x.T.astype(np.float32).tobytes(), check=True)
        print(out.name, st[0])


if __name__ == "__main__":
    main()
