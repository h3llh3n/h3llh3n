"""python -m mystery.short <이야기_short> [stills <그림 파일>]   긴 영상의 그림을 세로(1080x1920)로 다시 잡아 쇼츠를 만든다"""
import subprocess
import sys
from concurrent.futures import ProcessPoolExecutor
from types import SimpleNamespace

from . import make, music, voice
from .film import *
from .film import _grain, _vignette

VW, VH, Z = 1080, 1920, 1.5                         # 긴 영상 화면을 1.5배로 키워 가운데 720 폭만 보여 준다
GAP, HUSH, END = .26, music.HUSH, 1.5


def plan(sid):
    out, t = [], 0
    src = voice.script(sid)
    for k, (name, (x,)) in enumerate(src):
        lead = HUSH if x[0] == "*" else .12 if k == 0 else .06
        n = math.ceil((lead + make.seconds(x, sid) + (END if k == len(src) - 1 else GAP + .5 * (x[0] == "*"))) * FPS) / FPS
        out.append({"name": name, "lines": [x], "at": [lead], "dur": [make.seconds(x, sid)], "start": t, "len": n}); t += n
    return out


def scenes(st):
    """긴 영상의 그림 함수. 가로 화면에 맞춘 글자는 잘리므로 빼고, 쇼츠 글자를 따로 얹는다"""
    art = make.art_of(st.LONG)
    for n in ("text", "note", "stamp", "tag"): setattr(art, n, lambda *a, **k: 0)
    return art.SCENES


def chunks(x):
    """한 번에 보여 줄 짧은 자막"""
    w, out = x.lstrip("*").split(), [[]]
    for i, q in enumerate(w):
        out[-1].append(q)
        if len(" ".join(w[i + 1:])) > 9 and (q[-1] in ".,?:" and q != "Mr." and len(" ".join(out[-1])) > 5 or len(" ".join(out[-1])) > 15 and not (w[i + 1][-1] in ".,?:" and len(" ".join(out[-1] + [w[i + 1]])) < 27)): out.append([])
    return [" ".join(q) for q in out]


def caption(c, sc, t):
    x, s = sc["lines"][0], t - sc["at"][0]
    if not 0 <= s <= sc["dur"][0] + .25: return
    cs = chunks(x); n = np.cumsum([len(q) + 3 for q in cs]) / sum(len(q) + 3 for q in cs) * sc["dur"][0]
    i = min(int((s >= n).sum()), len(cs) - 1); u = s - (n[i - 1] if i else 0)
    size = min(86, 86 * 880 / font(86).measureText(cs[i])); z = .92 + .08 * ease(u / .12)
    c.save(); c.translate(VW / 2 - 20, 1480); c.scale(z, z)
    for dx, dy in ((-4, 0), (4, 0), (0, -4), (0, 5)): text(c, cs[i], dx, dy, size, "#000000", .8)
    text(c, cs[i], 0, 0, size, "#ff8a74" if x[0] == "*" else BONE, 1, "c", 12); c.restore()


@lru_cache(1)
def logo(): return skia.Image.open(str(ROOT / "docs/brand/mr-mysterious-logo.png"))


def frame(st, art, scs, k, t):
    sc, last = scs[k], k == len(scs) - 1
    name, i, off, x0, x1, _ = st.SHOTS[sc["name"]]
    lg = st._p[name]
    T = clamp(lg["at"][i] + off + t, 0, lg["len"] - .05); L = make.Lines(lg, T)
    s = skia.Surface(VW, VH); c = s.getCanvas(); c.clear(0xFF05080C)
    u = t / sc["len"]; z = Z * (1 + .05 * u); x = lerp(x0, x1, ease(u)); star = sc["lines"][0][0] == "*"; h = t - sc["at"][0]
    if star and h > 0: z *= 1 + .03 * math.exp(-h * 1.4) * abs(sin(h * 5.2))
    c.save(); c.translate(VW / 2, 960); c.scale(z, z); c.translate(-x, -540); c.clipRect(skia.Rect(0, 0, W, H)); art[name](c, T, L); c.restore()
    vgrad(c, ((0, "#05080c"), (1, "#05080c")), 0, 156, 0, VW); vgrad(c, ((0, "#05080c"), (1, "#05080c")), 1764, VH, 0, VW)
    for a, b, y0, y1 in ((1, 0, 150, 560), (0, 1, 1180, 1770)):
        p = skia.Paint(); p.setShader(skia.GradientShader.MakeLinear([skia.Point(0, y0), skia.Point(0, y1)], [rgb("#05080c", a).toColor(), rgb("#05080c", b).toColor()])); c.drawRect(skia.Rect(0, y0, VW, y1), p)
    red = 0 if not star else ease((h + HUSH) / HUSH) * .5 if h < 0 else math.exp(-h / 2.2)
    if last: c.drawRect(skia.Rect(0, 0, VW, VH), fill("#05080c", .55 * ease(t / .5)))
    if red: c.drawRect(skia.Rect(0, 0, VW, VH), fill("#6a1010", .45 * red, mode=skia.BlendMode.kMultiply))
    lin = skia.SamplingOptions(skia.FilterMode.kLinear); f = int((sc["start"] + t) * 12); p = skia.Paint(); p.setBlendMode(skia.BlendMode.kOverlay); p.setAlphaf(.3)
    c.drawImageRect(_vignette(), skia.Rect(0, 0, W // 4, H // 4), skia.Rect(0, 0, VW, VH), lin)
    c.drawImageRect(_grain(f % 5), skia.Rect(0, 0, VW // 2, H // 2), skia.Rect(0, 0, VW, VH), lin, p)
    if sc["name"] in st.MARK: text(c, st.MARK[sc["name"]], VW / 2, 470, 28, AMBER, .9, "c", 8, 3)
    if last:
        a = ease(t / .5); r = 190
        c.save(); q = skia.Path(); q.addCircle(540, 800, r); c.clipPath(q, True); p = skia.Paint(); p.setAlphaf(a); c.drawImageRect(logo(), skia.Rect(0, 0, 1024, 1024), skia.Rect(540 - r, 800 - r, 540 + r, 800 + r), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear), p); c.restore()
        c.drawCircle(540, 800, r, stroke(AMBER, 6, a)); text(c, "Mr. Mysterious", 540, 1100, 84, BONE, a, "c", 10); text(c, "FULL STORY ON THE CHANNEL", 540, 1172, 38, AMBER, a, "c", 8, 3)
    text(c, st.TOP[0], VW / 2, 300, 82, BONE, 1, "c", 14); text(c, st.TOP[1], VW / 2, 366, 40, AMBER, 1, "c", 10)
    caption(c, sc, t)
    if not last and t < .1 and k: c.drawRect(skia.Rect(0, 0, VW, VH), fill("#000000", .5 * (1 - t / .1)))
    return s


def prepare(sid):
    st = voice.story(sid); st._p = {s["name"]: s for s in make.plan(st.LONG)}
    return st, scenes(st), plan(sid)


def render(a):
    sid, k = a; st, art, scs = prepare(sid); o = make.OUT / f"{sid}_{k:02d}.mp4"
    p = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{VW}x{VH}", "-r", str(FPS), "-i", "-", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-pix_fmt", "yuv420p", "-threads", "1", str(o)], stdin=subprocess.PIPE)
    for f in range(round(scs[k]["len"] * FPS)): p.stdin.write(frame(st, art, scs, k, f / FPS).makeImageSnapshot().toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    p.stdin.close()
    if p.wait(): raise RuntimeError(scs[k]["name"])
    return o


def srt(sid, lang="en"):
    scs, st = plan(sid), voice.story(sid)
    return make.srt([s | {"lines": [st.KO[k]]} if lang == "ko" else s for k, s in enumerate(scs)])


def stills(sid, out):
    st, art, scs = prepare(sid); s = skia.Surface(7 * 270, 2 * 480); c = s.getCanvas()
    for k, sc in enumerate(scs): c.drawImageRect(frame(st, art, scs, k, sc["at"][0] + sc["dur"][0] * .8).makeImageSnapshot(), skia.Rect(0, 0, VW, VH), skia.Rect.MakeXYWH(k % 7 * 270, k // 7 * 480, 266, 476), skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    s.makeImageSnapshot().save(out, skia.kPNG)


def main(sid):
    make.OUT.mkdir(parents=True, exist_ok=True); scs, st = plan(sid), voice.story(sid); total = sum(s["len"] for s in scs); assert total < 60
    if miss := [x for s in scs for x in s["lines"] if not voice.path(x, sid).exists()]: raise SystemExit(f"음성 없음: {miss}")
    art = SimpleNamespace(MOOD={n: v[5] for n, v in st.SHOTS.items()}, SEA=[n for n, v in st.SHOTS.items() if v[5] == "sea"], EVENTS=[("food", 0, 0, "creak"), ("sword", 0, 0, "hit"), ("barrels", 0, 0, "hit")])
    wav, lst = make.OUT / f"{sid}.wav", make.OUT / f"{sid}.txt"; print(music.mix(sid, scs, total, str(wav), art), flush=True)
    with ProcessPoolExecutor(4) as ex: parts = list(ex.map(render, [(sid, k) for k in range(len(scs))]))
    lst.write_text("".join(f"file '{p.name}'\n" for p in parts))
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-i", str(lst), "-i", str(wav), "-map", "0:v", "-map", "1:a", "-c:v", "copy", "-af", "loudnorm=I=-15:TP=-3:LRA=14", "-ar", "48000", "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", str(make.OUT / f"{sid}.mp4")], check=True)
    for p in parts: p.unlink()
    for g, n in (("en", ""), ("ko", "-dub")): (make.OUT / f"{sid}{n}.srt").write_text(srt(sid, g), "utf-8")
    print(f"{total:.1f}초")


if __name__ == "__main__":
    stills(sys.argv[1], sys.argv[3]) if len(sys.argv) > 3 else main(sys.argv[1])
