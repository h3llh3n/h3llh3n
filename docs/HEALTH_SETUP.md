# 건강 채널 준비

영상 만들기는 [health.yml](../.github/workflows/health.yml) 이 한다. 처음 한 번만 아래를 설정한다.

## 1. 채널 만들기
1. [YouTube](https://www.youtube.com) 에 로그인 → 오른쪽 위 프로필 → **설정** → **채널 추가 또는 관리** → **채널 만들기**
2. 새 채널로 바꾼 뒤 [전화번호 인증](https://www.youtube.com/verify) (썸네일에 필요)
3. YouTube 스튜디오 → 설정 → 채널 → **기능 자격요건** 에서 **고급 기능** 사용 설정 (쇼츠의 관련 동영상에 필요)

## 2. 로그인 값
내 컴퓨터에서 `python -m health.login client_secret.json` 을 실행하고, 브라우저에서 **새 건강 채널**을 고른다.
GitHub Settings → Secrets and variables → Actions 에 `HEALTH_YT_CLIENT_ID`, `HEALTH_YT_CLIENT_SECRET`, `HEALTH_YT_REFRESH_TOKEN` 을 등록한다.
`health/channel.json` 의 `name` 에 채널 이름을 정확히 적는다. 첫 업로드에서 이름이 맞으면 채널 번호를 기억하고, 다르면 멈춘다.

## 3. 켜기와 끄기
Variables 에 `HEALTH_ENABLED` = `true` 를 추가하면 매일 미리 만들어 헝가리 시각 08:00 에 긴 영상과 쇼츠를 함께 공개한다. `false` 면 멈춘다.

## 언어
기본은 영어 영상이고, 영어와 한국어 자막, 한국어 제목과 설명은 자동으로 올라간다. 내 목소리 한국어 더빙은 저장소 Releases 의 "한국어 더빙 (건강)" 초안에서 mp3 를 받아 YouTube 스튜디오 → 영상 → **언어** → 한국어 → **오디오** 에 직접 올린다.

## 4. 쇼츠에서 긴 영상으로 넘어가게 하기 (한 편에 한 번, 직접)
쇼츠 설명란의 주소는 눌러지지 않는다. YouTube 가 허용하는 방법은 **관련 동영상**이고, 업로드 프로그램(API)에는 이 항목이 없다.
긴 영상이 공개된 뒤: YouTube 스튜디오 → 콘텐츠 → 쇼츠 선택 → **관련 동영상** → 긴 영상 선택 → 저장.
