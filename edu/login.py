"""내 컴퓨터에서 한 번만: python -m edu.login client_secret.json  (It's So Easy 채널로 로그인, 자막까지 올리는 권한)"""
import sys

from mystery.login import main

if __name__ == "__main__":
    main(sys.argv[1], "EDU")
