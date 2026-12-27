"""python -m eng.voice <이야기>          내레이션 (GitHub Actions 에서 실행)
python -m eng.voice audition           목소리 후보 샘플
특정 성우를 흉내 내거나 복제하지 않고, Google 의 기본 목소리 중 낮고 차분한 것을 쓴다."""
import hashlib
import os
import importlib
import subprocess
import sys
from pathlib import Path

import numpy as np

from shorts_factory import tts

ROOT = Path(__file__).parent
CFG = {"voice": "ko-KR-Chirp3-HD-" + os.environ.get("ENG_VOICE", "Enceladus"), "speaking_rate": .95}
CANDIDATES = ["Charon", "Iapetus", "Algenib", "Orus", "Enceladus", "Schedar", "Umbriel", "Sadaltager"]
SAMPLE = "범인은, 눈에 보이지 않는 곳에 있었습니다. 오늘의 사건. 금속은 왜 지치는가."


def path(text, sid):
    return ROOT / "voice" / sid / (hashlib.sha256(f"{CFG['voice']}|{CFG['speaking_rate']}|{text}".encode()).hexdigest()[:16] + ".mp3")


def write(p, v):
    if v is None:
        raise SystemExit("목소리 설정이 없습니다")
    p.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(tts.SR), "-ac", "1", "-i", "-", "-b:a", "128k", str(p)], input=v.astype(np.float32).tobytes(), check=True)


def read(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(p), "-f", "f32le", "-ac", "1", "-ar", str(tts.SR), "-"], stdout=subprocess.PIPE, check=True).stdout, np.float32)


def main(sid):
    if sid == "audition":
        for v in CANDIDATES:
            p = ROOT / "voice" / "audition" / f"{v}.mp3"
            if not p.exists():
                write(p, tts.synthesize(SAMPLE, {"voice": f"ko-KR-Chirp3-HD-{v}", "speaking_rate": .95}))
        return
    for _, lines in importlib.import_module(f"eng.stories.{sid}").SCENES:
        for x in lines:
            if not path(x, sid).exists():
                write(path(x, sid), tts.synthesize(x, CFG))


if __name__ == "__main__":
    main(sys.argv[1])
