"""내 컴퓨터에서 한 번만: python -m eng.login client_secret.json  (공대 사건 파일 새 채널로 로그인)"""
import sys

from shorts_factory.youtube import authorize

if __name__ == "__main__":
    authorize(sys.argv[1], "ENG_")
