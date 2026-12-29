"""python -m eng.voice <이야기>          내레이션 (GitHub Actions 에서 실행)
python -m eng.voice audition           목소리 후보 샘플
채널 주인 본인의 음색만 입힌다 (shorts_factory/my_voice.py, 비밀 값 MY_VOICE). 다른 사람의 목소리는 흉내 내거나 복제하지 않는다.
001, 002 는 그 전에 Google 기본 목소리로 만들었고 다시 만들지 않는다."""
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
EN = "en-US-Chirp3-HD-Charon"             # 영어 바탕. 한국어 바탕(my_voice.BASE)과 같은 사람의 영어판이고 본인 음색을 입힌다
CFG = {"voice": my_voice.BASE, "speaking_rate": .95}
OLD = {"comet": "ko-KR-Chirp3-HD-Enceladus", "pioneer": "ko-KR-Chirp3-HD-Enceladus"}
CANDIDATES = ["Charon", "Iapetus", "Algenib", "Orus", "Enceladus", "Schedar", "Umbriel", "Sadaltager"]
SAMPLE = "범인은, 눈에 보이지 않는 곳에 있었습니다. 오늘의 사건. 금속은 왜 지치는가."


def path(text, sid, lang="ko"):
    voice = "my-voice/en-base/" + EN if lang == "en" else OLD.get(sid, "my-voice/" + my_voice.BASE)
    return ROOT / "voice" / sid / (hashlib.sha256(f"{voice}|{CFG['speaking_rate']}|{text}".encode()).hexdigest()[:16] + ".mp3")


def write(p, v):
    if v is None:
        raise SystemExit("목소리 설정이 없습니다")
    p.parent.mkdir(parents=True, exist_ok=True)
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(tts.SR), "-ac", "1", "-i", "-", "-b:a", "128k", str(p)], input=v.astype(np.float32).tobytes(), check=True)


def read(p):
    return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(p), "-f", "f32le", "-ac", "1", "-ar", str(tts.SR), "-"], stdout=subprocess.PIPE, check=True).stdout, np.float32)


def tempo(x, r):
    """높낮이는 그대로 두고 r 배 빠르게"""
    if r < 1.005: return x
    return np.frombuffer(subprocess.run(["ffmpeg", "-loglevel", "error", "-f", "f32le", "-ar", str(tts.SR), "-ac", "1", "-i", "-", "-af", f"atempo={r:.4f}", "-f", "f32le", "-"], input=x.astype(np.float32).tobytes(), stdout=subprocess.PIPE, check=True).stdout, np.float32)


def squeeze(x, longest=.6, keep=.5):
    """문장 안의 너무 긴 쉼을 줄인다"""
    n = tts.SR // 100
    f = np.sqrt((x[:len(x) // n * n].reshape(-1, n) ** 2).mean(1)); q = f < f.max() * .03
    out, i = [], 0
    while i < len(q):
        j = i
        while j < len(q) and q[j] == q[i]: j += 1
        a = x[i * n:j * n]
        if q[i] and i and j < len(q) and j - i > longest * 100:
            h, r = int(keep * tts.SR / 2), n
            a, b = a[:h].copy(), a[-h:].copy(); a[-r:] *= np.linspace(1, 0, r); b[:r] *= np.linspace(0, 1, r); a = np.concatenate([a, b])
        out.append(a); i = j
    return np.concatenate(out + [x[len(q) * n:]])


def owner(x, sr):
    """영어 바탕 목소리의 음색을 빼고 본인 음색을 입힌다. my_voice 는 한국어 바탕을 쓰므로 바탕만 바꿔 부른다 (값은 Google 기본 목소리에서 뽑은 것)"""
    keep = my_voice.base
    my_voice.base = lambda *a: my_voice.decode(json.loads(Path(__file__).with_name("voice_base.json").read_text("utf-8"))[EN])
    try:
        return my_voice.apply(x, sr)
    finally:
        my_voice.base = keep


def english(text):
    """영어 문장. 한국어 전용인 tts.synthesize 대신 같은 방법으로 만든다"""
    r = tts._post(tts.URL, headers={"X-Goog-Api-Key": os.environ["GOOGLE_TTS_API_KEY"]}, timeout=60, json={
        "input": {"text": text}, "voice": {"languageCode": "en-US", "name": EN},
        "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": 24000, "speakingRate": CFG["speaking_rate"]}})
    if not r.ok:
        raise RuntimeError(f"TTS 실패 {r.status_code}: {r.text[:400]}")
    with wave.open(io.BytesIO(base64.b64decode(r.json()["audioContent"]))) as w:
        pcm = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        return squeeze(tts._trim(owner(tts._resample(pcm, w.getframerate()), tts.SR)))


def scripts(story):
    """[(언어, 장면들)]. KO 가 있는 편은 영어가 기본이고 한국어는 더빙이다"""
    return [("en", story.SCENES), ("ko", story.KO)] if hasattr(story, "KO") else [("ko", story.SCENES)]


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
    for lang, scenes in scripts(importlib.import_module(f"eng.stories.{sid}")):
        for _, lines in scenes:
            for x in lines:
                if not path(x, sid, lang).exists():
                    write(path(x, sid, lang), english(x) if lang == "en" else tts.synthesize(x, CFG))


if __name__ == "__main__":
    main(sys.argv[1])
