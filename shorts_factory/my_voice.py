"""채널 주인의 음색을 입힌다 (OpenVoice V2, MIT). 비밀 값 MY_VOICE 가 있을 때만 켜진다.

Google 내레이션(BASE)의 발음과 억양은 그대로 두고 음색만 바꾼다. MY_VOICE 는 본인 녹음에서 뽑은 음색 숫자라서
저장소에 올리지 않는다. 바탕 목소리의 음색(my_voice_base.json)은 Google 기본 목소리에서 뽑은 것이다.

python -m shorts_factory.my_voice extract <녹음.wav 22050Hz 모노>   MY_VOICE 값을 출력
"""
import base64
import functools
import hashlib
import json
import os
import sys
from pathlib import Path

import numpy as np

BASE = "ko-KR-Chirp3-HD-Charon"         # 모든 채널이 같은 바탕을 써야 같은 목소리가 된다
BASE_EN = "en-US-Chirp3-HD-Charon"      # 영어 내레이션의 바탕
URL = "https://huggingface.co/myshell-ai/OpenVoiceV2/resolve/f36e7edfe1684461a8343844af60babc2efbb727/converter/checkpoint.pth"
SHA = "9652c27e92b6b2a91632590ac9962ef7ae2b712e5c5b7f4c34ec55ee2b37ab9e"
CACHE = Path.home() / ".cache/openvoice/checkpoint.pth"
SR, FFT, HOP = 22050, 1024, 256
MODEL = dict(zero_g=True, inter_channels=192, hidden_channels=192, filter_channels=768, n_heads=2, n_layers=6, kernel_size=3,
             p_dropout=.1, resblock="1", resblock_kernel_sizes=[3, 7, 11], resblock_dilation_sizes=[[1, 3, 5]] * 3,
             upsample_rates=[8, 8, 2, 2], upsample_initial_channel=512, upsample_kernel_sizes=[16, 16, 4, 4], gin_channels=256)

SAMPLE = ("The morning ferry left the harbor a little late, and the passengers stood along the rail, watching the town grow small behind them.",
          "Nobody spoke for a while. Then an old man laughed, pointed at the gulls, and said that they had never once paid for a ticket.",
          "By noon the wind had changed. Clouds gathered over the hills, and a quiet, steady rain began to fall on the water.")


def on():
    return bool(os.environ.get("MY_VOICE"))


def resample(x, a, b):
    n = round(len(x) * b / a)
    f = np.fft.rfft(x)
    out = np.zeros(n // 2 + 1, complex)
    k = min(len(f), len(out))
    out[:k] = f[:k]
    return (np.fft.irfft(out, n) * n / len(x)).astype(np.float32)


@functools.cache
def model():
    import torch
    if not hasattr(torch.jit, "script"):        # 새 torch 에는 없다. 속도용 장식이라 없어도 결과는 같다
        torch.jit.script = lambda f: f
    from openvoice.models import SynthesizerTrn
    if not CACHE.exists():
        import requests
        r = requests.get(URL, timeout=300)
        r.raise_for_status()
        CACHE.parent.mkdir(parents=True, exist_ok=True)
        CACHE.write_bytes(r.content)
    if hashlib.sha256(CACHE.read_bytes()).hexdigest() != SHA:
        CACHE.unlink()
        raise RuntimeError("OpenVoice 모델 파일이 확인된 것과 다릅니다")
    m = SynthesizerTrn(0, FFT // 2 + 1, n_speakers=0, **MODEL).eval()
    m.load_state_dict(torch.load(CACHE, map_location="cpu", weights_only=True)["model"])
    return m


def spec(x):
    import torch
    p = (FFT - HOP) // 2
    y = torch.nn.functional.pad(torch.from_numpy(np.array(x, np.float32))[None, None], (p, p), mode="reflect")[0]
    s = torch.stft(y, FFT, HOP, FFT, torch.hann_window(FFT), center=False, return_complex=True)
    return torch.sqrt(s.real ** 2 + s.imag ** 2 + 1e-6)


def tone(parts):
    """10초 안팎의 조각들에서 뽑은 평균 음색 (256개 숫자)."""
    import torch
    with torch.no_grad():
        return torch.stack([model().ref_enc(spec(p).transpose(1, 2)) for p in parts]).mean(0)[0].numpy()


def encode(v):
    return base64.b64encode(np.asarray(v, "<f4").tobytes()).decode()


def decode(s):
    v = np.frombuffer(base64.b64decode("".join(s.split())), "<f4")
    if v.shape != (256,) or not np.isfinite(v).all():
        raise RuntimeError("MY_VOICE 값이 잘못됐습니다. 빠진 글자 없이 다시 등록하세요")
    return v


@functools.cache
def base(name=BASE):
    """바탕 목소리의 음색. 파일에 없으면(영어를 처음 쓸 때) 예문을 읽혀서 뽑는다."""
    known = json.loads(Path(__file__).with_name("my_voice_base.json").read_text("utf-8"))
    if name in known:
        return decode(known[name])
    from . import tts
    v = tone([resample(tts.google(s, name, 1.0), tts.SR, SR) for s in SAMPLE])
    print(f"바탕 음색 {name}: {encode(v)}")          # Google 기본 목소리의 값이라 비밀이 아니다. my_voice_base.json 에 넣으면 다시 뽑지 않는다
    return v


def apply(x, sr, name=BASE):
    import torch
    g = lambda v: torch.from_numpy(v.copy())[None, :, None]
    s = spec(resample(x, sr, SR))
    with torch.no_grad():
        y = model().voice_conversion(s, torch.LongTensor([s.size(-1)]), sid_src=g(base(name)), sid_tgt=g(decode(os.environ["MY_VOICE"])), tau=.3)[0][0, 0].numpy()
    y = resample(y, SR, sr)
    rms = lambda a: np.sqrt((a ** 2).mean()) + 1e-9
    y *= rms(x) / rms(y)                        # 원래 내레이션과 같은 크기로
    return y * min(1, .98 / np.abs(y).max())


if __name__ == "__main__":
    import wave
    with wave.open(sys.argv[2]) as w:
        assert w.getframerate() == SR and w.getnchannels() == 1
        x = np.frombuffer(w.readframes(w.getnframes()), np.int16) / 32768
    x = x / np.abs(x).max() * .9
    f = np.sqrt((x[:len(x) // 512 * 512].reshape(-1, 512) ** 2).mean(1))
    x = x[:len(f) * 512].reshape(-1, 512)[f > f.max() * .02].ravel()        # 쉬는 부분 빼기
    print(encode(tone([x[i:i + 10 * SR] for i in range(0, len(x) - 3 * SR, 10 * SR)])))
