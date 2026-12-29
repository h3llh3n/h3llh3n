"""python -m eng.docu_logo   DocuDocu 의 로고 후보, 프로필 사진(2번으로 확정, 2026-12-30)과 채널 배너를 만든다.
프로필은 원으로 잘린다. 배너는 2560x1440 이고 휴대폰은 가운데 1546x423, 컴퓨터는 가운데 높이 423 만 보인다"""
import numpy as np
import skia
from PIL import Image, ImageDraw

from . import doc, film, make

OUT = make.OUT / "docudocu"
N = 1024
INK, GOLD, CREAM, TEAL = "#0b1020", "#f5b942", "#f6f1e4", "#2fc4ab"
col = lambda h: skia.Color(*(int(h[i:i + 2], 16) for i in (1, 3, 5)))
P = lambda c, **k: skia.Paint(AntiAlias=True, Color=col(c), **k)


def dee(x, y, w, h, t, flip=False):
    """굵기 t 인 글자 D. flip 은 좌우를 뒤집은 것"""
    def body(x, y, w, h):
        r = min(h / 2, w); p = skia.Path()
        p.moveTo(x, y); p.lineTo(x + w - r, y); p.arcTo(skia.Rect.MakeXYWH(x + w - 2 * r, y, 2 * r, h), -90, 180, False); p.lineTo(x, y + h); p.close()
        return p
    p = skia.Op(body(x, y, w, h), body(x + t, y + t, w - 2 * t, h - 2 * t), skia.PathOp.kDifference_PathOp)
    if flip: p.transform(skia.Matrix().setScale(-1, 1, x + w / 2, 0))
    return p


def tri(c, cx, cy, r, color):
    """모서리가 둥근 재생 단추"""
    p = skia.Path(); p.addPoly([skia.Point(cx - r * .5, cy - r * .87), skia.Point(cx + r, cy), skia.Point(cx - r * .5, cy + r * .87)], True)
    c.drawPath(p, P(color, Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=r * .22, StrokeJoin=skia.Paint.kRound_Join))


def ground(c):
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(N / 2, N * .42), N * .75, [col("#1d2a4d"), col(INK)])))


def lens(c):
    """1 마주 본 두 개의 D 가 렌즈가 되고 가운데가 재생 단추"""
    c.drawPath(dee(150, 182, 340, 660, 92, True), P(GOLD)); c.drawPath(dee(534, 182, 340, 660, 92), P(CREAM)); 
    c.drawCircle(512, 512, 172, P(INK)); tri(c, 500, 512, 104, GOLD)


def twin(c):
    """2 나란한 D D, 두 번째 D 속이 재생 단추"""
    c.drawPath(dee(150, 292, 340, 440, 88), P(CREAM))
    p = skia.Path(); p.addPath(dee(536, 292, 340, 440, 220)); c.drawPath(dee(536, 292, 340, 440, 219), P(GOLD)); tri(c, 676, 512, 84, INK)


def page(c):
    """3 모서리를 접은 문서와 재생 단추, 뒤에 한 장 더"""
    def sheet(x, y, color, fold=None):
        w, h, f = 430, 560, 130; p = skia.Path()
        p.addPoly([skia.Point(x, y), skia.Point(x + w - f, y), skia.Point(x + w, y + f), skia.Point(x + w, y + h), skia.Point(x, y + h)], True)
        c.drawPath(p, P(color, Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=36, StrokeJoin=skia.Paint.kRound_Join))
        if fold:
            q = skia.Path(); q.addPoly([skia.Point(x + w - f, y), skia.Point(x + w - f, y + f), skia.Point(x + w, y + f)], True)
            c.drawPath(q, P(fold, Style=skia.Paint.kStrokeAndFill_Style, StrokeWidth=20, StrokeJoin=skia.Paint.kRound_Join))
    sheet(352, 178, GOLD); c.save(); sheet(246, 268, INK); c.restore()
    c.save(); c.translate(462, 548); c.scale(.93, .93); c.translate(-462, -548); sheet(246, 268, CREAM, "#c9bfa6"); c.restore(); tri(c, 440, 590, 108, INK)


def echo(c):
    """4 겹쳐 퍼지는 D, 이야기가 울려 퍼지는 모양"""
    c.drawPath(dee(236, 172, 580, 680, 84), P(GOLD)); c.drawPath(dee(388, 324, 300, 376, 76), P(CREAM))


MARKS = [lens, twin, page, echo]


def draw(f, plain=False):
    s = skia.Surface(N, N); c = s.getCanvas()
    if not plain: ground(c)
    f(c); return Image.fromarray(s.toarray(colorType=skia.kRGBA_8888_ColorType), "RGBA")


def circle(im, d):
    m = Image.new("L", (d * 4, d * 4)); ImageDraw.Draw(m).ellipse((0, 0, d * 4 - 1, d * 4 - 1), fill=255)
    o = im.resize((d, d), Image.Resampling.LANCZOS); o.putalpha(m.resize((d, d), Image.Resampling.LANCZOS)); return o


def net(g, x0, y0):
    """이어진 점들: 인공지능의 신경망"""
    L = [[(x0 + i * 150, y0 + (j - (n - 1) / 2) * 92) for j in range(n)] for i, n in enumerate((4, 6, 5, 3))]
    rng = np.random.default_rng(4)
    for a, b in zip(L, L[1:]):
        for p in a:
            for q in b:
                w = rng.random(); g.line([p, q], GOLD if w > .82 else "#5a78b8", 2.5 if w > .82 else 1.5, .85 if w > .82 else .35, 1 if w > .82 else 0)
    for i, l in enumerate(L):
        for p in l: g.glow(*p, 60, GOLD if i % 2 else "#5aa0ff", .4); g.orb(*p, 21, GOLD if i % 2 else "#5a8ee0")


def banner():
    g = film.F(); g.surf = skia.Surface(2560, 1440); c = g.c = g.surf.getCanvas()
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeRadial(skia.Point(1280, 720), 1500, [col("#1d2a4d"), col(INK), col("#05070e")])))
    rng = np.random.default_rng(9)
    for u, v, z, w in rng.random((110, 4)): g.glow(u * 2560, v * 1440, 5 + 16 * z ** 4, "#9fb6e8", .12 + .2 * w)
    g.crystal(film.Cam(.5, .32, 330, 215, 720)); net(g, 2085, 720)
    c.drawPaint(skia.Paint(Shader=skia.GradientShader.MakeLinear([skia.Point(330, 0), skia.Point(2230, 0)], [skia.Color(11, 16, 32, 0), skia.Color(11, 16, 32, 245), skia.Color(11, 16, 32, 245), skia.Color(11, 16, 32, 0)], [0, .16, .84, 1])))
    im = Image.fromarray(g.surf.toarray(colorType=skia.kRGBA_8888_ColorType)).convert("RGB"); d = ImageDraw.Draw(im)
    f, s = doc.face("sub", 190), doc.face("body", 50)
    m = draw(twin, True).crop((150, 292, 876, 732)); m = m.resize((round(726 * 170 / 440), 170), Image.Resampling.LANCZOS)
    a, b = d.textlength("Docu", f), d.textlength("DocuDocu", f); x = 1280 - (m.width + 56 + b) / 2
    im.paste(m, (round(x), 590), m); x += m.width + 56; base = 590 + 170
    d.text((x, base), "Docu", CREAM, f, anchor="ls"); d.text((x + a, base), "Docu", GOLD, f, anchor="ls")
    d.text((1280, 860), TAG, "#c3cde4", s, anchor="ms")
    im.save(OUT / "banner.png"); return im


TAG = "The stories behind the technology that shapes our world"


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    draw(twin).convert("RGB").resize((800, 800), Image.Resampling.LANCZOS).save(OUT / "profile.png"); banner()
    o = Image.new("RGB", (1920, 760), "#f3f3f5"); d = ImageDraw.Draw(o)
    for k, f in enumerate(MARKS):
        im = draw(f); im.convert("RGB").save(OUT / f"logo-{k + 1}.png")
        x = 240 + k * 480; a = circle(im, 380); o.paste(a, (x - 190, 40), a)
        d.text((x, 470), str(k + 1), (20, 20, 30), doc.face("sub", 52), anchor="mm")
        e = circle(im, 88); o.paste(e, (x - 170, 560), e); d.text((x - 66, 592), "DocuDocu", (20, 20, 30), doc.face("sub", 40), anchor="lm")
        e = circle(im, 40); o.paste(e, (x - 146, 678), e); d.text((x - 66, 698), "DocuDocu", (110, 110, 120), doc.face("sub", 22), anchor="lm")
    o.save(OUT / "compare.png")


if __name__ == "__main__":
    main()
