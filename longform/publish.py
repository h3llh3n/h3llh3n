"""python -m longform.publish <check|reserve|upload> <이야기>  긴 영상을 한 번만 공개로 올린다."""
import json
import subprocess
import sys
from pathlib import Path

import requests

from shorts_factory import slot, youtube
from shorts_factory.__main__ import now

from . import catalog, render

THUMB = "https://www.googleapis.com/upload/youtube/v3/thumbnails/set"


def save(name, **entry):
    catalog.STATE.write_text(json.dumps(catalog.published() | {name: entry | {"at": now()} | slot.note()}, ensure_ascii=False, indent=2) + "\n", "utf-8")


def metadata(name):
    text = Path(f"docs/longform-{name}-youtube.txt").read_text("utf-8")
    title, desc = text.split("[제목]\n")[1].split("\n\n[설명]\n")
    title, desc = title.strip(), desc.strip().replace("{chapters}", render.chapters(catalog.load(name)))
    assert title and len(title) <= 100 and len(desc.encode()) <= 5000 and not set("<>") & set(title + desc)
    return {"snippet": {"title": title, "description": desc,
                        "tags": [w[1:] for w in desc.splitlines()[-1].split() if w.startswith("#")],
                        "categoryId": "27", "defaultLanguage": "ko", "defaultAudioLanguage": "ko"},
            "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": False}}


def check(video):
    """길이와 소리가 정상일 때만 올린다."""
    d = json.loads(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "stream=codec_type,duration", "-of", "json",
                                   str(video)], check=True, capture_output=True).stdout)["streams"]
    length = {s["codec_type"]: float(s["duration"]) for s in d}
    assert 600 <= length["video"] <= 900 and abs(length["video"] - length["audio"]) < 1, length


def main():
    cmd, name = sys.argv[1:3]
    video, thumb, body = Path(f"out/{name}.mp4"), Path(f"out/{name}_thumb.jpg"), metadata(name)
    if cmd == "check":
        check(video)
        print(body["snippet"]["description"])
        return
    if cmd == "reserve":
        if name in catalog.published():
            raise SystemExit(f"{name} 은 이미 처리됨: {catalog.published()[name]}")
        check(video)
        assert 0 < thumb.stat().st_size < 2_000_000
        save(name, status="uploading")
        return
    if catalog.published().get(name, {}).get("status") != "uploading":
        raise SystemExit("먼저 reserve 를 실행하세요")
    body = slot.apply(body)
    try:
        r = youtube.upload(video, body)
    except Exception as e:
        save(name, status="failed", error=str(e)[:300])
        raise
    entry = {"status": "published", "video_id": r["id"], "privacy": r.get("status", {}).get("privacyStatus")}
    save(name, **entry, thumbnail="pending")
    try:
        t = requests.post(THUMB, params={"videoId": r["id"], "uploadType": "media"}, data=thumb.read_bytes(), timeout=120,
                          headers={"Authorization": f"Bearer {youtube.access_token()}", "Content-Type": "image/jpeg"})
        result = "ok" if t.ok else f"{t.status_code}: {t.text[:300]}"
    except Exception as e:                  # 영상은 이미 올라갔으므로 썸네일 실패로 멈추지 않는다
        result = str(e)[:300]
    save(name, **entry, thumbnail=result)
    print(f"https://youtu.be/{r['id']} ({entry['privacy']}, 예약 {r.get('status', {}).get('publishAt')}) 썸네일: {result}")


if __name__ == "__main__":
    main()
