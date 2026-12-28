"""python -m eng.voice <이야기>          내레이션 (GitHub Actions 에서 실행)
python -m eng.voice audition           목소리 후보 샘플
채널 주인 본인의 음색만 입힌다 (shorts_factory/my_voice.py, 비밀 값 MY_VOICE). 다른 사람의 목소리는 흉내 내거나 복제하지 않는다.
001, 002 는 그 전에 Google 기본 목소리로 만들었고 다시 만들지 않는다."""
import hashlib
import importlib
import subprocess
import sys
from pathlib import Path

import numpy as np

from shorts_factory import my_voice, tts

ROOT = Path(__file__).parent
CFG = {"voice": my_voice.BASE, "speaking_rate": .95}
OLD = {"comet": "ko-KR-Chirp3-HD-Enceladus", "pioneer": "ko-KR-Chirp3-HD-Enceladus"}
CANDIDATES = ["Charon", "Iapetus", "Algenib", "Orus", "Enceladus", "Schedar", "Umbriel", "Sadaltager"]
SAMPLE = "범인은, 눈에 보이지 않는 곳에 있었습니다. 오늘의 사건. 금속은 왜 지치는가."


def path(text, sid):
    voice = OLD.get(sid, "my-voice/" + my_voice.BASE)
    return ROOT / "voice" / sid / (hashlib.sha256(f"{voice}|{CFG['speaking_rate']}|{text}".encode()).hexdigest()[:16] + ".mp3")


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
    if sid in OLD:
        raise SystemExit("이미 올린 영상의 음성은 다시 만들지 않습니다")
    if not my_voice.on() or tts.provider() != "google":        # 다른 목소리가 본인 목소리로 기록되지 않게 멈춘다
        raise SystemExit("MY_VOICE 와 GOOGLE_TTS_API_KEY 가 있어야 하고 ElevenLabs 설정은 없어야 합니다")
    for _, lines in importlib.import_module(f"eng.stories.{sid}").SCENES:
        for x in lines:
            if not path(x, sid).exists():
                write(path(x, sid), tts.synthesize(x, CFG))


if __name__ == "__main__":
    main(sys.argv[1])
