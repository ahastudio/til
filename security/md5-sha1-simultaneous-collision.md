# MD5·SHA-1 동시 충돌

<https://github.com/kpdyer/dualcoll>

HN 토론: <https://news.ycombinator.com/item?id=51107070> (119점, 12개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/6sndty/first_collisions_for_md5_sha_1_md5_sha_0> (1점, 0개 댓글)

## 소개

`dualcoll`은 Kevin P. Dyer가 공개한 코드와 논문이다.
MD5와 SHA-1, MD5와 SHA-0에서 동시에 충돌하는 메시지 쌍을 만든다.
저자는 자신이 아는 한 두 해시 조합의 첫 동시 충돌이며,
MD5의 동일 접미사 충돌을 처음 실증했다고 밝힌다.
라이선스는 MIT이고, AI 도우미가 구현과 편집에 기여했다고 적혀 있다.

## 결과

| 대상        | 내용                                                   |
| ----------- | ------------------------------------------------------ |
| MD5와 SHA-1 | SHAttered PDF를 16코어에서 20초 안에 확장해 MD5도 일치 |
| MD5와 SHA-0 | 충돌 PDF를 처음부터 2분 안에 생성                      |
| 다중 충돌   | MD5와 SHA-0 값이 같은 파일 1,024개                     |

## 방법

1. 이미 있는 길이가 같고 블록에 맞춰진 SHA 충돌 쌍에서 출발한다.
2. 두 파일 뒤에 똑같은 바이트만 붙여 SHA 내부 상태의 일치를 유지한다.
3. 남은 MD5 상태 차이를 약 50개의 공유 블록으로 조금씩 지운다.

블록을 만들 때에는 SAT 풀이기와 메시지 터널링을 쓴다.

## 분석

### 조합이 주는 안전의 한계

TLS 1.0과 1.1은 MD5와 SHA-1을 이어 붙여,
하나가 깨져도 둘 다 깨지기는 어렵게 하려 했다.
tptacek은 이 설계가 실제 TLS에 있었다고 짚는다.[^tptacek]
이번 결과는 약한 해시 둘을 이어 붙인 값이 두 길이를
더한 만큼의 충돌 저항을 주지 않음을 보여 준다.

orlp는 어려운 SHA-1 충돌을 먼저 마친 쌍을 가져다 쓰므로
비용이 둘의 곱이 아니라 합에 가깝다고 설명한다.[^orlp]

### 적용 범위

README에 따르면 새 SHA-1 접두사를
충돌시키려면 여전히 SHA-1 전체 상태 충돌이 먼저 필요하다.
TLS 1.0과 1.1의 실제 세션은 임의의 난수가
섞이므로 이 결과만으로 공격되는 것이 아니다.
woodruffw는 SHA-256처럼 충돌이 알려지지 않은
함수에는 이 방식을 쓸 수 없다고 본다.[^woodruffw]

## 비평

### “첫 번째”라는 주장

저자는 “아는 한”이라는 조건을 붙인다.
Joux 등의 이론 구성은 오래전부터 있었고,
새로움은 실행할 수 있는 비용으로 실제 파일을 만든 데 있다.

### SHA-0 결과의 의미

userbinator는 SHA-0을 쓰는 곳이 거의 없어 이 부분은
불필요해 보인다고 말한다.[^userbinator]
방법의 일반성을 보이는 실험으로 읽는 편이 맞다.

## 인사이트

### 파일 식별에는 안전한 해시 하나면 된다

JoshTriplett은 SHA-256이 있는데
깨진 해시를 여러 개 함께 쓸 이유가 없다고 말한다.[^josh]
무결성 목록이나 중복 제거 색인이 MD5와 SHA-1 쌍에 기대고
있다면 SHA-256 계열로 옮겨야 한다.

---

[^tptacek]: <https://news.ycombinator.com/item?id=51107511>

[^orlp]: <https://news.ycombinator.com/item?id=51107663>

[^woodruffw]: <https://news.ycombinator.com/item?id=51107957>

[^userbinator]: <https://news.ycombinator.com/item?id=51109268>

[^josh]: <https://news.ycombinator.com/item?id=51107749>
