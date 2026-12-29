"""대본 -> 1080x1920 mp4."""
import importlib
import re
import subprocess
import tempfile
from concurrent.futures import ProcessPoolExecutor
from dataclasses import dataclass
from functools import lru_cache
from pathlib import Path
import os

import numpy as np
import skia

import bilingual

from . import english, music, tts
from .scenes import H, SCENES, W, clamp, ease, fill, lerp, stroke

FONTS = Path(__file__).parent / "assets" / "fonts"
TITLE_CENTER, CAP_CENTER, CAP_WIDTH = 262, 590, 900   # 쇼츠 UI 와 겹치지 않는 위쪽 영역
GOLD = "#ffd84d"


@dataclass
class Shot:
    scene: str
    role: str
    text: str
    start: float
    dur: float
    speech: float
    source: str = ""
    custom: str = ""                # "s005:0" 이면 custom/s005.py 의 첫 장면


def custom_scenes(script_id):
    """이 대본만을 위해 그린 장면들. 없으면 None (공용 장면을 쓴다)."""
    name = "s" + script_id.split("-")[0]
    if (Path(__file__).parent / "custom" / f"{name}.py").exists():
        return name, importlib.import_module(f".custom.{name}", __package__).SCENES


def painter(shot):
    if not shot.custom:
        return SCENES[shot.scene]
    name, i = shot.custom.split(":")
    return importlib.import_module(f".custom.{name}", __package__).SCENES[int(i)]


@lru_cache(None)
def font(name, size):
    face = skia.Typeface.MakeFromFile(str(FONTS / name))
    if face is None:
        raise RuntimeError(f"폰트를 찾을 수 없음: {name}")
    f = skia.Font(face, size)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    f.setSubpixel(True)
    return f


def chunks(text):
    """자막을 문장 단위 화면으로 나눈다."""
    return [s.strip() for s in re.split(r"(?<=[.?!…])\s+", text) if s.strip()]


def wrap(text, f, width):
    """어절 단위 줄바꿈. 가장 긴 줄이 최소가 되게 균형을 맞춘다."""
    words = text.split()
    size = lambda a, b: f.measureText(" ".join(words[a:b]))
    n = len(words)
    for lines in range(1, n + 1):
        @lru_cache(None)
        def best(i, k):
            if k == 1:
                return size(i, n), (n,)
            return min((max(size(i, j), best(j, k - 1)[0]), (j,) + best(j, k - 1)[1])
                       for j in range(i + 1, n - k + 2))
        w, cuts = best(0, lines)
        if w <= width:
            return [words[a:b] for a, b in zip((0,) + cuts, cuts)]
    raise ValueError(f"한 어절이 화면보다 깁니다: {text}")


def fit(text, quote):
    for size in ((84, 78, 72, 66, 60) if quote else (80, 74, 68, 62, 56)):
        f = font("GowunBatang-Bold.ttf", size)
        try:
            lines = wrap(text, f, CAP_WIDTH)
        except ValueError:
            continue
        if len(lines) <= 4:
            return f, size, lines
    raise ValueError(f"자막이 너무 깁니다: {text}")


def caption(c, shot, t):
    quote = shot.role == "quote"
    marks = iter(re.sub(r"\*([^*]+)\*", lambda m: " ".join(w + "\0" for w in m[1].split()), shot.text).split())
    parts = [shot.text] if quote else chunks(shot.text.replace("*", ""))
    total = sum(map(len, parts))
    at = 0.0
    for i, part in enumerate(parts):
        span = shot.speech * len(part) / total
        end = shot.dur if i == len(parts) - 1 else at + span
        if at <= t < end or (i == len(parts) - 1 and t >= at):
            break
        at += span
    for skip in " ".join(parts[:i]).split():
        next(marks)
    local = t - at
    out = 1.0 if i == len(parts) - 1 else ease((end - t) / .18)
    f, size, lines = fit(part, quote)
    lh = size * 1.42
    y0 = CAP_CENTER - lh * (len(lines) - 1) / 2 + size * .35
    if len(lines) > 3:
        y0 = max(y0, 490)                   # 긴 인용문이 제목에 붙지 않게
    if quote and len(lines) <= 2:         # 세 줄부터는 제목과 겹쳐서 생략
        c.drawString("“", W / 2 - 34, y0 - size * .62, font("GowunBatang-Bold.ttf", 150), fill("#ffd38a", ease(local / .4)))
    seen, chars = 0, len(part)
    for li, words in enumerate(lines):
        x = W / 2 - f.measureText(" ".join(words)) / 2
        for word in words:
            hot = "\0" in next(marks)
            start = seen / chars * span * (.35 if shot.role == "hook" else .82) - (.15 if shot.role == "hook" else 0)
            a = ease((local - start) / .28) * out
            if a > 0:
                y = y0 + li * lh + (1 - a) * 18
                c.drawString(word, x + 2, y + 5, f, fill("#0a0714", .75 * a, blur=9))
                c.drawString(word, x, y, f, stroke("#0a0714", 5, .35 * a))
                c.drawString(word, x, y, f, fill("#ffe7b8" if quote else GOLD if hot else "#ffffff", a))
            x += f.measureText(word + " ")
            seen += len(word) + 1
    if quote and shot.source:
        a = ease((local - span * .55) / .5)
        f2 = font("GowunDodum.ttf", 46)
        w = f2.measureText(shot.source)
        y = y0 + len(lines) * lh + 22
        c.drawLine(W / 2 - 40, y - 52, W / 2 + 40, y - 52, stroke("#ffd38a", 3, a))
        c.drawRoundRect(skia.Rect(W / 2 - w / 2 - 26, y - 36, W / 2 + w / 2 + 26, y + 32), 34, 34, fill("#0a0714", .5 * a))
        c.drawString(shot.source, W / 2 - w / 2, y + 12, f2, fill("#ffffff", .95 * a))


@lru_cache(None)
def _grain():
    n = np.random.default_rng(1).normal(128, 26, (512, 512)).clip(0, 255).astype(np.uint8)
    px = np.dstack([n, n, n, np.full_like(n, 255)])
    return skia.Image.fromarray(px, colorType=skia.kRGBA_8888_ColorType)


def finish(c, frame):
    """위쪽 어둡게(자막 가독성) + 비네트 + 필름 그레인."""
    p = skia.Paint(Dither=True)
    p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, 0), skia.Point(0, 900)],
                                               [skia.Color(10, 7, 24, 175), skia.Color(10, 7, 24, 0)]))
    c.drawRect(skia.Rect(0, 0, W, 900), p)
    p = skia.Paint(Dither=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(W / 2, H / 2), 1180,
                                               [skia.Color(0, 0, 0, 0), skia.Color(0, 0, 0, 0), skia.Color(5, 2, 15, 130)], [0, .6, 1]))
    c.drawPaint(p)
    r = np.random.default_rng(frame // 2)
    m = skia.Matrix.Translate(float(r.integers(512)), float(r.integers(512)))
    p = skia.Paint(BlendMode=skia.BlendMode.kOverlay, Alphaf=.10)
    p.setShader(_grain().makeShader(skia.TileMode.kRepeat, skia.TileMode.kRepeat, skia.SamplingOptions(), m))
    c.drawPaint(p)


def headline(c, title):
    """영상 내내 고정되는 제목. 중간에 들어온 시청자도 주제를 바로 안다."""
    for size in (76, 70, 64, 58, 52):
        f = font("GowunBatang-Bold.ttf", size)
        lines = wrap(title, f, 940)
        if len(lines) <= 2:
            break
    lh = size * 1.32
    for i, words in enumerate(lines):
        s = " ".join(words)
        x, y = W / 2 - f.measureText(s) / 2, TITLE_CENTER + (i - (len(lines) - 1) / 2) * lh + size * .35
        c.drawString(s, x, y + 4, f, fill("#0a0714", .8, blur=10))
        c.drawString(s, x, y, f, stroke(GOLD, 1.6))
        c.drawString(s, x, y, f, fill(GOLD))


def draw(c, shots, title, t, cfg, frame=0):
    xf = cfg["crossfade"]
    cur = max(i for i, s in enumerate(shots) if s.start <= t or i == 0)

    def scene(i, alpha=None):
        s = shots[i]
        lt = t - s.start
        if alpha is not None:
            c.saveLayerAlpha(None, int(255 * alpha))
        c.save()
        z = 1.0 + .05 * clamp(lt / s.dur)      # 느린 줌인
        c.translate(W / 2, H * .7)
        c.scale(z, z)
        c.translate(-W / 2, -H * .7)
        painter(s)(c, lt + .6, s.dur + .6)
        c.restore()
        if alpha is not None:
            c.restore()

    s = shots[cur]
    lt = t - s.start
    if cur and lt < xf:
        scene(cur - 1)
        scene(cur, ease(lt / xf))
    else:
        scene(cur)
    finish(c, frame)
    headline(c, title)
    caption(c, s, lt)
    if cfg.get("handle"):
        f = font("GowunDodum.ttf", 34)
        c.drawString(cfg["handle"], W / 2 - f.measureText(cfg["handle"]) / 2, 130, f, fill("#ffffff", .55))


def _segment(job):
    shots, title, cfg, lo, hi, path = job
    surf = skia.Surface(W, H)
    c = surf.getCanvas()
    ff = subprocess.Popen(
        ["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}",
         "-r", str(cfg["fps"]), "-i", "-", "-vf", "scale=out_color_matrix=bt709:out_range=tv",
         "-c:v", "libx264", "-preset", "fast", "-crf", "21", "-threads", "2",
         "-pix_fmt", "yuv420p", "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709",
         str(path)], stdin=subprocess.PIPE)
    for n in range(lo, hi):
        draw(c, shots, title, n / cfg["fps"], cfg, n)
        ff.stdin.write(surf.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    ff.stdin.close()
    if ff.wait():
        raise RuntimeError("ffmpeg 인코딩 실패")
    return path


def timeline(script, quotes, cfg, korean=None, source=""):
    """대본 -> (장면 목록, 음성 목록, 전체 길이). korean: 문장별 한국어. 주면 긴 쪽에 시간을 맞추고, 더빙 음성을 dub 에 담는다."""
    shots, voices, t = [], [], 0.0
    dub, rows = [], []
    own = custom_scenes(script.id)
    if own and len(own[1]) != len(script.beats):
        raise ValueError(f"{script.id}: 전용 장면 {len(own[1])}개와 문장 {len(script.beats)}개가 다릅니다")
    if not own:
        print(f"::warning::{script.id}: 전용 장면이 없어 공용 배경을 씁니다")
    for b in script.beats:
        v = tts.synthesize(b.plain, cfg)
        speech = len(v) / tts.SR if v is not None else tts.estimate(b.plain, cfg)
        lead = .25 if shots else .1
        if korean:
            ko = korean[len(shots)]
            k = tts.synthesize(ko, cfg)
            speech = bilingual.slot(speech, len(k) / tts.SR if k is not None else tts.estimate(ko, cfg))
            if k is not None:
                dub.append((t + lead, bilingual.squeeze(k, tts.SR, speech)))
            rows.append((t + lead, speech, b.plain, ko))
        dur = lead + speech + cfg["beat_padding"] + (.6 if b.role == "quote" else 0)
        src = (source or quotes[script.quote_id].source) if b.role == "quote" else ""
        shots.append(Shot(b.scene, b.role, b.text, t, dur, speech + lead, src, f"{own[0]}:{len(shots)}" if own else ""))
        if v is not None:
            voices.append((t + lead, v))
        t += dur
    shots[-1].dur += .8
    return (shots, voices, t + .8, dub, rows) if korean else (shots, voices, t + .8)


def render(script, quotes, cfg, out):
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    dub, rows = [], []
    if english.english_file(script.id).exists():
        script, ko, src = english.film(script, quotes)
        shots, voices, total, dub, rows = timeline(script, quotes, cfg, ko, src)
    else:
        shots, voices, total = timeline(script, quotes, cfg)
    if total > 175:
        raise ValueError(f"쇼츠 최대 길이(3분)를 넘습니다: {total:.0f}초")
    frames, workers = round(total * cfg["fps"]), os.cpu_count() or 2
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        cuts = [round(frames * i / workers) for i in range(workers + 1)]
        jobs = [(shots, script.title, cfg, a, b, d / f"{i}.mp4") for i, (a, b) in enumerate(zip(cuts, cuts[1:])) if b > a]
        with ProcessPoolExecutor(workers) as ex:
            segs = list(ex.map(_segment, jobs))
        (d / "list.txt").write_text("".join(f"file '{p}'\n" for p in segs))
        music.mixdown(d / "a.wav", total, script.mood, voices, seed=sum(script.id.encode()))
        subprocess.run(
            ["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(d / "list.txt"),
             "-i", str(d / "a.wav"), "-c:v", "copy", "-af", "loudnorm=I=-14:TP=-1.5:LRA=11", "-ar", "48000",
             "-ac", "2", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "-shortest", str(out)], check=True)
        if rows:
            stem = out.with_suffix("")
            bilingual.write_srt(stem, [(a, n, x) for a, n, x, _ in rows], [(a, n, x) for a, n, _, x in rows])
        if dub:
            music.mixdown(d / "k.wav", total, script.mood, dub, seed=sum(script.id.encode()))
            bilingual.encode_dub(d / "k.wav", f"{stem}-korean-dub.mp3", -14)
    return {"duration": round(total, 1), "narrated": bool(voices), "english": bool(rows)}
