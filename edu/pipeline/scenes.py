"""Step 3. 장면 분할. 음성이 있으면 실제 길이로, 없으면 추정 길이로 시간을 정한다."""
from shorts_factory import tts

from .common import GAP, LEAD, QUIZ_GAP, TAIL, VOICE_CFG, load, save, stop
from .voice import cached


def build(script):
    out, t = [], 0.0
    for s in script["segments"]:
        at, lines = LEAD, []
        for i, x in enumerate(s["sentences"]):
            v = cached(x)
            d = len(v) / tts.SR if v is not None else tts.estimate(x, VOICE_CFG)
            lines.append({"text": x, "at": round(at, 3), "dur": round(d, 3), "voice": v is not None} | ({"en": s["en"][i]} if "en" in s else {}))
            think = "".join(s["sentences"][i + 1:i + 2]).startswith("정답")      # 정답 전에 생각할 시간
            at += d + (QUIZ_GAP if think else GAP)
        dur = round((lines[-1]["at"] + lines[-1]["dur"] + TAIL) * 30) / 30
        out.append({"scene_id": s["scene_id"], "start": round(t, 4), "narration": " ".join(s["sentences"]),
                    "visual_description": s["visual_description"], "motion": s["motion"], "duration_sec": round(dur, 4),
                    "concept_id": s["concept_id"], "reference_ids": s["reference_ids"], "part": s["part"], "lines": lines})
        t += dur
    return out


def check(scenes):
    e = [f"{s['scene_id']}: {s['duration_sec']}초 (10~20초여야 함)" for s in scenes if not 10 <= s["duration_sec"] <= 20]
    total = sum(s["duration_sec"] for s in scenes)
    if not 180 <= total <= 300:
        e.append(f"전체 {total:.0f}초 (180~300초여야 함)")
    if len({m for s in scenes for m in s["motion"]}) < 3:
        e.append("모션 유형이 3종 미만")
    seen = [tuple(s["motion"]) for s in scenes]
    e += [f"{s['scene_id']}: 다른 장면과 모션 구성이 같음" for s in scenes if seen.count(tuple(s["motion"])) > 1]
    e += [f"{s['scene_id']}: concept_id 또는 reference_ids 없음" for s in scenes if not (s["concept_id"] and s["reference_ids"])]
    return e


def run():
    scenes = build(load("script.json"))
    stop(check(scenes), "3 장면")
    save("scenes.json", scenes)
    return f"{len(scenes)}장면, {sum(s['duration_sec'] for s in scenes):.1f}초, 모션 {len({m for s in scenes for m in s['motion']})}종"
