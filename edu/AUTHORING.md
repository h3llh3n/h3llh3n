# 매일 1편 만들기 안내

2026-12-29 부터 하루 1편, 공개 시각은 한국 시간 08:00. 과목은 날마다 경제 → 과학 → 철학 → 국어 → 수학 → AI → 메카트로닉스공학 (2026-12-28 이 경제).
미리 비공개로 올리면 YouTube 가 `publishAt` 시각에 공개한다. 이미 지난 자리는 채우지 않는다.

## 순서
1. `git pull` 후 `python -m edu.pipeline.schedule 2` 로 오늘과 내일의 빈 자리와 과목을 본다. `edu/published.json` 에 `failed`, `uploading` 이 남아 있으면 먼저 까닭을 확인하고, YouTube 에 이미 올라갔을 수 있으니 함부로 지우고 다시 올리지 않는다.
2. 주제를 정한다. `edu/drafts/` 에 있는 주제, 비유, 예시와 겹치지 않는 "왜 ~할까?" 질문이 좋다.
3. 웹 검색으로 사실을 확인한다. 항목마다 서로 다른 자료 2개 이상. `mit.edu`, `youtube.com` 은 검색에서 뺀다. 확인하지 못한 것은 쓰지 않는다. 정치, 종교, 투자 권유, 특정 상품 추천은 피한다.
4. 파일을 쓴다. 가장 최근 영상의 같은 파일을 본보기로 삼는다.
   - `edu/input/<이름>/concepts.json`, `references.json`: 개념 3개, 근거 번호 연결
   - `edu/drafts/<이름>.json`: 14장면(시작 1, 개념마다 질문·비유·설명·퀴즈 4, 정리 1), 문장 25자 이내, 새 비유. 장면은 10~20초(대략 5~7문장)
   - 영어 자막과 제목(필수): 초안의 장면마다 `en`(문장 수와 같은 쉬운 영어 문장, 80자 이내), 맨 바깥에 `en: {title, opening, summary, note, names}`(names 는 개념 순서대로 영어 이름). 음성과 화면 글자는 한국어가 기본이다
   - `edu/stages/<이름>.py`: `Video(Stage)` 의 `s01`~`s14` 와 `thumb_props`. 소품은 `edu/pipeline/props.py`. 문장 번호는 0부터 `self.at(i, ...)`. 퀴즈는 `self.think`
   - `edu/schedule.json`: 자리와 이름
5. `EDU_VIDEO=<이름> python -m edu.pipeline.run validate script` 통과 후 커밋, 푸시.
6. Actions `daily-short.yml` 을 작업 브랜치에서 `edu=voice`, `edu_video=<이름들>` 로 실행하고 `git pull`. 비밀 값 `MY_VOICE` 가 있으면 새 영상은 운영자 본인 음색으로 만들어진다. 어느 목소리인지는 `edu/voice/<이름>/voice.json` 에서 확인해 알린다. `MY_VOICE` 가 없으면 예전 목소리(Leda)로 만들어 그대로 올리고, 그 사실을 알린다. 이미 만든 영상의 음성은 다시 만들지 않는다. 녹음 파일과 `MY_VOICE` 값은 저장소, 로그, 채팅에 남기지 않는다.
7. `EDU_VIDEO=<이름> python -m edu.pipeline.run all` 로 만들고, 장면마다 문장 끝 화면을 모아 직접 본다. 글자 겹침, 화면 밖으로 나감, 물에 잠겨 안 보이는 글자, 그림과 말의 어긋남을 고친다. 썸네일도 본다. 음량은 약 -15 LUFS.
8. `python -m pytest edu/tests` 통과 후 커밋, 푸시.
9. `edu=publish` 를 **한 편씩** 실행한다. 앞 실행이 끝난 뒤 다음 것을 실행한다.
10. `edu/published.json` 에서 `published`, `private`, `publish_at`, `thumbnail: ok`, `captions_en: ok` 를 확인하고 결과를 알린다.

`captions_en` 이 403 이면 로그인 권한(youtube.force-ssl)이 모자란 것이다. 영상은 그대로 두고, `edu/build/<이름>/en.srt` 를 운영자에게 보내며 `python -m edu.login` 재로그인을 부탁한다. 영상을 다시 올리지 않는다.

## 지킬 것
- MIT OCW 의 영상, 음성, 자막, 강의 자료, 문장, 예시, 목차는 열지도 쓰지도 않는다. 다른 영상과 책의 표현, 그림, 음악도 쓰지 않는다.
- 배경음악은 마림바, 퀴즈 장면만 탐정 음악. "셋, 둘, 하나" 는 넣지 않는다.
- 비유를 사람이 확인하지 않았으면 확인했다고 쓰지 않는다. 자동 업로드는 `edu/approvals/auto.json` 의 지시에 따른다.
- 검사를 통과하지 못하면 올리지 않고 까닭을 알린다. 검사를 느슨하게 고쳐 통과시키지 않는다.
- `EDU_YT_*` 로그인만 쓴다. main 에는 합치지 않는다.
