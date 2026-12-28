"""Step 6. 장면 영상, 음성, 직접 합성한 음악과 효과음, 자막을 합쳐 final.mp4 를 만든다."""
import json
import subprocess
import wave

import numpy as np

from shorts_factory import tts

from . import bgm
from .common import BUILD, FONT, load, save, stop
from .voice import MINE, cached

SR = tts.SR


def tone(freqs, dur, decay, vol):
    t = np.arange(int(dur * SR)) / SR
    return (vol * np.exp(-t * decay) * sum(np.sin(2 * np.pi * f * t) for f in freqs) / len(freqs)).astype(np.float32)


MAIN, QUIZ = "marimba", "detective"
SOLO, UNDER = .038, .40          # 음악 크기(목소리 평균 .13 기준), 목소리가 나올 때의 비율


def music(scenes, n):
    """기본은 MAIN, 퀴즈 장면에서만 QUIZ. 이어지는 장면끼리 한 덩어리로 만들어 박자가 끊기지 않게 한다."""
    bed, blocks = np.zeros((2, n), np.float32), []
    for s in scenes:
        style = QUIZ if s["part"] == "quiz" else MAIN
        if blocks and blocks[-1][0] == style:
            blocks[-1][2] += s["duration_sec"]
        else:
            blocks.append([style, s["start"], s["duration_sec"]])
    for style, a, d in blocks:
        x, i = bgm.compose(style, d + .4), int(a * SR)          # 다음 곡과 살짝 겹쳐 넘어간다
        x = x[:, :n - i]
        bed[:, i:i + x.shape[1]] += x * SOLO / .1
    return bed


def mix(scenes, total):
    n = int(total * SR)
    voice, gate, fx = (np.zeros(n, np.float32) for _ in range(3))

    def put(buf, x, at):
        i = int(at * SR)
        x = x[:n - i]
        buf[i:i + len(x)] += x
    rms = lambda v: np.sqrt((v[np.abs(v) > .01] ** 2).mean())
    for s in scenes:
        for x in s["lines"]:
            at, v = s["start"] + x["at"], cached(x["text"])
            put(voice, v * .13 / rms(v), at)
            gate[max(0, int((at - .15) * SR)):int((at + x["dur"] + .3) * SR)] = 1
            if x["text"].startswith("정답"):
                put(fx, tone([1047, 1319], .7, 6, .09), at - .22)
                put(fx, tone([1568, 2093], .9, 5, .08), at - .08)
    for s in scenes[1:]:                                    # 종이 넘기는 소리
        w = np.random.default_rng(int(s["start"])).normal(0, 1, int(.3 * SR))
        put(fx, (np.convolve(w, np.ones(9) / 9, "same") * np.hanning(len(w)) * .04).astype(np.float32), s["start"] - .15)
    sm = np.convolve(gate[::64], np.ones(200) / 200, "same")
    bed = music(scenes, n) * (1 - (1 - UNDER) * np.interp(np.arange(n), np.arange(len(sm)) * 64, sm))
    x = voice + fx + bed
    x *= min(1.6, .85 / np.abs(x).max())
    with wave.open(str(BUILD / "mix.wav"), "wb") as w:
        w.setparams((2, 2, SR, 0, "NONE", ""))
        w.writeframes((x.T * 32767).astype(np.int16).tobytes())
    return {"voice_db": db(voice[gate > 0]), "music_under_voice_db": db(bed[:, gate > 0]), "music_alone_db": db(bed[:, gate == 0])}


def db(x):
    return round(float(20 * np.log10(np.sqrt((x ** 2).mean()) + 1e-9)), 1)


def run():
    scenes = load("scenes.json")
    total = sum(s["duration_sec"] for s in scenes)
    levels = mix(scenes, total)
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
    save("compose.json", {"seconds": round(st["video"], 2), "audio_seconds": round(st["audio"], 2), "music": {"main": MAIN, "quiz": QUIZ} | levels})
    save("assets_log.json", [
        {"asset": "캐릭터, 배경, 소품, 전환 (edu/pipeline/props.py, stage.py)", "source": "이 프로젝트에서 코드로 직접 그림", "license": "자체 제작"},
        {"asset": "배경음악, 효과음 (edu/pipeline/bgm.py, compose.py)", "source": "코드로 직접 합성", "license": "자체 제작"},
        {"asset": "글꼴 Jua (edu/assets/Jua.ttf)", "source": "https://www.npmjs.com/package/@fontsource/jua (한글과 영문 파일을 하나로 합침)", "license": "SIL Open Font License 1.1 (상업 이용 허용, Jua-OFL.txt)"},
        {"asset": f"내레이션 ({load('voice.json')['voice']})", "source": "Google Cloud Text-to-Speech 로 자체 대본을 읽음" + (", OpenVoice V2 로 운영자 본인 음색을 입힘" if load("voice.json")["voice"] == MINE else ""), "license": "Google Cloud 서비스 약관에 따름" + (", OpenVoice V2 는 MIT" if load("voice.json")["voice"] == MINE else "")},
    ])
    return f"{st['video']:.1f}초"
