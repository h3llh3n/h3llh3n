"""내 컴퓨터에서 한 번만: py -m shorts_factory.login client_secret.json

영상 제작용 패키지 없이 google-auth-oauthlib 만으로 실행되게 다른 모듈을 불러오지 않는다.
"""
import sys

SCOPES = ["https://www.googleapis.com/auth/youtube.upload", "https://www.googleapis.com/auth/youtube.force-ssl"]     # 뒤의 것은 자막용


def authorize(client_secret_file, prefix=""):
    """브라우저 로그인 후 refresh token 출력."""
    from google_auth_oauthlib.flow import InstalledAppFlow
    creds = InstalledAppFlow.from_client_secrets_file(client_secret_file, SCOPES).run_local_server(
        port=0, access_type="offline", prompt="consent")
    print("\nGitHub Secrets 에 등록하세요 (다른 곳에 공유 금지):")
    print(prefix + "YT_CLIENT_ID     =", creds.client_id)
    print(prefix + "YT_CLIENT_SECRET =", creds.client_secret)
    print(prefix + "YT_REFRESH_TOKEN =", creds.refresh_token)


if __name__ == "__main__":
    authorize(sys.argv[1])
