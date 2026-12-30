"""건강 채널에 긴 영상과 쇼츠를 함께 올린다. 채널 전용 로그인(HEALTH_YT_*)만 쓴다.

python -m health.publish next                  다음에 만들 주제. 없으면 빈 줄
python -m health.publish login                 로그인 값이 살아 있는지만 확인
python -m health.publish check <주제>          올려도 되는지 검사
python -m health.publish reserve <주제>        중복 업로드 방지 기록
python -m health.publish upload <주제>         긴 영상 → 쇼츠 순서로 업로드 (비공개, 정한 시각에 자동 공개)
"""
import json
import shutil
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests

from shorts_factory import slot, youtube

from . import anatomy, glitch, timeline

ROOT = Path(__file__).parent
STATE, CHANNEL, PLAN = ROOT / "published.json", ROOT / "channel.json", ROOT / "schedule.json"
CAPTIONS = Path("captions")
THUMB = "https://www.googleapis.com/upload/youtube/v3/thumbnails/set"
RANGE = {"long": (300, 600), "short": (25, 60)}


def load(p):
    return json.loads(p.read_text("utf-8")) if p.exists() else {}


def record(name, **entry):
    STATE.write_text(json.dumps(load(STATE) | {name: entry | {"at": datetime.now(timezone.utc).isoformat(timespec="seconds")} | slot.note()}, ensure_ascii=False, indent=2) + "\n", "utf-8")


def waiting():
    done = load(STATE)
    return [n for n in json.loads(PLAN.read_text("utf-8"))["order"] if n not in done]


def info(name):
    return json.loads((ROOT / "topics" / f"{name}.json").read_text("utf-8"))


def metadata(name, kind, link=""):
    """영어가 기본, 한국어 제목과 설명을 함께."""
    t, i = timeline.topic(name), info(name)
    ko = _korean(name, kind, link)
    clock = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
    tail = ["This video is general health information. It does not replace diagnosis or treatment. If you have symptoms, talk to a doctor.", "",
            "Sources", *[f"- {t.table.get(s, s)}" for s in i["sources"]], "",
            f"3D anatomy: {anatomy.CREDIT} (recolored and reshaped; nerves and the disc cross-section were added)", "https://creativecommons.org/licenses/by/4.0/",
            "Color, size and movement are exaggerated or simplified in places to make things clear.",
            "AI voice narration. Script and pictures were made with the help of AI. Original music. Font: Pretendard (SIL OFL)", ""]
    tags = lambda n: " ".join("#" + x.replace(" ", "") for x in t.EN["tags"][:n])
    if kind == "long":
        ch = [f"{clock(s['start'])} {s['youtube']}" for s in timeline.plan(name, "long")[0] if s.get("youtube")]
        title, body = t.EN["title"], [t.table[i["summary"]], "", *ch, "", *tail, tags(3)]
    else:
        title, body = t.table[i["short_title"]], [t.table[i["short_summary"]], "", *([f"Full video: {link}", ""] if link else []), *tail, tags(2) + " #shorts"]
    return {"snippet": {"title": title, "description": "\n".join(body), "tags": t.EN["tags"], "categoryId": "27", "defaultLanguage": "en", "defaultAudioLanguage": "en"},
            "localizations": {"ko": {"title": ko[0], "description": "영어 영상입니다. 설정에서 한국어 자막을 고를 수 있고, 한국어 더빙은 준비되는 대로 오디오 트랙에 추가됩니다.\n\n" + ko[1]}},
            "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": False}}


def _korean(name, kind, link):
    i = info(name)
    clock = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
    tail = ["이 영상은 일반적인 건강 정보이며, 개인의 진단이나 처방을 대신하지 않습니다. 증상이 있으면 의사와 상의하세요.", "",
            "참고 자료", *[f"- {s}" for s in i["sources"]], "",
            f"인체 모형: {anatomy.CREDIT} (색과 모양을 바꾸고 신경과 디스크 단면을 더했습니다)", "https://creativecommons.org/licenses/by/4.0/",
            "이해를 돕기 위해 색, 크기, 움직임을 과장하거나 단순하게 그린 장면이 있습니다.",
            "내레이션은 AI 음성이고, 대본과 그림은 AI 의 도움을 받아 만들었습니다. 음악은 직접 만들었습니다. 글꼴: Pretendard (SIL OFL)", ""]
    if kind == "long":
        ch = [f"{clock(s['start'])} {s['youtube_ko']}" for s in timeline.plan(name, "long")[0] if s.get("youtube_ko")]
        body = [i["summary"], "", *ch, "", *tail, " ".join("#" + t.replace(" ", "") for t in i["tags"][:3])]
        title = i["title"]
    else:
        body = [i["short_summary"], "", f"긴 영상: {link}" if link else "", "", *tail, " ".join("#" + t.replace(" ", "") for t in i["tags"][:2] + ["쇼츠"])]
        title = i["short_title"]
    return title, "\n".join(body)


def video(name, kind):
    return Path(f"out/{name}-{kind}.mp4")


def reasons(name):
    """업로드를 막는 이유. 비어 있어야 올릴 수 있다."""
    e, i = [], info(name)
    e += [f"근거가 두 개 미만: {c['claim']}" for c in i["claims"] if len(c["sources"]) < 2 and not c.get("study")]
    if name in load(STATE):
        e.append(f"이미 처리됨: {load(STATE)[name]['status']}")
    for kind, (lo, hi) in RANGE.items():
        m, f = metadata(name, kind, "https://youtu.be/00000000000"), video(name, kind)
        if any(not s["title"] or len(s["title"]) > 100 or len(s["description"].encode()) > 5000 or set("<>") & set(s["title"] + s["description"]) for s in (m["snippet"], m["localizations"]["ko"])):
            e.append(f"{kind}: 제목이나 설명이 YouTube 형식에 맞지 않음")
        if missing := sum(not timeline.voice_file(name, x).exists() for sh in timeline.shots(timeline.topic(name), kind) for x in sh["say"] + sh["ko"]):
            e.append(f"{kind}: 음성이 없는 문장 {missing}개")
        if not f.exists():
            e.append(f"{kind}: 영상 파일이 없음")
            continue
        d = {x["codec_type"]: float(x["duration"]) for x in json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "json", str(f)], check=True, capture_output=True).stdout)["streams"]}
        if not lo <= d.get("video", 0) <= hi or abs(d["video"] - d.get("audio", 0)) > 1:
            e.append(f"{kind}: 길이가 벗어남 {d}")
        out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(f), "-vn", "-af", "loudnorm=print_format=json", "-f", "null", "-"], capture_output=True, text=True, check=True).stderr
        n = json.loads(out[out.rindex("{"):out.rindex("}") + 1])
        if not -18 < float(n["input_i"]) < -12:
            e.append(f"{kind}: 소리 크기가 벗어남 {n['input_i']} LUFS")
        if bad := glitch.odd(glitch.read(f)):
            e.append(f"{kind}: 한 장만 튀는 화면 " + ", ".join(f"{k / timeline.FPS:.2f}초" for k, _ in bad[:9]))
    return e


def upload(name):
    now = load(STATE).get(name, {})
    if now.get("status") != "uploading":
        raise SystemExit("먼저 reserve 를 실행하세요")
    entry, c = {}, load(CHANNEL)
    try:
        for kind in ("long", "short"):
            r = youtube.upload(video(name, kind), slot.apply(metadata(name, kind, f"https://youtu.be/{entry.get('long')}")))
            sn = r.get("snippet", {})
            entry |= {kind: r["id"], "channel_id": sn.get("channelId"), "privacy": r.get("status", {}).get("privacyStatus")}
            if not c["channel_id"] and c["name"] and sn.get("channelTitle") == c["name"]:
                c["channel_id"] = sn["channelId"]        # 첫 업로드: 이름이 맞으면 채널을 기억한다
                CHANNEL.write_text(json.dumps(c, ensure_ascii=False) + "\n", "utf-8")
            if not c["channel_id"] or sn.get("channelId") != c["channel_id"]:
                record(name, **entry, status="wrong_channel")
                raise SystemExit(f"다른 채널에 비공개로 올라갔습니다: {sn.get('channelTitle')}. HEALTH_YT_REFRESH_TOKEN 을 확인하세요")
            record(name, **entry, status="uploading")
    except Exception as x:
        record(name, **entry, status="failed", error=str(x)[:300])
        raise
    try:
        t = requests.post(THUMB, params={"videoId": entry["long"], "uploadType": "media"}, data=Path(f"out/{name}-thumb.jpg").read_bytes(), timeout=120,
                          headers={"Authorization": f"Bearer {youtube.access_token()}", "Content-Type": "image/jpeg"})
        thumb = "ok" if t.ok else f"{t.status_code}: {t.text[:300]}"
    except Exception as x:                       # 영상은 이미 올라갔으므로 썸네일 실패로 멈추지 않는다
        thumb = str(x)[:300]
    CAPTIONS.mkdir(exist_ok=True)
    for kind in ("long", "short"):               # 자막은 bilingual.captions 가 올린다
        for lang in ("en", "ko"):
            shutil.copy(video(name, kind).with_suffix(f".{lang}.srt"), CAPTIONS / f"{name}-{kind}.{lang}.srt")
    record(name, **entry, status="published", thumbnail=thumb, captions="pending", srt={entry[k]: str(CAPTIONS / f"{name}-{k}") for k in ("long", "short")})
    print(f"긴 영상 https://youtu.be/{entry['long']}\n쇼츠 https://youtube.com/shorts/{entry['short']}\n썸네일 {thumb}")


def main(cmd, name=None):
    if cmd == "next":
        print(next(iter(waiting()), ""))
    elif cmd == "login":
        youtube.access_token()
        print("로그인 값이 작동합니다")
    elif cmd == "upload":
        upload(name)
    elif cmd in ("check", "reserve"):
        if e := reasons(name):
            raise SystemExit("업로드 차단\n- " + "\n- ".join(e))
        if cmd == "reserve":
            record(name, status="uploading")
        print("통과")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(*sys.argv[1:])
