# 공대 사건 파일 만들기 안내

공대에서 배우는 개념과 이론을 누구나 이해하도록 도트 애니메이션으로 설명하는 시리즈. 실제 사건이나 수수께끼에서 시작해 단서(개념)를 하나씩 찾는 "사건 추적" 형식이다.

## 운영자가 정한 것
- 분야 순서: 물리학 → 화학 → 재료역학 → 신소재공학 → 반도체공학 → 메카트로닉스공학 → 기계공학 → 전기공학 → 전자공학 → 컴퓨터공학
- 정보가 다양하게 들어 있고, 집중해서 볼 수 있도록 화면 효과가 많아야 한다. 배경음악은 장면 분위기에 맞춘다.
- 수익용 영상이라 저작권 문제를 항상 피한다.
- It's So Easy, 쇼츠 채널과 **다른 새 채널**에 올린다. 채널 이름은 「공대 사건 파일」. 채널은 운영자가 만들어 로그인한다.
- 목소리: 002 까지는 Google Enceladus. **003 부터는 운영자 본인의 음색**(비밀 값 `MY_VOICE`, 바탕은 Google Charon). `MY_VOICE` 가 없으면 `eng.voice` 가 멈춘다. 만든 영상의 음성은 다시 만들지 않는다. 녹음과 `MY_VOICE` 값은 저장소, 로그에 남기지 않는다.

- 로고: 1번 돋보기 속 톱니바퀴. 프로필 사진과 배너는 `python -m eng.banner` → `out/eng/channel/` (배너 교체는 운영자가 YouTube 스튜디오에서 한다)

## 편 목록
| 번호 | 분야 | 이야기 | 상태 |
|---|---|---|---|
| 001 | 재료역학 | `comet` 금속은 왜 지치는가 (5분 34초) | 공개 (2026-12-29) |
| 002 | 물리학 | `pioneer` 우주선은 왜 느려졌는가 (5분 49초) | 2026-12-30 오전 8시 예약 |
| 003 | 화학 | `ozone` 오존은 왜 사라졌는가 (6분 10초) | 본인 음색으로 완성. 승인받아 2026-12-31 오전 8시 공개로 예약함 |
| 004 | 신소재공학 | `nitinol` 금속은 어떻게 기억하는가 | 본인 음색으로 완성 (5분 36초). 2027-01-01 오전 8시 공개로 예약 |

**005~016 은 이어지는 반도체 시리즈 12부작이다. 계획과 규칙: `docs/eng-semiconductor-series.md`**

재료역학은 001 로 만들었으므로 화학 다음은 신소재공학으로 넘어간다.

## 순서
1. 웹 검색으로 사실을 확인한다. 항목마다 자료 2개 이상이 좋다. `mit.edu`, `youtube.com` 은 뺀다. 확인한 것, 일반 지식, 직접 계산한 것을 `docs/eng-<이름>.md` 에 나눠 적는다. (본보기: `docs/eng-comet.md`)
2. `eng/stories/<이름>.py` 에 대본(14장면, 80문장 안팎, 5~6분), `<이름>_art.py` 에 장면 그림을 쓴다. 본보기는 `comet`. 그림 도구는 `eng/px.py`, 음악과 효과음은 `eng/music.py`. 효과음이 나는 때는 `_art.py` 의 `EVENTS` 에 적는다.
3. 푸시한 뒤 Actions 로 음성을 만들고 `git pull` 한다.
   `gh api -X POST repos/h3llh3n/h3llh3n/actions/workflows/daily-short.yml/dispatches -f ref=<작업 브랜치> -F 'inputs[upload]=false' -f 'inputs[edu]=eng-voice' -f 'inputs[edu_video]=<이름>'`
4. `python -m eng.sheet <이름> <저장할 앞이름>` 으로 모든 문장의 화면을 직접 보고 겹침, 잘림, 깨진 글자를 고친다. (σ 는 11픽셀 글꼴에만 있다)
5. `python -m eng.make <이름>` → `out/eng/<이름>.mp4` (4코어에서 약 1분 30초). 길이, 음량 -15 LUFS 안팎, 몇 장면을 확인한다.
6. 완성본을 운영자에게 보낸다.

설치: `sudo apt-get install ffmpeg`, `pip install -r requirements.txt pillow scipy`

## 새 채널 연결 (Windows PowerShell, 명령은 `py`)
1. 운영자가 새 YouTube 채널을 만들고 전화번호 인증을 한다. (맞춤 썸네일에 필요)
2. 기존 Google Cloud 프로젝트 Hellhen 의 계정으로 데스크톱 앱 클라이언트를 만들고 JSON 을 받는다.
3. 브랜치 zip 을 받아 `py -u -m eng.login client_secret.json` 을 실행하고 **새 채널**을 고른다.
4. 나온 값을 GitHub Secrets 에 `ENG_YT_CLIENT_ID`, `ENG_YT_CLIENT_SECRET`, `ENG_YT_REFRESH_TOKEN` 으로 등록한다. `YT_*`(쇼츠), `EDU_YT_*`(It's So Easy) 는 바꾸지 않는다.

## 지킬 것
- 특정 성우나 배우의 목소리를 복제하거나 흉내 내지 않는다. 다른 작품의 제목, 음악, 인물도 쓰지 않는다.
- 사망자가 있는 사고는 희화화하지 않는다. 확인하지 못한 것은 단정하지 않는다.
- 키와 비밀번호를 채팅이나 저장소에 넣지 않는다.
- 이 채널의 매일 예약 공개는 허락받았다. 다른 채널에 올리거나 main 에 합치는 것은 허락 없이 하지 않는다. `edu/`, `longform/`, `shorts_factory/` 는 다른 세션이 쓰므로 고치지 않는다.

## 업로드 (운영자가 정한 것)

- **운영자가 2026-12-29 에 허락함: 편마다 묻지 않고, 만들어 점검을 통과하면 비어 있는 가장 빠른 날 오전 8시로 바로 예약한다.** 완성본은 올린 뒤 보내 준다. 사실 확인이나 점검을 통과하지 못하면 올리지 않고 알린다.
- 매일 1편, 한국 시간 오전 8시 예약 공개. 채널: https://www.youtube.com/channel/UCCcWyL84X62iUyXSGq2K4UQ
- 001 은 2026-12-29 바로 공개, 002 는 2026-12-30 오전 8시 예약. 기록은 `eng/published.json`
- 새 편: 이야기 파일에 `INFO`, 그림 파일에 `thumb` 를 만들고, `eng/schedule.json` 에 시각을 적은 뒤 `daily-short.yml` 을 `edu=eng-publish`, `edu_video=<이야기>` 로 실행
- 로그인 권한은 업로드뿐이라 올린 뒤의 수정, 예약 변경, 삭제는 운영자가 YouTube 스튜디오에서 한다
