#!/bin/sh
# 쇼츠와 긴 영상 작업이 동시에 기록을 남겨도 서로 막히지 않게, 최신 내용을 받은 뒤 올린다
for i in 1 2 3 4 5; do
  git pull -q --rebase --autostash && git push -q && exit 0
  sleep $((i * 3))
done
exit 1
