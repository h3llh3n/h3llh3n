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
python -m shorts_factory auth client_secret.json
```
올릴 채널을 선택하면 값 3개가 출력됩니다. 비밀번호와 같으니 저장소에 올리지 마세요.

## 3. GitHub 저장소 설정
Settings → Secrets and variables → Actions

| 종류 | 이름 | 필수 |
|---|---|---|
| Secret | `YT_CLIENT_ID`, `YT_CLIENT_SECRET`, `YT_REFRESH_TOKEN` | 업로드에 필수 |
| Secret | `GOOGLE_TTS_API_KEY` | 업로드에 필수 (내 목소리를 쓰면 생략 가능) |
| Secret | `ELEVENLABS_API_KEY`, `ELEVENLABS_VOICE_ID` | 내 목소리를 쓸 때. 있으면 Google 목소리 대신 사용 |
| Secret | `ANTHROPIC_API_KEY` | 준비된 대본 14개를 다 쓴 뒤부터 필수 |
| Variable | `SHORTS_ENABLED` = `true` | 매일 자동 실행을 켤 때 |

예약 실행은 워크플로가 **기본 브랜치(main)** 에 있어야 작동합니다.

## 4. 확인하고 공개로 전환
1. Actions → daily-short → Run workflow 를 `upload` 끈 채 실행하고 Artifacts 의 영상을 봅니다.
2. `upload` 를 켜고 한 번 실행합니다. 기본값이 **비공개**라 본인만 볼 수 있습니다.
3. 괜찮으면 `shorts_factory/config.json` 의 `privacy` 를 `public` 으로 바꾸고 `SHORTS_ENABLED` 를 `true` 로 설정합니다.

## 내용 바꾸기
- 책 문장 추가: `content/quotes.json`. 저작권이 있는 책은 `rights` 를 `short_quote` 로 하고 60자 이내 한 문장, 책 제목과 쪽수를 적습니다. 직접 책에서 확인한 문장만 넣으세요. 짧은 인용이라도 권리자가 문제 삼을 수 있습니다.
- 대본 추가: `content/scripts/` 에 JSON 을 추가합니다. 번호 순서대로 올라갑니다.
- 목소리, 채널 이름 표시, 공개 상태: `config.json`
- 업로드 시간: `.github/workflows/daily-short.yml` 의 `cron` (UTC)

## 문제가 생기면
`state/published.json` 에 결과가 남습니다. 중복 업로드를 막기 위해 `failed` 나 `uploading` 으로 남은 영상은 자동으로 재시도하지 않습니다. YouTube 스튜디오에 영상이 없는 것을 확인한 뒤 해당 항목을 지우면 다시 올라갑니다.

사용한 폰트 Gowun Batang, Gowun Dodum 은 Google Fonts 에서 SIL Open Font License 로 배포됩니다. 배경음악은 코드로 합성합니다.
