"""내 컴퓨터에서 한 번만: python -m health.login client_secret.json  (새 건강 채널로 로그인)"""
import sys

from shorts_factory.youtube import authorize

if __name__ == "__main__":
    authorize(sys.argv[1], "HEALTH_")
