# 암호학 중심 보안 논의 비판

원문: [Cryptography's Main-Character-Syndrome Problem](https://www.metzdowd.com/pipermail/cryptography/2026-December/039869.html)

HN 토론: <https://news.ycombinator.com/item?id=51125003> (144점, 83개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/ptd3nj/cryptography_s_main_character_syndrome>

## 요약

Peter Gutmann이 2026-12-19에 cryptography mailing list에 보낸 글이다.
data 유출 알림은 날마다 쌓이는데 암호학계의 경고는 아직 입증되지
않았거나 실용적이지 않다고 발표자도 말한 위협을 향한다고 본다.

근거로 2012년에 드러난 약한 DKIM key를 든다.
시험한 약 12,000개 domain 가운데 4,000개 이상이 깨질 수 있는 key를 썼고,
14년 뒤에도 1,024 bit 미만 key를 쓰는 조직이
2,500곳 가까이 있었지만, 공격 증거는 없었다고 한다.
지키는 대상이 공격할 가치가 없었고,
이메일 spoofing은 DKIM의 강도와 무관하게 가능했다는 설명이다.

공격자는 algorithm이나 key 크기에 관심이 없으므로,
완전히 깨진 것만 빼면 무엇을 써도 차이가 없다고 주장한다.
IETF에 쏟아지는 암호 제안은 바깥에서 구분할 수 없는 소음이 되고, 그 노력을
buffer overflow, injection, 설정 오류, 접근 통제에 썼어야 한다고 결론짓는다.

## 분석

### 위협 model의 주장

글의 핵심은 algorithm의 안전성이 아니라 방어 자원의 배분이다.
공격자가 암호를 우회할 길이 있으면 암호 강화의 한계 효용은 작다.
tptacek은 암호 결함이 다른 취약점보다 훨씬 드물게 악용되고
대개 다른 결함이 있어야 쓸 수 있다는 점에서 일리가 있다고 했다.[^tptacek]

### 수사 방식

Gutmann은 암호학자를 색칠 도구가 있는 방에
두자는 제안까지 하며 과장을 섞어 쓴다.
tptacek은 최근 몇 년 그가 괴짜 역할에 기울었다고도 덧붙였다.[^tptacek]

## 비평

### 증거 없음의 해석

elevation은 log가 없으면 언제든 공격 증거가 없다고
말할 수 있다고 지적했다.[^elevation]
alfiedotwtf는 나중에 풀려고 암호문을 모으는
행위도 증거가 남지 않는다고 했다.[^alfiedotwtf]

### 공격자의 다양성

TazeTSchnitzel은 일반 범죄자는 TLS를 깨지 않지만 정보기관은 다를 것이라고
했고,[^TazeTSchnitzel] chr15m은 대부분의 사람에게 현재 위협은 script kiddie와
잡범이지만, 암호학자는 10년 뒤의 국가 행위자까지 봐야 한다고 구분했다.[^chr15m]

### 인력의 대체 가능성

throwme0827349는 WEP과 3DES가 기한을 넘겨 쓰여 실제 피해가 있었고,
암호학자와 다른 보안 인력은 서로 바꿔 쓸 수 없다고 반론했다.[^throwme]
암호 연구를 줄이면 그 노력이 bug 찾기로 옮겨 간다는
전제는 글에서 뒷받침되지 않는다.

## 인사이트

### 우선순위의 점검

조직의 보안 backlog에서 암호 전환 항목만 늘고
접근 통제와 설정 점검이 밀린다면 글의 경고가 해당한다.
반대로 오래 보관해야 하는 비밀이 있다면 전환 일정을
별도의 위험으로 관리할 이유가 충분하다.

### 둘 다 하는 방법

atoav는 buffer overflow를 막는 일과 적절한 암호 primitive를
고르는 일이 서로 맞바꾸는 관계라고 느낀 적이 없다고 했다.[^atoav]
검증된 library의 기본값을 따르면 암호 선택에 드는
비용을 줄이고 남는 시간을 일상적 결함에 쓸 수 있다.

---

[^tptacek]: <https://news.ycombinator.com/item?id=51125655>

[^elevation]: <https://news.ycombinator.com/item?id=51125483>

[^alfiedotwtf]: <https://news.ycombinator.com/item?id=51127172>

[^TazeTSchnitzel]: <https://news.ycombinator.com/item?id=51126239>

[^chr15m]: <https://news.ycombinator.com/item?id=51127180>

[^throwme]: <https://news.ycombinator.com/item?id=51126915>

[^atoav]: <https://news.ycombinator.com/item?id=51125770>
