"""내 컴퓨터에서 한 번만: python -m eng.login client_secret.json  (공대 사건 파일 채널로 로그인)

올리기 권한과 함께 자막, 한국어 제목을 넣는 권한(youtube.force-ssl)을 받는다. 이 권한은 영상 수정과 삭제도 할 수 있으므로
eng/publish.py 는 방금 올린 영상에 자막과 한국어 제목을 넣는 데만 쓴다."""
import sys

from shorts_factory import youtube

SCOPES = [youtube.SCOPE, "https://www.googleapis.com/auth/youtube.force-ssl"]


def authorize(client_secret_file, prefix="ENG_"):
    from google_auth_oauthlib.flow import InstalledAppFlow
    c = InstalledAppFlow.from_client_secrets_file(client_secret_file, SCOPES).run_local_server(port=0, access_type="offline", prompt="consent")
    print("\nGitHub Secrets 에 등록하세요 (다른 곳에 공유 금지):")
    for k, v in (("CLIENT_ID", c.client_id), ("CLIENT_SECRET", c.client_secret), ("REFRESH_TOKEN", c.refresh_token)): print(f"{prefix}YT_{k} = {v}")


if __name__ == "__main__":
    authorize(sys.argv[1])
