"""python -m mystery.login client_secret.json   내 컴퓨터에서 한 번만 실행하는 「기묘한 기록」 채널 로그인.

자막까지 자동으로 올리려고 다른 채널보다 넓은 권한(youtube.force-ssl)을 받는다. 로그인한 채널 이름을 먼저 보여 준다."""
import sys

import requests

SCOPES = ["https://www.googleapis.com/auth/youtube.upload", "https://www.googleapis.com/auth/youtube.force-ssl"]


def main(client, prefix):
    from google_auth_oauthlib.flow import InstalledAppFlow
    c = InstalledAppFlow.from_client_secrets_file(client, SCOPES).run_local_server(port=0, access_type="offline", prompt="consent")
    cid, name = channel(c.token)
    print(f"\n로그인한 채널: {name}\n채널 주소: https://www.youtube.com/channel/{cid}\n이 이름이 올릴 채널이 아니면 아래 값을 쓰지 말고 다시 실행하세요.")
    print("\nGitHub Secrets 에 등록하세요 (다른 곳에 공유 금지):")
    print(f"{prefix}_YT_CLIENT_ID     =", c.client_id)
    print(f"{prefix}_YT_CLIENT_SECRET =", c.client_secret)
    print(f"{prefix}_YT_REFRESH_TOKEN =", c.refresh_token)


def channel(token):
    r = requests.get("https://www.googleapis.com/youtube/v3/channels", params={"part": "snippet", "mine": "true"}, headers={"Authorization": f"Bearer {token}"}, timeout=30)
    if not r.ok:
        raise SystemExit(f"채널 확인 실패 {r.status_code}: {r.text[:300]}")
    items = r.json().get("items") or []
    if not items:
        raise SystemExit("이 계정에는 YouTube 채널이 없습니다. 새 채널을 고르고 다시 로그인하세요")
    return items[0]["id"], items[0]["snippet"]["title"]


if __name__ == "__main__":
    main(sys.argv[1], "MYS")
