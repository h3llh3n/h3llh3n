"""python -m eng.make <이야기> [stills]   도트 애니메이션 만들기 (음성은 eng/voice 에 있어야 한다)"""
import importlib
import subprocess
import sys
import wave
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path

import numpy as np

from . import doc, music, voice
from .px import *

OUT = Path("out/eng")
LEAD, GAP, TAIL = .55, .32, .6


class Lines:
    """문장 시각. 장면 함수가 q(진행), s(지난 초), d(길이), i(지금 문장) 로 쓴다."""
    def __init__(self, at, dur, t):
        self.at, self.dur, self.t = at, dur, t
        self.i = max(0, sum(a <= t + 1e-6 for a in at) - 1)

    def s(self, i): return self.t - self.at[i]
    def d(self, i): return (self.at[i + 1] if i + 1 < len(self.at) else self.at[i] + self.dur[i] + .3) - self.at[i]
    def q(self, i, d=1.0): return max(0, min(1, self.s(i) / d))


is_bi = lambda story: hasattr(story, "KO")           # 영어가 기본, 한국어는 더빙과 자막
FASTEST = 1.12                                        # 한국어가 영어보다 길 때 빠르게 하는 한도


@lru_cache(None)
def length(p):
    return len(voice.read(p)) / voice.tts.SR


def takes(story, sid, lang):
    """장면마다 [문장, 길이]"""
    return [[(x, length(voice.path(x, sid, lang))) for x in lines] for _, lines in dict(voice.scripts(story))[lang]]


def plan(sid):
    """두 언어 편은 문장마다 긴 쪽에 자리를 맞춰 영어, 더빙, 자막이 같은 그림에 놓이게 한다"""
    story, out, t0 = importlib.import_module(f"eng.stories.{sid}"), [], 0
    main_ = "en" if is_bi(story) else "ko"
    if is_bi(story) and [(n, len(x)) for n, x in story.SCENES] != [(n, len(x)) for n, x in story.KO]:
        raise SystemExit("영어와 한국어 대본의 장면이나 문장 수가 다릅니다")
    A, B = takes(story, sid, main_), takes(story, sid, "ko") if is_bi(story) else None
    for k, (name, lines) in enumerate(story.SCENES):
        t = LEAD if name != "title" else 1.2
        at, dur, say = [], [], {main_: [], "ko": []}
        for j, x in enumerate(lines):
            n = A[k][j][1]; say[main_].append((x, n, 1.0))
            if B:
                y, m = B[k][j]; r = min(FASTEST, max(1, m / n)); say["ko"].append((y, m / r, r)); n = max(n, m / r)
            at.append(t); dur.append(n)
            t += n + GAP
        end = round((t - GAP + (TAIL if name not in ("title", story.SCENES[-1][0]) else 1.6)) * FPS) / FPS
        out.append({"name": name, "lines": lines, "at": at, "dur": dur, "start": t0, "len": end, "say": say})
        t0 += end
    return story, out


def wrap(s, w=372):
    if mask(s, 11, 1).width <= w:
        return [s]
    ws = s.split(" ")
    k = min(range(1, len(ws)), key=lambda k: abs(mask(" ".join(ws[:k]), 11, 1).width - mask(" ".join(ws[k:]), 11, 1).width))
    return [" ".join(ws[:k]), " ".join(ws[k:])]


@lru_cache(None)
def wave_bars(p, n=66):
    """한 문장의 소리 크기를 n 칸으로 (0~1)"""
    x = np.abs(voice.read(p)); r = np.array([np.sqrt((c ** 2).mean()) for c in np.array_split(x, n)])
    return r / max(r.max(), 1e-6)


def box(g, story, sc, L, t):
    """대화창: 조사관 얼굴과 타자기처럼 나오는 자막"""
    s, d = L.s(L.i), L.dur[L.i]
    talk = 0 <= s <= d
    g.rect(0, FLOOR, W, H - FLOOR, INK)
    g.rect(6, FLOOR + 4, W - 12, H - FLOOR - 9, "#131b33", "#4a5f92"); g.rect(8, FLOOR + 6, W - 16, H - FLOOR - 13, None, "#26345c")
    g.rect(12, FLOOR + 9, 42, 40, "#24365e")
    person(g, 13, FLOOR + 9, t, talk)
    g.rect(12, FLOOR + 9, 42, 40, None, "#4a5f92")
    if s < 0:
        return
    if is_bi(story):                                  # 말은 유튜브 자막으로 고른다. 빈 창 대신 어느 언어에나 맞는 말소리 파형을 둔다
        d = sc["say"]["en"][L.i][1]; talk = s <= d
        for k, v in enumerate(wave_bars(voice.path(sc["lines"][L.i], story.ID, "en"))):
            h = 1 + round(14 * v); on = k / 66 <= s / d
            g.rect(66 + k * 6, FLOOR + 29 - h, 3, h * 2, (AMBER if talk and (k + 1) / 66 > s / d else TEAL) if on else "#2c3c68")
        return
    x = sc["lines"][L.i]
    n = int(len(x) * min(1, s / (d * .9)) + 1)
    rows = wrap(x)
    y = FLOOR + (23 if len(rows) == 1 else 14)
    for r in rows:
        g.text(r[:max(0, n)], 66, y, CREAM); n -= len(r) + 1
        y += 18
    if not talk and int(t * 4) % 2:
        g.poly([(456, 256), (464, 256), (460, 260)], AMBER)


FLOOR = 212
is_doc = lambda story: getattr(story, "DOC", False)


def frame(art, story, sc, t, last):
    """도트 편은 480x270, 다큐멘터리 편(DOC)은 1920x1080 배열"""
    L = Lines(sc["at"], sc["dur"], t)
    if is_doc(story):
        return np.asarray(doc.frame(art, story, sc, L, t, sc["start"] == 0, last))
    g = G()
    art.SCENES[sc["name"]](g, t, L)
    if sc["name"] != "title":
        g.text(f"{story.NO:03d}  {story.SUBJECT}", W - 10, 5, GRAY, 9, 1, "r", INK)
        box(g, story, sc, L, t)
    e = sc["len"] - t
    if sc["start"] > 0: g.mosaic = max(g.mosaic, 1 - t / .28)
    if e < .28 and not last: g.mosaic = max(g.mosaic, 1 - e / .28)
    if last and e < 1: g.flash, g.flash_color = 1 - e, INK
    return g.out(t)


def render(a):
    sid, k = a
    story, scs = plan(sid)
    art, sc = importlib.import_module(f"eng.stories.{sid}_art"), scs[k]
    size, enc = (f"{doc.PW}x{doc.PH}", ["libx264", "-pix_fmt", "yuv420p", "-crf", "12"]) if is_doc(story) else (f"{W}x{H}", ["libx264rgb", "-crf", "0"])
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgb24", "-s", size, "-r", str(FPS), "-i", "-", "-c:v", *enc, "-preset", "ultrafast", "-threads", "1", str(OUT / f"{sid}_{k:02d}.mkv")], stdin=subprocess.PIPE)
    for f in range(round(sc["len"] * FPS)):
        p.stdin.write(frame(art, story, sc, f / FPS, k == len(scs) - 1).tobytes())
    p.stdin.close()
    if p.wait():
        raise RuntimeError(sc["name"])
    return k


def stills(sid, names=None):
    story, scs = plan(sid)
    art, ims = importlib.import_module(f"eng.stories.{sid}_art"), []
    for sc in scs:
        if names and sc["name"] not in names: continue
        L = Lines(sc["at"], sc["dur"], 0)
        ts = []
        for i in range(len(sc["lines"])):
            ts += [sc["at"][i] + sc["dur"][i] * .45, sc["at"][i] + sc["dur"][i] + .1]
        row = [Image.fromarray(frame(art, story, sc, t, False)) for t in ts]
        if is_doc(story): row = [r.resize((W, H), Image.Resampling.LANCZOS) for r in row]
        for a in range(0, len(row), 7):
            im = Image.new("RGB", (W * 7, H))
            for j, r in enumerate(row[a:a + 7]): im.paste(r, (j * W, 0))
            ims.append(im)
    return ims


def clock(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def halves(x, limit):
    """두 줄로 나누기"""
    ws = x.split(" ")
    if len(x) <= limit or len(ws) < 2: return x
    k = min(range(1, len(ws)), key=lambda k: abs(len(" ".join(ws[:k])) - len(" ".join(ws[k:]))))
    return " ".join(ws[:k]) + "\n" + " ".join(ws[k:])


def srt(story, scs, lang):
    """유튜브에 올릴 자막"""
    out = []
    for s in scs:
        for i, ((x, n, _), a) in enumerate(zip(s["say"][lang], s["at"])):
            for p, q in getattr(story, "SHOW", {}).items(): x = x.replace(p, q)
            t = s["start"] + a; end = t + n + .25
            out.append(f"{len(out) + 1}\n{clock(t)} --> {clock(min(end, s['start'] + (s['at'][i + 1] if i + 1 < len(s['at']) else s['len'])))}\n{halves(x, 42 if lang == 'en' else 26)}\n")
    return "\n".join(out)


LOUD = "loudnorm=I=-15:TP=-1.5:LRA=11,alimiter=limit=0.8:level=false"


def subtitles(sid):
    story, scs = plan(sid); OUT.mkdir(parents=True, exist_ok=True)
    for lang in ("en", "ko"): (OUT / f"{sid}.{lang}.srt").write_text(srt(story, scs, lang), "utf-8")


def dub(sid):
    """한국어 더빙(음악과 효과음까지 섞은 것)과 두 언어 자막"""
    story, scs = plan(sid)
    total = sum(s["len"] for s in scs)
    r = music.mix(sid, scs, total, str(OUT / f"{sid}.ko.wav"), "ko")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-i", str(OUT / f"{sid}.ko.wav"), "-af", LOUD, "-ar", "48000", "-b:a", "192k", str(OUT / f"{sid}.ko.mp3")], check=True)
    (OUT / f"{sid}.ko.wav").unlink()
    subtitles(sid)
    return r


def main(sid):
    OUT.mkdir(parents=True, exist_ok=True)
    story, scs = plan(sid)
    total = sum(s["len"] for s in scs)
    with ProcessPoolExecutor(4) as ex:
        m = ex.submit(music.mix, sid, scs, total, str(OUT / f"{sid}.wav"), "en" if is_bi(story) else "ko")
        ko = ex.submit(dub, sid) if is_bi(story) else None
        list(ex.map(render, [(sid, k) for k in sorted(range(len(scs)), key=lambda k: -scs[k]["len"])]))
        print(m.result())
        if ko: print("한국어", ko.result())
    join(sid, story, scs, total)


def join(sid, story, scs, total):
    """장면과 영어(또는 한국어) 소리를 합친다"""
    (OUT / f"{sid}.txt").write_text("".join(f"file '{sid}_{k:02d}.mkv'\n" for k in range(len(scs))))
    # 브라운관 같은 옅은 가로줄
    lines = np.full((H * SCALE, W * SCALE, 4), 0, np.uint8); lines[3::4, :, 3] = 38
    Image.fromarray(lines).save(OUT / "scan.png")
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", str(OUT / f"{sid}.txt"), "-i", str(OUT / "scan.png"), "-i", str(OUT / f"{sid}.wav"),
                    "-filter_complex", "[0:v]format=yuv420p[v]" if is_doc(story) else f"[0:v]scale={W * SCALE}:{H * SCALE}:flags=neighbor[a];[a][1:v]overlay,format=yuv420p[v]", "-map", "[v]", "-map", "2:a",
                    "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-af", LOUD, "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(OUT / f"{sid}.mp4")], check=True)
    for p in OUT.glob(f"{sid}_*.mkv"): p.unlink()
    print(f"{total:.1f}초", OUT / f"{sid}.mp4")


if __name__ == "__main__":
    main(sys.argv[1])
