"""완성본을 새 채널에 한 번 올린다. 공개 시각은 운영자가 정한 eng/schedule.json 을 따른다 ("now" 는 바로 공개).

python -m eng.publish login                로그인 값이 살아 있는지만 확인 (올리지 않는다)
python -m eng.publish prepare <이야기>      썸네일과 제목, 설명 만들기
python -m eng.publish check <이야기>        올려도 되는지 검사
python -m eng.publish reserve <이야기>      중복 업로드 방지 기록
python -m eng.publish upload <이야기>       업로드
"""
import importlib
import json
import re
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

from shorts_factory import youtube

from . import doc, make
from .px import *

ROOT = Path(__file__).parent
STATE, CHANNEL, PLAN = ROOT / "published.json", ROOT / "channel.json", ROOT / "schedule.json"
THUMB = "https://www.googleapis.com/upload/youtube/v3/thumbnails/set"


def state():
    return json.loads(STATE.read_text("utf-8")) if STATE.exists() else {}


def record(sid, **entry):
    STATE.write_text(json.dumps(state() | {sid: entry | {"at": datetime.now(timezone.utc).isoformat(timespec="seconds")}}, ensure_ascii=False, indent=2) + "\n", "utf-8")


def channel():
    return json.loads(CHANNEL.read_text("utf-8"))["channel_id"]


def when(sid):
    """"now", 예약 시각(datetime), 일정에 없으면 None"""
    t = json.loads(PLAN.read_text("utf-8")).get(sid)
    return t if t in (None, "now") else datetime.fromisoformat(t).astimezone(timezone.utc)


def status(sid):
    t = when(sid)
    s = {"privacyStatus": "public" if t == "now" else "private", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": False}
    return s | ({"publishAt": t.strftime("%Y-%m-%dT%H:%M:%SZ")} if isinstance(t, datetime) else {})


def thumbnail(sid):
    story, art = importlib.import_module(f"eng.stories.{sid}"), importlib.import_module(f"eng.stories.{sid}_art")
    p = make.OUT / f"{sid}.jpg"
    if make.is_doc(story):
        g = art.CANVAS(); art.thumb(g)
        g.compose(0, 0, doc.PH).resize((1280, 720), Image.Resampling.LANCZOS).save(p, quality=93, subsampling=0)
        return p
    g = G()
    art.thumb(g)
    g.tag(f"{story.NO:03d} {story.SUBJECT}", 48, 158, RED, WHITE)
    g.im.crop((0, 0, 320, 180)).resize((1280, 720), 0).save(p, quality=93, subsampling=0)
    return p


def metadata(sid):
    story, scs = make.plan(sid)
    i = story.INFO
    clock = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
    ch = [f"{clock(s['start'])} {i['chapters'][s['name']]}" for s in scs if s["name"] in i["chapters"]]
    pics = ["", "사진 출처 (잘라 내고 밝기를 고쳐 씀)", *[f"- {c['full']}" for c in doc.used(sid)]] if make.is_doc(story) else []
    fonts = "Galmuri, Pretendard, 나눔명조" if make.is_doc(story) else "Galmuri"
    desc = "\n".join([i["summary"], "", *ch, "", "참고자료", *[f"- {u}" for u in i["sources"]], *pics, "",
                      "이해를 돕기 위해 모양과 크기를 과장하거나 단순하게 그린 장면이 있습니다.",
                      "내레이션은 AI 음성이고, 대본과 그림은 AI 의 도움을 받아 만들었습니다. 음악과 효과음은 직접 만들었습니다. 글꼴: " + fonts + " (SIL OFL)", "",
                      " ".join("#" + t.replace(" ", "") for t in ([] if make.is_doc(story) else ["공대사건파일"]) + i["tags"][:3 if make.is_doc(story) else 2])])
    return {"snippet": {"title": i["title"], "description": desc, "tags": i["tags"] + ([] if make.is_doc(story) else ["공대 사건 파일", "공학", "도트 애니메이션"]), "categoryId": "27", "defaultLanguage": "ko", "defaultAudioLanguage": "ko"},
            "status": status(sid)}


def reasons(sid):
    """업로드를 막는 이유. 비어 있어야 올릴 수 있다."""
    e, m, f = [], metadata(sid), make.OUT / f"{sid}.mp4"
    s = m["snippet"]
    t = when(sid)
    if make.is_doc(make.plan(sid)[0]):
        e.append("다큐멘터리 편은 공대 사건 파일이 아닌 다른 채널에 올린다 (운영자 결정 2026-12-30). 그 채널은 아직 연결되지 않음")
    if t is None:
        e.append("eng/schedule.json 에 공개 일정이 없음")
    elif t == "now" and not re.fullmatch(r"UC[\w-]{22}", channel()):
        e.append("채널 ID 를 확인하기 전에는 바로 공개하지 않음 (예약 영상을 먼저 올리면 확인된다)")
    elif t != "now" and t < datetime.now(timezone.utc) + timedelta(minutes=20):
        e.append(f"예약 시각이 지났거나 너무 가까움: {t}")
    if sid in state():
        e.append(f"이미 처리됨: {state()[sid]['status']}")
    if len(s["title"]) > 100 or len(s["description"].encode()) > 5000 or set("<>") & set(s["title"] + s["description"]):
        e.append("제목이나 설명이 YouTube 형식에 맞지 않음")
    if not f.exists():
        return e + ["영상 파일이 없음"]
    d = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", str(f)], capture_output=True, text=True, check=True).stdout)
    want = sum(x["len"] for x in make.plan(sid)[1])
    if abs(d - want) > 1:
        e.append(f"영상 길이가 다름: {d:.1f}초, 예정 {want:.1f}초")
    out = subprocess.run(["ffmpeg", "-hide_banner", "-i", str(f), "-vn", "-af", "loudnorm=print_format=json", "-f", "null", "-"], capture_output=True, text=True, check=True).stderr
    n = json.loads(out[out.rindex("{"):out.rindex("}") + 1])
    if not -17 < float(n["input_i"]) < -13 or float(n["input_tp"]) > 0:
        e.append(f"소리 크기가 벗어남: {n['input_i']} LUFS, 최고 {n['input_tp']} dBTP")
    return e


def upload(sid):
    if state().get(sid, {}).get("status") != "uploading":
        raise SystemExit("먼저 reserve 를 실행하세요")
    try:
        r = youtube.upload(make.OUT / f"{sid}.mp4", metadata(sid))
    except Exception as x:
        record(sid, status="failed", error=str(x)[:300])
        raise
    sn, st = r.get("snippet", {}), r.get("status", {})
    c = json.loads(CHANNEL.read_text("utf-8"))
    if not c["channel_id"] and sn.get("channelTitle") == c["name"]:      # 첫 업로드: 이름이 맞으면 채널 ID 를 기억한다
        c["channel_id"] = sn["channelId"]
        CHANNEL.write_text(json.dumps(c, ensure_ascii=False) + "\n", "utf-8")
    ok = bool(channel()) and sn.get("channelId") == channel()
    entry = {"video_id": r["id"], "channel": sn.get("channelTitle"), "channel_id": sn.get("channelId"), "privacy": st.get("privacyStatus"), "publish_at": st.get("publishAt"), "status": "uploaded" if ok else "wrong_channel"}
    record(sid, **entry, thumbnail="pending")
    if not ok:
        raise SystemExit(f"채널이 다르거나 확인되지 않았습니다: {sn.get('channelTitle')} https://youtu.be/{r['id']}")
    try:
        t = requests.post(THUMB, params={"videoId": r["id"], "uploadType": "media"}, data=thumbnail(sid).read_bytes(), timeout=120,
                          headers={"Authorization": f"Bearer {youtube.access_token()}", "Content-Type": "image/jpeg"})
        result = "ok" if t.ok else f"{t.status_code}: {t.text[:300]}"
    except Exception as x:                       # 영상은 이미 올라갔으므로 썸네일 실패로 멈추지 않는다
        result = str(x)[:300]
    record(sid, **entry, thumbnail=result)
    print(f"https://youtu.be/{r['id']} ({entry['privacy']}, 예약 {entry['publish_at']}) 썸네일: {result}")


def main(cmd, sid=None):
    if cmd == "login":
        youtube.access_token()
        print("로그인 값이 작동합니다")
    elif cmd == "prepare":
        make.OUT.mkdir(parents=True, exist_ok=True)
        m = metadata(sid)
        print(thumbnail(sid), m["snippet"]["title"], m["snippet"]["description"], sep="\n")
    elif cmd == "upload":
        upload(sid)
    elif cmd in ("check", "reserve"):
        if e := reasons(sid):
            raise SystemExit("업로드 차단\n- " + "\n- ".join(e))
        if cmd == "reserve":
            record(sid, status="uploading")
        print("통과")
    else:
        raise SystemExit(__doc__)


if __name__ == "__main__":
    main(*sys.argv[1:])
