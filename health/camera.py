"""카메라. Blender 와 자막 합성이 같은 계산을 써서 이름표가 정확한 자리에 붙는다."""
import math

import numpy as np

SENSOR = 36.0


def eye(cam):
    """cam: (방향각, 높이각, 거리, x, y, z, 렌즈). 방향각 0 은 뒤, 90 은 왼쪽 몸, 180 은 앞."""
    az, el, d, x, y, z, _ = cam
    a, e = math.radians(az), math.radians(el)
    return np.array([x + math.sin(a) * math.cos(e) * d, y + math.cos(a) * math.cos(e) * d, z + math.sin(e) * d])


def axes(cam):
    e, t = eye(cam), np.array(cam[3:6], float)
    f = (t - e) / np.linalg.norm(t - e)
    r = np.cross(f, (0, 0, 1))
    r /= np.linalg.norm(r)
    return e, r, np.cross(r, f), f


def project(cam, p, w, h):
    e, r, u, f = axes(cam)
    q = np.asarray(p, float) - e
    k = cam[6] / SENSOR * max(w, h) / (q @ f)        # Blender 기본값: 긴 변에 센서 폭을 맞춘다
    return w / 2 + (q @ r) * k, h / 2 - (q @ u) * k


def aim(az, el, d, x, y, z, lens, left=0.0, up=0.0):
    """(x, y, z) 를 화면 가운데에서 왼쪽, 위로 옮겨 잡는다. left, up: 긴 변에 대한 비율."""
    cam = (az, el, d, x, y, z, lens)
    _, r, u, _ = axes(cam)
    t = np.array((x, y, z), float) + (r * left - u * up) * d * SENSOR / lens
    return (az, el, d, *(round(float(x), 6) for x in t), lens)      # 컴퓨터마다 끝자리가 달라 그림 이름이 어긋나는 일을 막는다
