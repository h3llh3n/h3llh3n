"""python -m mystery.voice <이야기>   채널 주인의 목소리로 내레이션을 만든다 (GitHub Actions 에서 실행)"""
import hashlib
import importlib
import subprocess
import sys
from pathlib import Path

import numpy as np

from shorts_factory import my_voice, tts

ROOT = Path(__file__).parent
CFG = {"voice": my_voice.BASE, "speaking_rate": .9}


def script(sid):
    return importlib.import_module(f"mystery.stories.{sid}").SCENES


def path(text, sid):
    text = text.lstrip("*")
    return ROOT / "voice" / sid / (hashlib.sha256(f"own|{CFG['speaking_rate']}|{text}".encode()).hexdigest()[:16] + ".mp3")


def read(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(p), "-f", "f32le", "-ac", "1", "-ar", str(tts.SR), "-"], stdout=subprocess.PIPE, check=True).stdout, np.float32)


def main(sid):
    if not my_voice.on():
        raise SystemExit("MY_VOICE 가 없습니다. 다른 목소리로 대신 만들지 않습니다")
    keep = set()
    for _, lines in script(sid):
        for x in lines:
            p = path(x, sid)
            keep.add(p.name)
            if p.exists():
                continue
            v = tts.synthesize(x.lstrip("*"), CFG)
            if v is None:
                raise SystemExit("목소리 설정이 없습니다")
            p.parent.mkdir(parents=True, exist_ok=True)
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(tts.SR), "-ac", "1", "-i", "-", "-b:a", "128k", str(p)], input=v.astype(np.float32).tobytes(), check=True)
    for p in (ROOT / "voice" / sid).glob("*.mp3"):
        if p.name not in keep:
            p.unlink()
    print(f"{len(keep)}문장")


if __name__ == "__main__":
    main(sys.argv[1])
