# shorts_factory

책 속 한 문장과 인생의 깨달음을 애니메이션 쇼츠로 만들어 YouTube 에 올립니다.

```
python -m shorts_factory list               # 대본 목록과 상태
python -m shorts_factory make               # 다음 영상 만들기 -> out/
python -m shorts_factory make --id 002-tao-64
```

`writer`(대본) → `tts`(목소리) → `scenes`+`render`(애니메이션) → `music`(배경음악) → `youtube`(업로드)

설정은 [docs/SETUP.md](../docs/SETUP.md), 채널 분석은 [docs/BENCHMARK.md](../docs/BENCHMARK.md) 를 보세요.
ffmpeg 와 libEGL(`apt install ffmpeg libegl1 libgl1`)이 필요합니다.
