"""python -m mystery.make <이야기> [join | stills <장면,...> <그림 파일>]   다큐멘터리 영상 만들기 (음성은 mystery/voice 에 있어야 한다)"""
import importlib
import re
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

from . import voice
from .film import *

OUT = Path("out/mystery")
LEAD, GAP, TAIL, HUSH = .7, .42, .8, .75            # HUSH: 핵심 사실 앞의 침묵


def art_of(sid):
    """그림 모듈. 다른 언어판은 원래 그림에 화면 글자만 바꿔 쓴다"""
    story = importlib.import_module(f"mystery.stories.{sid}")
    LANG.clear()
    if getattr(story, "LANG", "ko") != "ko": LANG.update(text=story.TEXT, rules=story.RULES)
    return importlib.import_module(f"mystery.stories.{getattr(story, 'ART', sid)}_art")


class Lines:
    """문장 시각. s(i) 지난 초, q(i, d) 진행(0~1), d(i) 길이"""
    def __init__(self, sc, t):
        self.at, self.dur, self.t = sc["at"], sc["dur"], t
        self.i = max(0, sum(a <= t + 1e-6 for a in self.at) - 1)

    def s(self, i): return self.t - self.at[i]
    def d(self, i): return (self.at[i + 1] if i + 1 < len(self.at) else self.at[i] + self.dur[i] + .5) - self.at[i]
    def q(self, i, d=1.0): return clamp(self.s(i) / d)


def seconds(text, sid):
    p = voice.path(text, sid)
    return len(voice.read(p)) / voice.tts.SR if p.exists() else len(re.sub(r"\W", "", text)) / (5.6 if re.search("[가-힣]", text) else 13) + .4


def plan(sid, track=None):
    """장면과 문장 시각. 더빙(DUB)이 있으면 문장마다 두 언어 중 긴 쪽에 맞춰, 한 화면에 어느 음성을 얹어도 맞게 한다.
    track 을 주면 같은 시각에 그 언어의 문장을 넣어 돌려준다."""
    dub = getattr(voice.story(sid), "DUB", None)
    other = dict(voice.script(dub)) if dub else {}
    out, t0, src, hold = [], 0, voice.script(sid), getattr(voice.story(sid), "HOLD", {})
    for name, lines in src:
        t, at, dur = LEAD if name != "title" else 1.4, [], []
        for i, x in enumerate(lines):
            if x.startswith("*"): t += HUSH
            n = seconds(x, sid); m = seconds(other[name][i], dub) if dub else 0; at.append(t); dur.append(m if track == dub and dub else n); t += max(n, m) + GAP + (.7 if x.startswith("*") else 0) + hold.get((name, i), 0)
        n = math.ceil((t - GAP + (TAIL if name not in ("title", src[-1][0]) else 2.6)) * FPS)
        out.append({"name": name, "lines": other[name] if track == dub and dub else lines, "at": at, "dur": dur, "start": t0, "len": n / FPS}); t0 += n / FPS
    return out


def srt(scs):
    f = lambda t: "%02d:%02d:%02d,%03d" % (t // 3600, t // 60 % 60, t % 60, t * 1000 % 1000)
    rows = [(s["start"] + a, s["start"] + a + d + .25, x.lstrip("*")) for s in scs for x, a, d in zip(s["lines"], s["at"], s["dur"])]
    return "".join(f"{i}\n{f(a)} --> {f(b)}\n{x}\n\n" for i, (a, b, x) in enumerate(rows, 1))


def subtitle(c, sc, L):
    x, s = sc["lines"][L.i], L.s(L.i)
    if not 0 <= s <= L.dur[L.i] + .3: return
    key = x.startswith("*"); x = x.lstrip("*")
    a = min(1, s / .2) * min(1, (L.dur[L.i] + .3 - s) / .2)
    text(c, x, W / 2, H - 46, 47 if font(47).measureText(x) < W - 240 else 41, "#ff9a86" if key else BONE, a, "c", 5)


def shock(sc, L):
    """핵심 사실이 나올 때의 세기: 앞의 침묵에서 차오르고, 말할 때 크게 울린 뒤 가라앉는다"""
    v = 0
    for i, x in enumerate(sc["lines"]):
        if x.startswith("*"):
            s = L.s(i); v = max(v, ease((s + HUSH) / HUSH) * .5 if s < 0 else math.exp(-s / 2.6))
    return v


def frame(art, sc, t, first=False, last=False, subs=True):
    s = skia.Surface(W, H); c = s.getCanvas(); L = Lines(sc, t); k = shock(sc, L)
    c.clear(0xFF000000); c.save()
    if k > .5:                                      # 심장 박동처럼 밀려드는 화면
        z = 1 + .022 * (k - .5) * 2 * abs(sin(t * 5.2)); c.translate(W / 2, H / 2); c.scale(z, z); c.translate(-W / 2, -H / 2)
    art.SCENES[sc["name"]](c, t, L); c.restore()
    e = sc["len"] - t
    dark = max(1 - t / (.9 if first else .45), 1 - e / (2.0 if last else .45), 0)
    finish(c, sc["start"] + t, clamp(dark), clamp(k * 1.1) if k > .02 else 0)
    if sc["name"] != "title":
        rect(c, 0, 0, W, BAR, "#000000"); rect(c, 0, H - BAR, W, BAR, "#000000")
        if subs: subtitle(c, sc, L)
    return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)


def render(a):
    sid, k, f0, f1 = a
    scs = plan(sid); sc = scs[k]; art = art_of(sid)
    o = OUT / f"{sid}_{k:02d}_{f0:05d}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{W}x{H}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-threads", "1", str(o)], stdin=subprocess.PIPE)
    for f in range(f0, f1): p.stdin.write(frame(art, sc, f / FPS, k == 0, k == len(scs) - 1, not hasattr(voice.story(sid), "DUB")).tobytes())
    p.stdin.close()
    if p.wait(): raise RuntimeError(sc["name"])


def still(a):
    sid, k, t = a
    im = skia.Image.fromarray(frame(art_of(sid), plan(sid)[k], t), colorType=skia.kRGBA_8888_ColorType)
    s = skia.Surface(640, 360); s.getCanvas().drawImageRect(im, skia.Rect(0, 0, W, H), skia.Rect(0, 0, 640, 360), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)); return s.makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType)


def stills(sid, names, out):
    jobs, rows = [], []
    for k, sc in enumerate(plan(sid)):
        if sc["name"] in names:
            ts = [a + d * .85 for a, d in zip(sc["at"], sc["dur"])]; rows.append(len(ts)); jobs += [(sid, k, t) for t in ts]
    with ProcessPoolExecutor(4) as ex: ims = list(ex.map(still, jobs))
    n = 4; m = sum(-(-r // n) for r in rows); s = np.zeros((m * 360, n * 640, 4), np.uint8); y = i = 0
    for r in rows:
        for j in range(r): s[(y + j // n) * 360:(y + j // n + 1) * 360, j % n * 640:(j % n + 1) * 640] = ims[i]; i += 1
        y += -(-r // n)
    skia.Image.fromarray(s, colorType=skia.kRGBA_8888_ColorType).save(out, skia.kPNG)


def main(sid, join=False):
    from . import music
    OUT.mkdir(parents=True, exist_ok=True)
    scs = plan(sid); total = sum(s["len"] for s in scs); jobs = []
    if miss := [x for s in scs for x in s["lines"] if not voice.path(x, sid).exists()]: raise SystemExit(f"음성 없음: {miss}")
    for k, s in enumerate(scs):
        n = round(s["len"] * FPS); jobs += [(sid, k, f, min(n, f + 240)) for f in range(0, n, 240)]
    print(music.mix(sid, scs, total, str(OUT / f"{sid}.wav")), flush=True)      # 소리부터 만들어 잘못이 있으면 일찍 드러나게 한다
    names = [f"{sid}_{k:02d}_{a:05d}.mp4" for _, k, a, _ in jobs]
    if not join:                                                               # join: 이미 만든 화면에 소리만 다시 붙인다
        with ProcessPoolExecutor(4) as ex: list(ex.map(render, jobs))
    (OUT / f"{sid}.txt").write_text("".join(f"file '{n}'\n" for n in names))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", str(OUT / f"{sid}.txt"), "-i", str(OUT / f"{sid}.wav"), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-15:TP=-1.5:LRA=14", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(OUT / f"{sid}.mp4")], check=True)
    if dub := getattr(voice.story(sid), "DUB", None):                            # 유튜브에서 고르는 음성과 자막은 따로 만든다
        ko = plan(sid, dub); wav, mp3 = OUT / f"{sid}-dub.wav", OUT / f"{sid}-dub.mp3"
        print(music.mix(dub, ko, total, str(wav)))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(wav), "-af", "loudnorm=I=-15:TP=-1.5:LRA=14", "-ar", "48000", "-c:a", "libmp3lame", "-b:a", "192k", str(mp3)], check=True)
        (OUT / f"{sid}.srt").write_text(srt(scs), "utf-8"); (OUT / f"{sid}-dub.srt").write_text(srt(ko), "utf-8")
    print(f"{total:.1f}초", OUT / f"{sid}.mp4")


def thumb(sid):
    s = skia.Surface(W, H); c = s.getCanvas(); art_of(sid).thumb(c); finish(c, 3)
    o = skia.Surface(1280, 720); o.getCanvas().drawImageRect(s.makeImageSnapshot(), skia.Rect(0, 0, W, H), skia.Rect(0, 0, 1280, 720), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    OUT.mkdir(parents=True, exist_ok=True); o.makeImageSnapshot().save(str(OUT / f"{sid}-thumb.jpg"), skia.kJPEG)


if __name__ == "__main__":
    stills(sys.argv[1], sys.argv[3].split(","), sys.argv[4]) if len(sys.argv) > 3 else (thumb(sys.argv[1]), main(sys.argv[1], sys.argv[2:] == ["join"]))
