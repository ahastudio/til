# Tiny SFO

<https://tinysfo.com/>

Show HN: [I made a tiny live replica of SFO](https://news.ycombinator.com/item?id=50681616)

GN 토론: <https://news.hada.io/topic?id=38026>

## 소개

Tiny SFO는 샌프란시스코 국제공항(SFO)을 브라우저 안에 작게 재현한 웹 페이지다.
Eliot Hertenstein이 만들었고, 사이트는 비행기, 열차, 항공 관제(ATC) 같은
대부분의 요소가 실시간이며 숨은 요소(easter egg)가 많다고 소개한다.
작성자는 Show HN 글에서 베이 에어리어에서 자란 사람으로서 이 공항에 대한 애정을
담았다고 밝히고, 실제 항공기와 관제, 맞춤 도색(liveries), AirTrain, BART가
들어 있다고 설명한다.

## 데이터 출처

사이트가 밝히는 데이터 출처는 다음과 같다.

| 요소        | 출처                                                                   |
| ----------- | ---------------------------------------------------------------------- |
| 지도        | OpenStreetMap                                                          |
| 항공기      | adsb.fi                                                                |
| 항공편      | flysfo.com                                                             |
| ATIS        | atis.info                                                              |
| 활주로 조명 | FAA NASR                                                               |
| BART        | api.bart.gov                                                           |
| Caltrain    | GTFS 시간표, 추정 위치이며 실제 추적이 아님(Millbrae 정류장은 지도 밖) |

화면에는 항공기 목록(기종, 등록번호, 기령), ATC 기록, 관제탑과 지상 관제, 공항
정보 패널이 있다.
작성자는 AirTrain이 실제 시간표와 맞는다는 점에서만 실시간이라고 설명한다.
SFO가 역 안에서도 AirTrain 시각을 표시하지 않고 2분 간격이라고만 알리기
때문이다.[^eiiot-airtrain]
도로 교통의 혼잡은 보여 주기 위한 연출이며 교통 API 연동은 생각해 볼 수 있는
일이라고 답했다.

## 분석

### 실시간과 연출이 섞인 구성

이 사이트의 실시간성은 요소마다 정도가 다르다.
항공기 위치는 ADS-B 수신 데이터에서, 활주로 조명과 항공편은 공개 자료에서 오고,
Caltrain은 시간표를 바탕으로 한 추정이다.
AirTrain은 시간표와 같은 주기로 움직이게 한 것이고 도로 교통은 장식이다.
작성자가 이 차이를 댓글로 직접 밝혔으므로
화면에 보이는 모든 것이 실측은 아니라는 점을 전제로 보면 된다.
같은 맥락에서 비행기를 택시 라인에 붙이려고 노력하지만 더 나은 데이터가 생기면
나아질 것이라는 작성자의 답도 있다.

### 소요 시간을 둘러싼 논쟁

Hacker News 댓글의 큰 줄기는 이 프로젝트가 AI로 만들어졌느냐였다.
gkoberger는 AI에 대한 비판을 이해하지만 AI가 없었다면 이만한 시간을 수익 없이
쏟는 사람이 없어 이 작품이 없었을 것이라고 썼다.[^gkoberger]
reaperducer는 이것이 노력이 적은 모방이며 인간은 독창성과 새로움을 본능적으로
높이 평가한다고 반박했다.[^reaperducer]
작성자는 자신이 미술사를 공부하며 파생적이고 노력이 적게 든 것으로 보이는 작품도
가치가 있다고 보고, 이 프로젝트에 약 100시간을 썼으며 Claude가 한 번에 만들 수
있다고 생각하면 시도해 보라고 답했다.[^eiiot-effort]

## 비평

### 성능과 안정성

여러 사용자가 성능 문제를 보고했다.
jasonjmcghee는 캔버스를 손가락으로 계속 움직이지 않으면 프레임 속도가 낮다며
이벤트가 있을 때만 그리지 말고 `requestAnimationFrame`으로 일정하게 그리라고
조언했다.[^jasonjmcghee]
piskov는 iPhone에서 확대하자 페이지가 다시 불러와졌다고 썼고,[^piskov]
ryandrake는 iOS 15.8.8 Safari에서 환영 애니메이션에서 멈췄다고 했다.[^ryandrake]
talmr는 초당 약 30KB의 상태가 전송되어 몇 분 보니 탭이 데이터를 너무 많이 쓴다는
경고가 떴다고 적었다.[^talmr]
작성자는 성능 개선 작업이 한창이라고 답했다.[^eiiot-perf]

### 정확성

2143은 유나이티드 599편(워싱턴 덜레스행)의 기종이 A380으로 표시되는데 미국
항공사는 쓰지 않으니 787일 것이라고 지적했다.[^2143]
운항 정보를 그대로 보여 주는 화면은 이런 오류가 곧 신뢰도로 이어진다.
사이트는 데이터 출처를 밝히지만 기종 같은 항목의 매칭 방식은 알려 주지 않는다.

### 비슷한 프로젝트의 연속

ayaros는 도시나 일부를 축소한 모델이 새 장르가 되어
몇 달 새 열두 개쯤 올라왔다고 썼다.[^ayaros]
vunderba는 같은 시기의 A miniature San Francisco와 Isometric SF를 함께
언급했다.[^vunderba]
공통점이 많아 보인다는 반응에 대해 gkoberger는 실시간 요소가 큰 차이라며 유행이
제대로 구현된 사례로 본다고 답했다.

## 인사이트

### 작품을 평가하는 기준의 갈림

AI 논쟁에서 갈리는 지점은 결과물이 좋은가와 만드는 데 얼마나 노력이 들었는가라는
두 기준이다.
libraryofbabel은 노력의 증거를 기준으로 삼는 사람과 결과 자체의 장점을 보는
사람이 있고, 이는 미술계의 오래된 논쟁이라고 정리했다.[^libraryofbabel]
wavemode는 AI로 만든 Show HN이 쓰레기인 것은 AI 때문이 아니라 사람의 생각과
검증이 없어서이며, 이 작품은 그렇지 않다고 썼다.[^wavemode]
이 스레드의 사례에서는 작성자가 투입 시간(약 100시간)과 실시간 데이터를 밝힌
것이 평가의 근거가 되었다.

### 라이브 데이터가 주는 체험

marzell은 알래스카 라운지에 앉아 창밖의 비행기와 함께 거의 실시간으로 갱신되는
화면을 보고 있다고 썼다.[^marzell]
in12parsecs는 정신을 차리니 28분이 지나 있었다고 했다.[^in12parsecs]
작은 모형이 주는 재미는 모형이 정교해서라기보다
눈앞의 실제와 맞아떨어질 때 생긴다.
요청이 많았던 기능(항공편 검색, 관제 음성, 출발 대기열 표시)도 모두 그 연결을
더 직접적으로 만드는 방향이었다.

---

[^eiiot-airtrain]: <https://news.ycombinator.com/item?id=50682189>

[^gkoberger]: <https://news.ycombinator.com/item?id=50681915>

[^reaperducer]: <https://news.ycombinator.com/item?id=50682553>

[^eiiot-effort]: <https://news.ycombinator.com/item?id=50682767>

[^jasonjmcghee]: <https://news.ycombinator.com/item?id=50684004>

[^piskov]: <https://news.ycombinator.com/item?id=50683873>

[^ryandrake]: <https://news.ycombinator.com/item?id=50684310>

[^talmr]: <https://news.ycombinator.com/item?id=50685133>

[^eiiot-perf]: <https://news.ycombinator.com/item?id=50683237>

[^2143]: <https://news.ycombinator.com/item?id=50685046>

[^ayaros]: <https://news.ycombinator.com/item?id=50683908>

[^vunderba]: <https://news.ycombinator.com/item?id=50683383>

[^libraryofbabel]: <https://news.ycombinator.com/item?id=50683294>

[^wavemode]: <https://news.ycombinator.com/item?id=50682678>

[^marzell]: <https://news.ycombinator.com/item?id=50685450>

[^in12parsecs]: <https://news.ycombinator.com/item?id=50684521>
