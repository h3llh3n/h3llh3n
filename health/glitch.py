"""한 장만 튀거나 깨진 화면을 찾는다: 앞뒤 장끼리는 비슷한데 가운데 장만 다른 곳. python -m health.glitch <영상>"""
import subprocess
import sys

import numpy as np

W, H, LIMIT = 480, 480, 30


def odd(frames):
    """[(몇 번째 장, 차이)]. 가운데 장의 색이 앞 장과 뒤 장 사이를 얼마나 벗어나는지 본다. 빠른 움직임은 여러 장이 이어서 벗어나고, 깨진 그림은 한 장만 벗어난다."""
    out, q = [0.0], []
    for n, f in enumerate(frames):
        q = q[-2:] + [f.astype(np.int16)]
        if len(q) == 3:
            a, m, c = q
            x = np.maximum(m - np.maximum(a, c), np.minimum(a, c) - m).clip(0).mean(2)
            x = x.reshape(H // 16, 16, W // 16, 16).mean((1, 3)).max()
            out.append(float(x))
    near = lambda k: max([12.0] + [out[k + o] for o in (-2, -1, 1, 2) if 0 <= k + o < len(out)])
    return [(k, round(x)) for k, x in enumerate(out) if x > LIMIT and x > 2.2 * near(k)]


def read(path):
    p = subprocess.Popen(["ffmpeg", "-v", "error", "-i", str(path), "-vf", f"scale={W}:{H}", "-f", "rawvideo", "-pix_fmt", "rgb24", "-"], stdout=subprocess.PIPE)
    while len(b := p.stdout.read(W * H * 3)) == W * H * 3:
        yield np.frombuffer(b, np.uint8).reshape(H, W, 3)


if __name__ == "__main__":
    print(odd(read(sys.argv[1])))
