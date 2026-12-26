# Hellhen Shorts 개인정보처리방침

시행일: 2026-12-26

Hellhen Shorts 는 운영자 본인의 YouTube 채널에 직접 만든 영상을 올리기 위한 개인용 도구입니다. 일반 사용자에게 서비스를 제공하지 않습니다.

## 접근하는 정보
- Google 로그인으로 **YouTube 동영상 업로드 권한**(`youtube.upload`)만 요청합니다.
- 이 권한은 운영자가 승인한 채널에 영상과 제목, 설명, 태그를 올리는 데만 사용합니다.
- 업로드 결과로 받은 영상 ID, 공개 상태, 처리 시각을 저장소에 기록합니다. 시청자의 개인정보는 수집하지 않습니다.

## 보관과 공유
- 로그인 토큰은 GitHub Actions 의 암호화된 Secrets 에 보관합니다.
- Google 사용자 데이터를 판매하거나 광고에 사용하지 않으며, 업로드를 위한 Google 및 GitHub 이외의 제3자에게 제공하지 않습니다.

## 삭제와 권한 해제
- [Google 계정 권한 페이지](https://myaccount.google.com/permissions)에서 언제든지 접근 권한을 해제할 수 있습니다.
- 저장된 토큰은 GitHub Secrets 에서 삭제하면 제거됩니다.

## 관련 약관
이 도구는 YouTube API 서비스를 사용합니다. [YouTube 서비스 약관](https://www.youtube.com/t/terms)과 [Google 개인정보처리방침](https://policies.google.com/privacy)이 함께 적용됩니다.

## 문의
[저장소 Issues](https://github.com/h3llh3n/h3llh3n/issues)
