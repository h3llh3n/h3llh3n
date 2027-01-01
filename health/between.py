"""3D 그림 두 장 사이의 화면을 만든다. 점마다 어디로 움직였는지 계산해서 옮기므로 겹쳐 보이지 않는다."""
from functools import lru_cache

import cv2
import numpy as np

cv2.setNumThreads(1)                         # 여러 프로세스가 나눠 만든다
DIS = cv2.DISOpticalFlow_create(cv2.DISOPTICAL_FLOW_PRESET_MEDIUM)


def gray(a):
    return ((a[..., :3] @ np.float32([.114, .587, .299]) + (1 - a[..., 3]) * .12) * 255).clip(0, 255).astype(np.uint8)


@lru_cache(4)
def load(p):
    """알파를 곱해 둔 BGRA."""
    a = cv2.imread(p, cv2.IMREAD_UNCHANGED).astype(np.float32) / 255
    if a.shape[2] == 3:                      # 화면을 꽉 채운 그림은 투명도 없이 저장된다
        a = np.dstack([a, np.ones(a.shape[:2], np.float32)])
    a[..., :3] *= a[..., 3:]
    return a


@lru_cache(2)
def flows(p, q):
    a, b = gray(load(p)), gray(load(q))
    return DIS.calc(a, b, None), DIS.calc(b, a, None)


def middle(p, q, t):
    """p 에서 q 로 t(0~1) 만큼 간 그림. RGBA, 알파를 곱한 값."""
    (a, b), (f, g) = (load(p), load(q)), flows(p, q)
    h, w = a.shape[:2]
    x, y = np.meshgrid(np.arange(w, dtype=np.float32), np.arange(h, dtype=np.float32))
    u, v = -(1 - t) * t * f + t * t * g, (1 - t) ** 2 * f - t * (1 - t) * g
    warp = lambda i, m: cv2.remap(i, x + m[..., 0], y + m[..., 1], cv2.INTER_LINEAR, borderMode=cv2.BORDER_REPLICATE)
    out = ((1 - t) * warp(a, u) + t * warp(b, v)) * 255
    return np.ascontiguousarray(out.clip(0, 255).astype(np.uint8)[..., [2, 1, 0, 3]])
