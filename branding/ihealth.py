"""python -m branding.ihealth <폴더>  I health 채널 로고 시안. 유튜브 프로필은 둥글게 잘리므로 가운데 원 안에 그린다."""
import math
import sys
from pathlib import Path

import skia

ROOT = Path(__file__).resolve().parent.parent
N = 1600
NAVY, DEEP, MINT, AQUA, CORAL, IVORY = "#1f5a78", "#081722", "#5fe3a6", "#45c4e0", "#ff6a55", "#fff4df"
C = lambda h, a=1.0: skia.Color(int(h[1:3], 16), int(h[3:5], 16), int(h[5:7], 16), int(255 * a))


def fill(*cols, box=(0, 0, N, N), a=1.0):
    p = skia.Paint(AntiAlias=True, Dither=True)
    if len(cols) == 1:
        p.setColor(C(cols[0], a))
    else:
        p.setShader(skia.GradientShader.MakeLinear([skia.Point(*box[:2]), skia.Point(*box[2:])], [C(c, a) for c in cols]))
    return p


def line(p, w):
    p.setStyle(skia.Paint.kStroke_Style)
    p.setStrokeWidth(w)
    p.setStrokeCap(skia.Paint.kRound_Cap)
    p.setStrokeJoin(skia.Paint.kRound_Join)
    return p


def glow(p, r):
    p.setMaskFilter(skia.MaskFilter.MakeBlur(skia.kNormal_BlurStyle, r))
    return p


def ground(c, a=NAVY, b=DEEP):
    p = skia.Paint(Dither=True)
    p.setShader(skia.GradientShader.MakeRadial(skia.Point(N * .5, N * .42), N * .72, [C(a), C(b)]))
    c.drawPaint(p)


def vertebra(c, x, y, w, h, paint):
    """가운데가 살짝 잘록한 등뼈."""
    q, k = skia.Path(), h * .16
    q.moveTo(x - w * .42, y - h / 2)
    q.quadTo(x, y - h / 2 + k, x + w * .42, y - h / 2)
    q.quadTo(x + w * .54, y - h * .46, x + w * .48, y - h * .2)
    q.quadTo(x + w * .40, y, x + w * .48, y + h * .2)
    q.quadTo(x + w * .54, y + h * .46, x + w * .42, y + h / 2)
    q.quadTo(x, y + h / 2 - k, x - w * .42, y + h / 2)
    q.quadTo(x - w * .54, y + h * .46, x - w * .48, y + h * .2)
    q.quadTo(x - w * .40, y, x - w * .48, y - h * .2)
    q.quadTo(x - w * .54, y - h * .46, x - w * .42, y - h / 2)
    q.close()
    c.drawPath(q, paint)


def spine(c):
    """A: 등뼈로 쌓은 i. 점은 머리, 한 칸은 빛나는 디스크."""
    ground(c)
    x = N / 2
    c.drawCircle(x, 400, 148, fill(IVORY, "#e8d3ab", box=(x, 250, x, 550)))
    y = 700
    for i in range(4):
        w, h = 300 + i * 28, 122
        vertebra(c, x, y, w, h, fill(IVORY, "#e8d3ab", box=(x, y - h / 2, x, y + h / 2)))
        if i < 3:
            hot = i == 1
            r = skia.Rect.MakeXYWH(x - w * .43, y + h / 2 + 8, w * .86, 42)
            if hot:
                c.drawRoundRect(r.makeOutset(14, 14), 40, 40, glow(fill(MINT, a=.9), 30))
            c.drawRoundRect(r, 21, 21, fill(MINT if hot else AQUA))
        y += h + 58


def heart(x, y, s):
    q = skia.Path()
    q.moveTo(x, y + s * .92)
    q.cubicTo(x - s * 1.5, y - s * .05, x - s * .86, y - s * 1.12, x, y - s * .36)
    q.cubicTo(x + s * .86, y - s * 1.12, x + s * 1.5, y - s * .05, x, y + s * .92)
    q.close()
    return q


def pulse(c):
    """B: 점이 심장인 i, 기둥을 심장 박동이 지난다."""
    ground(c, "#1c6a66", "#06191c")
    x = N / 2
    c.drawPath(heart(x, 418, 186), glow(fill(CORAL, a=.55), 46))
    c.drawPath(heart(x, 418, 186), fill("#ff8a70", "#f2473f", box=(x, 260, x, 600)))
    c.drawRoundRect(skia.Rect.MakeXYWH(x - 118, 680, 236, 580), 118, 118, fill(IVORY, "#dcefe6", box=(x, 680, x, 1260)))
    q = skia.Path()
    for i, (a, b) in enumerate(((250, 990), (590, 990), (668, 880), (776, 1130), (880, 800), (958, 990), (1350, 990))):
        (q.lineTo if i else q.moveTo)(a, b)
    c.drawPath(q, line(fill("#0a2a2c"), 92))
    c.drawPath(q, line(fill(MINT, AQUA, box=(250, 990, 1350, 990)), 46))


def person(c):
    """C: 두 팔을 벌린 사람 i. 팔이 몸을 감싸는 하트 모양의 선이 된다."""
    ground(c, "#2a6fa0", "#0a1a30")
    x = N / 2
    c.drawCircle(x, 462, 128, fill(IVORY))
    q = skia.Path()                                      # 하트처럼 올라간 두 팔
    q.moveTo(x, 1290)
    q.cubicTo(x - 700, 900, x - 560, 330, x - 330, 420)
    q.moveTo(x, 1290)
    q.cubicTo(x + 700, 900, x + 560, 330, x + 330, 420)
    c.drawPath(q, line(fill(MINT, AQUA, box=(300, 400, 1300, 1290)), 112))
    c.drawRoundRect(skia.Rect.MakeXYWH(x - 92, 660, 184, 440), 92, 92, fill(IVORY))


def picture(draw):
    s = skia.Surface(N, N)
    draw(s.getCanvas())
    return s.makeImageSnapshot()


def sheet(ims, names, out):
    """둥글게 잘린 모습과 작은 크기에서의 모습."""
    s = skia.Surface(1800, 860)
    c = s.getCanvas()
    c.clear(C("#ffffff"))
    f = lambda z, b="Bold": skia.Font(skia.Typeface.MakeFromFile(str(ROOT / f"health/fonts/Pretendard-{b}.otf")), z)
    lin = skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear)

    def round_(im, x, y, d):
        c.save()
        c.clipPath(skia.Path.Circle(x + d / 2, y + d / 2, d / 2), True)
        c.drawImageRect(im.withDefaultMipmaps(), skia.Rect.MakeXYWH(x, y, d, d), lin)
        c.restore()
    for i, (im, n) in enumerate(zip(ims, names)):
        x = 60 + i * 580
        c.drawString(n, x + 260 - f(40).measureText(n) / 2, 70, f(40), fill("#0c1822"))
        round_(im, x + 40, 110, 440)
        round_(im, x + 60, 610, 96)
        c.drawString("I health", x + 176, 652, f(38), fill("#0c1822"))
        c.drawString("3D anatomy, explained", x + 176, 692, f(26, "Medium"), fill("#66727c"))
        round_(im, x + 60, 750, 48)
        c.drawString("comment size", x + 124, 783, f(24, "Medium"), fill("#66727c"))
    s.makeImageSnapshot().save(out, skia.kPNG)


if __name__ == "__main__":
    out = Path(sys.argv[1])
    out.mkdir(parents=True, exist_ok=True)
    kinds = {"1_spine": spine, "2_pulse": pulse, "3_person": person}
    ims = {k: picture(d) for k, d in kinds.items()}
    for k, im in ims.items():
        im.resize(800, 800, skia.SamplingOptions(skia.CubicResampler.Mitchell())).save(str(out / f"ihealth_{k}.png"), skia.kPNG)
    sheet(ims.values(), ("1. Spine", "2. Pulse", "3. Person"), str(out / "sheet.png"))
