# Intel Hyper-Threading erratum

원문: [Intel Confirms Unfixable Hyper-Threading Flaw in Alder, Raptor, and Meteor Lake CPUs](https://tldrdailynews.com/news/technology/technology/intel-confirms-unfixable-hyper-threading-flaw-in-alder-raptor-and-meteor-lake-cpus-blwieqih1m)

HN 토론: <https://news.ycombinator.com/item?id=50781892> (308점, 146개 댓글)

## 요약

뉴스 모음 사이트 tl;dr Daily News가 2026년 12월 5일에 올린 글이다.
TechPowerUp, Wccftech, Notebookcheck 같은 매체의 보도를 정리한 것이다.
Intel이 2026년 11월 사양 갱신 문서에서 여러 세대의 Core 프로세서에
영향을 주는 Hyper-Threading 결함을 공식으로 문서화했다는 내용이다.
같은 물리 코어를 나눠 쓰는 두 논리 스레드 가운데 하나가 특정 미세 구조 조건에서
긴 지연의 명령을 실행하면 다른 스레드의 명령 실행이 늦어진다고 한다.

영향받는 제품은 Alder Lake(ADL095), Raptor Lake와 Refresh(RPL081),
Meteor Lake(MTL085), 일부 Core Ultra 200U(ARL080)다.
Intel은 이 항목을 실리콘에서는 고치지 않는 `No Fix`로 분류했고,
메인보드나 노트북 제조사의 BIOS와 펌웨어 갱신이 완화할 수 있다고만 적는다.
어떤 명령이 문제를 일으키는지, 얼마나 자주 일어나는지,
실제 성능 영향이 어떤지는 공개되지 않았고
시스템 소프트웨어가 기대대로 동작하지 않을 수 있다는 설명만 있다.
Hyper-Threading를 끄는 것은 공식 우회책으로 올라 있지 않지만
일부 논평자가 완화책으로 제안한다고 글은 쓴다.

## 분석

### 문서화된 범위와 공개되지 않은 범위

글에서 분명한 것은 세 가지다.
어느 제품에 해당하는지, 고치지 않는다는 분류,
완화를 제조사의 BIOS에 맡긴다는 점이다.
반대로 트리거 명령과 빈도, 영향 크기는 없다.
이 구도에서는 영향이 작은 지연 현상일 수도 있고 특정 작업에서 크게 나타날 수도
있어서, 글의 결론이 말하는 불확실성은 정보가 비어 있다는 사실 그대로의 반영이다.

### 배경이 되는 Intel의 동향

글은 Raptor Lake의 다른 erratum인 RPL063이 높은 전압 요청 때문에
13세대와 14세대 데스크톱 칩을 불안정하게 한다고
적었던 점을 짚고, 이번 건이 그 전압 문제와 별개라고 밝힌다.
또 Intel이 Arrow Lake와 Lunar Lake에서는 Hyper-Threading을 쓰지 않으며
2028년 Coral Rapids Xeon에서 SMT를 다시 도입할 계획이라고 쓴다.
erratum이 나온 세대와 이 방향 전환은 시간상 이어져 있지만
글은 둘의 인과를 주장하지 않는다.

## 비평

### 영향의 크기를 모르는 채로 쓰인 제목

제목은 고칠 수 없는 결함이라고 단정하지만 본문은 실제 영향이 불분명하다고 쓴다.
HN에서 mort96은 이것이 일부 작업이 아주 조금 느려지는 사소한 성능 버그인지 묻고
글이 영향을 설명하려는 시도조차 하지 않는다고 지적했다.[^mort96]
이 글은 원 보도를 모은 요약이어서
원문 사양 갱신의 서술을 넘는 정보를 더하지 못한다.
글 아래쪽에는 글쓴이가 AI의 도움을 받아 네 개의 출처를 정리했다는 표시가 있다.

### erratum이 흔하다는 반론

adrian_b는 HN에서 모든 CPU에는 수십에서 수백 개의 erratum이 있어서
항목마다 보도 자료를 내지 않는 것이 합리적이라고 적었다.[^adrian_b]
Intel의 사양 갱신 문서와 AMD의 개정 가이드는
컴파일러나 드라이버 개발자가 읽어야 하는 문서이고,
공개판은 점점 불완전하거나 최신이 아닌 경우가 늘었다는 것이다.[^adrian_b]
이 의견에 따르면 이번 항목은 드문 사건이 아니라 문서화된 erratum 하나이고,
뉴스가 된 이유는 영향을 받는 세대가 넓고 `No Fix`라는 분류에 있다.

## 인사이트

### 공유 환경에서만 의미가 큰 문제

murderfs는 HN에서 이 결함이 asm-hall-of-shame에 나온 것처럼 한 스레드가 형제
스레드를 아주 오래 멈추게 하는 종류일 수 있고, 혼자 쓰는 기계에서는 상관없지만
클라우드 사업자는 신경 쓸 것이라고 적었다.[^murderfs]
alanfranz는 공유 환경에서 서비스 거부나 은닉 통신 채널로 쓰일 수 있는지 물었고,
thijsr는 공유 클라우드는 코어 스케줄링을 켜고
고객 작업을 돌려야 한다고 답했다.[^thijsr]
markhahn은 HT 형제 스레드가 서로 다른 고객에게 줄 만큼의
격리를 준 적이 없다고 덧붙였다.[^markhahn]
영향이 개인 사용자에게는 불분명하고 다중 임차 환경에서는 격리의
문제라는 점에서 이 erratum의 무게는 사용 환경에 따라 갈린다.

### 투명성의 기준

CoastalCoder는 HN에서 Intel의 신입 교육 영상이
FDIV 사건을 사례로 프로세서 문제의 솔직함을 강조했다며
이번 처리가 그와 어긋나는 것 같다고 적었다.[^CoastalCoder]
dofm은 FDIV가 개발자 한 사람의 경력만큼 오래된 일이라 지금 일하는
사람들은 경험이 아니라 무용담으로 그 교훈을 안다고 답했다.[^dofm]
erratum은 사양 갱신 문서라는 정해진 자리에 적혔고
이번 보도는 그 문서에서 시작했으므로 공개 여부보다 공개의 구체성이 쟁점이다.
트리거와 빈도가 비어 있으면 사용자는 위험이 없는지 알 수 없다.

---

[^mort96]: <https://news.ycombinator.com/item?id=50782341>

[^adrian_b]: <https://news.ycombinator.com/item?id=50783343>

[^murderfs]: <https://news.ycombinator.com/item?id=50782400>

[^thijsr]: <https://news.ycombinator.com/item?id=50782422>

[^markhahn]: <https://news.ycombinator.com/item?id=50787917>

[^CoastalCoder]: <https://news.ycombinator.com/item?id=50782239>

[^dofm]: <https://news.ycombinator.com/item?id=50782362>
