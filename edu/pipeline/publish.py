"""Step 9. 모든 검사를 통과했을 때만 비공개로 한 번 올린다.

python -m edu.pipeline.publish gate|login|preflight|reserve|upload
"""
import json
import sys
from datetime import datetime, timedelta, timezone

import requests

from shorts_factory import youtube

from . import schedule
from .common import BUILD, CHANNEL_ID, ROOT, VIDEO, load, now, sha, stop
from .similarity import approval, standing

STATE = ROOT / "published.json"
THUMB = "https://www.googleapis.com/upload/youtube/v3/thumbnails/set"


def state():
    return json.loads(STATE.read_text("utf-8")) if STATE.exists() else {}


def record(**entry):
    STATE.write_text(json.dumps(state() | {VIDEO: entry | {"at": now()}}, ensure_ascii=False, indent=2) + "\n", "utf-8")


def reasons(final=True):
    """업로드를 막는 이유. 비어 있어야 올릴 수 있다. final=False 는 영상을 만들기 전에 볼 수 있는 것만 본다."""
    e, val, script = [], load("validation.json"), load("script.json")
    if not val["ok"]:
        e.append("입력 검사 실패")
    e += [f"[검토 필요] {k}" for k, c in val["claims"].items() if c["status"] != "확인"]
    at = schedule.publish_at(VIDEO)
    if not approval(script) and not (standing() and at):
        e.append("비유와 예시를 사람이 확인하지 않았고, 자동 업로드 일정에도 없음")
    if at and datetime.fromisoformat(at) < datetime.now(timezone.utc) + timedelta(minutes=20):
        e.append(f"공개 예약 시각이 지났거나 너무 가까움: {at}")
    e += schedule.check()
    if VIDEO in state():
        e.append(f"이미 처리됨: {state()[VIDEO]['status']}")
    if final:
        if not load("similarity.json")["ok"]:
            e.append("유사도 기준 초과")
        if load("similarity.json")["subject_sha256"] != load("provenance.json")["similarity"]["subject_sha256"]:
            e.append("유사도 결과와 증빙이 다름")
        if not 180 <= load("compose.json")["seconds"] <= 300:
            e.append("영상 길이가 3~5분이 아님")
        if load("provenance.json")["final_sha256"] != sha((BUILD / "final.mp4").read_bytes()):
            e.append("검사한 영상과 올릴 영상이 다름")
        if load("metadata.json")["status"]["privacyStatus"] != "private":
            e.append("비공개 설정이 아님")
        if load("metadata.json")["status"].get("publishAt") != at:
            e.append("예약 시각이 일정과 다름")
    return e


def upload():
    if state().get(VIDEO, {}).get("status") != "uploading":
        raise SystemExit("먼저 reserve 를 실행하세요")
    try:
        r = youtube.upload(BUILD / "final.mp4", load("metadata.json"))
    except Exception as e:
        record(status="failed", error=str(e)[:300])
        raise
    ch = r.get("snippet", {}).get("channelId")
    entry = {"video_id": r["id"], "privacy": r.get("status", {}).get("privacyStatus"), "publish_at": r.get("status", {}).get("publishAt"), "status": "published" if ch == CHANNEL_ID else "wrong_channel"}
    record(**entry, thumbnail="pending")
    if ch != CHANNEL_ID:
        raise SystemExit("다른 채널에 비공개로 올라갔습니다. EDU_YT_REFRESH_TOKEN 을 It's So Easy 채널로 다시 만드세요")
    try:
        t = requests.post(THUMB, params={"videoId": r["id"], "uploadType": "media"}, data=(BUILD / "thumbnail.jpg").read_bytes(), timeout=120,
                          headers={"Authorization": f"Bearer {youtube.access_token()}", "Content-Type": "image/jpeg"})
        result = "ok" if t.ok else f"{t.status_code}: {t.text[:300]}"
    except Exception as e:                      # 영상은 이미 올라갔으므로 썸네일 실패로 멈추지 않는다
        result = str(e)[:300]
    if (BUILD / "en.srt").exists():
        entry["captions_en"] = youtube.caption(r["id"], "en", BUILD / "en.srt")
    record(**entry, thumbnail=result)
    print(f"https://youtu.be/{r['id']} ({entry['privacy']}) 썸네일: {result}")


def check_login():
    """영상을 만들기 전에 로그인한 채널과 자막 권한을 확인한다. 아무것도 바꾸지 않는다."""
    from mystery import login
    token = youtube.access_token()
    cid, name = login.channel(token)
    if cid != CHANNEL_ID:
        raise SystemExit(f"다른 채널({name})로 로그인돼 있습니다. python -m edu.login 으로 It's So Easy 를 골라 다시 로그인하세요")
    vid = next(v["video_id"] for v in state().values() if v.get("status") == "published")
    r = requests.get("https://www.googleapis.com/youtube/v3/captions", params={"part": "snippet", "videoId": vid}, headers={"Authorization": f"Bearer {token}"}, timeout=30)
    print("채널 확인:", name, "/ 자막 권한:", "있음" if r.ok else f"없음 {r.status_code}: {r.text[:200]}")


def main():
    cmd = sys.argv[1]
    if cmd == "upload":
        return upload()
    if cmd == "login":
        return check_login()
    stop(reasons(final=cmd != "preflight"), "9 업로드 차단")
    if cmd == "preflight":
        check_login()                           # 로그인이 없거나 만료됐으면 영상을 만들기 전에 멈춘다
    if cmd == "reserve":
        record(status="uploading")
    print("통과")


if __name__ == "__main__":
    main()
