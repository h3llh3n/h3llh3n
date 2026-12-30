"""python -m mystery.publish <preflight|reserve|upload> <이야기>   「기묘한 기록」 채널에 비공개로 한 번만 올린다. schedule.json 에 날짜가 있으면 그 시각에 공개되도록 예약한다.

영어가 기본이고 한국어 제목, 설명, 자막을 함께 올린다. 한국어 더빙 파일(-dub.mp3)은 YouTube 스튜디오의 언어 화면에서 사람이 올린다."""
import json
import subprocess
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

from shorts_factory import youtube
from shorts_factory.__main__ import now

from . import login, make, schedule, short, voice

ROOT = Path(__file__).parent
STATE, CHANNEL = ROOT / "published.json", ROOT / "channel.json"
API = "https://www.googleapis.com/upload/youtube/v3/"


def state(): return json.loads(STATE.read_text("utf-8")) if STATE.exists() else {}


def record(sid, **entry):
    STATE.write_text(json.dumps(state() | {sid: entry | {"at": now()}}, ensure_ascii=False, indent=2) + "\n", "utf-8")


def plan(sid): return (short if sid.endswith("_short") else make).plan(sid)


def metadata(sid):
    m = json.loads((ROOT / "stories" / f"{sid}.json").read_text("utf-8"))
    if "long" in m:                                         # 쇼츠: 긴 영상 주소를 설명에 적는다
        vid = state().get(m["long"], {}).get("video_id")
        for v in (m["en"], m["ko"]): v["description"] = v["description"].replace("{long}", f"https://youtu.be/{vid}" if vid else "{long}")
    at = {s["name"]: int(s["start"]) for s in plan(sid)}
    for i, v in enumerate((m["en"], m["ko"])):
        v["description"] = v["description"].replace("{chapters}", "\n".join(f"{at[c[0]] // 60}:{at[c[0]] % 60:02d} {c[1 + i]}" for c in m.get("chapters", ())))
        assert v["title"] and len(v["title"]) <= 100 and len(v["description"].encode()) <= 5000 and not set("<>") & set(v["title"] + v["description"])
    t = schedule.publish_at(sid)
    return {"snippet": {**m["en"], "tags": m["tags"], "categoryId": "27", "defaultLanguage": "en", "defaultAudioLanguage": "en"},
            "localizations": {"ko": m["ko"]},
            "status": {"privacyStatus": "private", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": False} | ({"publishAt": t.astimezone(timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")} if t else {})}


def check_channel():
    """정해 둔 채널이 아니면 아무것도 올리지 않는다."""
    if not CHANNEL.exists():
        raise SystemExit("mystery/channel.json 에 올릴 채널이 아직 없습니다. 지금 로그인된 채널: %s %s" % login.channel(youtube.access_token()))
    want, (cid, name) = json.loads(CHANNEL.read_text("utf-8"))["id"], login.channel(youtube.access_token())
    if cid != want:
        raise SystemExit(f"다른 채널({name})로 로그인돼 있어 올리지 않습니다. MYS_YT_REFRESH_TOKEN 을 다시 만드세요")
    print("채널 확인:", name)


def check_files(sid):
    f = make.OUT / f"{sid}.mp4"
    d = {s["codec_type"]: float(s["duration"]) for s in json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "json", str(f)], check=True, capture_output=True).stdout)["streams"]}
    want = sum(s["len"] for s in plan(sid))
    assert abs(d["video"] - want) < 1 and abs(d["audio"] - want) < 1, d
    assert sid.endswith("_short") or 0 < (make.OUT / f"{sid}-thumb.jpg").stat().st_size < 2_000_000
    assert (make.OUT / f"{sid}.srt").read_text("utf-8").count("-->") == (make.OUT / f"{sid}-dub.srt").read_text("utf-8").count("-->") > 0


def attach(auth, vid, sid):
    """썸네일과 자막. 영상은 이미 올라갔으므로 실패해도 멈추지 않고 결과만 남긴다."""
    out = {}

    def send(name, call):
        try:
            r = call(); out[name] = "ok" if r.ok else f"{r.status_code}: {r.text[:300]}"
        except requests.RequestException as e: out[name] = str(e)[:300]
    if not sid.endswith("_short"): send("thumbnail", lambda: requests.post(API + "thumbnails/set", params={"videoId": vid, "uploadType": "media"}, data=(make.OUT / f"{sid}-thumb.jpg").read_bytes(), headers=auth | {"Content-Type": "image/jpeg"}, timeout=120))
    for lang, f in (("en", f"{sid}.srt"), ("ko", f"{sid}-dub.srt")):
        out[f"captions_{lang}"] = youtube.caption(vid, lang, make.OUT / f)
    return out


def main():
    cmd, sid = sys.argv[1:3]
    body = metadata(sid)
    if "{long}" in str(body): raise SystemExit("긴 영상을 먼저 올려야 쇼츠를 올릴 수 있습니다")
    if cmd in ("preflight", "reserve"):
        if sid in state(): raise SystemExit(f"{sid} 은 이미 처리됨: {state()[sid]}")
        assert all(voice.path(x, s).exists() for s in filter(None, (sid, getattr(voice.story(sid), "DUB", None))) for _, ls in voice.script(s) for x in ls)
        t = schedule.publish_at(sid)
        if t and t < datetime.now(timezone.utc) + timedelta(minutes=20): raise SystemExit(f"공개 시각 {t:%m-%d %H:%M} 이 지났거나 너무 가깝습니다. schedule.json 을 고치세요")
        if cmd == "preflight": return check_channel()
        check_files(sid); return record(sid, status="uploading")
    if state().get(sid, {}).get("status") != "uploading": raise SystemExit("먼저 reserve 를 실행하세요")
    check_channel()
    try: r = youtube.upload(make.OUT / f"{sid}.mp4", body)
    except Exception as e:
        record(sid, status="failed", error=str(e)[:300]); raise
    entry = {"status": "published", "video_id": r["id"], "privacy": r.get("status", {}).get("privacyStatus"), "publish_at": r.get("status", {}).get("publishAt")}
    record(sid, **entry)
    entry |= attach({"Authorization": f"Bearer {youtube.access_token()}"}, r["id"], sid)
    record(sid, **entry); print(f"https://youtu.be/{r['id']}", entry)


if __name__ == "__main__":
    main()
