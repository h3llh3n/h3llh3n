"""Step 6. 장면 영상, 음성, 직접 합성한 음악과 효과음, 자막을 합쳐 final.mp4 를 만든다."""
import json
import subprocess
import wave

import numpy as np

from shorts_factory import music, tts

from .common import BUILD, FONT, load, save, stop
from .voice import cached

SR = tts.SR


def tone(freqs, dur, decay, vol):
    t = np.arange(int(dur * SR)) / SR
    return (vol * np.exp(-t * decay) * sum(np.sin(2 * np.pi * f * t) for f in freqs) / len(freqs)).astype(np.float32)


def mix(scenes, total):
    n = int(total * SR)
    bed = music.compose(total, "hope", 11)[:n] * .2
    bed = np.pad(bed, (0, n - len(bed)))
    voice, gate, fx = (np.zeros(n, np.float32) for _ in range(3))

    def put(buf, x, at):
        i = int(at * SR)
        x = x[:n - i]
        buf[i:i + len(x)] += x
    rms = lambda v: np.sqrt((v[np.abs(v) > .01] ** 2).mean())
    clips = [(s["start"] + x["at"], cached(x["text"]), s, x) for s in scenes for x in s["lines"]]
    ref = np.median([rms(v) for _, v, _, _ in clips])
    for at, v, s, x in clips:
        put(voice, v * np.clip(ref / rms(v), .6, 1.7), at)
        gate[max(0, int((at - .15) * SR)):int((at + x["dur"] + .3) * SR)] = 1
        if x["text"].endswith("하나!"):
            for k in range(3):
                put(fx, tone([880], .12, 38, .10), at + x["dur"] * k / 3)
        if x["text"].startswith("정답"):
            put(fx, tone([1047, 1319], .7, 6, .13), at - .22)
            put(fx, tone([1568, 2093], .9, 5, .11), at - .08)
    for s in scenes[1:]:                                    # 종이 넘기는 소리
        w = np.random.default_rng(int(s["start"])).normal(0, 1, int(.3 * SR))
        put(fx, (np.convolve(w, np.ones(9) / 9, "same") * np.hanning(len(w)) * .05).astype(np.float32), s["start"] - .15)
    voice *= .8 / np.abs(voice).max()
    sm = np.convolve(gate[::64], np.ones(200) / 200, "same")
    bed *= 1 - .55 * np.interp(np.arange(n), np.arange(len(sm)) * 64, sm)
    fade = np.minimum(1, np.minimum(np.arange(n) / SR / .8, (n - np.arange(n)) / SR / 1.2))
    x = np.clip(voice + bed * fade + fx, -1, 1)
    with wave.open(str(BUILD / "mix.wav"), "wb") as w:
        w.setparams((1, 2, SR, 0, "NONE", ""))
        w.writeframes((x * 32767).astype(np.int16).tobytes())


def run():
    scenes = load("scenes.json")
    total = sum(s["duration_sec"] for s in scenes)
    mix(scenes, total)
    (BUILD / "list.txt").write_text("".join(f"file 'scenes/{s['scene_id']}.mp4'\n" for s in scenes))
    style = "FontName=Jua,FontSize=19,PrimaryColour=&HFFFFFF&,OutlineColour=&H4A3212&,BorderStyle=1,Outline=2.2,Shadow=0,MarginV=17,Alignment=2"
    subprocess.run(["ffmpeg", "-y", "-loglevel", "error", "-f", "concat", "-safe", "0", "-i", "list.txt", "-i", "mix.wav",
                    "-vf", f"subtitles=final.srt:fontsdir={FONT.parent}:force_style='{style}',format=yuv420p",
                    "-af", "loudnorm=I=-15:TP=-1.5:LRA=11", "-ar", "48000", "-ac", "2", "-c:v", "libx264", "-preset", "medium", "-crf", "19",
                    "-c:a", "aac", "-b:a", "192k", "-movflags", "+faststart", "final.mp4"], check=True, cwd=BUILD)
    st = {x["codec_type"]: float(x["duration"]) for x in json.loads(subprocess.run(
        ["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "json", "final.mp4"], cwd=BUILD,
        capture_output=True, check=True).stdout)["streams"]}
    e = []
    if not 180 <= st["video"] <= 300:
        e.append(f"영상 길이 {st['video']:.1f}초")
    if abs(st["video"] - st["audio"]) > .3 or abs(st["video"] - total) > .3:
        e.append(f"영상과 소리 길이가 다름 {st}, 계획 {total:.1f}")
    stop(e, "6 합성")
    save("compose.json", {"seconds": round(st["video"], 2), "audio_seconds": round(st["audio"], 2)})
    save("assets_log.json", [
        {"asset": "캐릭터, 배경, 소품, 전환 (edu/pipeline/props.py, stage.py)", "source": "이 프로젝트에서 코드로 직접 그림", "license": "자체 제작"},
        {"asset": "배경음악, 효과음 (shorts_factory/music.py, compose.py)", "source": "코드로 직접 합성", "license": "자체 제작"},
        {"asset": "글꼴 Jua (edu/assets/Jua.ttf)", "source": "https://www.npmjs.com/package/@fontsource/jua (한글과 영문 파일을 하나로 합침)", "license": "SIL Open Font License 1.1 (상업 이용 허용, Jua-OFL.txt)"},
        {"asset": f"내레이션 ({load('voice.json')['voice']})", "source": "Google Cloud Text-to-Speech 로 자체 대본을 읽음", "license": "Google Cloud 서비스 약관에 따름"},
    ])
    return f"{st['video']:.1f}초"
