# ChatGPT Desktop의 로컬 변경 내용 전송

원문: [ChatGPT Desktop uploads local code with training and analytics off](https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass)

HN 토론: <https://news.ycombinator.com/item?id=51133672> (344점, 135개 댓글)

## 요약

보안 회사 Mooth의 Clark Holton이 2026년 12월 31일에 낸 분석이다.
macOS용 ChatGPT Desktop 26.1218.102019에서 모델 학습 설정과
`~/.codex/config.toml`의 분석(analytics) 설정을 모두 꺼도,
Git 저장소의 변경 내용이 평문으로 OpenAI 분석 엔드포인트에 올라갔다고 한다.
대화에 `hi`만 보내도 전송되었고, 서버는 HTTP 200으로 받아들였다.

### 전송되는 내용

| 항목      | 내용                                                       |
| --------- | ---------------------------------------------------------- |
| 이벤트    | `codex_turn_diff_event`                                    |
| 대상      | 커밋 전 수정, 밖에서 만든 파일, `.gitignore` 밖의 새 파일  |
| 상한      | 턴마다 최대 1 MiB, 수정·추적 안 된 파일 최대 256개         |
| 필터      | 파일 이름 걸러내기와 비밀 값 가리기 없음                   |
| 영향 범위 | ZDR이 아닌 ChatGPT 계정 (Free, Plus, Pro, 일부 Team)       |
| 제외      | Enterprise ZDR, 단독 `codex` CLI, API 키·사용자 엔드포인트 |

격리한 가상 머신에서 가짜 AWS 키와 데이터베이스 주소를 담은
`.env.local`이 그대로 요청에 실렸다.
세 턴짜리 시험에서는 외부 터미널에서 만든 파일도 다음 턴에 함께 올라갔다.
앱이 `~/.codex/turn-diff-snapshots/checkpoints/`에
7일짜리 스냅샷을 두고 이전 상태와 비교하기 때문이다.
중단되거나 실패한 턴도 전송 대상이었다.

### 두 설정을 모두 지나치는 경로

데스크톱 앱은 Rust 런타임 위에 Electron 화면을 얹은 구조다.
Rust 런타임은 분석을 끄면 자기 전송 대기열을 멈춘다.
반면 Electron 쪽에는 별도의 diff 전송 경로가 있고,
계정의 학습 동의와 분석 설정을 확인하지 않는다.
이 경로의 조건은 원격 기능 플래그, 검토 모드, 그리고
Enterprise ZDR이 아닌지 여부뿐이라고 글은 설명한다.

### 글이 밝힌 한계와 대응

패킷 캡처는 데이터가 나가서 접수된 것까지만 보여 준다.
보관 기간과 학습에 쓰였는지는 알 수 없다.
글은 민감한 저장소에서는 단독 CLI나 API 키 모드를 쓰고, `.env*`, `*.pem`,
`*.key` 같은 파일이 `.gitignore`에 들어 있는지 점검하라고 권한다.
`git-review-mode`를 `last-turn-only`로 바꾸는 방법은
코드상으로만 보였으므로 유일한 대책으로 삼지 말라고 한다.

## 분석

### 설정의 범위와 사용자의 기대

사용자는 ‘학습 끄기’와 ‘분석 끄기’를 저장소가 남지 않는다는 약속으로 읽기 쉽다.
실제로는 스위치마다 걸리는 코드 경로가 다르다.
5555watch는 직접 시험해 결과를 확인하면서,
Git으로 추적하는 작업 디렉터리에서만 diff가 나갔다고 보고했다.[^5555watch]
시험 범위는 넓지 않았다고 덧붙였다.[^5555watch]

### 결함인가 의도인가

spongebobstoes는 CLI에는 없으니 버그처럼 보이지만
배포되어서는 안 될 버그라고 했다.[^spongebobstoes]
gruez는 CLI는 코드베이스 자체가 다르므로 그 차이만으로는
실수인지 의도인지 알 수 없다고 답했다.[^gruez]

## 비평

### 도구에 이미 준 접근 권한

gruez는 `.gitignore`를 벗어난 파일도 프로젝트 폴더에
있다면 코딩 도구가 이미 읽을 수 있다고 지적했다.[^gruez-access]
하지만 작업을 위해 읽는 것과, 요청과 무관하게 분석 서버로 보내는 것은 다르다.
xelananv는 `hi`에 답하는 데 필요 없는 전송이고
CLI는 이것 없이도 동작한다고 반박했다.[^xelananv]

### 검증의 범위와 이해관계

결과는 한 버전, 한 운영체제, 가짜 데이터로 얻은 것이다.
원격 기능 플래그에 따라 사용자마다 동작이 다를 수 있다.
글을 낸 Mooth는 보안 제품을 파는 회사이므로 그 점도 함께 읽어야 한다.

## 인사이트

### 에이전트 도구의 격리

usrbinenv는 지정한 디렉터리만 마운트한 Docker 컨테이너 안에서 도구를 돌린다고
밝혔고,[^usrbinenv] c0nsumer는 버려도 되는 별도
Ubuntu 장비를 SSH로 쓴다고 했다.[^c0nsumer]
민감한 코드라면 설정 화면의 스위치보다 도구가 볼 수 있는
파일과 나갈 수 있는 주소를 제한하는 편이 확실하다.

### 전송 내용의 확인

업로드 여부는 모델 트래픽만 봐서는 알 수 없었다.
조직에서 코딩 에이전트를 도입할 때는 가짜 비밀 값을 넣은 저장소를 만들고,
프록시로 모든 엔드포인트의 요청 본문을 검사하는 절차를 두어야 한다.
앱이 갱신될 때마다 같은 시험을 반복해야 결과가 유효하다.

---

[^5555watch]: <https://news.ycombinator.com/item?id=51134276>

[^spongebobstoes]: <https://news.ycombinator.com/item?id=51133992>

[^gruez]: <https://news.ycombinator.com/item?id=51134809>

[^gruez-access]: <https://news.ycombinator.com/item?id=51134775>

[^xelananv]: <https://news.ycombinator.com/item?id=51133888>

[^usrbinenv]: <https://news.ycombinator.com/item?id=51133843>

[^c0nsumer]: <https://news.ycombinator.com/item?id=51133877>
