"""python -m shorts_factory.stills <대본 id>  문장마다 처음, 가운데, 끝 모습을 한 장으로 모아 본다."""
import sys

import skia

from . import render, schema


def make(sid, out, at=(.12, .5, .93)):
    q = schema.load_quotes()
    s = schema.load_scripts(q)[sid]
    cfg = schema.load_config()
    shots = render.timeline(s, q, cfg)[0]
    w, h = 270, 480
    sheet = skia.Surface(w * len(shots), h * len(at))
    f = skia.Surface(render.W, render.H)
    for i, x in enumerate(shots):
        for j, k in enumerate(at):
            render.draw(f.getCanvas(), shots, s.title, x.start + x.dur * k, cfg)
            sheet.getCanvas().drawImageRect(f.makeImageSnapshot(), skia.Rect.MakeXYWH(i * w, j * h, w, h),
                                            skia.SamplingOptions(skia.FilterMode.kLinear, skia.MipmapMode.kLinear))
    sheet.makeImageSnapshot().save(out, skia.kJPEG)


if __name__ == "__main__":
    make(sys.argv[1], f"out/{sys.argv[1]}.jpg")
    print(f"out/{sys.argv[1]}.jpg")
