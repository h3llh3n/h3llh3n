"""python -m longform.publish <check|reserve|upload> <이야기>  긴 영상을 한 번만 공개로 올린다."""
import json
import shutil
import subprocess
import sys
from pathlib import Path

import requests

from shorts_factory import slot, youtube
from shorts_factory.__main__ import now

from . import catalog, render

KOREAN = "영어 영상입니다. 설정에서 한국어 자막을 고를 수 있고, 한국어 더빙은 준비되는 대로 오디오 트랙에 추가됩니다.\n\n"
CAPTIONS = Path("captions")
THUMB = "https://www.googleapis.com/upload/youtube/v3/thumbnails/set"


def save(name, **entry):
    catalog.STATE.write_text(json.dumps(catalog.published() | {name: entry | {"at": now()} | slot.note()}, ensure_ascii=False, indent=2) + "\n", "utf-8")


def metadata(name):
    text = Path(f"docs/longform-{name}-youtube.txt").read_text("utf-8")
    title, desc = text.split("[제목]\n")[1].split("\n\n[설명]\n")
    story = catalog.film(name)
    en = getattr(story, "EN", None)
    title, desc = title.strip(), desc.strip().replace("{chapters}", render.chapters(story, "chapter_ko" if en else "chapter"))
    good = lambda t, d: t and len(t) <= 100 and len(d.encode()) <= 5000 and not set("<>") & set(t + d)
    assert good(title, desc)
    if en:                                  # 영어가 기본, 한국어 제목과 설명은 한국어 시청자에게 보인다
        text = en["description"].replace("{chapters}", render.chapters(story)) + "\n\n" + " ".join("#" + t.replace(" ", "") for t in en["tags"][:4])
        assert good(en["title"], text) and "{" not in text
        return {"snippet": {"title": en["title"], "description": text, "tags": en["tags"], "categoryId": "27", "defaultLanguage": "en", "defaultAudioLanguage": "en"},
                "localizations": {"ko": {"title": title, "description": KOREAN + desc}},
                "status": {"privacyStatus": "public", "selfDeclaredMadeForKids": False, "containsSyntheticMedia": False}}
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
    if "localizations" in body:             # 자막은 bilingual.captions 가 올린다
        CAPTIONS.mkdir(exist_ok=True)
        for lang in ("en", "ko"):
            shutil.copy(f"out/{name}.{lang}.srt", CAPTIONS / f"{name}.{lang}.srt")
        entry |= {"captions": "pending", "srt": {r["id"]: str(CAPTIONS / name)}}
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
