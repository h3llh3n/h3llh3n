"""Step 5. 음성과 자막. 음성 키는 GitHub Actions 에만 있으므로 거기서 만들어 edu/voice 에 저장한다."""
import re
import subprocess

import numpy as np

from shorts_factory import tts

from .common import ROOT, BUILD, VIDEO, VOICE_CFG, load, save, sha, stop

DIR = ROOT / "voice" / VIDEO


def path(text):
    return DIR / (sha(f"{VOICE_CFG['voice']}|{VOICE_CFG['speaking_rate']}|{text}")[:16] + ".mp3")


def cached(text):
    if not path(text).exists():
        return None
    raw = subprocess.run(["ffmpeg", "-loglevel", "error", "-i", str(path(text)), "-f", "f32le", "-ac", "1", "-ar", str(tts.SR), "-"],
                         stdout=subprocess.PIPE, check=True).stdout
    return np.frombuffer(raw, np.float32)


def make():
    """없는 문장만 새로 만든다."""
    DIR.mkdir(parents=True, exist_ok=True)
    lines = [x for s in load("script.json")["segments"] for x in s["sentences"]]
    for x in lines:
        if not path(x).exists():
            v = tts.synthesize(x, VOICE_CFG)
            if v is None:
                raise SystemExit("목소리 설정이 없습니다")
            subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "f32le", "-ar", str(tts.SR), "-ac", "1", "-i", "-",
                            "-b:a", "96k", str(path(x))], input=v.astype(np.float32).tobytes(), check=True)
    keep = {path(x).name for x in lines}
    for p in DIR.glob("*.mp3"):
        if p.name not in keep:
            p.unlink()
    return f"음성 {len(keep)}문장"


def stamp(t):
    ms = round(t * 1000)
    return f"{ms // 3600000:02d}:{ms // 60000 % 60:02d}:{ms // 1000 % 60:02d},{ms % 1000:03d}"


def run():
    scenes, cues, errors = load("scenes.json"), [], []
    for s in scenes:
        for x in s["lines"]:
            v = cached(x["text"])
            if v is None:
                errors.append(f"음성 없음: {x['text']}")
                continue
            a = s["start"] + x["at"]
            cues.append((a, a + x["dur"], x["text"]))
            if abs(len(v) / tts.SR - x["dur"]) > .05:
                errors.append(f"{s['scene_id']}: 음성과 자막 길이가 다름 '{x['text']}'")
            rate = len(re.sub(r"\W", "", x["text"])) / x["dur"]
            if not (1 if "하나!" in x["text"] else 2) < rate < 11:
                errors.append(f"{s['scene_id']}: 말 빠르기 이상 초당 {rate:.1f}자 '{x['text']}'")
    errors += [f"자막 겹침 {b[2]}" for a, b in zip(cues, cues[1:]) if b[0] < a[1]]
    stop(errors, "5 음성·자막")
    (BUILD / "final.srt").write_text("".join(f"{i}\n{stamp(a)} --> {stamp(b)}\n{x}\n\n" for i, (a, b, x) in enumerate(cues, 1)), "utf-8")
    save("voice.json", {"voice": VOICE_CFG["voice"], "ai_voice": True, "sentences": len(cues), "max_diff_sec": .05})
    return f"자막 {len(cues)}개, 음성과 길이 일치"
