# 코딩 시험 앱의 macOS 전체 디스크 접근 요구

Ask HN: [Is requiring Full Disk Access for a coding test normal now?](https://news.ycombinator.com/item?id=51090202)

HN 토론: <https://news.ycombinator.com/item?id=51090202> (818점, 551개 댓글)

GN 토론: <https://news.hada.io/topic?id=40001>

## 요약

amarlearning은 엔지니어 직무에 지원한 뒤 90분짜리 HackerRank 시험을 받았다.
macOS에서는 전용 desktop 앱이 필요했고,
문제를 보기 전에 다음 권한을 요구했다고 한다.

- Screen Recording
- Accessibility
- Full Disk Access

글쓴이는 Full Disk Access가 좁은 점검용 설정이
아니라 비공개 binary에 폭넓은 접근을 주는 권한이라고 본다.
2026년 12월 22일에 갱신된 HackerRank의 안내 문서에는 웹캠, 화면 점검,
화면 공유는 있지만 Full Disk Access와 Accessibility는 없었다고 지적한다.
그는 지원을 그만두었고, 선택지가 적은 지원자가 더 걱정된다고 적었다.

HackerRank의 안내 문서는 Desktop App Mode가 다른 앱 사용을 막고
전체 화면을 강제하며, virtual machine에서는
시험이 실행되지 않게 한다고 설명한다.[^hackerrank]
권한 항목에는 앱 종료, 웹캠, 다중 모니터 점검, 화면 공유를 든다.

## 분석

### 감독 도구가 요구하는 신뢰

부정행위를 막으려면 시험 앱은 다른 프로그램을 감시해야 한다.
감시 범위가 넓어질수록 지원자가 넘겨야 하는 신뢰도 커진다.
시험은 90분이지만 권한은 회수하기 전까지 남는다.

HN의 r0hi7는 Full Disk Access가 Mail, Messages, browser profile,
SSH key, 동기화 문서까지 읽을 수 있게 한다고 설명한다.[^r0hi7]

### 선택지의 불균형

devy는 개인용이나 회사용 컴퓨터를 쓰지 말고
지울 수 있는 별도 장비를 쓰라고 권한다.[^devy]
gorgoiler는 고용주가 면접에 필요한 장비를 제공해야 하며,
여분의 컴퓨터를 요구하면 자원이 있는 지원자만 거르게 된다고 본다.
[^gorgoiler]

## 비평

### 주장의 확인 범위

글은 권한 요청 화면이나 앱의 동작 분석을 싣지 않는다.
안내 문서에 없다는 점은 실제 앱이 요청하지 않는다는 뜻도,
요청한 권한을 악용한다는 뜻도 아니다.
pcthrowaway는 회사가 직접 운영하는 소프트웨어라면 key를 훔치지는 않겠지만,
악의나 무능의 가능성은 남는다고 말한다.[^pcthrowaway]

### virtual machine이라는 대안의 한계

여러 댓글은 VM에서 실행하라고 권한다.
안내 문서대로라면 이 mode는 VM 실행을
막으므로 그 방법은 통하지 않을 수 있다.[^hackerrank]

## 인사이트

### 권한을 먼저 공개하는 채용

시험 안내에 요구 권한과 이유, 수집하는 자료, 보관 기간을 미리 적으면
지원자가 시험 직전에 결정하지 않아도 된다.
권한이 없는 browser 방식이나 현장 면접을 대안으로 주는 것도 방법이다.

### 지원자의 최소 방어

응해야 한다면 중요한 자료가 없는 별도 기기를 쓰고,
시험 뒤에는 System Settings의 Privacy & Security에서 권한을 회수한다.
채용을 가장한 악성 코드도 있으므로 보낸 사람과
내려받는 주소를 회사의 공식 경로로 확인하는 것이 좋다.
vova_hn2는 과제로 보낸 압축 파일이 저장된 비밀번호와
SSH key를 노린 사례를 여러 번 들었다고 말한다.[^vova_hn2]

---

[^hackerrank]: HackerRank, [HackerRank Desktop App Mode](https://support.hackerrank.com/articles/5973590014-hackerrank-desktop-app-mode)

[^r0hi7]: <https://news.ycombinator.com/item?id=51115631>

[^devy]: <https://news.ycombinator.com/item?id=51115956>

[^gorgoiler]: <https://news.ycombinator.com/item?id=51117052>

[^pcthrowaway]: <https://news.ycombinator.com/item?id=51115702>

[^vova_hn2]: <https://news.ycombinator.com/item?id=51116148>
