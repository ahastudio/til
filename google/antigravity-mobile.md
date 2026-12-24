# Google Antigravity 모바일 앱 출시

원문: [Introducing Google Antigravity on Android and iOS](https://antigravity.google/blog/antigravity-mobile/)

HN 토론: <https://news.ycombinator.com/item?id=50994007> (545점, 178개 댓글)

GN 토론: <https://news.hada.io/topic?id=39456>

## 요약

Google이 2026년 12월 21일 코딩 에이전트 도구 Antigravity의
Android와 iOS 앱을 내놓았다.
휴대폰에서 에이전트에게 일을 맡기고, 진행을 보고,
변경한 코드를 검토하고 승인할 수 있다.

| 방식           | 작업이 도는 곳              | 쓰임                                            |
| -------------- | --------------------------- | ----------------------------------------------- |
| Remote Agents  | Google이 관리하는 격리 환경 | 컴퓨터 없이 시작하고, 앱과 브라우저를 미리 보기 |
| Remote Control | 연결해 둔 자기 컴퓨터       | 무거운 빌드는 컴퓨터에서 돌리고 휴대폰으로 지시 |

첫 화면에는 답을 기다리는 작업, 실행 중인 작업, 끝난 작업이 나뉘어 보인다.
에이전트가 막히거나 일을 마쳤을 때만 알림이 온다.
계획 문서에 의견을 달고, 코드 변경과 시험 결과를 보고,
터미널 명령을 허용하거나 거부할 수 있다.
접는 휴대폰과 태블릿에서는 대화와 변경 내역을 나란히 보여 준다.

개인 Google 계정과 일부 Workspace 계정으로 쓸 수 있고,
Gemini Enterprise 계정은 쓸 수 없다.
유럽경제지역과 영국, 스위스에서는 모바일 앱을 제공하지 않는다.

## 분석

### 작성 도구가 아니라 승인 도구

앱은 휴대폰에서 코드를 쓰게 하려 하지 않는다.
기다리는 작업을 앞에 놓고 한 손으로 승인하게 하는 구성이다.
에이전트가 오래 혼자 일할수록 사람의 대기 시간은
코딩이 아니라 판단에서 생긴다는 전제가 깔려 있다.
다만 작은 화면에서 판단이 빨라지는 만큼 검토의 깊이는 얕아질 수 있다.

### 두 실행 방식의 차이

Remote Agents는 컴퓨터를 꺼도 되고 격리되어 있지만,
자기 환경의 도구와 비공개 자원에 닿기 어렵다.
Remote Control은 익숙한 환경을 그대로 쓰는 대신,
휴대폰이 업무용 컴퓨터로 들어가는 문이 된다.
편리함의 차이보다 권한의 차이로 골라야 한다.

### 웹 앱에서 네이티브 앱으로

모바일에서 전혀 쓸 수 없던 것은 아니다.
yoz-y는 여러 Google 계정을 쓸 때 웹 앱이 제대로 동작하지 않아 직접 앱을
만들어 썼다고 했고,[^yoz-y] tkgally는 웹보다 분명히 나아졌다고 평했다.[^tkgally]

## 비평

### 앱보다 먼저 나온 불만

토론의 상당 부분은 모바일 기능이 아니라 Antigravity 자체의 완성도를 다룬다.
Robdel12와 k9294는 자동 승인을 골라도 허락을 자꾸 묻는다고
했다.[^robdel12][^k9294]
휴대폰 알림이 에이전트가 막혔을 때만 온다는 장점은,
막힐 필요가 없는 일에서 멈춘다면 단점이 된다.
GeekNews의 balthasar는 Claude에서 옮긴 뒤 CLI가 무겁고
진행 상황이 잘 보이지 않아 힘들었다고 했다.[^balthasar]

### 넓어지는 공격 경로

글은 연결이 암호화된다고만 적는다.
cromka는 이런 원격 기능이 자기 컴퓨터에서 회사 서버로
이어지는 뒷문이 되지 않느냐고 물었다.[^cromka]
SoftTalker는 개인 기기에서 업무용 컴퓨터로 들어간 경로가
사고로 이어진 일을 들며 걱정했다.[^softtalker]
잃어버린 휴대폰에서 명령을 승인하지 못하게 하는 방법처럼,
도입 전에 알아야 할 내용이 발표에는 없다.

### 설명 없는 지역 제한

유럽에서 앱만 빠지고 데스크톱과 웹은 쓸 수 있는 까닭을 글은 설명하지 않는다.
Narushia는 다른 경로로 앱 파일을 받아 설치하니 동작했다고 했다.[^narushia]
공식 배포처 밖의 파일은 바뀌었는지 확인하기 어렵고,
코드와 컴퓨터를 다루는 앱이라면 위험이 더 크다.

## 인사이트

### 휴대폰에서 승인할 일의 목록

모든 승인을 휴대폰으로 옮길 필요는 없다.
시험을 다시 돌리거나 질문에 답하는 일은 이동 중에도 할 수 있다.
배포, 데이터 삭제, 의존성 추가처럼 되돌리기 어려운 일은
큰 화면에서 보도록 남겨 두는 편이 낫다.
이 구분을 도구의 권한 설정에 넣어 두면 피곤할 때의 실수를 줄일 수 있다.

### 사라지는 업무의 경계

robenheimer는 왜 휴대폰으로 에이전트를 다루어야 하느냐며,
쉬는 시간에 하는 일이냐고 물었다.[^robenheimer]
기다리는 시간을 없애는 도구는 쉬는 시간도 함께 없앨 수 있다.
팀에서 쓴다면 알림에 언제까지 답해야 하는지,
밤에는 작업을 멈출지를 먼저 정해야 한다.

### 계정 하나에 묶이는 위험

paoliniluis는 Google 계정이 정지되고
2주가 넘도록 답을 받지 못했다고 했다.[^paoliniluis]
이메일과 문서, 코딩 에이전트가 한 계정에 묶이면 정지 한 번이 모든 일을 멈춘다.
저장소와 작업 기록을 Google 밖에도 두고,
다른 도구로 이어 갈 수 있는지 미리 시험해 볼 만하다.

---

[^yoz-y]: <https://news.ycombinator.com/item?id=50995385>

[^tkgally]: <https://news.ycombinator.com/item?id=50998634>

[^robdel12]: <https://news.ycombinator.com/item?id=50996907>

[^k9294]: <https://news.ycombinator.com/item?id=50997937>

[^balthasar]: <https://news.hada.io/topic?id=39456#cid72122>

[^cromka]: <https://news.ycombinator.com/item?id=50997156>

[^softtalker]: <https://news.ycombinator.com/item?id=50996553>

[^narushia]: <https://news.ycombinator.com/item?id=50997021>

[^robenheimer]: <https://news.ycombinator.com/item?id=50998697>

[^paoliniluis]: <https://news.ycombinator.com/item?id=50994573>
