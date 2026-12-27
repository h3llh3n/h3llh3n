import hashlib
import json
import os
import re
from datetime import datetime, timezone
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VIDEO = os.environ.get("EDU_VIDEO") or "snack-price"      # 만들 영상
INPUT = ROOT / "input" / VIDEO
BUILD = ROOT / "build" / VIDEO
FONT = ROOT / "assets" / "Jua.ttf"
FPS = 30
LEAD, GAP, QUIZ_GAP, TAIL = .7, .28, 2.2, .75       # 초: 장면 시작, 문장 사이, 생각할 시간, 장면 끝
VOICE_CFG = {"voice": "ko-KR-Chirp3-HD-Leda", "speaking_rate": .92, "chars_per_second": 6.0,
             "elevenlabs_model": "eleven_multilingual_v2"}
CHANNEL_ID = "UCruJ8u8lZ2jlibRZL1a2Rpw"             # @ItsSoEasy-q8b


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def load(name, base=None):
    return json.loads(((base or BUILD) / name).read_text("utf-8"))


def save(name, node):
    BUILD.mkdir(parents=True, exist_ok=True)
    (BUILD / name).write_text(json.dumps(node, ensure_ascii=False, indent=2) + "\n", "utf-8")


def sha(data):
    return hashlib.sha256(data if isinstance(data, bytes) else data.encode()).hexdigest()


def sha_json(node):
    return sha(json.dumps(node, ensure_ascii=False, sort_keys=True))


def norm(text):
    return re.sub(r"[^0-9A-Za-z가-힣]", "", text)


def stop(errors, step):
    if errors:
        raise SystemExit(f"[{step}] 중단\n" + "\n".join(f"- {e}" for e in errors))
