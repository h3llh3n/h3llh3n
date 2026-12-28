"""완성본을 새 채널에 비공개로 한 번 올린다.

python -m eng.publish login                로그인 값이 살아 있는지만 확인 (올리지 않는다)
python -m eng.publish prepare <이야기>      썸네일과 제목, 설명 만들기
python -m eng.publish check <이야기>        올려도 되는지 검사
python -m eng.publish reserve <이야기>      중복 업로드 방지 기록
python -m eng.publish upload <이야기>       비공개 업로드
"""
import importlib
import json
import re
import subprocess
import sys
from datetime import datetime, timezone
from pathlib import Path

import requests

from shorts_factory import youtube

from . import make
from .px import *

ROOT = Path(__file__).parent
STATE, CHANNEL = ROOT / "published.json", ROOT / "channel.json"
THUMB = "https://www.googleapis.com/upload/youtube/v3/thumbnails/set"


def state():
    return json.loads(STATE.read_text("utf-8")) if STATE.exists() else {}


def record(sid, **entry):
    STATE.write_text(json.dumps(state() | {sid: entry | {"at": datetime.now(timezone.utc).isoformat(timespec="seconds")}}, ensure_ascii=False, indent=2) + "\n", "utf-8")


def channel():
    return json.loads(CHANNEL.read_text("utf-8"))["channel_id"]


def thumbnail(sid):
    g = G()
    importlib.import_module(f"eng.stories.{sid}_art").thumb(g)
    story = importlib.import_module(f"eng.stories.{sid}")
    g.tag(f"{story.NO:03d} {story.SUBJECT}", 48, 158, RED, WHITE)
    p = make.OUT / f"{sid}.jpg"
    g.im.crop((0, 0, 320, 180)).resize((1280, 720), 0).save(p, quality=93, subsampling=0)
    return p


def metadata(sid):
    story, scs = make.plan(sid)
    i = story.INFO
    clock = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
    ch = [f"{clock(s['start'])} {i['chapters'][s['name']]}" for s in scs if s["name"] in i["chapters"]]
    desc = "\n".join([i["summary"], "", *ch, "", "참고자료", *[f"- {u}" for u in i["sources"]], "",
                      "이해를 돕기 위해 모양과 크기를 과장하거나 단순하게 그린 장면이 있습니다.",
                      "내레이션은 AI 음성이고, 대본과 그림은 AI 의 도움을 받아 만들었습니다. 음악과 효과음은 직접 만들었습니다. 글꼴: Galmuri (SIL OFL)", "",
                      " ".join("#" + t.replace(" ", "") for t in ["공대사건파일"] + i["tags"][:2])])
    return {"snippet": {"title": i["title"], "description": desc, "tags": i["tags"] + ["공대 사건 파일", "공학", "도트 애니메이션"], "categoryId": "27", "defaultLanguage": "ko", "defaultAudioLanguage": "ko"},
            "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": False}}


def reasons(sid):
    """업로드를 막는 이유. 비어 있어야 올릴 수 있다."""
    e, m, f = [], metadata(sid), make.OUT / f"{sid}.mp4"
    s = m["snippet"]
    if not re.fullmatch(r"UC[\w-]{22}", channel()):
        e.append("eng/channel.json 에 새 채널 ID 가 없음")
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
    ok = r.get("snippet", {}).get("channelId") == channel()
    entry = {"video_id": r["id"], "privacy": r.get("status", {}).get("privacyStatus"), "status": "uploaded" if ok else "wrong_channel"}
    record(sid, **entry, thumbnail="pending")
    if not ok:
        raise SystemExit("다른 채널에 비공개로 올라갔습니다. 새 채널을 골라 다시 로그인하세요")
    try:
        t = requests.post(THUMB, params={"videoId": r["id"], "uploadType": "media"}, data=thumbnail(sid).read_bytes(), timeout=120,
                          headers={"Authorization": f"Bearer {youtube.access_token()}", "Content-Type": "image/jpeg"})
        result = "ok" if t.ok else f"{t.status_code}: {t.text[:300]}"
    except Exception as x:                       # 영상은 이미 올라갔으므로 썸네일 실패로 멈추지 않는다
        result = str(x)[:300]
    record(sid, **entry, thumbnail=result)
    print(f"https://youtu.be/{r['id']} ({entry['privacy']}) 썸네일: {result}")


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
