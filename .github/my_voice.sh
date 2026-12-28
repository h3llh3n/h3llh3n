#!/bin/sh
# 비밀 값 MY_VOICE 가 있을 때만 음색 변환에 필요한 것을 설치한다
set -e
[ -n "$MY_VOICE" ] || { echo "MY_VOICE 없음: Google 기본 목소리를 씁니다"; exit 0; }
pip install -q torch==2.16.0 --index-url https://download.pytorch.org/whl/cpu
pip install -q --no-deps "git+https://github.com/myshell-ai/OpenVoice@74a1d147b17a8c3092dd5430504bd83ef6c7eb23"
