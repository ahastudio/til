# DHH와 BDFL 거버넌스 논쟁

영상: [DHH: The Most Controversial Developer Alive](https://www.youtube.com/watch?v=OVh2T6j4AiQ)

## 요약

개발 YouTube 채널 `Coding with Lewis`가
David Heinemeier Hansson(DHH)의 25년 이력을 따라가며,
한 사람이 최종 결정을 내리는 open source 운영 방식을 살핀 36분 영상이다.
Linux 배포판 Omarchy를 둘러싼 논쟁이 출발점이다.

### Rails와 `No`

DHH는 2001년 37signals에 시급 15달러의 원격 계약자로 합류했고,
2004년 7월 Basecamp를 만들며 쓴 도구를 Ruby on Rails로 공개했다.
2005년의 15분 blog 제작 시연이 관심을 끌었고,
개발자 대신 정해 둔 기본값이 Rails의 힘이 되었다.
2006년 Canada on Rails에서는 무리한 요구에
거절로 답하는 태도를 slide로 내보였다.
영상은 이를 Linus Torvalds의
`talk is cheap, show me the code`와 같은 전통에 놓는다.
2008년 경쟁 framework Merb는 결국 Rails 3에 합쳐졌고,
2012년에는 `Rails is omakase`라는 말로 주방장이 메뉴를 정하는 방식을 내세웠다.

### 2021년의 방침

2021년 4월 Basecamp는 회사 계정에서 사회·정치 토론을 금지했다.
최대 6개월분 급여의 퇴직 조건을
제시하자 57명 가운데 20명 이상이 떠나겠다고 했다.
며칠 뒤 Rails core team은 어느 개인이나 고용주도
framework를 단독으로 지배하지 않는다는 성명을 냈다.
영상은 DHH가 2019년 podcast에서 `benevolent dictator`라는 호칭을 거부했다가,
5년 뒤에는 그 방식을 지지한다고 쓴 변화를 대비한다.

### Omarchy와 행동 강령 논쟁

DHH는 2024년 6월 Ubuntu용 Omakub을 냈고,
2025년 6월 Arch로 옮겨 Omarchy라고 이름 붙였다.
2025년 9월 24일 Drew DeVault가 행동 강령 도입을 묻는
issue를 열었고, issue는 다음 날 닫혔다.[^issue]
영상은 DHH가 행동 강령을 `Trojan horse`라고 부르는 댓글을 남겼다고 전한다.

issue보다 9일 앞선 9월 15일 DHH는 `As I remember London`을 썼다.
London에 영국 태생 주민이 더는 다수가 아니라는 점을 들어 대량 이민을 비판하고,
Tommy Robinson의 행진을 반긴 글이다.[^london]
영상은 이 글이 논쟁의 배경이 되었다고 설명한다.
이후 Lex Fridman의 질문에 DHH는 조금도 후회하지 않는다고 답했다.

2026년 9월 공개한 Omarchy Doctrine은 자신의 프로젝트가
민주주의가 아니라 benevolent dictatorship이며,
행동 강령 대신 `친절하고 진실하라`를 내세운다.[^doctrine]

### 반대 움직임

| 움직임       | 내용                                                         |
| ------------ | ------------------------------------------------------------ |
| Plan Vert    | DHH와 결별하고 Rails를 hard fork 하자는 공개 서한[^planvert] |
| Mosscap      | 서한 참여자들의 Rails fork, BDFL을 두지 않음[^mosscap]       |
| Stop Omarchy | Omarchy 후원 기업의 불매를 요청하는 site[^stop]              |

영상은 Plan Vert의 서명이 152개를 넘었고,
Mosscap은 녹화 시점까지 release가 없었다고 말한다.

### 세 창립자의 규칙

Linus Torvalds는 2018년 거친 말투를 사과하고
kernel에 행동 강령을 넣었지만 최종 결정권은 유지했다.
Ruby의 Matz는 Contributor Covenant를 거절하고 짧은 규칙 네 개를 택했다.
DHH는 2015년 그 강령을 Rails에 넣었다가 2025년 Ruby식 규칙으로 바꿨고,
Omarchy 저장소에는 행동 강령 파일을 두지 않았다.

### 영상 제작자의 판단

제작자는 DHH를 인종주의자나 파시스트라고 생각하지 않는다고 말한다.
다만 이제 약자가 아니라 힘을 가진 쪽이라는 점을 스스로 알아채지 못하며,
이민자를 비인간화하는 말은 의도와 달리 증오를 모으는 결과가 될 수 있다고 본다.
project가 한 사람의 성향을 담게 되는 것은 실력 때문만이
아니라 대개 초기에 그 사람만 책임을 지기 때문이라고 결론짓는다.

## 분석

### 핵심 주장

결정권이 한 사람에게 있으면 방향이 뚜렷해지지만,
project 이름에 그 사람이 붙으면 그의 견해까지 함께 받게 된다는 것이다.
Omarchy는 이름에 `by DHH`를 내걸어 그 연결을 더 분명히 한다.

### 빠져나갈 길

open source는 fork가 가능해 독재형 운영을 견디게 한다.
Merb와 Mosscap의 예는 code를 복사하는 일보다 사용자와
유지 인력을 옮기는 일이 더 어렵다는 것도 보여 준다.

## 비평

### 인과의 근거

2021년의 퇴사가 DHH의 태도를 바꾼 전환점이라는
해석은 제작자 스스로 추측이라고 밝힌 것이다.
발언의 시간 순서만으로 원인이 정해지지는 않는다.

### 반대편의 목소리

DHH의 글과 발언은 인용으로 소개되지만,
행동 강령을 요청한 쪽과 떠난 직원의 설명은 짧게 다뤄진다.
이 논쟁의 사실 판단은 원문을 함께 읽어야 한다.

### 비교의 한계

Linus와 Matz, DHH를 나란히 놓지만 project의 규모,
재단과 회사의 관계, 후계 구조가 달라 결정권의 형태만으로 비교하기 어렵다.

## 인사이트

### 결정권과 발언의 분리

project를 고를 때는 code의 품질과 함께 결정 구조, 후계 계획,
창립자 개인의 발언이 project에 붙어 있는 정도를 볼 만하다.

### 규칙의 공개

행동 강령을 두든 두지 않든, 갈등이 생겼을 때 누가 어떤 절차로
결정하는지를 적어 두면 기여자가 참여하기 전에 판단할 수 있다.

---

[^issue]: [Code of conduct? · Issue #1913 · omacom/omarchy](https://github.com/omacom/omarchy/issues/1913)

[^london]: [As I remember London](https://world.hey.com/dhh/as-i-remember-london-e7d38e64)

[^doctrine]: [The Omarchy Doctrine](https://omarchy.org/doctrine)

[^planvert]: [Plan Vert: An open letter to the Rails Core team and Ruby community](https://github.com/Plan-Vert/open-letter)

[^mosscap]: [Mosscap](https://mosscap.dev/)

[^stop]: [STOP OMARCHY: Boycott Tech's Far-Right Backers](https://stopomarchy.org/)
