"""긴 영상(1920x1080) 편집기: 대본 -> 음성 -> 그림 -> mp4."""
import hashlib
import json
import math
import os
import re
import subprocess
import sys
import tempfile
import wave
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path

import numpy as np
import skia

import bilingual
from shorts_factory import music, tts
from shorts_factory.render import FONTS, wrap

from . import maps, people, sets
from .ink import H, INK, W, Pen, clamp, curve, ease, fill, lerp, oval, paper, path, rgb, stroke

FPS = 24
CFG = {"voice": "ko-KR-Chirp3-HD-Charon", "elevenlabs_model": "eleven_multilingual_v2", "speaking_rate": .97, "chars_per_second": 6.2}
GAP, LEAD, TAIL, XF = .38, .55, .75, .45      # 문장 사이, 장면 앞뒤 여백, 전환
VOICE = Path(__file__).parent / "voice"
SS = 1.2                                       # 배경은 크게 그려 두고 확대해도 흐려지지 않게


@lru_cache(None)
def font(size, bold=True):
    f = skia.Font(skia.Typeface.MakeFromFile(str(FONTS / ("GowunBatang-Bold.ttf" if bold else "GowunDodum.ttf"))), size)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    f.setSubpixel(True)
    return f


# ---- 음성
def load_voice(p):
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(p), "-f", "f32le", "-ac", "1", "-ar", str(tts.SR), "-"], stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.float32)


def cached(story, text):
    for p in (VOICE / story).glob(hashlib.sha256(text.encode()).hexdigest()[:16] + ".mp3"):
        return p


def make_voices(story, lines):
    """문장마다 mp3 로 저장한다. 이미 있으면 다시 만들지 않는다."""
    out = VOICE / story
    out.mkdir(parents=True, exist_ok=True)
    keep = set()
    for text in lines:
        p = out / (hashlib.sha256(text.encode()).hexdigest()[:16] + ".mp3")
        keep.add(p.name)
        if p.exists():
            continue
        v = tts.synthesize(text, CFG)
        if v is None:
            raise SystemExit("목소리 설정이 없습니다")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(tts.SR), "-ac", "1", "-i", "-", "-b:a", "80k", str(p)],
                       input=v.astype(np.float32).tobytes(), check=True)
    for p in out.glob("*.mp3"):
        if p.name not in keep:
            p.unlink()


def chapters(story, field="chapter"):
    """YouTube 설명란에 넣는 장별 시각."""
    return "\n".join(f"{int(s['start']) // 60}:{int(s['start']) % 60:02d} {s[field]}" for s in timeline(story)[0] if s.get(field))


LEAST, MAX_REST = 630, .5               # 이보다 짧으면(초) 문장 사이를 고르게 더 쉰다. 문장마다 최대 0.5초


def timeline(story, dub=False):
    """장면마다 시작, 길이, 문장별 (시작, 길이)를 정한다. 두 언어면 긴 쪽에 맞춘다. dub: 한국어 더빙의 음성을 돌려준다."""
    heard = {}

    def hear(text):
        if text not in heard:
            p = cached(story.NAME, text)
            v = load_voice(p) if p else None
            heard[text] = v, len(v) / tts.SR if v is not None else tts.estimate(text, CFG)
        return heard[text]

    out = _lay(story, dub, hear, 0.0)
    n = sum(len(s["marks"]) for s in out[0])
    if n and out[2] < LEAST and any(s.get("ko") for s in story.SHOTS):
        out = _lay(story, dub, hear, min(MAX_REST, (LEAST - out[2]) / n))
    return out


def _lay(story, dub, hear, rest):
    t, shots, voices = 0.0, [], []
    for sh in story.SHOTS:
        s = dict(sh)
        u, marks = s.get("lead", LEAD), []
        for i, text in enumerate(s.get("say", [])):
            v, d = hear(text)
            if s.get("ko"):
                k, e = hear(s["ko"][i])
                d = bilingual.slot(d, e)
                if dub:
                    v = bilingual.squeeze(k, tts.SR, d) if k is not None else None
            if v is not None:
                voices.append((t + u, v))
            marks.append((u, d))
            u += d + GAP + rest
        s.update(start=t, marks=marks, dur=max(u - (GAP if marks else 0) + s.get("tail", TAIL), s.get("min", 0)))
        t += s["dur"]
        shots.append(s)
    return shots, voices, t


# ---- 그림
@lru_cache(12)
def background(name, layer=0):
    s = skia.Surface(int((W + 200) * SS), int((H + 120) * SS))
    c = s.getCanvas()
    c.clear(0)
    c.scale(SS, SS)
    c.translate(100, 60)
    p = Pen(c, sum(name.encode()) + layer * 5)
    if layer:
        sets.FRONT[name](p)
    elif name in maps.VIEWS:
        maps.paint(p, name)
    else:
        sets.SETS[name](p)
    return s.makeImageSnapshot()


def at(sh, i):
    """i 번째 문장이 시작하는 시각. 소수면 그 문장 안의 위치. 음수면 장면 시작."""
    if i < 0 or not sh["marks"]:
        return 0.0
    n = min(int(i), len(sh["marks"]) - 1)
    a, d = sh["marks"][n]
    return a + d * (i - int(i))


def speaking(sh, t, lines):
    return any(a <= t < a + d for j, (a, d) in enumerate(sh["marks"]) if lines is True or j in lines)


def actor(c, sh, a, t):
    """a: who,x,y,s,face,arms,legs,mood,talk,acts[(문장, {바꿀 값})],to(x),prop"""
    st = {k: a.get(k, d) for k, d in (("arms", "down"), ("legs", "stand"), ("mood", "calm"), ("face", 1), ("look", (0, 0)), ("tilt", 0), ("prop", None), ("lean", 0))}
    a0, a1, k = st["arms"], None, 0
    for i, ch in a.get("acts", []):
        u = t - at(sh, i)
        if u < 0:
            break
        if "arms" in ch and ch["arms"] != st["arms"]:
            a0, a1, k = st["arms"], ch["arms"], clamp(u / .38)
        if "tilt" in ch:
            ch = dict(ch, tilt=lerp(st["tilt"], ch["tilt"], ease(u / .4)))
        st.update(ch)
    x, y = a["x"], a["y"]
    if "to" in a:
        t0, t1 = at(sh, a.get("from", -1)), at(sh, a["till"]) if "till" in a else sh["dur"]
        q = clamp((t - t0) / max(.1, t1 - t0))
        x = lerp(x, a["to"], q)
        if q >= 1 or t < t0:
            st["legs"] = a.get("then", "stand")
    if a.get("crowd"):
        return people.crowd(c, a["who"], x, y, a.get("s", 1), t, st["face"], st["arms"], st["legs"], st["mood"], a.get("seed", 0), a.get("speed", 1), a.get("gun", False))
    people.person(c, a["who"], x, y, a.get("s", 1.35), st["face"], t, a0, st["legs"], st["mood"], speaking(sh, t, a.get("talk", ())), st["tilt"],
                  st["look"], a.get("seed", 0), a.get("speed", 1), a1, k, getattr(people, st["prop"]) if st["prop"] else None, lean=st["lean"])


def plate(c, text, sub, k):
    """왼쪽 위 장소와 날짜."""
    if k <= 0:
        return
    f, g = font(46), font(32, False)
    w = max(f.measureText(text), g.measureText(sub) if sub else 0) + 64
    h = 122 if sub else 78
    x = lerp(-w - 40, 70, ease(k))
    p = Pen(c, 21)
    p.shape([(x, 60), (x + w, 56), (x + w - 6, 60 + h), (x + 4, 62 + h)], "#f3e8cb", 4, dx=7, dy=6)
    c.drawString(text, x + 32, 118, f, fill(INK))
    if sub:
        c.drawString(sub, x + 32, 162, g, fill("#8a4a3a"))


def big(c, text, sub, k, x=W / 2, y=360, size=150, col="#b8453a"):
    if k <= 0:
        return
    k = ease(k)
    size = fitted(text, size, 1500)
    f, g = font(size), font(fitted(sub, max(int(size * .32), 26), 1300, False), False)
    w, w2 = f.measureText(text), g.measureText(sub)
    m = max(w, w2) / 2 + 60
    x = min(max(x, m + 40), W - m - 40)          # 글자판이 화면 밖으로 나가지 않게
    c.save()
    c.translate(x, y)
    c.scale(.8 + .2 * k, .8 + .2 * k)
    p = Pen(c, 17)
    if k > .5:
        p.shape([(-m, -size * .95), (m + 8, -size * 1.0), (m, size * .84), (-m - 6, size * .80)], "#f3e8cb", 5, dx=9, dy=8)
    c.drawString(text, -w / 2, size * .12, f, fill(col, k))
    c.drawString(sub, -w2 / 2, size * .6, g, fill(INK, k))
    c.restore()


def card(c, sh, t):
    """장 제목 화면."""
    c.drawRect(skia.Rect(-110, -70, W + 110, H + 70), fill(sh.get("bgcol", "#8a3b34")))
    p = Pen(c, 40 + int(t * 6) % 3)
    p.dry(-60, 0, W + 60, H, "#a8534a" if "bgcol" not in sh else "#ffffff", 26, .22, 50)
    p.shape([(330, 300), (1590, 285), (1575, 800), (345, 790)], "#f3e8cb", 6, dx=14, dy=12)
    k = ease(t / .7)
    f, g = font(fitted(sh["title"], sh.get("size", 104), 1130)), font(fitted(sh.get("sub", ""), 48, 1130, False), False)
    for txt, y, ff, col in ((sh["no"], 420, g, "#8a4a3a"), (sh["title"], 580, f, INK), (sh.get("sub", ""), 700, g, "#5d5148")):
        c.drawString(txt, W / 2 - ff.measureText(txt) / 2, y + (1 - k) * 20, ff, fill(col, k))


def quote(c, sh, t):
    q = sh["quote"]
    k = ease((t - at(sh, q.get("at", 0))) / .8)
    if k <= 0:
        return
    p = Pen(c, 9)
    x0, y0, x1, y1 = q.get("box", (560, 120, 1640, 620))
    p.shape([(x0, y0), (x1, y0 - 8), (x1 - 8, y1), (x0 + 8, y1 + 6)], "#f8f0da", 5, dx=10, dy=9)
    size = q.get("size", 66)
    while True:                                 # 글이 길면 상자 안에 들어올 때까지 줄인다
        f, g = font(size), font(fitted(q["src"], 38, x1 - x0 - 80, False), False)
        lines = wrap(q["text"], f, x1 - x0 - 140)
        lh = min(96, size * 1.5)
        if len(lines) * lh <= y1 - y0 - 130 or size <= 34:
            break
        size -= 4
    cy = (y0 + y1) / 2 - 18 - (len(lines) - 1) * lh / 2
    for i, l in enumerate(lines):
        s = " ".join(l)
        c.drawString(s, (x0 + x1) / 2 - f.measureText(s) / 2, cy + i * lh, f, fill(INK, k))
    s = q["src"]
    c.drawString(s, (x0 + x1) / 2 - g.measureText(s) / 2, y1 - 52, g, fill("#8a4a3a", k))


def split(text):
    """자막 한 화면(두 줄 이내)으로 나눈다."""
    out = []
    for s in re.split(r"(?<=[.?!…])\s+", text):
        w = s.split()
        while w:
            n, size = 0, 0
            while n < len(w) and size + len(w[n]) + 1 <= 56:
                size += len(w[n]) + 1
                n += 1
            if n < len(w):                    # 되도록 쉼표에서 끊고, 끝에 한두 어절만 남기지 않는다
                cut = [i + 1 for i in range(max(1, n // 2), n) if w[i].endswith(",")]
                n = cut[-1] if cut else max(n // 2 + 1, n - 3) if len(w) - n < 3 else n
            out.append(" ".join(w[:n]))
            w = w[n:]
    return out


@lru_cache(None)
def _lines(part):
    f = font(50)
    return tuple(" ".join(x) for x in wrap(part, f, 1380))


def subtitle(c, sh, t):
    for text, (a, d) in zip(sh.get("say", []), sh["marks"]):
        if a - .05 <= t < a + d + GAP * .8:
            parts = split(text)
            tot = sum(map(len, parts))
            u = a
            for i, part in enumerate(parts):
                e = u + d * len(part) / tot
                if t < e or i == len(parts) - 1:
                    f, ls = font(50), _lines(part)
                    for j, s in enumerate(ls):
                        x, y = W / 2 - f.measureText(s) / 2, 1012 - (len(ls) - 1 - j) * 66
                        c.drawString(s, x, y, f, stroke("#1d1714", 13, .92))
                        c.drawString(s, x, y, f, fill("#fffaf0"))
                    return
                u = e


def map_marks(c, sh, t):
    view = sh["bg"]
    for r in sh.get("routes", []):
        t0, t1 = at(sh, r["at"]), at(sh, r.get("till", r["at"] + .95))
        maps.route(c, view, r["pts"], (t - t0) / max(.3, t1 - t0), r.get("w", 8), r.get("w", 8), r.get("col", "#b8453a"), r.get("dash", False))
    for m in sh.get("pins", []):
        x, y = maps.project(view, *m["ll"])
        maps.marker(c, float(x), float(y), m["name"], (t - at(sh, m.get("at", -1))) / .4, font, m.get("big", False), m.get("side", 1))
    for g in sh.get("flags", []):
        k = ease((t - at(sh, g.get("at", -1))) / .5)
        if k > 0:
            x, y = maps.project(view, *g["ll"])
            maps.flag(c, g["kind"], float(x), float(y) - 40 * (1 - k), g.get("w", 110) * k, t)
    for g in sh.get("words", []):
        k = ease((t - at(sh, g.get("at", -1))) / .5)
        if k > 0:
            x, y = maps.project(view, *g["ll"])
            f = font(g.get("size", 46))
            c.drawString(g["text"], float(x) - f.measureText(g["text"]) / 2, float(y), f, stroke("#f6eed8", 9, .8 * k))
            c.drawString(g["text"], float(x) - f.measureText(g["text"]) / 2, float(y), f, fill(g.get("col", INK), k))


def shot(c, sh, t):
    if sh["bg"] == "card":
        return card(c, sh, t)
    x0, y0, z0, x1, y1, z1 = sh.get("cam", (960, 560, 1.0, 960, 560, 1.06))
    k = ease(t / sh["dur"]) * .5 + clamp(t / sh["dur"]) * .5
    z, cx, cy = lerp(z0, z1, k), lerp(x0, x1, k), lerp(y0, y1, k)
    # 화면이 그림 밖으로 나가지 않게
    cx, cy = clamp(cx, W / 2 / z - 96, W + 96 - W / 2 / z), clamp(cy, H / 2 / z - 56, H + 56 - H / 2 / z)
    c.save()
    c.translate(W / 2, H / 2)
    c.scale(z, z)
    c.translate(-cx, -cy)
    lay = lambda n: c.drawImageRect(background(sh["bg"], n), skia.Rect(-100, -60, W + 100, H + 60), skia.SamplingOptions(skia.FilterMode.kLinear), skia.Paint())
    fx = lambda when: [sets.FX[f[0]](c, t, sh["dur"], **(f[1] if len(f) > 1 else {})) for f in sh.get("fx", []) if (f[2] if len(f) > 2 else "back" if f[0] in ("waves", "birds") else "front") == when]
    lay(0)
    fx("back")
    if sh["bg"] in maps.VIEWS:
        map_marks(c, sh, t)
    for g in sh.get("waving", []):
        maps.flag(c, g[0], g[1], g[2], g[3], t)
    late = [a for a in sh.get("cast", []) if a.get("front")]
    for a in sh.get("cast", []):
        if not a.get("front"):
            actor(c, sh, a, t)
    if sh["bg"] in sets.FRONT and not sh.get("notable"):
        lay(1)
    for a in late:
        actor(c, sh, a, t)
    fx("front")
    c.restore()
    if "quote" in sh:
        quote(c, sh, t)
    if "plate" in sh:
        pl = sh["plate"]
        plate(c, pl[0], pl[1], min((t - .4) / .5, (6.5 - t) / .4))
    for b in sh.get("big", []):
        u, v = at(sh, b["at"]), at(sh, b["till"]) if "till" in b else sh["dur"] + 9
        big(c, b["text"], b["sub"], min((t - u) / .35, (v - t) / .3), b.get("x", W / 2), b.get("y", 330), b.get("size", 150), b.get("col", "#b8453a"))


def frame(c, shots, t):
    i = max(j for j, s in enumerate(shots) if s["start"] <= t + 1e-6)
    s, u = shots[i], t - shots[i]["start"]
    c.clear(skia.ColorBLACK)
    if i and u < XF:
        p = shots[i - 1]
        shot(c, p, p["dur"] + u)
        c.saveLayerAlpha(None, int(255 * ease(u / XF)))
        shot(c, s, u)
        c.restore()
    else:
        shot(c, s, u)
    c.drawImage(paper(), 0, 0, skia.SamplingOptions(), skia.Paint(BlendMode=skia.BlendMode.kMultiply))
    p = skia.Paint(Dither=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), 1200, [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 0), skia.Color(30, 16, 6, 95)], [0, .62, 1]))
    c.drawPaint(p)
    if "ko" not in s:                      # 영어 영상은 자막을 새기지 않고, YouTube 자막(영어, 한국어)으로 고르게 한다
        subtitle(c, s, u)
    total = shots[-1]["start"] + shots[-1]["dur"]
    dark = max(1 - t / .6, (t - total + 1.2) / 1.1, 0)
    if dark > 0:
        c.drawRect(skia.Rect(0, 0, W, H), fill("#000000", clamp(dark)))


def _segment(job):
    shots, lo, hi, out = job
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-",
                           "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "veryfast", "-crf", "23", "-tune", "animation",
                           "-threads", "1", "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(out)], stdin=subprocess.PIPE)
    for n in range(lo, hi):
        frame(c, shots, n / FPS)
        ff.stdin.write(surf.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    ff.stdin.close()
    if ff.wait():
        raise RuntimeError("ffmpeg 인코딩 실패")
    return out


def score(shots, total, seed):
    """장면마다 정한 분위기로 음악을 잇는다."""
    spans = []
    for s in shots:
        m = s.get("mood")
        if m and (not spans or spans[-1][0] != m):
            spans.append([m, s["start"]])
    if not spans or spans[0][1] > 0:
        spans.insert(0, ["night", 0.0])
    bed = np.zeros(int(total * tts.SR) + 1, np.float32)
    for i, (m, a) in enumerate(spans):
        b = spans[i + 1][1] + 1.6 if i + 1 < len(spans) else total
        x = music.compose(min(b, total) - a, m, seed + i)
        n = int(a * tts.SR)
        bed[n:n + len(x)] += x[:len(bed) - n]
    return bed


def mix_audio(p, shots, voices, total, seed, bed=None):
    """bed: 배경음악. 없으면 장면 분위기에 맞춘 이 채널의 음악."""
    bed = score(shots, total, seed) * .32 if bed is None else bed
    voice, gate = np.zeros(len(bed), np.float32), np.zeros(len(bed), np.float32)
    if voices:
        ref = np.median([np.sqrt((v[np.abs(v) > .01] ** 2).mean()) for _, v in voices])
        for a, v in voices:
            g = ref / np.sqrt((v[np.abs(v) > .01] ** 2).mean())
            i = int(a * tts.SR)
            v = v[:len(voice) - i]
            voice[i:i + len(v)] += v * g
            gate[max(0, i - 6000):i + len(v) + 14000] = 1
        voice *= .82 / np.abs(voice).max()
        k = 220
        sm = np.convolve(gate[::64], np.ones(k) / k, "same")
        bed = bed * (1 - .70 * np.interp(np.arange(len(bed)), np.arange(len(sm)) * 64, sm))
    x = np.clip(bed + voice, -1, 1)
    with wave.open(str(p), "wb") as w:
        w.setparams((1, 2, tts.SR, 0, "NONE", ""))
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def rows(shots, field):
    return [(s["start"] + a, d, x) for s in shots for (a, d), x in zip(s["marks"], s.get(field, []))]


def extras(story, stem, shots, total):
    """한국어 더빙 파일과 두 언어 자막."""
    bilingual.write_srt(stem, rows(shots, "say"), rows(shots, "ko"))
    voices = timeline(story, dub=True)[1]
    if voices:
        with tempfile.TemporaryDirectory() as d:
            mix_audio(Path(d) / "a.wav", shots, voices, total, sum(story.NAME.encode()))
            bilingual.encode_dub(Path(d) / "a.wav", f"{stem}-korean-dub.mp3", -15)


def fitted(text, size, width, bold=True):
    """폭에 들어오는 글자 크기."""
    while size > 24 and max(font(size, bold).measureText(x) for x in text.split("\n")) > width:
        size -= 2
    return size


def render(story, out, a=0.0, b=None):
    shots, voices, total = timeline(story)
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    lo, hi = int(a * FPS), int(min(b or total, total) * FPS)
    workers = os.cpu_count() or 2
    n = max(workers, (hi - lo) // (FPS * 20))
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        cuts = [lo + round((hi - lo) * i / n) for i in range(n + 1)]
        with ProcessPoolExecutor(workers) as ex:
            segs = list(ex.map(_segment, [(shots, p, q, d / f"{i:03d}.mp4") for i, (p, q) in enumerate(zip(cuts, cuts[1:]))]))
        (d / "l.txt").write_text("".join(f"file '{p}'\n" for p in segs))
        mix_audio(d / "a.wav", shots, voices, total, sum(story.NAME.encode()) if story.NAME != "napoleon" else 7)
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(d / "l.txt"), "-ss", str(lo / FPS), "-i", str(d / "a.wav"),
                        "-c:v", "copy", "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "160k",
                        "-movflags", "+faststart", "-shortest", str(out)], check=True)
    if any("ko" in s for s in shots):
        extras(story, out.with_suffix(""), shots, total)
    return {"duration": round(total, 1), "voices": len(voices), "lines": sum(len(s.get("say", [])) for s in shots)}
