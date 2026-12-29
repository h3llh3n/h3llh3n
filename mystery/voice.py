"""python -m mystery.voice <이야기>   채널 주인의 목소리로 내레이션을 만든다 (GitHub Actions 에서 실행)

영어판은 같은 사람인 Google 영어 목소리(Charon)를 바탕으로 쓰고, 그 바탕의 음색을 새로 뽑아 채널 주인의 음색으로 바꾼다."""
import base64
import hashlib
import importlib
import io
import json
import os
import subprocess
import sys
import wave
from pathlib import Path

import numpy as np

from shorts_factory import my_voice, tts

ROOT = Path(__file__).parent
CFG = {"voice": my_voice.BASE, "speaking_rate": .9}
EN = {"voice": "en-US-Chirp3-HD-Charon", "speaking_rate": .92}


def story(sid): return importlib.import_module(f"mystery.stories.{sid}")
def script(sid): return story(sid).SCENES
def english(sid): return getattr(story(sid), "LANG", "ko") == "en"


def path(text, sid):
    text = text.lstrip("*")
    tag = f"own|{CFG['speaking_rate']}" if not english(sid) else f"own|{EN['voice']}|{EN['speaking_rate']}"
    return ROOT / "voice" / sid / (hashlib.sha256(f"{tag}|{text}".encode()).hexdigest()[:16] + ".mp3")


def read(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(p), "-f", "f32le", "-ac", "1", "-ar", str(tts.SR), "-"], stdout=subprocess.PIPE, check=True).stdout, np.float32)


def write(p, v):
    p.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(tts.SR), "-ac", "1", "-i", "-", "-b:a", "128k", str(p)], input=np.asarray(v, np.float32).tobytes(), check=True)


def google_en(text):
    r = tts._post(tts.URL, headers={"X-Goog-Api-Key": os.environ["GOOGLE_TTS_API_KEY"]}, timeout=60, json={
        "input": {"text": text}, "voice": {"languageCode": "en-US", "name": EN["voice"]},
        "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": 24000, "speakingRate": EN["speaking_rate"]}})
    if not r.ok:
        raise RuntimeError(f"TTS 실패 {r.status_code}: {r.text[:400]}")
    with wave.open(io.BytesIO(base64.b64decode(r.json()["audioContent"]))) as w:
        return tts._trim(tts._resample(np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768, w.getframerate()))


def make_en(sid, todo):
    raw = {x: google_en(x) for x in todo}
    f = ROOT / "voice" / "base_en.json"                 # Google 목소리의 음색이라 공개해도 된다 (MY_VOICE 가 아니다)
    if not f.exists():
        x = my_voice.resample(np.concatenate(list(raw.values())), tts.SR, my_voice.SR); n = 10 * my_voice.SR
        if len(x) < 6 * n: raise SystemExit("바탕 음색을 뽑기에 문장이 모자랍니다")
        f.write_text(json.dumps({EN["voice"]: my_voice.encode(my_voice.tone([x[i:i + n] for i in range(0, len(x) - n + 1, n)]))}) + "\n", "utf-8")
    src = my_voice.decode(json.loads(f.read_text("utf-8"))[EN["voice"]])
    for x, v in raw.items(): write(path(x, sid), tts._trim(my_voice.apply(v, tts.SR, src)))
    first = [x.lstrip("*") for x in script(sid)[0][1]]
    if all(x in raw for x in first):                    # 비교해 들어 볼 수 있게 음색을 바꾸지 않은 첫 장면도 남긴다
        write(ROOT / "samples" / f"{sid}-google.mp3", np.concatenate([np.concatenate([raw[x], np.zeros(tts.SR // 2, np.float32)]) for x in first]))


def main(sid):
    if not my_voice.on():
        raise SystemExit("MY_VOICE 가 없습니다. 다른 목소리로 대신 만들지 않습니다")
    lines = [x.lstrip("*") for _, ls in script(sid) for x in ls]
    todo = [x for x in dict.fromkeys(lines) if not path(x, sid).exists()]
    if english(sid):
        if todo: make_en(sid, todo)
    else:
        for x in todo:
            v = tts.synthesize(x, CFG)
            if v is None: raise SystemExit("목소리 설정이 없습니다")
            write(path(x, sid), v)
    keep = {path(x, sid).name for x in lines}
    for p in (ROOT / "voice" / sid).glob("*.mp3"):
        if p.name not in keep: p.unlink()
    print(f"{len(keep)}문장")


if __name__ == "__main__":
    main(sys.argv[1])
