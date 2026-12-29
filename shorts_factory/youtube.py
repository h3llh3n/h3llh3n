"""YouTube Data API v3 이어올리기 업로드."""
import json
import os
import time
from pathlib import Path

import requests

UPLOAD = "https://www.googleapis.com/upload/youtube/v3/videos"
TOKEN = "https://oauth2.googleapis.com/token"
SCOPE = "https://www.googleapis.com/auth/youtube.upload"
CHUNK = 8 * 1024 * 1024


def access_token():
    try:
        data = {"client_id": os.environ["YT_CLIENT_ID"], "client_secret": os.environ["YT_CLIENT_SECRET"],
                "refresh_token": os.environ["YT_REFRESH_TOKEN"], "grant_type": "refresh_token"}
    except KeyError as e:
        raise SystemExit(f"환경변수 {e} 가 필요합니다. docs/SETUP.md 참고") from None
    r = requests.post(TOKEN, data=data, timeout=30)
    if not r.ok:
        raise RuntimeError(f"토큰 갱신 실패 {r.status_code}: {r.text[:300]} (invalid_grant 면 auth 를 다시 실행하세요)")
    return r.json()["access_token"]


def metadata(script, quotes, cfg):
    q = quotes.get(script.quote_id)
    body = [b.plain for b in script.beats if b.role not in ("quote", "close")]
    lines = [script.summary, "", *body, ""]
    if q:
        lines += [f"“{q.ko}”", f"- {q.source} {q.ref}"] + [f"원문: {q.original}", "우리말 번역: 채널에서 직접 옮김"] + [""]
    lines += [script.question, ""]
    tags = list(dict.fromkeys(script.tags + cfg["base_tags"]))
    lines.append(" ".join("#" + t.replace(" ", "") for t in script.tags[:3] + ["쇼츠"]))
    clean = lambda s: s.replace("<", "").replace(">", "")       # API 가 거부하는 문자
    return {
        "snippet": {"title": clean(script.title)[:100], "description": clean("\n".join(lines)), "tags": tags,
                    "categoryId": cfg["category_id"], "defaultLanguage": "ko", "defaultAudioLanguage": "ko"},
        "status": {"privacyStatus": cfg["privacy"], "selfDeclaredMadeForKids": False,
                   "containsSyntheticMedia": cfg["contains_synthetic_media"]}}


def upload(path, body):
    path = Path(path)
    size = path.stat().st_size
    auth = {"Authorization": f"Bearer {access_token()}"}
    r = requests.post(UPLOAD, params={"uploadType": "resumable", "part": ",".join(body)}, timeout=60,
                      headers=auth | {"Content-Type": "application/json; charset=UTF-8",
                                      "X-Upload-Content-Type": "video/mp4", "X-Upload-Content-Length": str(size)},
                      data=json.dumps(body).encode())
    if not r.ok:
        raise RuntimeError(f"업로드 시작 실패 {r.status_code}: {r.text[:500]}")
    url, pos, fails = r.headers["Location"], 0, 0
    with path.open("rb") as f:
        while True:
            try:
                if fails:               # 끊긴 뒤에는 서버가 받은 위치부터 다시
                    time.sleep(min(60, 2 ** fails))
                    r = requests.put(url, headers=auth | {"Content-Range": f"bytes */{size}"}, timeout=60)
                else:
                    f.seek(pos)
                    data = f.read(CHUNK)
                    r = requests.put(url, data=data, timeout=300, headers=auth | {
                        "Content-Range": f"bytes {pos}-{pos + len(data) - 1}/{size}"})
            except requests.RequestException:
                r = None
            if r is not None and r.status_code in (200, 201):
                return r.json()
            if r is not None and r.status_code == 308:
                pos = int(r.headers["Range"].split("-")[1]) + 1 if "Range" in r.headers else 0
                fails = 0
                continue
            if r is not None and r.status_code < 500 and r.status_code != 429:
                raise RuntimeError(f"업로드 실패 {r.status_code}: {r.text[:500]}")
            fails += 1
            if fails > 7:
                raise RuntimeError("업로드 재시도 횟수 초과")


def caption(video_id, lang, path):
    """자막 올리기. youtube.force-ssl 권한이 있는 로그인이어야 한다. 결과를 글로 돌려준다."""
    meta = json.dumps({"snippet": {"videoId": video_id, "language": lang, "name": "", "isDraft": False}})
    body = f"--SRT\r\nContent-Type: application/json; charset=UTF-8\r\n\r\n{meta}\r\n--SRT\r\nContent-Type: application/octet-stream\r\n\r\n{Path(path).read_text('utf-8')}\r\n--SRT--"
    try:
        r = requests.post("https://www.googleapis.com/upload/youtube/v3/captions", params={"part": "snippet", "uploadType": "multipart"}, data=body.encode(), timeout=120,
                          headers={"Authorization": f"Bearer {access_token()}", "Content-Type": "multipart/related; boundary=SRT"})
        return "ok" if r.ok else f"{r.status_code}: {r.text[:300]}"
    except Exception as e:                      # 영상은 이미 올라갔으므로 멈추지 않는다
        return str(e)[:300]


def authorize(client_secret_file, prefix=""):
    """내 컴퓨터에서 한 번만 실행: 브라우저 로그인 후 refresh token 출력."""
    from google_auth_oauthlib.flow import InstalledAppFlow
    creds = InstalledAppFlow.from_client_secrets_file(client_secret_file, [SCOPE]).run_local_server(
        port=0, access_type="offline", prompt="consent")
    print("\nGitHub Secrets 에 등록하세요 (다른 곳에 공유 금지):")
    print(prefix + "YT_CLIENT_ID     =", creds.client_id)
    print(prefix + "YT_CLIENT_SECRET =", creds.client_secret)
    print(prefix + "YT_REFRESH_TOKEN =", creds.refresh_token)
