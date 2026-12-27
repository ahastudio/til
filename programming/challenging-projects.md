# 프로그래머를 위한 도전 프로젝트

원문: [Challenging projects every programmer should try](https://austinhenley.com/blog/challengingprojects.html)

HN 토론: <https://news.ycombinator.com/item?id=51052301> (214점, 99개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/urnmru/challenging_projects_every_programmer> (41점, 7개 댓글)

## 요약

Austin Z. Henley가 2019년 12월 11일에 쓴 글이다.
곁가지 프로젝트를 하고 싶지만 무엇을 만들지 모르는 사람에게,
여러 번 다시 만들어도 새로 배울 것이 있는 과제를 권한다.

| 과제                | 주로 배우는 것                                        |
| ------------------- | ----------------------------------------------------- |
| 텍스트 편집기       | 로프, 갭 버퍼, 피스 테이블, 커서 동작, 실행 취소 설계 |
| 스페이스 인베이더   | 화면 그리기, 게임 루프, 입력 처리, 객체 관리          |
| Tiny BASIC 컴파일러 | 어휘 분석, 구문 분석, 의미 검사, 코드 생성            |
| 소형 운영체제       | x86 모드, 메모리 관리, 페이징                         |
| 스프레드시트        | 셀 표현, 수식 인터프리터, 의존 관계                   |
| 게임기 에뮬레이터   | CPU와 하드웨어의 동작 재현                            |

스프레드시트와 에뮬레이터는 더 어려운 과제로 따로 둔다.
에뮬레이터는 실제 기기보다 가상 기기인 CHIP-8부터 시작하라고 권한다.
편집기는 화면의 글 상자를 직접 만들어야 하고,
컴파일러는 기계어가 아니라 익숙한 다른 언어를 출력해도 된다.

## 분석

목록의 과제들은 모두 매일 쓰는 도구이다.
겉모양이 익숙해서 작아 보이지만, 만들어 보면 감춰진 상태와 예외 상황이 드러난다.
HN의 5324_1은 스프레드시트를 가장 얕잡아 봤다며, 의존 순서,
순환 참조, 오류 전파가 진짜 일이라고 말한다.[^5324_1]

게임과 컴파일러에는 디자인 패턴과 자료 구조를
필요해진 시점에 배우게 만드는 구조가 있다.
필자가 실행 취소를 상태 배열, 메멘토, 커맨드 순으로 바꾼 것이 그 예이다.

## 비평

목록은 필자가 배운 경험에서 나온 것이라 범위가 치우쳐 있다.
데이터베이스, 레이 트레이서, 채팅 앱 같은
과제는 본문이 아니라 뒤의 제안 목록에만 있다.
구문 분석에 흥미가 없다면 BASIC은 벽이 될 수 있어,
QuadmasterXLII는 정규식과 JSON 파서로 건너뛰고
클로저와 가비지 컬렉터를 만들었다고 말한다.[^QuadmasterXLII]
andyjohnson0은 학습용이라면 BASIC보다 Scheme을 권한다.[^andyjohnson0]

빠진 과제로는 저장 장치를 다루는 것이 있다.
Lobste.rs의 snej는 키-값 저장소를 직접 만들며, 고정 크기 페이지에 가변 길이
값을 담는 B-트리 분할이 자신이 쓴 가장 어려운 코드에 든다고 말한다.[^snej]
huntie는 비슷한 과제를 모은 옛 책으로 Charles Wetherell의
Etudes for Programmers를 소개한다.[^huntie]

2019년 글이라 AI 도구가 없는 상황을 전제한다.
blobbers는 Claude로 모두 풀었다고 적었고, bigstrat2003은 그것은
스스로 푼 것이 아니라고 답한다.[^blobbers][^bigstrat2003]
이 글의 목적이 결과물이 아니라 배움이므로 답변 쪽이 글의 취지에 가깝다.

## 인사이트

직접 만드는 연습의 값어치는 채용에서도 나타난다.
noahbp는 책과 다른 언어로 쓴 3,000줄 인터프리터가 2020년에 기회를 얻는 근거가
되었다고 말하며, 지금의 졸업생에게는 무엇이 그 역할을 할지 묻는다.[^noahbp]

과제를 고를 때는 난이도보다 설명할 수 있는 결정이 남는지를 보는 편이 낫다.
코드는 도구가 써 줄 수 있어도, 왜 그 자료 구조를
골랐는지는 만들어 본 사람이 답할 수 있다.

---

[^5324_1]: <https://news.ycombinator.com/item?id=51052995>

[^QuadmasterXLII]: <https://news.ycombinator.com/item?id=51052941>

[^andyjohnson0]: <https://news.ycombinator.com/item?id=51054446>

[^blobbers]: <https://news.ycombinator.com/item?id=51057192>

[^bigstrat2003]: <https://news.ycombinator.com/item?id=51058599>

[^noahbp]: <https://news.ycombinator.com/item?id=51053107>

[^snej]: <https://lobste.rs/s/urnmru/challenging_projects_every_programmer#c_ovo4f9>

[^huntie]: <https://lobste.rs/s/urnmru/challenging_projects_every_programmer#c_ic5pkd>
