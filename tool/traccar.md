# Traccar GPS 추적 플랫폼

<https://www.traccar.org/>

<https://github.com/traccar/traccar>

HN 토론: <https://news.ycombinator.com/item?id=19756216> (128점, 49개 댓글)

GN 토론: <https://news.hada.io/topic?id=39900>

## 소개

Traccar는 무료 오픈소스 GPS 추적 플랫폼이다.
저장소는 Java로 작성한 서버이며,
200개가 넘는 GPS 프로토콜과 2,000종 넘는 추적기 모델을 지원한다.
직접 호스팅하거나 개발사 Tananaev Solutions의
관리형 서비스를 쓸 수 있고, 라이선스는 Apache License 2.0이다.

## 구성 요소

| 구성 요소       | 역할                                          |
| --------------- | --------------------------------------------- |
| traccar         | 기기 프로토콜을 받고 웹과 API를 제공하는 서버 |
| traccar-web     | 브라우저 대시보드                             |
| Traccar Manager | 추적 중인 기기를 보는 모바일 앱               |
| Traccar Client  | 휴대전화를 추적기로 쓰는 모바일 앱            |

## 주요 기능

- 실시간 위치 표시와 도로 지도, 위성 사진
- 지오펜스(geofence) 이탈, 급격한 운전, 연료 감소, 정비 알림
- 운행 기록과 요약 보고서, Excel 내보내기
- 계정과 기기 관리, 이메일과 SMS, REST API

## 시작하기

MySQL을 함께 띄우는 Docker Compose 예제를 제공하며
웹 화면은 8082 포트에서 열린다.

```shell
curl -o compose.yaml \
  https://raw.githubusercontent.com/traccar/traccar/master/docker/compose/traccar-mysql.yaml
docker compose up -d
```

## 아키텍처

서버는 하나의 Java 애플리케이션이며 네트워크 인터페이스가 둘이다.
Netty가 기기 프로토콜을 처리하고 내장 Jetty가 웹 화면과 API를 맡는다.

프로토콜마다 전송 처리기, 해독기(decoder), 지원 명령을 정의한다.
해독기는 기기별 메시지를 공통 `Position` 객체로 바꾼다.
저장은 JDBC와 HikariCP를 쓰며 H2, PostgreSQL, MySQL, MariaDB,
Microsoft SQL Server를 지원하고 Liquibase가 스키마를 관리한다.
여러 인스턴스를 돌릴 때에는 Redis나 멀티캐스트로
위치 갱신과 캐시 무효화를 주고받는다.

## 비용과 상태

관리형 서비스는 공유 서버의 계정이 월 9.95달러부터,
전용 서버가 월 49.95달러부터다.
소프트웨어 자체는 계속 무료로 공개하겠다고 밝힌다.
2026년 12월 29일 기준 저장소의 별은 8,482개이고
최신 릴리스는 2026년 12월 3일의 `v6.18.1`이다.

## 분석

### 프로토콜 흡수가 핵심 자산이다

GPS 추적기는 제조사마다 전송 형식이 다르다.
Traccar는 이를 해독기 계층에서 공통 위치 객체로 모으므로,
위쪽의 알림, 보고서, API는 기기 종류를 몰라도 된다.
사용자는 기기를 바꾸거나 섞어도 같은 화면과 데이터를 유지한다.

### 수익 구조

같은 소프트웨어를 개발사가 운영해 주는 요금으로 수익을 낸다.
2019년 HN 토론에서도 제작자 tananaev는 가격이 호스팅 서비스에 대한 것이며
소프트웨어는 무료라고 답했다.[^tananaev]

## 비평

### 위치 정보의 책임

같은 토론에서 tananaev는 오픈소스 서버가 기본으로 익명 집계 통계를 수집하며
설정에서 끌 수 있다고 설명했다.[^tananaev-stats]
직접 호스팅하는 이용자는 이 설정을 먼저 확인할 필요가 있다.

당시 Fnoord는 휴대전화 소유자에게 잘 보이지 않도록 이름과 아이콘을 바꾼 Android
클라이언트 안내를 문제로 삼았고, 이는 악성 코드의 수법이라고 비판했다.[^fnoord]
회사 소유 기기 관리라는 용도가 있더라도, 추적 대상에게
알리지 않는 기능은 감시와 가정 폭력에 쓰일 수 있다.

### 운영 부담

직접 호스팅하면 지도, 알림 발송, 데이터베이스 용량과 백업,
기기별 포트 개방을 스스로 챙겨야 한다.
cranberryturkey는 2025년 토론에서 문서만으로는 부족하고
예제가 필요하다고 적었다.[^cranberryturkey]

## 인사이트

### 추적 시스템은 데이터 보관 시스템이다

위치 기록은 쌓일수록 생활 습관과 동선을 드러낸다.
도입할 때에는 지원 기기 수와 함께 누가 보는지,
얼마나 보관하는지, 추적 대상이 아는지를 먼저 정해야 한다.

### 직접 호스팅의 가치

precommunicator는 직접 호스팅해 차량에 GPS를 달고
온도 센서까지 연결해 계산 속성으로 저장한 경험을 소개한다.[^precommunicator]
원시 값을 자기 식으로 가공할 수 있다는 점이 위치 데이터를 남의
서버에 맡기지 않는 것 다음의 이점이다.

---

[^tananaev]: <https://news.ycombinator.com/item?id=19765948>

[^tananaev-stats]: <https://news.ycombinator.com/item?id=19766480>

[^fnoord]: <https://news.ycombinator.com/item?id=19765327>

[^cranberryturkey]: <https://news.ycombinator.com/item?id=44700302>

[^precommunicator]: <https://news.ycombinator.com/item?id=44743935>
