"""python -m shorts_factory <명령>"""
import argparse
import json
import os
import shutil
from datetime import datetime, timezone
from pathlib import Path

from . import english, login, schema, slot, youtube

STATE = schema.ROOT / "state" / "published.json"
OUT = Path("out")
CAPTIONS = Path("captions")


def load_state():
    return json.loads(STATE.read_text("utf-8")) if STATE.exists() else {}


def save_state(state):
    STATE.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", "utf-8")


def now():
    return datetime.now(timezone.utc).isoformat(timespec="seconds")


def cmd_make(a):
    from . import tts
    from .render import render
    cfg, quotes = schema.load_config(), schema.load_quotes()
    scripts, state = schema.load_scripts(quotes), load_state()
    if a.id:
        s = scripts[a.id]
    else:
        s = next((x for x in scripts.values() if x.id not in state and english.english_file(x.id).exists()), None)       # 영어까지 준비된 것만
        if s is None:
            raise SystemExit("영어 대본(content/en)이 있는 쇼츠가 없습니다")
    if a.require_voice and not tts.provider():
        raise SystemExit("목소리 설정이 없습니다. GOOGLE_TTS_API_KEY 또는 ELEVENLABS_* 를 설정하세요")
    info = render(s, quotes, cfg, OUT / f"{s.id}.mp4")
    (OUT / "job.json").write_text(json.dumps({"id": s.id, "video": str(OUT / f"{s.id}.mp4"), **info}))
    print(f"{s.id}: {OUT / (s.id + '.mp4')} {info}")


def job():
    return json.loads((OUT / "job.json").read_text())


def cmd_reserve(a):
    """업로드 전에 먼저 기록한다. 중간에 죽어도 같은 영상을 두 번 올리지 않는다."""
    state, j = load_state(), job()
    if j["id"] in state:
        raise SystemExit(f"{j['id']} 는 이미 처리됨: {state[j['id']]}")
    state[j["id"]] = {"status": "uploading", "at": now(), **slot.note()}
    save_state(state)


def cmd_upload(a):
    cfg, quotes, j, state = schema.load_config(), schema.load_quotes(), job(), load_state()
    if state.get(j["id"], {}).get("status") != "uploading":
        raise SystemExit("먼저 reserve 를 실행하세요")
    s = schema.load_scripts(quotes)[j["id"]]
    body = slot.apply(youtube.metadata(s, quotes, cfg))
    try:
        r = youtube.upload(j["video"], body)
    except Exception as e:
        state[s.id] = {"status": "failed", "at": now(), "error": str(e)[:300], **slot.note()}
        save_state(state)
        raise
    got = r.get("status", {}).get("privacyStatus")
    state[s.id] = {"status": "published", "at": now(), "video_id": r["id"], "privacy": got, **slot.note()}
    if "localizations" in body:             # 자막은 bilingual.captions 가 올린다
        CAPTIONS.mkdir(exist_ok=True)
        for lang in ("en", "ko"):
            shutil.copy(Path(j["video"]).with_suffix(f".{lang}.srt"), CAPTIONS / f"{s.id}.{lang}.srt")
        state[s.id] |= {"captions": "pending", "srt": {r["id"]: str(CAPTIONS / s.id)}}
    save_state(state)
    print(f"https://youtube.com/shorts/{r['id']} ({got})")
    if body["status"].get("publishAt"):
        print(f"예약 공개: {r['status'].get('publishAt')}")
        if not r["status"].get("publishAt"):
            print("::warning::예약 공개 시각이 저장되지 않았습니다. YouTube 스튜디오에서 확인하세요.")
    elif got != cfg["privacy"]:
        print(f"::warning::요청한 공개 상태는 {cfg['privacy']} 인데 {got} 로 올라갔습니다. API 프로젝트 심사 상태를 확인하세요.")


def cmd_list(a):
    state = load_state()
    for s in schema.load_scripts().values():
        print(f"{state.get(s.id, {}).get('status', '대기'):10} {s.id:24} {s.title}")


def main():
    p = argparse.ArgumentParser(prog="shorts_factory")
    sub = p.add_subparsers(required=True)
    m = sub.add_parser("make", help="다음 영상 만들기")
    m.add_argument("--id")
    m.add_argument("--require-voice", action="store_true")
    m.set_defaults(f=cmd_make)
    sub.add_parser("reserve", help="업로드 예약 기록").set_defaults(f=cmd_reserve)
    sub.add_parser("upload", help="YouTube 업로드").set_defaults(f=cmd_upload)
    sub.add_parser("list", help="대본 목록과 상태").set_defaults(f=cmd_list)
    t = sub.add_parser("auth", help="최초 1회 YouTube 로그인")
    t.add_argument("client_secret")
    t.set_defaults(f=lambda a: login.authorize(a.client_secret))
    a = p.parse_args()
    a.f(a)


if __name__ == "__main__":
    main()
