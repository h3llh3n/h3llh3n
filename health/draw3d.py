"""python -m health.draw3d <주제> <몇 번째> <전부 몇 개> [미리 보기 배율]  3D 그림을 나눠 그린다. bpy 가 필요하다."""
import sys
import time
from pathlib import Path

from . import timeline


def run(jobs, out, scale=1.0, samples=8):
    from . import stage          # bpy 는 그릴 때만 필요하다
    out.mkdir(parents=True, exist_ok=True)
    now, st = None, None
    for i, (k, kind, (view, cam, val)) in enumerate(jobs):
        p = out / f"{k}.webp"
        if p.exists():
            continue
        if now != (view, kind):
            now = (view, kind)
            st = stage.Stage(view, tuple(int(x * scale) for x in timeline.SIZE3D[kind]), samples)
        a = time.time()
        tmp = out / f"tmp-{k}.webp"
        st.render(cam, val, tmp)
        tmp.rename(p)
        if i % 20 == 0:
            print(f"{i + 1}/{len(jobs)} {view} {time.time() - a:.1f}초", flush=True)


def missing(f, out):
    return [x for x in f if not (out / f"{x[0]}.webp").exists()]


def part(f, n, m):
    return f[n::m]              # 오래 걸리는 장면이 한 대에 몰리지 않게 번갈아 나눈다


if __name__ == "__main__":
    name, n, m = sys.argv[1], int(sys.argv[2]), int(sys.argv[3])
    print(len(missing(timeline.frames(name), Path("out/3d") / name)), "장을 새로 그린다", flush=True)
    run(part(missing(timeline.frames(name), Path("out/3d") / name), n, m), Path("out/3d") / name, float(sys.argv[4]) if len(sys.argv) > 4 else 1.0)
