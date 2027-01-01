# 보안 대비 연휴 서비스 중단 목록

<https://www.adriankrebs.ch/blog/holiday-shutdowns/>

<https://github.com/AdrianKrebs/holiday-shutdowns>

Show HN: [Websites that closed for the holidays for security reasons](https://news.ycombinator.com/item?id=51117176)

## 소개

Adrian Krebs는 보험사, 정부, 학교 등이 사이버 공격 위험 때문에 연휴에 online
서비스를 끈다는 안내를 점점 많이 받았고, 이를 세어 보려고 목록을 만들었다.
2026년 12월 30일 공개분은 17개국 129개 조직이다.

상태는 다음과 같이 나눈다.

| 상태              | 뜻                                   |
| ----------------- | ------------------------------------ |
| Offline           | 웹사이트나 online 서비스 전체를 끔   |
| Partly offline    | 일부만 끔                            |
| Restricted        | VPN이나 국내 접속 등 일부에게만 열림 |
| Incident recovery | 사고에서 복구하는 중                 |

이유는 대부분 해당 조직의 공지에서, 일부는 언론 보도에서 인용했다.
번역하거나 줄인 것도 있다.
항목 대부분에는 12월 30일의 화면 capture가 붙어 있다.
목록은 GitHub에서 누구나 보탤 수 있다.

## 사례

| 조직                       | 조치                           | 공지의 이유                  |
| -------------------------- | ------------------------------ | ---------------------------- |
| Australian Bureau of Stats | 전체 웹사이트를 1월 4일까지 끔 | 예방 조치                    |
| National Radio Astronomy   | 공개 사이트와 원격 접속 중단   | 갱신을 위해 미리 끔          |
| Canton of Basel-Stadt      | 해외 접속 차단                 | AI 에이전트 공격 증가 예상   |
| Sophia University          | 일부 끄고 나머지는 VPN         | 생성 AI로 취약점 발견이 쉬움 |
| Canton of Zurich           | 건축 허가 platform 중단        | AI 에이전트가 위협을 높임    |

## 분석

### 가용성을 내주는 선택

방어 인력이 가장 적은 기간에 공격 표면을 줄이는 방식이다.
고치거나 감시할 사람이 없으면 끄는 것이 가장 값싼 통제가 된다.
px1999는 호주 정부의 권고가 가용성보다 보안을 앞세우라는 것이며
지금은 합리적이라고 본다.[^px1999]

### 학교와 연구 기관의 비중

범주별로는 교육이 39곳, 정부가 34곳으로 많다.
jdthedisciple은 독일 대학이 많은 것은 최근 LMU Munich 해킹과
관련 있을 것이라 추측한다.[^jdthedisciple]

## 비평

### 비교할 기준의 부재

저자 스스로 이전 연도의 수치가 없어 늘었는지 알 수 없고,
나라별 수는 검색한 곳에 좌우된다고 밝힌다.
사고 복구까지 같은 목록에 들어 있으므로
129곳 전체를 예방적 중단으로 읽으면 안 된다.

### 끄는 것이 해법인지

ada-h00k은 며칠을 지키지 않고 둘 수 없다면 처음부터 안전하지 않은 것이며,
공격 대부분은 알려진 취약점을 쓴다고 비판한다.[^ada-h00k]
반면 funciton은 충분히 복잡한 시스템에는 늘 취약점이 있다고 반박한다.
[^funciton]
lmc는 논문 대부분이 외부 학술지에 있으므로
대학의 중단은 IT 보안 문제라고 본다.[^lmc]

## 인사이트

### 연휴 운영 계획의 항목

끄기는 임시 수단이므로 대상, 기간, 대체 경로,
다시 켜는 조건을 미리 정해야 이용자의 피해가 줄어든다.
Hanseatic Bank처럼 처음에는 점검이라 하고
뒤에 사고를 알리면 신뢰를 잃는다는 지적도 있다.[^quietfox]

### 평소의 노출면

연휴에 꺼도 되는 시스템이라면 평소에도 모두에게 열 필요가 있는지 물을 수 있다.
VPN, 접속 지역 제한, 정적 페이지는 중단 없이 노출면을 줄이는 수단이다.

---

[^px1999]: <https://news.ycombinator.com/item?id=51117810>

[^jdthedisciple]: <https://news.ycombinator.com/item?id=51117327>

[^ada-h00k]: <https://news.ycombinator.com/item?id=51118119>

[^funciton]: <https://news.ycombinator.com/item?id=51118190>

[^lmc]: <https://news.ycombinator.com/item?id=51119293>

[^quietfox]: <https://news.ycombinator.com/item?id=51118001>
