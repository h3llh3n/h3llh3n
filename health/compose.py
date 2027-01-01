"""3D 그림 위에 이름표, 표, 자막을 얹고 소리를 붙여 mp4 로 만든다."""
import json
import re
import os
import subprocess
import tempfile
from concurrent.futures import ProcessPoolExecutor
from functools import lru_cache
from pathlib import Path

import skia

import bilingual
from longform import render as lf

from . import between, camera, tunes
from .timeline import FPS, ROOT, SIZE, at, bracket, clamp, ease, key, plan, split, state, topic

XF = .45
BG = {"navy": ("#24506b", "#0b1722"), "red": ("#6b2430", "#1c0a10"), "green": ("#1f6355", "#081c1a"), "warm": ("#6a5230", "#1b1309")}
WHITE, SOFT, RED, GREEN, GOLD, INK = "#ffffff", "#b9d4e2", "#ff6a55", "#5fe3a6", "#ffd36b", "#0c1822"
LIN = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)


@lru_cache(None)
def font(size, bold=True):
    f = skia.Font(skia.Typeface.MakeFromFile(str(ROOT / f"fonts/Pretendard-{'Bold' if bold else 'Medium'}.otf")), size)
    f.setEdging(skia.Font.Edging.kAntiAlias)
    f.setSubpixel(True)
    return f


def col(h, a=1.0):
    return skia.Color(int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), int(255 * clamp(a)))


def paint(h, a=1.0, w=0):
    p = skia.Paint(AntiAlias=True, Color=col(h, a))
    if w:
        p.setStyle(skia.Paint.kStroke_Style)
        p.setStrokeWidth(w)
        p.setStrokeCap(skia.Paint.kRound_Cap)
        p.setStrokeJoin(skia.Paint.kRound_Join)
    return p


def text(c, s, x, y, size, h=WHITE, a=1.0, bold=True, align=0, shade=False):
    """align: 0 왼쪽, .5 가운데, 1 오른쪽"""
    f = font(size, bold)
    x -= f.measureText(s) * align
    if shade:
        c.drawString(s, x, y, f, paint(INK, .75 * a, size * .16))
    c.drawString(s, x, y, f, paint(h, a))


def box(c, x, y, w, h, a=1.0, fill=INK, r=22, edge=None):
    q = skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x, y, w, h), r, r)
    c.drawRRect(q, paint(fill, a))
    if edge:
        c.drawRRect(q, paint(edge, a, 3))


@lru_cache(6)
def picture(p):
    return skia.Image.MakeFromEncoded(skia.Data.MakeFromFileName(p))


class Film:
    def __init__(self, name, kind, pics):
        self.name, self.kind, self.pics = name, kind, Path(pics)
        self.W, self.H = SIZE[kind]
        self.shots, self.voices, self.total = plan(name, kind)

    # ---- 바탕과 3D
    def backdrop(self, c, s, t):
        a, b = BG[s.get("bg", "navy")]
        W, H = self.W, self.H
        p = skia.Paint(Dither=True)
        p.setShader(skia.GradientShader.MakeRadial(skia.Point(W * .5, H * .44), max(W, H) * .62, [col(a), col(b)]))
        c.drawPaint(p)
        for i in range(26):                          # 천천히 떠오르는 작은 빛
            x = (i * 397 % 1000) / 1000 * W + 24 * __import__("math").sin(t * .3 + i)
            y = H - ((i * 613 % 1000) / 1000 * H + t * (6 + i % 5 * 3)) % H
            c.drawCircle(x, y, 2 + i % 4, paint(WHITE, .05 + .02 * (i % 4)))
        if s["view"] == "figure":                    # 발밑 그림자
            _, cam, _ = state(s, bracket(s, t)[0])       # 그림과 같은 시각이라야 장면이 바뀔 때 어긋나지 않는다
            x, y = camera.project(cam, (0, 0, .2), W, H)
            c.drawOval(skia.Rect.MakeXYWH(x - W * .30, y - 22, W * .60, 54), paint(INK, .45))

    def model(self, c, s, t):
        a, b, k = bracket(s, t)
        fs = [self.pics / f"{key(state(s, u), self.kind)}.webp" for u in (a, b)]
        for f in fs:
            if not f.exists():
                raise SystemExit(f"3D 그림이 빠졌습니다: {self.name} {f.name}")
        if fs[0] == fs[1]:
            im = picture(str(fs[0]))
        else:
            im = skia.Image.fromarray(between.middle(str(fs[0]), str(fs[1]), k), colorType=skia.kRGBA_8888_ColorType, alphaType=skia.kPremul_AlphaType)
        c.drawImageRect(im, skia.Rect(0, 0, self.W, self.H), LIN)

    # ---- 얹는 것들
    def labels(self, c, s, t):
        view, cam, _ = state(s, min(t, s["dur"]))
        big = self.kind == "short"
        for l in s.get("labels", []):
            t0, t1 = at(s, l.get("at", 0)) + l.get("wait", 0), at(s, l["till"]) if "till" in l else s["dur"] + 9
            k = min(ease((t - t0) / .45), ease((t1 - t) / .3))
            if k <= 0:
                continue
            x, y = camera.project(cam, l["p"], self.W, self.H)
            dx, dy = l["to"]
            hh = 116 if "sub" in l else 76
            top = 240 if big else 150 if s.get("steps") else 24
            ex, ey = x + dx * k, clamp(y + dy * k, top + hh / 2, self.H - 200)
            h = l.get("col", WHITE)
            c.drawLine(x, y, ex, ey, paint(INK, .5 * k, 8))
            c.drawLine(x, y, ex, ey, paint(h, k, 3.5))
            c.drawCircle(x, y, 9, paint(h, k))
            c.drawCircle(x, y, 17, paint(h, .5 * k, 3))
            f, g = font(48 if not big else 52), font(30 if not big else 34, False)
            w = max(f.measureText(l["text"]), g.measureText(l.get("sub", ""))) + 48
            bx = ex if dx >= 0 else ex - w
            bx = clamp(bx, 24, self.W - w - 24)
            box(c, bx, ey - hh / 2, w, hh, .80 * k, edge=h, r=18)
            text(c, l["text"], bx + 24, ey - hh / 2 + 55, f.getSize(), h, k)
            if "sub" in l:
                text(c, l["sub"], bx + 24, ey - hh / 2 + 97, g.getSize(), SOFT, k, False)

    def panel(self, c, s, t):
        """오른쪽(또는 왼쪽) 목록. rows: [(문장, 글, 색?)]"""
        p = s.get("panel")
        if not p:
            return
        k = min(ease((t - at(s, p.get("at", 0))) / .5), ease((at(s, p["till"]) - t) / .3) if "till" in p else 1)
        if k <= 0:
            return
        short = self.kind == "short"
        size = p.get("size", 44)
        w = max([font(size).measureText(r[1]) for r in p["rows"]] + [font(40).measureText(p["title"])]) + 130
        full = 104 + len(p["rows"]) * (size + 40) + 16
        h = 104 + sum(ease((t - at(s, r[0])) / .4) for r in p["rows"]) * (size + 40) + 16
        x = (self.W - w) / 2 if short else (self.W - w - 80 if p.get("side", "right") == "right" else 80)
        y = p.get("y", 300 if short else (self.H - 130 - full) / 2 + 30)
        x += (1 - k) * (60 if p.get("side", "right") == "right" else -60)
        box(c, x, y, w, h, .82 * k, edge=p.get("col", "#5aa6c8"))
        text(c, p["title"], x + 40, y + 66, 40, p.get("col", "#8fd3f0"), k)
        for i, r in enumerate(p["rows"]):
            q = ease((t - at(s, r[0])) / .4)
            if q <= 0:
                continue
            yy, h_ = y + 104 + i * (size + 40) + size, r[2] if len(r) > 2 else WHITE
            c.drawCircle(x + 54, yy - size * .34, 9, paint(h_, q))
            text(c, r[1], x + 84 + (1 - q) * 20, yy, size, h_, q)

    def big(self, c, s, t):
        for b in s.get("big", []):
            t0, t1 = at(s, b["at"]), at(s, b["till"]) if "till" in b else s["dur"] + 9
            k = min(ease((t - t0) / .35), ease((t1 - t) / .3))
            if k <= 0:
                continue
            short = self.kind == "short"
            x, y = b.get("x", self.W / 2 if short else 1440), b.get("y", 420 if short else 440)
            size = b.get("size", 150)
            room = 960 if short else min(780, 2 * min(x, self.W - x) - 220)       # 그림을 가리지 않게 긴 글자는 줄인다
            size = min(size, int(size * room / font(size).measureText(b["text"])))
            c.save()
            c.translate(x, y)
            c.scale(.85 + .15 * k, .85 + .15 * k)
            text(c, b["text"], 0, 0, size, b.get("col", GOLD), k, align=.5, shade=True)
            subs, edge = b.get("sub", "").split("\n"), 2 * min(x, self.W - x) - 80       # 화면 밖으로 잘리지 않게 줄인다
            small = min(42, int(42 * edge / max(1, *(font(42, False).measureText(l) for l in subs), 1)))
            for i, l in enumerate(subs):
                text(c, l, 0, 74 + i * 54, small, WHITE, k, False, .5, True)
            c.restore()

    def people(self, c, s, t):
        """열 사람 가운데 몇 사람. dots: {at, n, soft(어쩌면 포함), x, y, col, cap}"""
        for d in s.get("dots", []):
            k = ease((t - at(s, d["at"])) / .4)
            if k <= 0:
                continue
            u, z = t - at(s, d["at"]), d.get("z", 1.0)
            for i in range(10):
                x, y = d["x"] + i % 5 * 104 * z, d["y"] + i // 5 * 178 * z
                on = ease((u - .25 - i * .09) / .25)
                h = d.get("col", GREEN) if i < d["n"] else "#a9d9a8" if i < d["n"] + d.get("soft", 0) else "#5b7383"
                a = k * (.35 + .65 * on if i < d["n"] else .35 + .4 * on if i < d["n"] + d.get("soft", 0) else .45)
                c.drawCircle(x, y, 26 * z, paint(h, a))
                c.drawRRect(skia.RRect.MakeRectXY(skia.Rect.MakeXYWH(x - 32 * z, y + 34 * z, 64 * z, 88 * z), 30 * z, 30 * z), paint(h, a))
            text(c, d["cap"], d["x"] + 208 * z, d["y"] - 64 * z, 44, WHITE, k, align=.5, shade=True)

    def steps(self, c, s, t):
        """진행 단계 막대."""
        st = s.get("steps")
        if not st:
            return
        n, short = len(st["names"]), self.kind == "short"
        if "title" in s and t < 4.1:  # 장 제목 카드가 사라진 뒤에 나온다
            return
        now = max([i for i, a in enumerate(st["at"]) if t >= at(s, a)], default=-1)
        w = (self.W - 160 - (n - 1) * 16) / n if short else 250
        x0, y = (80, 250) if short else ((self.W - n * w - (n - 1) * 16) / 2, 60)
        for i, nm in enumerate(st["names"]):
            on = i == now
            h = (GREEN, GOLD, "#ffab5e", RED, RED)[min(i, 4)]
            box(c, x0 + i * (w + 16), y, w, 74, .92 if on else .55, h if on else INK, 16, None if on else h)
            size = min(36, int(36 * (w - 24) / font(36).measureText(f"{i + 1}  {nm}")))
            text(c, f"{i + 1}  {nm}", x0 + i * (w + 16) + w / 2, y + 50, size, INK if on else SOFT, 1, align=.5)

    def head(self, c, s, t):
        """장 제목과 출처."""
        if "title" in s:
            k = min(ease(t / .5), ease((4.2 - t) / .5))
            if k > 0:
                f, g = font(64), font(36)
                w = f.measureText(s["title"]) + 100
                x = 80 - (1 - k) * 60
                box(c, x, 70, w, 158, .86 * k, edge="#8fd3f0")
                text(c, s["chapter"], x + 48, 124, 36, "#8fd3f0", k)
                text(c, s["title"], x + 48, 198, 64, WHITE, k)
        for a, src in s.get("src", []):
            k = min(ease((t - at(s, a)) / .5), ease((at(s, a + 1) + .3 - t) / .3) if a + 1 < len(s["marks"]) else 1)
            if k > 0:
                short = self.kind == "short"
                text(c, "Source: " + src, self.W / 2 if short else self.W - 60, 1700 if short else 870, 28, SOFT, k, False, .5 if short else 1, True)
        if s.get("note"):
            k = ease((t - at(s, s["note"][0])) / .5)
            if k > 0:
                short = self.kind == "short"
                y = 1640 if short else 60
                f = font(34, False)
                w = f.measureText(s["note"][1]) + 60
                x = (self.W - w) / 2
                box(c, x, y, w, 62, .7 * k, r=31)
                text(c, s["note"][1], x + 30, y + 43, 34, SOFT, k, False)

    def subtitle(self, c, s, t):
        short = self.kind == "short"
        for line, (a, d) in zip(s["say"], s["marks"]):
            if not a - .05 <= t < a + d + .25:
                continue
            parts = split(line) if not short else shorten(line)
            tot, u = sum(map(len, parts)), a
            for i, part in enumerate(parts):
                e = u + d * len(part) / tot
                if t < e or i == len(parts) - 1:
                    size, wide = (68, 940) if short else (50, 1480)
                    ls = lines(part, size, wide)
                    lh = size * 1.32
                    y = (1420 if short else 1006) - (len(ls) - 1) * lh * (.5 if short else 1)
                    w = max(font(size).measureText(x) for x in ls) + 60
                    box(c, (self.W - w) / 2, y - size - 6, w, len(ls) * lh + 20, .5 if short else .62, r=20)
                    for j, x in enumerate(ls):
                        text(c, x, self.W / 2, y + j * lh, size, WHITE, 1, align=.5, shade=True)
                    return
                u = e

    def shot(self, c, s, t):
        c.save()
        self.backdrop(c, s, t)
        z = 1 + .035 * t / s["dur"]                  # 카메라가 멈춰도 화면은 살아 있게
        c.translate(self.W / 2, self.H / 2)
        c.scale(z, z)
        c.translate(-self.W / 2, -self.H / 2)
        self.model(c, s, t)
        if s.get("veil"):                            # 화면을 꽉 채우는 그림 위에서 글자가 읽히게 어둡게 깐다
            short, p = self.kind == "short", skia.Paint(Dither=True)
            a, b = ((0, self.H * .40), (0, self.H * .16)) if short else ((self.W * .40, 0), (self.W * .60, 0))
            p.setShader(skia.GradientShader.MakeLinear([skia.Point(*a), skia.Point(*b)], [col(INK, 0), col(INK, .78)]))
            c.drawPaint(p)
        self.labels(c, s, t)
        c.restore()
        for f in (self.steps, self.panel, self.people, self.big, self.head):
            f(c, s, t)

    def frame(self, c, t):
        i = max(j for j, s in enumerate(self.shots) if s["start"] <= t + 1e-6)
        s = self.shots[i]
        u = t - s["start"]
        if i and u < XF:
            self.shot(c, self.shots[i - 1], self.shots[i - 1]["dur"])
            c.saveLayerAlpha(None, int(255 * ease(u / XF)))
            self.shot(c, s, u)
            c.restore()
        else:
            self.shot(c, s, u)
        if self.kind == "short":                 # 긴 영상의 자막은 YouTube 에서 고른다 (영어, 한국어)
            self.subtitle(c, s, u)
        if self.kind == "short":
            c.drawRect(skia.Rect(0, 0, self.W * t / self.total, 10), paint(GOLD, .9))
        else:
            dark = max(1 - t / .5, (t - self.total + .9) / .8, 0)
            if dark > 0:
                c.drawColor(col("#000000", dark))


GLUE = {"a", "an", "the", "of", "in", "to", "and", "or", "your", "is", "with", "for"}


@lru_cache(None)
def lines(part, size, wide):
    """줄 길이가 비슷하게 나눈다."""
    f, w = font(size), part.split()
    n = 1
    while True:
        best = None
        def go(i, left, acc):
            nonlocal best
            if left == 1:
                r = acc + [" ".join(w[i:])]
                m = max(f.measureText(x) for x in r)
                if m <= wide and (best is None or m < best[0]):
                    best = (m, r)
                return
            for j in range(i + 1, len(w) - left + 2):
                go(j, left - 1, acc + [" ".join(w[i:j])])
        if n <= len(w):
            go(0, n, [])
        if best or n >= len(w):
            return best[1] if best else w
        n += 1


@lru_cache(None)
def shorten(line):
    """쇼츠 자막: 두 줄에 들어가는 묶음. 문장과 쉼표에서 먼저 끊는다."""
    out = []
    for sent in re.split(r"(?<=[.?!])\s+", line):
        cur = ""
        for bit in re.split(r"(?<=,)\s+", sent):
            if cur and len(cur) + len(bit) + 1 > 46:
                out.append(cur)
                cur = bit
            else:
                cur = f"{cur} {bit}".strip()
        w = cur.split()
        if len(cur) > 52:                        # 쉼표 없는 긴 문장은 반으로
            n = min(range(1, len(w)), key=lambda k: abs(len(" ".join(w[:k])) - len(cur) / 2) + (6 if w[k - 1].lower() in GLUE else 0))
            out += [" ".join(w[:n]), " ".join(w[n:])]
        else:
            out.append(cur)
    return out


def _segment(job):
    name, kind, pics, lo, hi, out = job
    f = Film(name, kind, pics)
    surf = skia.Surface(f.W, f.H)
    ff = subprocess.Popen(["ffmpeg", "-y", "-loglevel", "error", "-f", "rawvideo", "-pix_fmt", "rgba", "-s", f"{f.W}x{f.H}", "-r", str(FPS), "-i", "-",
                           "-vf", "scale=out_color_matrix=bt709:out_range=tv", "-c:v", "libx264", "-preset", "veryfast", "-crf", "20", "-threads", "1", "-pix_fmt", "yuv420p",
                           "-colorspace", "bt709", "-color_primaries", "bt709", "-color_trc", "bt709", str(out)], stdin=subprocess.PIPE)
    for n in range(lo, hi):
        f.frame(surf.getCanvas(), n / FPS)
        ff.stdin.write(surf.toarray(colorType=skia.kRGBA_8888_ColorType).tobytes())
    ff.stdin.close()
    if ff.wait():
        raise RuntimeError("ffmpeg 인코딩 실패")
    return out


def make(name, kind, pics, out):
    f = Film(name, kind, pics)
    n, w = int(f.total * FPS), os.cpu_count() or 2
    out = Path(out)
    out.parent.mkdir(parents=True, exist_ok=True)
    k = max(w, n // 480)
    cuts = [n * i // k for i in range(k + 1)]
    with tempfile.TemporaryDirectory() as d:
        d = Path(d)
        with ProcessPoolExecutor(w) as ex:
            seg = list(ex.map(_segment, [(name, kind, pics, a, b, d / f"{i:03d}.mp4") for i, (a, b) in enumerate(zip(cuts, cuts[1:]))]))
        (d / "l.txt").write_text("".join(f"file '{p}'\n" for p in seg))
        lf.mix_audio(d / "a.wav", f.shots, f.voices, f.total, 0, tunes.bed(f.shots, f.total))
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", str(d / "l.txt"), "-i", str(d / "a.wav"), "-c:v", "copy",
                        "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", "-c:a", "aac", "-b:a", "160k", "-movflags", "+faststart", "-shortest", str(out)], check=True)
    rows = lambda field: [(s["start"] + a, n, x) for s in f.shots for (a, n), x in zip(s["marks"], s[field])]
    bilingual.write_srt(out.with_suffix(""), rows("say"), rows("ko"))
    if dub := plan(name, kind, dub=True)[1]:
        with tempfile.TemporaryDirectory() as d:
            lf.mix_audio(Path(d) / "a.wav", f.shots, dub, f.total, 0, tunes.bed(f.shots, f.total))
            bilingual.encode_dub(Path(d) / "a.wav", f"{out.with_suffix('')}-korean-dub.mp3", -15)
    return {"file": str(out), "seconds": round(f.total, 1), "voices": len(f.voices), "lines": sum(len(s["say"]) for s in f.shots)}


def still(name, kind, pics, t, out):
    f = Film(name, kind, pics)
    s = skia.Surface(f.W, f.H)
    f.frame(s.getCanvas(), t)
    s.makeImageSnapshot().save(str(out), skia.kPNG)


def thumb(name, pics, out):
    """1280x720 썸네일."""
    f, t = Film(name, "long", pics), topic(name).THUMB
    s = skia.Surface(1280, 720)
    c = s.getCanvas()
    c.scale(1280 / f.W, 1280 / f.W)
    f.backdrop(c, dict(bg="navy", view=""), 0)
    c.drawImageRect(picture(str(Path(pics) / f"{key(t['state'], 'long')}.webp")), skia.Rect(0, 0, f.W, f.H), LIN)
    text(c, t["top"], 1830, 300, 190, t["col"], align=1, shade=True)
    for i, x in enumerate(t["main"]):
        text(c, x, 1830, 540 + i * 190, 160, WHITE, align=1, shade=True)
    s.makeImageSnapshot().save(str(out), skia.kJPEG, 92)


if __name__ == "__main__":
    import sys
    if sys.argv[2:] == ["thumb"]:
        thumb(sys.argv[1], f"out/3d/{sys.argv[1]}", f"out/{sys.argv[1]}-thumb.jpg")
        sys.exit()
    for kind in sys.argv[2:] or ("long", "short"):
        print(json.dumps(make(sys.argv[1], kind, f"out/3d/{sys.argv[1]}", f"out/{sys.argv[1]}-{kind}.mp4"), ensure_ascii=False), flush=True)
