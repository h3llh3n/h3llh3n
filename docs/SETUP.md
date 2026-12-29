# 설정 방법

## 1. Google Cloud (YouTube 업로드 + 목소리)
1. [Google Cloud Console](https://console.cloud.google.com) 에서 프로젝트를 만듭니다.
2. **YouTube Data API v3** 와 **Cloud Text-to-Speech API** 를 사용 설정합니다. TTS 는 결제 계정 연결이 필요합니다.
3. API 키를 만들고, 사용 범위를 Text-to-Speech API 로 제한합니다 → `GOOGLE_TTS_API_KEY`
4. OAuth 동의 화면을 만들고, 브랜딩에 홈페이지(저장소 주소)와 개인정보처리방침([PRIVACY.md](PRIVACY.md) 의 GitHub 주소)을 입력한 뒤 게시 상태를 **프로덕션**으로 바꿉니다. "테스트" 상태면 로그인이 7일마다 만료됩니다.
5. OAuth 클라이언트 ID 를 **데스크톱 앱** 유형으로 만들고 JSON 을 내려받습니다.

## 2. YouTube 로그인 (내 컴퓨터에서 한 번)
```
pip install -r requirements.txt
python -m shorts_factory.login client_secret.json
```
올릴 채널을 선택하면 값 3개가 출력됩니다. 비밀번호와 같으니 저장소에 올리지 마세요.

## 3. GitHub 저장소 설정
Settings → Secrets and variables → Actions

| 종류 | 이름 | 필수 |
|---|---|---|
| Secret | `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN` | 업로드에 필수 |
| Secret | `GOOGLE_TTS_API_KEY` | 업로드에 필수 (내 목소리를 쓰면 생략 가능) |
| Secret | `MY_VOICE` | 본인 음색 값. 있으면 Google 음성에 본인 음색을 입힘. 공개 저장소에 올리지 말 것 |
| Secret | `ELEVENLABS_API_KEY`, `ELEVENLABS_VOICE_ID` | 내 목소리를 쓸 때. 있으면 Google 목소리 대신 사용 |
| Secret | `ANTHROPIC_API_KEY` | 쓰지 않음 (영어 대본까지 준비된 쇼츠만 올림) |
| Variable | `SHORTS_ENABLED` = `true` | 매일 자동 실행을 켤 때 |

예약 실행은 워크플로가 **기본 브랜치(main)** 에 있어야 작동합니다.

## 4. 켜기와 끄기
- **켜기:** Settings → Secrets and variables → Actions → **Variables** 에 `SHORTS_ENABLED` = `true` 를 추가합니다. 전날 미리 만들어 비공개로 올려 두고, 매일 헝가리 시각 08:00 에 YouTube 가 자동으로 **공개**합니다.
- **끄기:** 그 값을 `false` 로 바꿉니다.
- **공개 상태:** `shorts_factory/config.json` 의 `privacy` (`public` / `unlisted` / `private`)
- **미리 보기:** Actions → daily-short → Run workflow 를 `upload` 끈 채 실행하면 업로드 없이 Artifacts 에 저장됩니다.

## 긴 영상 (10~15분)
- 하루 1편이 쇼츠와 같은 헝가리 시각 08:00 에 공개됩니다. 전날 미리 올려 두므로 그 전에 YouTube 스튜디오에서 먼저 볼 수 있습니다.
- **순서:** 유럽 → 중동 → 아시아 → 북미. 대본이 없는 지역은 건너뛰고, 대본이 하나도 없으면 그날은 쉽니다.
- **긴 영상만 끄기:** Variables 에 `LONGFORM_ENABLED` = `false` 를 추가합니다. `SHORTS_ENABLED` 를 끄면 둘 다 멈춥니다.
- **미리 보기:** Actions → daily-short → Run workflow 의 `preview` 칸에 이야기 이름(예: `saladin`)을 넣으면 올리지 않고 Artifacts 에 저장합니다.
- **대기 목록:** `python -m longform list`
- **대본 쓰는 기준:** [LONGFORM_AUTHORING.md](LONGFORM_AUTHORING.md). 매주 한 번 이 기준으로 7편을 채웁니다.
- **대본 추가:** `longform/stories/이름.py`, `docs/longform-이름.md`(근거), `docs/longform-이름-youtube.txt`(제목과 설명)를 만들고 `python -m pytest tests/test_longform.py` 를 통과시킵니다.
- 결과는 `longform/published.json` 에 남습니다.

## 영어 영상, 한국어 자막과 더빙
기본 영상은 영어(내 목소리)이고, 한국어 제목과 설명이 함께 들어갑니다.
- **자막 (자동):** 영어와 한국어 자막을 올립니다. 로그인에 자막 권한이 필요합니다. 2026년 12월 30일 전에 로그인했다면 위 2번을 한 번 더 하고 `YT_REFRESH_TOKEN` 을 새 값으로 바꾸세요. 그전에 올라간 영상의 자막은 `captions/` 에 모였다가 권한이 생긴 뒤 다음 실행에서 함께 올라갑니다.
- **더빙 (직접):** 저장소의 Releases 에 "한국어 더빙" 초안이 생깁니다. 로그인한 관리자에게만 보입니다. mp3 를 내려받아 YouTube 스튜디오 → 콘텐츠 → 영상 → **언어** → 한국어 → **오디오** 에 올립니다. 업로드 프로그램(API)에는 이 기능이 없습니다. 메뉴가 안 보이면 채널에 아직 열리지 않은 것입니다.
- **영어 대본:** 긴 영상은 `longform/en/`, 쇼츠는 `shorts_factory/content/en/`. 영어 대본이 없는 것은 올리지 않습니다. 쓰는 법은 [ENGLISH_STYLE.md](ENGLISH_STYLE.md)

## 내용 바꾸기
- 책 문장 추가: `content/quotes.json`. 저작권이 끝난 고전만, 원문과 함께 넣습니다. 출판된 번역문을 옮기지 마세요. [COPYRIGHT.md](COPYRIGHT.md) 참고
- 대본 추가: `content/scripts/` 에 JSON 을, `content/en/` 에 영어를 추가합니다. 번호 순서대로 올라갑니다.
- 목소리, 채널 이름 표시, 공개 상태: `config.json`
- 공개 시각: `shorts_factory/slot.py` 의 `HOUR`, `MINUTE` (UTC). 만드는 시각은 `.github/workflows/daily-short.yml` 의 `cron`

## 문제가 생기면
`state/published.json` 에 결과가 남습니다. 중복 업로드를 막기 위해 `failed` 나 `uploading` 으로 남은 영상은 자동으로 재시도하지 않습니다. YouTube 스튜디오에 영상이 없는 것을 확인한 뒤 해당 항목을 지우면 다시 올라갑니다.

사용한 폰트 Gowun Batang, Gowun Dodum 은 Google Fonts 에서 SIL Open Font License 로 배포됩니다. 배경음악은 코드로 합성합니다.
