"""python -m bilingual.captions <published.json>...  아직 자막이 없는 영상에 영어와 한국어 자막을 올린다.

로그인 권한에 youtube.force-ssl 이 없으면 알리기만 하고 넘어간다. 권한이 생긴 뒤 실행하면 밀린 것도 올라간다.
영상 기록에 {"captions": "pending", "srt": {영상번호: captions/이름}} 이 있어야 한다.
"""
import json
import sys
from pathlib import Path

import requests

from shorts_factory import youtube

LIST = "https://www.googleapis.com/youtube/v3/captions"
INSERT = "https://www.googleapis.com/upload/youtube/v3/captions"
NAMES = {"en": "", "ko": ""}                 # 빈 이름이면 언어 이름만 보인다


def push(token, vid, stem):
    auth = {"Authorization": f"Bearer {token}"}
    r = requests.get(LIST, params={"part": "snippet", "videoId": vid}, headers=auth, timeout=60)
    if r.status_code == 403:
        raise PermissionError(r.text[:200])
    r.raise_for_status()
    have = {i["snippet"]["language"] for i in r.json()["items"] if i["snippet"].get("trackKind") != "asr"}
    for lang, name in NAMES.items():
        if lang in have:                     # 같은 언어가 두 번 올라가지 않게
            continue
        meta = {"snippet": {"videoId": vid, "language": lang, "name": name, "isDraft": False}}
        r = requests.post(INSERT, params={"part": "snippet", "uploadType": "multipart"}, headers=auth, timeout=120,
                          files={"metadata": (None, json.dumps(meta), "application/json; charset=UTF-8"),
                                 "media": ("c.srt", Path(f"{stem}.{lang}.srt").read_bytes(), "application/octet-stream")})
        r.raise_for_status()


def main(paths):
    todo = [(Path(p), json.loads(Path(p).read_text("utf-8"))) for p in paths if Path(p).exists()]
    if not any(e.get("captions") == "pending" for _, d in todo for e in d.values()):
        return
    token = youtube.access_token()
    for p, d in todo:
        for name, e in d.items():
            if e.get("captions") != "pending" or e.get("status") != "published":
                continue
            try:
                for vid, stem in e["srt"].items():
                    push(token, vid, stem)
                e["captions"] = "ok"
                print(f"{name}: 자막 완료")
            except PermissionError:
                print("::warning::자막 권한이 없습니다. docs/SETUP.md 대로 YouTube 로그인을 한 번 더 하면 밀린 자막까지 올라갑니다")
                return
            except (requests.RequestException, OSError) as x:
                print(f"::warning::{name}: 자막 실패, 다음에 다시 합니다: {str(x)[:200]}")
        p.write_text(json.dumps(d, ensure_ascii=False, indent=2) + "\n", "utf-8")


if __name__ == "__main__":
    main(sys.argv[1:])
