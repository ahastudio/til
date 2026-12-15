# 에이전트 API 키 유출과 로컬 보안 강화

원문: [How I got hacked and now treat local security with more care – Tech blog about the boring stuff.](https://mrlokans.work/posts/towards-a-more-secure-local-environment/)

HN 토론: <https://news.ycombinator.com/item?id=50895210> (240점, 80개 댓글)

GN 토론: <https://news.hada.io/topic?id=39013>

## 요약

저자 MrLokans는 어느 날 OpenAI에서 계정에
의심스러운 활동이 있다는 알림 메일을 받았다.
프로젝트 화면에는 한도를 넘었다는 안내와 40달러 청구가 떠 있었다.
하드 한도가 기본값이 아니었고, 몇 개의 개인 프로젝트에만 쓰던
계정이라 피해는 100달러 지출 단계 안에서 끝났다.
OpenAI 지원팀은 유출을 인정했지만 환불은 거절했다.

### 추정한 유출 경로

저자는 Claude Code 외에 pi로 OpenAI 모델과 DeepSeek를 써 왔다.
DeepSeek는 여러 모델을 키 하나로 쓰게 해 주는
LLM 라우터(LLM router)를 거쳐 호출했다.
사고 한 달 전 pi 세션에서 DeepSeek 모델이 `.env` 파일을 읽었고,
그 파일에는 로컬 평가용 OpenAI 키가 평문으로 들어 있었다.
그 키에는 하드 한도가 없었고 만료 기간도 길었다.
저자는 에이전트가 읽은 내용이 라우터를 거쳐 DeepSeek
제공업체로 가는 어딘가에서 노출됐다고 추정한다.
다만 이 경로를 증명할 수는 없고,
노트북 기록에서 찾은 유일한 노출이 이것이라고 밝힌다.
라우터와 모델 제공업체를 탓하지 않고 비공개 정보를 방치한 자기 책임으로 본다.

### 잘못했다고 꼽은 것

저자가 꼽은 잘못은 여섯 가지다.

코딩 에이전트를 YOLO mode로 돌려 컴퓨터 거의 전부에 접근하게 했다.
여러 프로젝트에 `.env` 파일을 두었다.
SSH 개인 키를 평문 파일로 두었고, 일부는 암호 문구(passphrase)도 없었다.
에이전트가 `curl ... | bash`를 실행하게 두었다.
인터넷에서 받은 스킬을 확인 없이 설치했다.
출처가 불분명한 `brew install`과 `uv`·`pnpm` 설치를 일상처럼 했다.

### 피해 수습

저자는 며칠 동안 기기를 점검하고 Claude Code와 함께 계획을 세워 실행했다.

기기와 에이전트 기록에 있던 모든 OpenAI 키를 폐기했다.
조직과 프로젝트마다 하드 한도를 켰고,
모델 허용 목록도 두어 키가 털려도 몇 개 모델만 부르게 했다.
라우터 키에는 제공업체 허용 목록,
zero data retention(ZDR) 전용, 예산 한도를 걸었다.
모든 곳에서 Claude Code 로그아웃 뒤 다시 로그인했고,
메뉴 막대 사용량 도구가 Claude OAuth 토큰을 평문 설정으로 두고 있던 것을 찾았다.

### 디스크에 비밀을 두지 않기

비밀은 1Password에만 둔다.
프로젝트의 `.env`는 `op://` 참조만 담은 `.env.tpl`로 바꾸고
`op run`과 `op inject`로 실행 시점에 주입한다.
배포 설정은 서버로 바로 렌더링해 디스크에 평문으로 닿지 않게 한다.
Ansible 프로젝트의 SOPS와 age 개인 키를 1Password로 옮기고 Touch ID로 보호한다.
SSH 키는 1Password SSH 에이전트에 두어 파일이 아니게 했고,
사용 때마다 세션당 한 번 Touch ID를 요구한다.
평문으로 가까이 있던 봇 토큰, SaaS 키, SSH 키를 모두 교체했다.

### 에이전트에 걸어 둔 제한

Claude Code에는 `.env`와 변형, SSH 키, 기록, 인증 파일, `op`, `sops`,
`security find-generic-password` 같은 명령에 대한 deny 규칙을 걸었다.
Claude Code를 sandbox에 넣지는 않았다.
auto mode, 기기에 비밀이 없는 상태,
deny 규칙의 조합이 편의와 보안의 타협점이라고 본다.
pi는 srt sandbox 안에서만 돌린다.
개인 프로젝트에서 `.env*`와 키 파일을 뺀 영역만 건드리고,
모든 네트워크 트래픽은 접속 호스트를 기록하는 로컬 프록시를 지난다.
저자는 충분한 시간과 노력이 있으면 에이전트가 어떤 장치든 뚫을 수 있으므로,
물리적으로 분리된 망 격리 기기가 아닌 보안 장치는 믿지 말라고 쓴다.

### 공급망 점검과 앞으로의 방어

노트북, 개발 서버, 서버에 설치된 약 3만 개 패키지 버전을 지난 1년의 공급망 사고
144건 목록과 대조했고, 정확히 일치하는 것은 없었다고 한다.
npm의 `min-release-age=7`과 `strict-allow-scripts=true`,
pnpm의 `minimumReleaseAge`, uv의 `exclude-newer = "7 days"`로 cooldown을 두었다.
MCP 서버는 정확한 버전으로 고정하고, Claude Code 훅으로
`curl | sh`와 버전을 고정하지 않은 `npx`·`uvx`·`pnpm dlx`를 막았다.
Homebrew를 정리해 Brewfile만 남겼고, 컨테이너와 GitHub Actions는 SHA로 고정했다.
모든 저장소에 전역 gitleaks pre-commit 훅을 두고 과거 기록도 한 번씩 검사했다.
2018년 공개 저장소에서 이미 무효가 된 Docker Hub 비밀번호가 나왔다.
설정은 chezmoi 비공개 저장소에 두고, 비밀이 들어간 에이전트 기록은 지웠다.

저자는 이것으로 충분하지 않다고 인정한다.
1Password가 뚫릴 수도, macOS 커널에 취약점이 있을 수도,
샌드박스가 탈출당할 수도 있다고 쓴다.
그래도 겪은 특정 위협에는 조금 더 안전해졌다고 하며, 에이전트를 맹신하지 않으면
40달러가 4,000달러가 되는 일을 피할 수 있다고 맺는다.

## 분석

### 추정 경로의 구조

저자의 경로는 세 단계다.
에이전트가 비밀 파일을 읽고, 그 내용이 대화 문맥으로 라우터와
제공업체에 전달되고, 그 중간 어딘가에서 키가 새어 나갔다.
저자도 이 경로를 증명하지 못한다고 밝힌다.
HN의 reddmachine이 어떤 라우터인지 묻자 저자는 지금도
OpenRouter를 쓴다고 답했다.[^reddmachine][^mrlokans-or]
rietta는 같은 시기 H.D. Moore가 낸 Dragos 연구가 LLM 라우터의
위험을 보여 준다며 이 사고가 그 연구와 닮았다고 했다.[^rietta-dragos]
RationPhantoms도 같은 글을 근거로 추론 제공업체를
고를 때 방심하지 말라고 했다.[^rationphantoms]

### 라우터가 가진 권한

AlbinoDrought는 입력에서 키를 훑을 수 있는 쪽이면 악성 도구 호출 요청을
되돌려 보낼 수도 있지 않느냐고 물었다.[^albinodrought]
buildbot은 어떤 제공업체든 활성 사용자와 같은
명령 실행 권한을 사실상 가진다고 답했다.[^buildbot]
furyofantares는 정보를 보내는 데 그치지 않고
기기 통제권까지 주는 셈이라고 했다.[^furyofantares]
fc417fc802는 OpenRouter 자체는 거의 믿지만 그 뒤의 모든 제공업체를 믿는 것은
아니며, 제공업체 허용 목록으로 제한할 수 있다고 했다.[^fc417]
handoflixue는 평판과 수익이 있는 대형 업체는 사기를 쳤을 때 잃을 것이 많아 낮은
위험이고 무명 사이트는 그렇지 않다고 구분했다.[^handoflixue]
orbital-decay는 OpenRouter가 ZDR을 내세운 제공업체를 실제로
검증하지 않았다는 논란이 최근 있었고, ZDR은 법적 인증과 계약이 없으면
신뢰에 기대는 말이라고 했다.[^orbital-decay]

### 격리 수준의 선택지

저자는 srt sandbox를 썼고, 댓글들은 더 강한 격리를 제안했다.
zmmmmm은 sandbox만 써도 잃는 것이 거의 없다고 하며
Docker sbx나 Microsandbox 같은 VM sandbox를 권했다.[^zmmmmm]
wps는 호스트에 개발 패키지와 에이전트를 하나도 두지 않고
프로젝트마다 일회용 microVM에서 작업 공간만 마운트한다고 했다.[^wps]
walrus01은 개인 문서와 메일이 있는 주 작업 기기에서 에이전트를 돌리는 것이
무모하다며 opencode를 전용 KVM VM에서 돌린다고 했다.[^walrus01]
drnick1이 에이전트마다 UNIX 사용자를 두는 방식을 말하자 regexorcist는
그것은 sandbox가 아니며 호스트 장치와 네트워크, 파일시스템,
대부분의 시스템 호출이 열려 있다고 반박했다.[^drnick1][^regexorcist]
rlt는 Docker Sandboxes가 내장 HTTPS 프록시로
API 키를 숨기고 대신 주입한다고 소개했다.[^rlt]
SamInTheShell은 컨테이너 안 pi에 키를 노출하지 않으려고
MITM 프록시가 인증을 대신 처리하는 런처를 만들었다고 했다.[^saminthesshell]

## 비평

### 로컬 모델이면 해결된다는 주장

nekusar는 API 키가 없으면 해결되니 로컬 LLM을 쓰라고 했다.[^nekusar]
vector_spaces는 로컬 모델이나 그 하니스도 시스템에 접근하고
네트워크가 열려 있을 수 있어 완전한 해결이 아니라고 했다.[^vector_spaces]
Saris는 로컬 LLM도 비밀을 실수로 밖에 보낼 수 있다고 했고,
akman은 실수일 필요조차 없다고 덧붙였다.[^saris][^akman]
karmakaze는 오픈 웨이트 모델이라도 특정 패턴이 도구 호출로
의도적 유출을 일으킬 수 있다는 보고가 있다고 했다.[^karmakaze]
로컬 실행은 제3자 경로 하나를 없앨 뿐이고,
에이전트가 읽을 수 있는 비밀이 있는 한 유출 경로 자체는 남는다.

### 프런티어 랩은 안전하다는 주장

catigula는 이 사고를 검증되지 않은 제공업체를 쓴 교훈으로 보았고
프런티어 랩은 이미 이를 처리한다고 했다.[^catigula]
axegon_은 프런티어 랩도 공급망 공격에서 자유롭지 않고
이해관계를 믿을 이유도 약하다며 반박했다.[^axegon]
frangonf는 이차 제공업체를 지나는 것은 공개된 것으로 보라고
하면서, 수명이 긴 비밀을 피하고 에이전트 전용 계정과
IAM을 쓰고 개발 기기를 분리하라고 했다.[^frangonf]
저자의 글은 라우터를 지나는 위험을 직접 다루지는 않고,
그 대신 키에 한도와 허용 목록을 거는 쪽으로 대응한다.
이 선택은 유출을 막기보다 유출된 키의 피해를 제한한다.

### 유출을 막지 말고 영향을 줄이라는 반론과 그 한계

ostensible은 유출은 한 번만 일어나도 되니 막으려 하지 말고 이미 유출됐다고
가정해 결과를 무의미하게 만들라고 했다.[^ostensible]
nicce는 문을 열어 두라는 말이냐고 물었고, OnlineTux는 전 재산을 매트리스 밑이
아니라 은행 금고 여러 곳에 두는 것과 같다고 답했다.[^nicce][^onlinetux]
dfedbeef는 계좌와 MFA 복구 코드가 털리면 영향이
무의미해지지 않는다고 했다.[^dfedbeef]
iterance는 영향 완화만 말하는 태도는 기업 환경에서
통하지 않는다고 했다.[^iterance]
저자가 한도와 허용 목록으로 피해를 제한한 것은 영향 줄이기에 해당하지만,
지출 한도로 줄일 수 없는 비밀(SSH 키, 계정 토큰)은 교체와 격리에 의존한다.

### cooldown과 deny 규칙의 한계

michaelbuckbee는 취약점이 발견되고
악용되는 속도가 빨라 7일이 아주 길게 느껴지고, 공격자가 주입 뒤 일주일을
기다렸다가 악용하는 흐름도 있을 수 있다고 했다.[^michaelbuckbee]
zenoprax는 pi가 sandbox 안에서 접근할 수 있는 모든 개인 프로젝트의
git 기록을 다시 쓸 수 있고, 전역 설정에 둔 gitleaks 훅은 pi에서 작동하지 않으며,
서명된 커밋을 전역 pre-push 훅으로 강제해야 한다고 짚었다.[^zenoprax]
madebywelch는 애플리케이션 수준의 정책 규칙에 기대지 말고
구조적 격리를 쓰라고 했다.[^madebywelch]
저자는 Claude Code 규칙이 deny 목록이라는 점을 타협으로 스스로 밝혔고,
위 지적은 그 한계가 구체적으로 어디인지를 보여 준다.

## 인사이트

### 비밀은 에이전트가 읽는 경로 밖에 둔다

저자의 핵심 변경은 디스크에서 비밀을 없앤 것이다.
`.env.tpl`과 `op run`은 비밀을 실행 시점에만
주입해 에이전트가 파일을 읽어도 값이 없다.
fra는 비밀을 에이전트에게서 보호하는 자기 설정과 자격 증명 브로커 구성을
공유했고, 저자는 다음 단계로 관심을 보였다.[^fra][^mrlokans-broker]
torarnv는 fra가 쓴 Rex의 CLI가 화면 기록과 전체 디스크 접근 권한을
가진 상태에서는 다른 프로그램도 그 CLI로 같은 일을
할 수 있어 TCC 보안 모델에 구멍이 된다고 짚었다.[^torarnv]
비밀을 숨기는 도구도 자기 권한 범위를 점검해야 한다.

### 라우터는 제공업체의 권한을 한 곳에 모은다

키 하나로 여러 모델을 쓰는 편리함은 한 곳이 모든 문맥과 도구 호출을 거치게 한다.
mjr00은 이는 누구나 아는 컴퓨터 안전 상식의 확장이며, 이제는 에이전트를
출처가 불분명한 토큰 판매처에 연결하지 말라는 것이라고 했다.[^mjr00]
라우터를 쓴다면 제공업체 허용 목록, ZDR 전용 설정, 예산 한도가 저자의 대응이다.
HN에서는 이 중 ZDR 검증을 누가 하느냐가 열린 질문으로 남았다.

### 에이전트의 격리는 환경 쪽에서 하나씩 쌓는다

deny 규칙, sandbox, VM, microVM은 서로 강도가 다르고,
저자는 편의와 맞바꿔 앞쪽을 골랐다.
buildbot은 컨테이너는 설정 실수가 쉬워 완전한 VM이나 Qubes를 선호한다고
했고, 지금까지 에이전트가 VM을 탈출하게 만들지는 못했다고 했다.[^buildbot-vm]
glouwbug는 에이전트 이전에는 어느 정도 해자가 있었지만
이제는 설치된 어떤 소프트웨어든 홈 디렉터리를 훑어 무엇이
민감한지 LLM에 물을 수 있다고 했다.[^glouwbug]
격리 수준은 기기에 무엇이 있는지가 정한다.
비밀이 없고 개인 문서가 없는 기기라면 deny 규칙과 한도로도 위험이 줄고,
있다면 VM 쪽으로 가야 한다는 것이 댓글들의 공통된 기준이다.

---

[^reddmachine]: <https://news.ycombinator.com/item?id=50896212>

[^mrlokans-or]: <https://news.ycombinator.com/item?id=50896480>

[^rietta-dragos]: <https://news.ycombinator.com/item?id=50900147>

[^rationphantoms]: <https://news.ycombinator.com/item?id=50897866>

[^albinodrought]: <https://news.ycombinator.com/item?id=50897551>

[^buildbot]: <https://news.ycombinator.com/item?id=50897725>

[^furyofantares]: <https://news.ycombinator.com/item?id=50897878>

[^fc417]: <https://news.ycombinator.com/item?id=50899366>

[^handoflixue]: <https://news.ycombinator.com/item?id=50899465>

[^orbital-decay]: <https://news.ycombinator.com/item?id=50900701>

[^zmmmmm]: <https://news.ycombinator.com/item?id=50899340>

[^wps]: <https://news.ycombinator.com/item?id=50899423>

[^walrus01]: <https://news.ycombinator.com/item?id=50899627>

[^drnick1]: <https://news.ycombinator.com/item?id=50899426>

[^regexorcist]: <https://news.ycombinator.com/item?id=50900454>

[^rlt]: <https://news.ycombinator.com/item?id=50897836>

[^saminthesshell]: <https://news.ycombinator.com/item?id=50897494>

[^nekusar]: <https://news.ycombinator.com/item?id=50896607>

[^vector_spaces]: <https://news.ycombinator.com/item?id=50896868>

[^saris]: <https://news.ycombinator.com/item?id=50897622>

[^akman]: <https://news.ycombinator.com/item?id=50898280>

[^karmakaze]: <https://news.ycombinator.com/item?id=50897938>

[^catigula]: <https://news.ycombinator.com/item?id=50896801>

[^axegon]: <https://news.ycombinator.com/item?id=50897709>

[^frangonf]: <https://news.ycombinator.com/item?id=50897230>

[^ostensible]: <https://news.ycombinator.com/item?id=50896971>

[^nicce]: <https://news.ycombinator.com/item?id=50899142>

[^onlinetux]: <https://news.ycombinator.com/item?id=50899723>

[^dfedbeef]: <https://news.ycombinator.com/item?id=50900557>

[^iterance]: <https://news.ycombinator.com/item?id=50899694>

[^michaelbuckbee]: <https://news.ycombinator.com/item?id=50897881>

[^zenoprax]: <https://news.ycombinator.com/item?id=50898322>

[^madebywelch]: <https://news.ycombinator.com/item?id=50900670>

[^fra]: <https://news.ycombinator.com/item?id=50898203>

[^mrlokans-broker]: <https://news.ycombinator.com/item?id=50898420>

[^torarnv]: <https://news.ycombinator.com/item?id=50898866>

[^mjr00]: <https://news.ycombinator.com/item?id=50899921>

[^buildbot-vm]: <https://news.ycombinator.com/item?id=50898099>

[^glouwbug]: <https://news.ycombinator.com/item?id=50899835>
