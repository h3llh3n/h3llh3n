"""내 컴퓨터에서 한 번만 실행한다.

py -u -m eng.login client_secret.json          공대 사건 파일
py -u -m eng.login client_secret.json DOCU_    DocuDocu

올리기 권한과 함께 자막, 한국어 제목을 넣는 권한(youtube.force-ssl)을 받는다. 이 권한은 영상 수정과 삭제도 할 수 있으므로
eng/publish.py 는 방금 올린 영상에 자막과 한국어 제목을 넣고 채널 이름을 확인하는 데만 쓴다."""
import json
import os
import sys
from pathlib import Path

import requests

SCOPES = ["https://www.googleapis.com/auth/youtube.upload", "https://www.googleapis.com/auth/youtube.force-ssl"]
FILES = {"ENG_": "channel.json", "DOCU_": "docu_channel.json"}


def authorize(client_secret_file, prefix="ENG_"):
    from google_auth_oauthlib.flow import InstalledAppFlow
    os.environ["OAUTHLIB_RELAX_TOKEN_SCOPE"] = "1"       # 권한을 빼고 허용해도 멈추지 않고 아래에서 알려 준다
    want = json.loads((Path(__file__).parent / FILES[prefix]).read_text("utf-8"))["name"]
    print(f"브라우저에서 [{want}] 채널을 고르고, 권한 칸을 모두 체크한 뒤 계속을 누르세요.")
    flow = InstalledAppFlow.from_client_secrets_file(client_secret_file, SCOPES)
    c = flow.run_local_server(port=0, access_type="offline", prompt="consent")
    got = flow.oauth2session.token.get("scope") or []
    if set(SCOPES) - set(got.split() if isinstance(got, str) else got):
        raise SystemExit("\n권한 칸이 모두 체크되지 않았습니다. 같은 명령을 다시 실행하고 모두 체크해 주세요.")
    r = requests.get("https://www.googleapis.com/youtube/v3/channels", params={"part": "snippet", "mine": "true"}, headers={"Authorization": f"Bearer {c.token}"}, timeout=30)
    if not r.ok:
        raise SystemExit(f"\n채널 이름을 확인하지 못했습니다: {r.status_code} {r.text[:300]}")
    names = [x["snippet"]["title"] for x in r.json().get("items", [])]
    if names != [want]:
        raise SystemExit(f"\n다른 채널로 로그인했습니다: {', '.join(names) or '채널 없음'}\n같은 명령을 다시 실행하고 [{want}] 를 골라 주세요.")
    print(f"\n로그인한 채널: {want}\nGitHub Secrets 에 등록하세요 (다른 곳에 공유 금지):")
    for k, v in (("CLIENT_ID", c.client_id), ("CLIENT_SECRET", c.client_secret), ("REFRESH_TOKEN", c.refresh_token)): print(f"\n{prefix}YT_{k}\n{v}")


if __name__ == "__main__":
    authorize(*sys.argv[1:])
