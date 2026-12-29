"""내레이션. ElevenLabs(내 목소리)가 설정돼 있으면 우선 쓰고, 없으면 Google TTS 를 쓴다.
MY_VOICE 가 있으면 Google 음성에 채널 주인의 음색을 입힌다 (my_voice.py).

둘 다 없으면 자막+음악만으로 만든다.
"""
import base64
import io
import os
import re
import subprocess
import time
import wave

import numpy as np
import requests

from . import my_voice

ELEVEN = "https://api.elevenlabs.io/v1/text-to-speech/"
URL = "https://texttospeech.googleapis.com/v1/text:synthesize"
SR = 44100


def korean(text):
    return bool(re.search("[가-힣]", text))


def estimate(text, cfg):
    return max(2.4 if korean(text) else 1.2, len(re.sub(r"\s", "", text)) / (cfg["chars_per_second"] if korean(text) else 12.5) + (.6 if korean(text) else .3))


def _resample(x, sr):
    n = int(len(x) * SR / sr)
    return np.interp(np.arange(n) * sr / SR, np.arange(len(x)), x).astype(np.float32)


def _trim(x, level=.006):
    loud = np.flatnonzero(np.abs(x) > level)
    return x[max(0, loud[0] - 1500):loud[-1] + 3000] if len(loud) else x


def provider():
    key, voice = os.environ.get("ELEVENLABS_API_KEY"), os.environ.get("ELEVENLABS_VOICE_ID")
    if key and voice:
        return "elevenlabs"
    if key or voice:                    # 반쪽 설정이면 엉뚱한 목소리로 올리지 말고 멈춘다
        raise RuntimeError("ELEVENLABS_API_KEY 와 ELEVENLABS_VOICE_ID 를 둘 다 설정하세요")
    return "google" if os.environ.get("GOOGLE_TTS_API_KEY") else None


def _post(url, **k):
    """요청이 몰리거나(429) 서버가 잠깐 아프면(5xx) 쉬었다가 다시 시도한다."""
    for wait in (10, 20, 40, 60, 60, None):
        r = requests.post(url, **k)
        if r.ok or wait is None or not (r.status_code == 429 or r.status_code >= 500):
            return r
        time.sleep(wait)


def _eleven(text, cfg):
    r = _post(ELEVEN + os.environ["ELEVENLABS_VOICE_ID"], timeout=120,
                      params={"output_format": "mp3_44100_128"},
                      headers={"xi-api-key": os.environ["ELEVENLABS_API_KEY"]},
                      json={"text": text, "model_id": cfg["elevenlabs_model"]})
    if not r.ok:
        raise RuntimeError(f"ElevenLabs 실패 {r.status_code}: {r.text[:400]}")
    pcm = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", "-", "-f", "f32le", "-ac", "1", "-ar", str(SR), "-"],
                         input=r.content, stdout=subprocess.PIPE, check=True).stdout
    return _trim(np.frombuffer(pcm, np.float32))


def google(text, voice, rate):
    """Google 음성 그대로 (float32, SR)."""
    r = _post(URL, headers={"X-Goog-Api-Key": os.environ["GOOGLE_TTS_API_KEY"]}, timeout=60, json={
        "input": {"text": text}, "voice": {"languageCode": voice[:5], "name": voice},
        "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": 24000, "speakingRate": rate}})
    if not r.ok:
        raise RuntimeError(f"TTS 실패 {r.status_code}: {r.text[:400]}")
    with wave.open(io.BytesIO(base64.b64decode(r.json()["audioContent"]))) as w:
        return _resample(np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768, w.getframerate())


def synthesize(text, cfg):
    """float32 mono 44.1kHz. 글이 한국어면 한국어, 아니면 영어로 읽는다. 설정된 목소리가 없으면 None."""
    who = provider()
    if who == "elevenlabs":
        return _eleven(text, cfg)
    if not who:
        return None
    ko = korean(text)
    voice = (my_voice.BASE if my_voice.on() else cfg["voice"]) if ko else my_voice.BASE_EN
    x = google(text, voice, cfg["speaking_rate"] if ko else cfg.get("speaking_rate_en", 1.0))
    return _trim(my_voice.apply(x, SR, voice) if my_voice.on() else x)
