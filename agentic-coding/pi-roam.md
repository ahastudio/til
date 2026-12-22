# Pi Roam

<https://pi.dev/roam>

HN 토론: <https://news.ycombinator.com/item?id=50993391> (801점, 225개 댓글)

GN 토론: <https://news.hada.io/topic?id=39446>

## 소개

Pi Roam은 Earendil이 2026년 12월 21일 공개 alpha로
내놓은 agent 플랫폼이다.[^announcement]
자기 컴퓨터에서 서버를 실행하고, 데스크톱 앱이나 브라우저로
접속해 다른 사람과 함께 agent 작업을 하고 앱을 만든다.
기본 상태는 코딩 agent지만 코딩 앱 자체를 포함해 대부분이 plugin이며,
agent가 plugin을 직접 작성할 수 있다.[^announcement]

Pi CLI와 같은 기반 위에 만들었지만 다른 제품이다.
Pi CLI를 대체하지 않고, 아직 좋은 터미널 화면을 제공하지 않는다.[^announcement]

| 제품       | 성격                                                    |
| ---------- | ------------------------------------------------------- |
| Pi AI      | 추론 제공자와 통신하는 TypeScript 라이브러리            |
| Pi Durable | 충돌 뒤에도 살아남는 agent용 하네스(harness) 라이브러리 |
| Pi CLI     | 터미널 코딩 agent                                       |
| Pi Roam    | Durable과 Chord 위의 agent 플랫폼                       |

위 구분은 Earendil의 발표문을 따른 것이다.[^announcement]

## 구성

설치 하나를 “A Pi”라고 부른다.
서버는 소유자의 컴퓨터에서 동작하고 데이터를 그곳에 둔다.[^docs]

| 구성 요소 | 내용                                                       |
| --------- | ---------------------------------------------------------- |
| workspace | 최상위 Global 아래에 프로젝트와 session이 놓인다           |
| thing     | plugin 종류의 항목: 문서, 지침, SSH 호스트, 모델 로그인 등 |
| session   | 주 agent와 subagent가 함께 일하는 장소                     |
| app       | 화면을 채우는 단위: Home, Coding, plugin이 더한 앱         |

설정은 놓인 장소와 그 아래에 적용되고,
하위 장소에서 덮어쓰거나 끌 수 있다.[^docs]
agent는 소유자의 컴퓨터, SSH 호스트, Radius의 컴퓨터에서 read,
write, edit, bash 도구와 터미널로 일한다.[^docs]

## 권한

사람과 그룹, session의 agent는 장소나 항목마다 Viewer,
Participant, Editor, Admin, None 중 역할을 받는다.[^docs]
session의 agent는 자기 session에서는 Editor이고,
위에서 내려온 것에는 많아야 Participant다.[^docs]

초대받은 사람은 링크로 접속하며 계정 없이도 들어올 수 있다.[^announcement]

## 설치

macOS와 Linux용 설치 스크립트를 제공한다.

```bash
curl -fsSL https://pi.dev/roam/install.sh | sh
```

데스크톱 앱은 같은 웹 페이지를 감싼 얇은 wrapper다.
Windows 빌드는 실험 단계이고,
Linux는 데스크톱 앱 없이 웹 앱을 쓴다.[^announcement]

외부 접속은 직접 구성한 터널이나 유료 서비스인 Roaming on Radius를 쓴다.
Radius 없이도 Pi Roam은 동작한다.

## 함정

### 역할은 셸을 막지 않는다

alpha에는 sandbox가 없다.
agent는 일하는 컴퓨터에 전체 접근 권한을 가지며, 역할은 Roam 안의
항목에 대한 행동만 정하고 셸 명령은 제한하지 않는다.[^announcement]
TheMatten은 협업이 목표인데 agent에게 셸을 쓰라고 하면
접근 통제를 우회할 수 있어 전제가 깨진다고 적었다.[^TheMatten]
Earendil의 badlogic은 멀티플레이에는 sandbox가 분명히 필요하다며,
성탄절 전에 써 볼 수 있도록 기능 일부 없이 alpha를 냈다고 답했다.[^badlogic]

따라서 지금은 믿는 사람만 초대하고,
전용 컴퓨터나 VM처럼 잃어도 되는 환경에서 실행하는 편이 안전하다.

### Pi CLI 설정이 이어지지 않는다

Pi CLI는 `~/.pi`를, Roam은 `~/.config/pi`를 본다.
badlogic은 두 형식이 호환되지 않으며 가져오기 기능은 이번 alpha에 넣지 못했고,
따로 발전시키려는 선택이기도 하다고 설명했다.[^badlogic-config]

## 비평

### 쓰임새가 늦게 드러나는 소개

제품 페이지는 코딩 agent, 부부가 쓰는 일정 관리,
아이와 만드는 게임을 나란히 든다.
HN에서는 무엇인지 알기 어렵다는 반응이 여럿이었고,
dwoolf는 써 보니 Pi의 GUI에 가깝게 느껴졌다면서도 큰 업체 앱의
기능을 종속 없이 쓰고 싶다면 유용하다고 평했다.[^dwoolf]
the_mitsuhiko는 자기 마음대로 바꿀 수 있는 개인 agent 하네스 UI로
생각해 달라고 설명했다.[^the_mitsuhiko]

### 확장성과 보수 부담

agent가 plugin을 만들 수 있으면 앱은 빨리 늘지만,
데이터 손상 방지와 접근 통제는 기반이 책임져야 한다.
발표문은 Chord 위에 기반을 두어 그 부분을 지킨다고 말하나,[^announcement]
sandbox가 없는 상태에서 그 보장은 Roam 내부의 객체에 한정된다.

## 기억할 원칙

### 앱 수준 권한과 실행 격리의 구분

누가 무엇을 볼 수 있는지 정하는 역할과 agent 프로세스가
무엇을 할 수 있는지 정하는 격리는 별개다.
여럿이 함께 쓰는 agent 도구를 고를 때는 두 가지를 따로 확인해야 한다.

---

[^announcement]: Earendil, [Pi Goes Roaming](https://earendil.com/posts/pi-roam/), 2026-12-21

[^docs]: Earendil, [Pi Roam](https://docs.earendil.com/pi/latest/roam), 2026-12-21

[^TheMatten]: <https://news.ycombinator.com/item?id=50999152>

[^badlogic]: <https://news.ycombinator.com/item?id=51000692>

[^badlogic-config]: <https://news.ycombinator.com/item?id=51000706>

[^dwoolf]: <https://news.ycombinator.com/item?id=50995564>

[^the_mitsuhiko]: <https://news.ycombinator.com/item?id=50994024>
