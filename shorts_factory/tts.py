"""Google Cloud Text-to-Speech 내레이션. 키가 없으면 자막+음악만으로 만든다."""
import base64
import io
import os
import re
import wave

import numpy as np
import requests

URL = "https://texttospeech.googleapis.com/v1/text:synthesize"
SR = 44100


def estimate(text, cfg):
    return max(2.4, len(re.sub(r"\s", "", text)) / cfg["chars_per_second"] + .6)


def _resample(x, sr):
    n = int(len(x) * SR / sr)
    return np.interp(np.arange(n) * sr / SR, np.arange(len(x)), x).astype(np.float32)


def _trim(x, level=.006):
    loud = np.flatnonzero(np.abs(x) > level)
    return x[max(0, loud[0] - 1500):loud[-1] + 3000] if len(loud) else x


def synthesize(text, cfg):
    """float32 mono 44.1kHz. 키가 없으면 None."""
    key = os.environ.get("GOOGLE_TTS_API_KEY")
    if not key:
        return None
    r = requests.post(URL, headers={"X-Goog-Api-Key": key}, timeout=60, json={
        "input": {"text": text},
        "voice": {"languageCode": "ko-KR", "name": cfg["voice"]},
        "audioConfig": {"audioEncoding": "LINEAR16", "sampleRateHertz": 24000,
                        "speakingRate": cfg["speaking_rate"]}})
    if not r.ok:
        raise RuntimeError(f"TTS 실패 {r.status_code}: {r.text[:400]}")
    with wave.open(io.BytesIO(base64.b64decode(r.json()["audioContent"]))) as w:
        pcm = np.frombuffer(w.readframes(w.getnframes()), np.int16).astype(np.float32) / 32768
        return _trim(_resample(pcm, w.getframerate()))
