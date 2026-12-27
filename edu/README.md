# It's So Easy 교육 영상 파이프라인

`edu/input` 의 개념, 참고자료, 스타일만으로 초등 고학년용 3~5분 애니메이션을 만든다.

| 단계 | 이름 | 결과 (`edu/build/<이름>/`) |
|---|---|---|
| 1 입력 검사 | `validate` | `validation.json` |
| 2 대본 | `script` | `script.json` (초안은 `edu/drafts/`) |
| 3 장면 | `scenes` | `scenes.json` |
| 5 음성 | `voice` | `edu/voice/` (Google 키 필요, GitHub Actions 에서 실행) |
| 5 자막 | `subtitle` | `final.srt`, `voice.json` |
| 4 애니메이션 | `render` | `scenes/*.mp4`, `render.json` |
| 6 합성 | `compose` | `final.mp4`, `compose.json`, `assets_log.json` |
| 7 유사도 | `similarity` | `similarity_report.md`, `similarity.json` |
| 8 메타데이터 | `metadata` | `metadata.json` |
| 증빙, 썸네일 | `provenance`, `thumb` | `provenance.json`, `thumbnail.jpg` |
| 9 업로드 | `python -m edu.pipeline.publish` | `edu/published.json` |

장면 길이를 실제 음성에 맞추려고 음성을 애니메이션보다 먼저 만든다.

```
sudo apt-get install ffmpeg libpango1.0-dev libcairo2-dev pkg-config
pip install -r requirements.txt -r edu/requirements.txt
EDU_VIDEO=ship-float python -m edu.pipeline.run all   # 음성은 edu/voice 에 있는 것을 쓴다
python -m edu.pipeline.run render compose # 필요한 단계만
python -m pytest edu/tests
```

GitHub Actions 의 `daily-short.yml` 을 `edu: voice` 로 실행하면 음성을, `edu: publish` 로 실행하면 영상을 만들어 비공개로 올린다.

## 지키는 것
- 입력은 정해진 JSON 파일뿐이다. 다른 파일이 있으면 열지 않고 멈춘다. 원본 강의 자료는 어떤 단계에서도 쓰지 않는다.
- 서로 다른 자료 2개 이상으로 확인하지 못한 항목은 `[검토 필요]` 가 되고 업로드가 막힌다.
- `original_notes_hash.json` 이 없으면 유사도는 '검사 안 함' 으로 적는다. 비유와 예시를 사람이 확인했거나(`edu/approvals/<이름>.json`), 운영자의 자동 업로드 지시(`auto.json`)와 예약 시각이 있어야 올릴 수 있다. 보고서에는 둘을 구분해 적는다.
- 업로드는 `EDU_YT_*` 로그인만 쓰고 비공개, 아동용으로 올린다. 다른 채널이면 실패로 기록한다.
- 개념과 대본 초안은 AI 가 썼다. 출처는 검색 결과 발췌로 확인했고 원문 페이지는 직접 열지 못했다.

매일 2편을 만드는 순서는 [AUTHORING.md](AUTHORING.md) 에 있다. 일정은 `edu/schedule.json`, `python -m edu.pipeline.schedule` 로 본다.
