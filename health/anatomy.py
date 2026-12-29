"""인체 3D 모형 자료. BodyParts3D (c) The Database Center for Life Science, CC BY 4.0.

npm 에 올라온 묶음(@dagno/anatomy-model)을 정해진 판으로만 받아 쓴다. 단위는 10cm, 앞은 -y, 위는 +z.
"""
import gzip
import hashlib
import io
import json
import os
import re
import tarfile
import urllib.request
from functools import lru_cache
from pathlib import Path

import numpy as np

URL = "https://registry.npmjs.org/@dagno/anatomy-model/-/anatomy-model-0.1.2.tgz"
SHA = "b9fd81e62a45a24fd5fba7d04da9b0f404a41d40c62afbfe77ec6c8cb929f99f"
CREDIT = "BodyParts3D, © The Database Center for Life Science licensed under CC Attribution 4.0 International"
HOME = Path(os.environ.get("ANATOMY_DIR", Path.home() / ".cache/anatomy-model-0.1.2"))


def fetch():
    if (HOME / "atlas.json").exists():
        return HOME
    raw = urllib.request.urlopen(URL, timeout=300).read()
    if hashlib.sha256(raw).hexdigest() != SHA:
        raise SystemExit("인체 모형 파일이 정해 둔 것과 다릅니다")
    HOME.mkdir(parents=True, exist_ok=True)
    with tarfile.open(fileobj=io.BytesIO(raw)) as t:
        files = {Path(m.name).name: t.extractfile(m).read() for m in t.getmembers() if m.isfile() and "/model/" in m.name}
    for n in sorted(files, key=lambda n: n == "atlas.json"):        # atlas.json 을 마지막에 써서 받다 만 폴더를 구별한다
        (HOME / n).write_bytes(files[n])
    return HOME


@lru_cache(1)
def atlas():
    return json.loads((fetch() / "atlas.json").read_text("utf-8"))


@lru_cache(None)
def _chunk(i):
    return gzip.decompress((HOME / atlas()["chunks"][i]["gzip"]).read_bytes())


def parts(pattern, system=None):
    return [p for p in atlas()["parts"] if re.search(pattern, p["name"], re.I) and system in (None, p["system"])]


def mesh(p):
    b = _chunk(p["chunk"])
    v = np.frombuffer(b, "<f4", p["vertexCount"] * 3, p["positions"]).reshape(-1, 3)
    f = np.frombuffer(b, "<u4", p["indexCount"], p["indices"]).reshape(-1, 3)
    return np.stack([v[:, 0], -v[:, 2], v[:, 1]], 1).astype(float) * 10, f


@lru_cache(1)
def disc_frame():
    """4번과 5번 허리뼈 사이 디스크의 기울기(M)와 가운데(c)."""
    v, _ = mesh(parts("^Intervertebral disk of fourth lumbar", "skeletal")[0])
    c = v.mean(0)
    n = np.linalg.svd(v - c, full_matrices=False)[2][2]
    n *= np.sign(n[2])
    x = np.cross((0, 1, 0), n)
    x /= np.linalg.norm(x)
    return np.stack([x, np.cross(n, x), n], 1), c


def disc_point(p):
    """디스크 기준 자리(오른쪽 -x, 뒤 +y, 위 +z)를 몸 전체의 자리로."""
    M, c = disc_frame()
    return np.asarray(p, float) @ M.T + c
