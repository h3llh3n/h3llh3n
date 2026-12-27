# It's So Easy 교육 영상 파이프라인

| 단계 | 명령 | 결과 |
|---|---|---|
| 1 입력 검사 | `python -m edu.pipeline.validate` | `edu/build/snack-price/validation.json` |

- 입력은 `edu/input/` 의 정해진 JSON 파일뿐이다. 다른 파일이 있으면 열지 않고 멈춘다.
- `references.json` 의 `used_for` 에는 그 자료로 확인한 항목을 적는다 (`C1.definition`, `C1.formula`, `C1.F1` = 첫 번째 사실).
- 서로 다른 자료 2개 이상으로 확인하지 못한 항목은 `[검토 필요]` 가 된다.
- 개념 초안은 AI 가 쓰고 채널 운영자가 검토한다. 출처 본문은 검색 결과 발췌로 확인했고 원문 페이지는 직접 열지 못했다.
- 테스트: `python -m pytest edu/tests`
