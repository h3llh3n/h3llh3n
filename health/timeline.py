"""대본(장면 목록)을 시간표로 바꾸고, 시각마다 3D 화면의 상태를 정한다."""
import hashlib
import importlib
import json
import subprocess
from functools import lru_cache
from pathlib import Path
from types import SimpleNamespace

import numpy as np

import bilingual

from longform.render import load_voice, split      # noqa: F401  (자막 나누기를 함께 쓴다)
from shorts_factory import tts

ROOT = Path(__file__).parent
VOICE = ROOT / "voice"
CFG = {"voice": "ko-KR-Chirp3-HD-Charon", "elevenlabs_model": "eleven_multilingual_v2", "speaking_rate": 1.0, "chars_per_second": 6.4}
FPS, SLOW = 60, 15                      # 영상은 60장. 천천히 도는 해부 장면은 3D 를 15장만 그리고 사이는 움직임을 계산해 채운다 (between.py)
SIZE = {"long": (1920, 1080), "short": (1080, 1920)}
SIZE3D = {"long": (1600, 900), "short": (900, 1600)}
GAP, LEAD, TAIL = {"long": .34, "short": .16}, {"long": .5, "short": .12}, {"long": .55, "short": .22}

clamp = lambda x, a=0.0, b=1.0: max(a, min(b, x))
ease = lambda x: (lambda k: k * k * (3 - 2 * k))(clamp(x))


def raw(name):
    return importlib.import_module(f"health.topics.{name}")


def english_file(name):
    return ROOT / "en" / f"{name}.txt"


def source(name):
    """영어로 옮길 한국어 줄."""
    t, i = raw(name), json.loads((ROOT / "topics" / f"{name}.json").read_text("utf-8"))
    return bilingual.texts([t.LONG, t.SHORT, t.THUMB, i["summary"], i["short_summary"], i["short_title"], i["sources"]])


@lru_cache(None)
def topic(name):
    """영어 화면과 내레이션. 문장마다 한국어 원문을 ko 에 둔다."""
    t = raw(name)
    table, en = bilingual.table(english_file(name), source(name))
    both = lambda x: [dict(bilingual.swap(s, table), ko=s["say"], youtube_ko=s.get("youtube")) for s in x]
    return SimpleNamespace(NAME=t.NAME, LONG=both(t.LONG), SHORT=both(t.SHORT), THUMB=bilingual.swap(t.THUMB, table), EN=en, table=table)


def shots(t, kind):
    return t.LONG if kind == "long" else t.SHORT


def voice_file(name, text):
    return VOICE / name / (hashlib.sha256(text.encode()).hexdigest()[:16] + ".mp3")


def make_voices(name):
    t = topic(name)
    lines = [x for k in SIZE for s in shots(t, k) for x in s["say"] + s["ko"]]
    (VOICE / name).mkdir(parents=True, exist_ok=True)
    for text in lines:
        p = voice_file(name, text)
        if p.exists():
            continue
        v = tts.synthesize(text, CFG)
        if v is None:
            raise SystemExit("목소리 설정이 없습니다")
        subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(tts.SR), "-ac", "1", "-i", "-", "-b:a", "96k", str(p)], input=v.astype(np.float32).tobytes(), check=True)
    return lines


def plan(name, kind, dub=False):
    """장면마다 시작, 길이, 문장별 (시작, 길이). 영어와 한국어 중 긴 쪽에 맞춘다. dub: 한국어 음성을 돌려준다."""
    def heard(text):
        p = voice_file(name, text)
        v = load_voice(p) if p.exists() else None
        return v, len(v) / tts.SR if v is not None else tts.estimate(text, CFG)
    t, out, voices = 0.0, [], []
    for sh in shots(topic(name), kind):
        s, u, marks = dict(sh), sh.get("lead", LEAD[kind]), []
        for text, ko in zip(s["say"], s["ko"]):
            (v, d), (k, e) = heard(text), heard(ko)
            d = bilingual.slot(d, e)
            if dub:
                v = bilingual.squeeze(k, tts.SR, d) if k is not None else None
            if v is not None:
                voices.append((t + u, v))
            marks.append((u, d))
            u += d + GAP[kind]
        s.update(start=t, marks=marks, dur=u - GAP[kind] + s.get("tail", TAIL[kind]))
        t += s["dur"]
        out.append(s)
    return out, voices, t


def at(s, i):
    """i 번째 문장이 시작하는 시각. 1.5 는 두 번째 문장의 한가운데, 음수는 장면 시작."""
    if i < 0:
        return 0.0
    n = min(int(i), len(s["marks"]) - 1)
    a, d = s["marks"][n]
    return a + d * (i - n)


def state(s, t):
    """그 시각의 (장면 이름, 카메라, 값). keys: [(문장, {바꿀 값, cam, over(걸리는 초)})]"""
    cam, val = None, {}
    for i, ch in s["keys"]:
        u = t - at(s, i)
        if u < 0:
            break
        k = 1.0 if cam is None or ch.get("over") == 0 else ease(u / ch.get("over", 1.8))      # over=0: 바로 바뀐다
        c = ch.get("cam", cam)
        cam = c if cam is None else tuple(a + (b - a) * k for a, b in zip(cam, c))
        for n, v in ch.items():
            if n not in ("cam", "over"):
                o = val.get(n, 0)
                val[n] = v if isinstance(v, str) or isinstance(o, str) else o + (v - o) * k
    if "walk" in s or val.get("a") == "walk":                               # 57장(0.95초)에 두 걸음. 딱 떨어져야 같은 그림을 다시 쓴다
        w = f"walk{round(round(t * FPS) % 57 / 57, 4)}"
        val.update(a=w, b=w, k=0)
    return s["view"], tuple(round(x, 3) for x in cam), {k: v if isinstance(v, str) else round(v, 3) for k, v in sorted(val.items())}


def bracket(s, t):
    """시각 t 의 화면을 만들 두 3D 그림의 시각과 그 사이 비율. 사람이 움직이거나 모양이 빨리 변하면 60장을 모두 그린다."""
    d = s["dur"]
    n = round(min(max(t, 0), d) * FPS)
    m = n // (FPS // SLOW) * (FPS // SLOW)
    a, b = min(m / FPS, d), min((m + FPS // SLOW) / FPS, d)
    if n == m:
        return a, a, 0.0
    A, B = state(s, a)[2], state(s, b)[2]
    if s["view"] == "figure" or sum(1.0 if isinstance(v, str) and v != B.get(k) else 0.0 if isinstance(v, str) else abs(v - B.get(k, 0)) for k, v in A.items()) > .05:
        return min(n / FPS, d), min(n / FPS, d), 0.0
    return a, b, (n - m) / (FPS // SLOW)


def key(st, kind):
    return hashlib.sha256(json.dumps([st, SIZE3D[kind]], sort_keys=True).encode()).hexdigest()[:20]


def frames(name):
    """그려야 하는 3D 그림 목록 [(이름, 종류, 상태)]. 같은 그림은 한 번만 그린다."""
    seen = {}
    for kind in SIZE:
        for s in plan(name, kind)[0]:
            for n in range(int(s["dur"] * FPS) + 2):
                for u in bracket(s, n / FPS)[:2]:
                    st = state(s, u)
                    seen.setdefault(key(st, kind), (kind, st))
    st = topic(name).THUMB["state"]
    seen.setdefault(key(st, "long"), ("long", st))
    return sorted(((k, *v) for k, v in seen.items()), key=lambda x: (x[2][0], x[1]))
