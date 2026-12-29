"""Step 5. 음성과 자막. 음성 키는 GitHub Actions 에만 있으므로 거기서 만들어 edu/voice 에 저장한다."""
import json
import os
import re
import subprocess

import numpy as np

from shorts_factory import my_voice, tts

from .common import ROOT, BUILD, VIDEO, VOICE_CFG, load, save, sha, stop

DIR = ROOT / "voice" / VIDEO
NOTE = DIR / "voice.json"               # 이 영상의 목소리. 없으면 처음 목소리로 만든 영상이다
MINE = f"운영자 본인 음색 (바탕 {my_voice.BASE})"


def name():
    return json.loads(NOTE.read_text("utf-8"))["voice"] if NOTE.exists() else VOICE_CFG["voice"]


def choose():
    """새 영상을 처음 만들 때 한 번 정한다. 한 영상 안에서 목소리가 섞이지 않게 한다."""
    if not NOTE.exists() and not list(DIR.glob("*.mp3")):
        NOTE.write_text(json.dumps({"voice": MINE if my_voice.on() else VOICE_CFG["voice"]}, ensure_ascii=False) + "\n", "utf-8")


def path(text):
    return DIR / (sha(f"{name()}|{VOICE_CFG['speaking_rate']}|{text}")[:16] + ".mp3")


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
    choose()
    if not all(path(x).exists() for x in lines) and (name() == MINE) != my_voice.on():
        # 이미 있는 영상의 대본을 고칠 때: 처음 정한 목소리로만 이어서 만든다
        if name() == MINE:
            raise SystemExit("본인 목소리로 만든 영상인데 MY_VOICE 가 없습니다")
        os.environ.pop("MY_VOICE")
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
            cues.append((a, a + x["dur"], x["text"], x.get("en")))
            if abs(len(v) / tts.SR - x["dur"]) > .05:
                errors.append(f"{s['scene_id']}: 음성과 자막 길이가 다름 '{x['text']}'")
            rate = len(re.sub(r"\W", "", x["text"])) / x["dur"]
            if not 2 < rate < 11:
                errors.append(f"{s['scene_id']}: 말 빠르기 이상 초당 {rate:.1f}자 '{x['text']}'")
    errors += [f"자막 겹침 {b[2]}" for a, b in zip(cues, cues[1:]) if b[0] < a[1]]
    stop(errors, "5 음성·자막")
    for f, k in (("final.srt", 2), ("en.srt", 3)):              # 한국어는 화면에 넣고, 영어는 유튜브에서 고른다
        if cues[0][k]:
            (BUILD / f).write_text("".join(f"{i}\n{stamp(q[0])} --> {stamp(q[1])}\n{q[k]}\n\n" for i, q in enumerate(cues, 1)), "utf-8")
    save("voice.json", {"voice": name(), "ai_voice": True, "sentences": len(cues), "max_diff_sec": .05})
    return f"자막 {len(cues)}개, 음성과 길이 일치"
