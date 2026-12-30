"""완성본을 새 채널에 한 번 올린다. 공개 시각은 운영자가 정한 eng/schedule.json 을 따른다 ("now" 는 바로 공개).

python -m eng.publish login                로그인 값이 살아 있는지만 확인 (올리지 않는다)
python -m eng.publish prepare <이야기>      썸네일과 제목, 설명 만들기
python -m eng.publish check <이야기>        올려도 되는지 검사
python -m eng.publish reserve <이야기>      중복 업로드 방지 기록
python -m eng.publish upload <이야기>       업로드
python -m eng.publish fill <이야기>         이미 올린 영상에서 빠진 자막, 한국어 제목, 썸네일만 다시 넣기
"""
import importlib
import json
import os
import re
import subprocess
import sys
import time
from datetime import datetime, timedelta, timezone
from pathlib import Path

import requests

from shorts_factory import youtube

from . import doc, make
from .px import *

ROOT = Path(__file__).parent
STATE, CHANNEL, PLAN = ROOT / "published.json", ROOT / "channel.json", ROOT / "schedule.json"
DOCU = ROOT / "docu_channel.json"
CAPTIONS, VIDEOS = "https://www.googleapis.com/upload/youtube/v3/captions", "https://www.googleapis.com/youtube/v3/videos"
THUMB = "https://www.googleapis.com/upload/youtube/v3/thumbnails/set"


def state():
    return json.loads(STATE.read_text("utf-8")) if STATE.exists() else {}


def record(sid, **entry):
    STATE.write_text(json.dumps(state() | {sid: entry | {"at": datetime.now(timezone.utc).isoformat(timespec="seconds")}}, ensure_ascii=False, indent=2) + "\n", "utf-8")


def docu():
    """지금 로그인 값이 DocuDocu 것인가. 워크플로가 정한다"""
    return os.environ.get("ENG_CHANNEL") == "docu"


def book():
    return DOCU if docu() else CHANNEL


def channel():
    return json.loads(book().read_text("utf-8"))["channel_id"]


def login():
    """로그인 값과 채널 이름 확인. 이름이 맞으면 채널 ID 를 적어 둔다"""
    r = requests.get("https://www.googleapis.com/youtube/v3/channels", params={"part": "snippet", "mine": "true"}, headers={"Authorization": f"Bearer {youtube.access_token()}"}, timeout=30)
    c = json.loads(book().read_text("utf-8"))
    if r.status_code == 403 and not docu():
        return print("로그인 값이 작동합니다. 자막 권한은 없습니다")
    r.raise_for_status()
    got = r.json().get("items", [])
    if len(got) != 1 or got[0]["snippet"]["title"] != c["name"] or c["channel_id"] not in ("", got[0]["id"]):
        raise SystemExit(f"다른 채널의 로그인 값입니다: {[x['snippet']['title'] for x in got]}, 있어야 할 채널 {c['name']}")
    if not c["channel_id"]:
        book().write_text(json.dumps(c | {"channel_id": got[0]["id"]}, ensure_ascii=False) + "\n", "utf-8")
    print(f"로그인 값이 작동합니다. 채널: {c['name']}, 자막 권한 있음")


def when(sid):
    """"now", 예약 시각(datetime), "+10m" 은 올리는 때부터 10분 뒤, 일정에 없으면 None"""
    t = json.loads(PLAN.read_text("utf-8")).get(sid)
    if t and re.fullmatch(r"\+\d+m", t):
        return datetime.now(timezone.utc) + timedelta(minutes=int(t[1:-1]))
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
    s = f"{story.NO:03d} {story.SUBJECT}"
    g.tag(s, max(48, g.width(s) / 2 + 13), 158, RED, WHITE)
    g.im.crop((0, 0, 320, 180)).resize((1280, 720), 0).save(p, quality=93, subsampling=0)
    return p


TEXT = {
    "ko": ("사진 출처 (잘라 내고 밝기를 고쳐 씀)", "참고자료", "이해를 돕기 위해 모양과 크기를 과장하거나 단순하게 그린 장면이 있습니다.",
           "내레이션은 AI 음성이고, 대본과 그림은 AI 의 도움을 받아 만들었습니다. 음악과 효과음은 직접 만들었습니다. 글꼴: "),
    "en": ("Photo credits (cropped, brightness adjusted)", "Sources", "Some scenes exaggerate or simplify shapes and sizes to make the ideas easier to see.",
           "The narration is an AI voice, and the script and visuals were made with the help of AI. Music and sound effects are original. Fonts: ")}


def metadata(sid):
    """두 언어 편은 영어가 기본이고 한국어 제목과 설명은 localizations 에 담는다"""
    story, scs = make.plan(sid)
    if not make.is_bi(story):
        return page(sid, story, scs, story.INFO, "ko")
    m, k = page(sid, story, scs, story.INFO, "en"), page(sid, story, scs, story.INFO_KO, "ko")["snippet"]
    return m | {"localizations": {"en": {x: m["snippet"][x] for x in ("title", "description")}, "ko": {x: k[x] for x in ("title", "description")}}}


def page(sid, story, scs, i, lang):
    T = TEXT[lang]
    clock = lambda t: f"{int(t) // 60}:{int(t) % 60:02d}"
    ch = [f"{clock(s['start'])} {i['chapters'][s['name']]}" for s in scs if s["name"] in i["chapters"]]
    pics = ["", T[0], *[f"- {c['full']}" for c in doc.used(sid)]] if make.is_doc(story) and doc.used(sid) else []
    fonts = "Pretendard, Nanum Myeongjo" if make.is_doc(story) else "Galmuri"
    desc = "\n".join([i["summary"], "", *ch, "", T[1], *[f"- {u}" for u in i["sources"]], *pics, "",
                      T[2], T[3] + fonts + " (SIL OFL)", "",
                      " ".join("#" + t.replace(" ", "") for t in ([] if make.is_doc(story) else ["공대사건파일"]) + i["tags"][:3 if make.is_doc(story) else 2])])
    return {"snippet": {"title": i["title"], "description": desc, "tags": i["tags"] + ([] if make.is_doc(story) else ["공대 사건 파일", "공학", "도트 애니메이션"]), "categoryId": "27", "defaultLanguage": lang, "defaultAudioLanguage": lang},
            "status": status(sid)}


def reasons(sid):
    """업로드를 막는 이유. 비어 있어야 올릴 수 있다."""
    e, m, f = [], metadata(sid), make.OUT / f"{sid}.mp4"
    s = m["snippet"]
    t = when(sid)
    if make.is_doc(make.plan(sid)[0]) != docu():
        e.append("다큐멘터리는 DocuDocu 에, 나머지는 공대 사건 파일에 올린다. 지금 로그인 값은 다른 채널 것")
    if t is None:
        e.append("eng/schedule.json 에 공개 일정이 없음")
    elif t == "now" and not re.fullmatch(r"UC[\w-]{22}", channel()):
        e.append("채널 ID 를 확인하기 전에는 바로 공개하지 않음 (예약 영상을 먼저 올리면 확인된다)")
    elif t != "now" and not json.loads(PLAN.read_text("utf-8"))[sid].startswith("+") and t < datetime.now(timezone.utc) + timedelta(minutes=20):
        e.append(f"예약 시각이 지났거나 너무 가까움: {t}")
    if sid in state():
        e.append(f"이미 처리됨: {state()[sid]['status']}")
    if len(s["title"]) > 100 or len(s["description"].encode()) > 5000 or set("<>") & set(s["title"] + s["description"]):
        e.append("제목이나 설명이 YouTube 형식에 맞지 않음")
    if make.is_bi(make.plan(sid)[0]):
        k = m["localizations"]["ko"]
        if len(k["title"]) > 100 or len(k["description"].encode()) > 5000: e.append("한국어 제목이나 설명이 너무 김")
        e += [f"파일이 없음: {sid}.{x}" for x in ("ko.mp3", "ko.srt", "en.srt") if not (make.OUT / f"{sid}.{x}").exists()]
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


def languages(sid, vid, done=None):
    """방금 올린 영상에 자막 두 개와 한국어 제목, 설명을 넣는다. 권한이 없으면 까닭만 남기고 운영자가 스튜디오에서 넣는다.
    올린 직후에는 영상을 못 찾는다는 404 가 잠깐 날 수 있어 조금씩 쉬며 다시 한다. done 에 ok 로 적힌 것은 건너뛴다.
    한국어 더빙 음성은 API 로 넣을 수 없어 언제나 스튜디오에서 넣는다."""
    out = {k: v for k, v in (done or {}).items() if v == "ok"}

    def send(key, call):
        if key in out: return
        for wait in (10, 30, 60, 0):
            t = call()
            if t.ok or (t.status_code != 404 and t.status_code < 500) or not wait: break
            time.sleep(wait)
        out[key] = "ok" if t.ok else f"{t.status_code}: {t.text[:160]}"

    try:
        auth = {"Authorization": f"Bearer {youtube.access_token()}"}
        for lang in ("en", "ko"):
            head = json.dumps({"snippet": {"videoId": vid, "language": lang, "name": "", "isDraft": False}})
            body = f"--eng\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{head}\r\n--eng\r\nContent-Type: application/octet-stream\r\n\r\n".encode() + (make.OUT / f"{sid}.{lang}.srt").read_bytes() + b"\r\n--eng--"
            send("captions_" + lang, lambda: requests.post(CAPTIONS, params={"uploadType": "multipart", "part": "snippet"}, data=body, timeout=120, headers=auth | {"Content-Type": "multipart/related; boundary=eng"}))
        send("title_ko", lambda: requests.put(VIDEOS, params={"part": "localizations"}, json={"id": vid, "localizations": metadata(sid)["localizations"]}, timeout=60, headers=auth))
    except Exception as x:                       # 영상은 이미 올라갔으므로 멈추지 않는다
        out["error"] = str(x)[:200]
    return out


def send_thumbnail(sid, vid):
    try:
        t = requests.post(THUMB, params={"videoId": vid, "uploadType": "media"}, data=thumbnail(sid).read_bytes(), timeout=120,
                          headers={"Authorization": f"Bearer {youtube.access_token()}", "Content-Type": "image/jpeg"})
        return "ok" if t.ok else f"{t.status_code}: {t.text[:300]}"
    except Exception as x:                       # 영상은 이미 올라갔으므로 썸네일 실패로 멈추지 않는다
        return str(x)[:300]


def fill(sid):
    """이미 올린 영상에서 빠진 자막, 한국어 제목, 썸네일만 다시 넣는다. 영상은 다시 올리지 않는다."""
    e = state().get(sid, {})
    if e.get("status") != "uploaded" or not channel() or e.get("channel_id") != channel():
        raise SystemExit("이 채널에 올린 기록이 없습니다")
    out = {}
    if make.is_bi(make.plan(sid)[0]):
        make.subtitles(sid)
        out["languages"] = languages(sid, e["video_id"], e.get("languages"))
    if e.get("thumbnail") != "ok": out["thumbnail"] = send_thumbnail(sid, e["video_id"])
    record(sid, **e | out)
    print(f"https://youtu.be/{e['video_id']}", out)


def upload(sid):
    if state().get(sid, {}).get("status") != "uploading":
        raise SystemExit("먼저 reserve 를 실행하세요")
    try:
        r = youtube.upload(make.OUT / f"{sid}.mp4", {k: v for k, v in metadata(sid).items() if k != "localizations"})
    except Exception as x:
        record(sid, status="failed", error=str(x)[:300])
        raise
    sn, st = r.get("snippet", {}), r.get("status", {})
    c = json.loads(book().read_text("utf-8"))
    if not c["channel_id"] and sn.get("channelTitle") == c["name"]:      # 첫 업로드: 이름이 맞으면 채널 ID 를 기억한다
        c["channel_id"] = sn["channelId"]
        book().write_text(json.dumps(c, ensure_ascii=False) + "\n", "utf-8")
    ok = bool(channel()) and sn.get("channelId") == channel()
    entry = {"video_id": r["id"], "channel": sn.get("channelTitle"), "channel_id": sn.get("channelId"), "privacy": st.get("privacyStatus"), "publish_at": st.get("publishAt"), "status": "uploaded" if ok else "wrong_channel"}
    record(sid, **entry, thumbnail="pending")
    if not ok:
        raise SystemExit(f"채널이 다르거나 확인되지 않았습니다: {sn.get('channelTitle')} https://youtu.be/{r['id']}")
    result = send_thumbnail(sid, r["id"])
    if make.is_bi(make.plan(sid)[0]): entry["languages"] = languages(sid, r["id"])
    record(sid, **entry, thumbnail=result)
    print(f"https://youtu.be/{r['id']} ({entry['privacy']}, 예약 {entry['publish_at']}) 썸네일: {result} 자막: {entry.get('languages')}")


def main(cmd, sid=None):
    if cmd == "login":
        login()
    elif cmd == "prepare":
        make.OUT.mkdir(parents=True, exist_ok=True)
        m = metadata(sid)
        print(thumbnail(sid), m["snippet"]["title"], m["snippet"]["description"], sep="\n")
    elif cmd == "upload":
        upload(sid)
    elif cmd == "fill":
        fill(sid)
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
