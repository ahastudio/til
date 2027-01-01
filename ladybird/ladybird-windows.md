# Ladybird Windows 알파

원문: [Ladybird is now available for Windows](https://ladybird.org/posts/windows-alpha/)

HN 토론: <https://news.ycombinator.com/item?id=51120999> (872점, 440개 댓글)

## 요약

Andreas Kling은 2026-12-30에 Ladybird 알파를
Windows에서도 내려받을 수 있다고 알렸다.
2026.53.0 version부터이며 지금은 x64 PC만 지원한다.

원래는 훨씬 뒤에 낼 계획이었으나 요청이 많아 우선순위를 올렸다고 한다.
macOS, Linux판과 같은 engine을 쓰는 native build로, Direct3D로 page를 그리고
video를 GPU에서 decode하며 web content를 sandbox 안에서 실행한다.
맞춤법 검사와 media control 같은 Windows service와 연동하고
새 version을 스스로 내려받아 설치할 수 있다.

세 platform 가운데 가장 늦게 시작한 판이라 macOS와
Linux에 없는 bug가 있을 수 있다고 한다.
browser 안에서 깨진 site를 신고할 수 있고,
crash 뒤에는 보고서를 읽고 보낼지 정할 수 있다.
알파 동안 보안은 약속하지 않으며, 뚫은 사람은 방법을 알려 달라고 한다.

## 분석

### 계획을 앞당긴 배포

공지는 Windows판을 앞당긴 이유로 사용자 요청을 든다.
알파에서 얻은 첫 달의 보고가 많은 문제를 고치는 데 도움이 됐다고
하므로, 다양한 Windows PC에서 신고를 모으는 것이 이번 공개의 실익이다.
project가 직접 시험할 수 있는 것보다 PC 종류가
훨씬 많다는 설명도 같은 방향을 가리킨다.

### 독립 engine의 쓰임

HN의 Rezo는 Ladybird가 내장용으로 훌륭한 첫 비Chromium engine이며,
성능과 작은 runtime, 쓰기 좋은 API를 갖췄다고 평가했다.[^Rezo]
terminal graphics framework에서 web content의
rendering backend로 쓰고 있다고도 밝혔다.[^Rezo]
desktop browser 점유율과 별개로 embedding이 영향력의 경로가 될 수 있다.

## 비평

### 초기 사용 경험

gregsadetsky는 macOS에서 canvas를 많이 쓰는 일부 site가 Chrome보다 조금 느리고,
wasm 악기 하나는 지연이 50~100ms쯤 더 크다고 했다.[^gregsadetsky]
spapas82는 첫 실행에 112MB, 무거운 site 5~6개를 연 상태에서 약 1.5GB를 쓰고
tab을 닫으면 memory가 바로 줄었다고 적었다.[^spapas82]
pks016은 탐색은 빠르지만 YouTube가 1분쯤 뒤 멈춘다고 했다.[^pks016]
서로 다른 기기의 개별 경험이어서 호환성의 정도를 말해 주지는 않는다.

### 보안 약속의 부재

공지는 지원 범위를 x64 PC로 분명히 하지만,
어떤 용도까지 써도 되는지는 안내하지 않는다.
sandbox가 있다는 설명과 보안을 약속하지 않는다는 문장을 함께 읽으면,
계정과 결제를 다루는 주 browser로 삼기에는 이르다.

### library 사본

blinkingled는 Linux에서 fontconfig 같은 library의 오래된 사본을 쓰지 말고
최소 version을 요구하라고 제안했다.[^blinkingled]
phendrenad2는 Windows에서는 자체 사본을 쓰는
관행이 오래됐다고 답했다.[^phendrenad2]

## 인사이트

### 시험 대상으로서의 가치

web 개발자는 주요 화면을 Ladybird에서 열어 보면 특정
engine에만 기댄 code를 찾는 데 도움을 얻는다.
일상 browser와 분리한 profile이나 VM에서 시작하면
알파의 위험을 줄이면서 신고에 참여할 수 있다.

---

[^Rezo]: <https://news.ycombinator.com/item?id=51123651>

[^gregsadetsky]: <https://news.ycombinator.com/item?id=51123471>

[^spapas82]: <https://news.ycombinator.com/item?id=51125936>

[^pks016]: <https://news.ycombinator.com/item?id=51123567>

[^blinkingled]: <https://news.ycombinator.com/item?id=51122201>

[^phendrenad2]: <https://news.ycombinator.com/item?id=51122409>
