# open-weight 모델 가격과 Anthropic의 규제 로비 주장

원문: [AI open model economics cause Anthropic to capture market](https://mutable.cc/blog/deepseek-is-crushing-anthropic/)

HN 토론: <https://news.ycombinator.com/item?id=51000839> (526점, 200개 댓글)

GN 토론: <https://news.hada.io/topic?id=39487>

## 요약

mutable.cc의 2026년 12월 20일 글은 DeepSeek의 낮은
open-weight 모델 가격 때문에 Anthropic이 경쟁하기 어려워졌고,
그래서 규제를 통해 시장을 차지하려 한다고 주장한다.

글쓴이는 DeepSeek V4.1 Flash 1214의 성능이
Claude Sonnet 5.5 정도라고 놓고 비용을 비교한다.
구독끼리는 요청당 추정 비용이 Claude Pro 0.000745달러,
OpenCode Go 0.0002103달러로 3.5배 차이가 난다.
API 정가로는 격차가 더 커진다.

| 모델                          | 요청당 비용(추정) | Sonnet 대비 |
| ----------------------------- | ----------------- | ----------- |
| Claude Sonnet 5.5 (Anthropic) | 0.033100달러      | 기준        |
| DS V4.1 Flash (ModelRun)      | 0.000586달러      | 56.5배 저렴 |
| DS V4.1 Flash (Fireworks)     | 0.000638달러      | 51.9배 저렴 |
| DS V4.1 Flash (Cloudflare)    | 0.000980달러      | 33.8배 저렴 |

OpenRouter 사용 순위 상위 5개 중 3개가 DeepSeek 모델이라는 점도 든다.
프런티어 모델(frontier model)이 가장 똑똑해도
CRUD 앱에 그 성능이 필요하지는 않다고 말한다.

이어서 Anthropic의 대응을 반경쟁 행위와 규제 포획(regulatory capture)으로 본다.
pretraining 연구 차단, 모든 frontier 개발사에 적용할 법 지지, open-weight 모델을
막지 말라는 서한에 서명하지 않은 것, AI 관련 PAC 후원 등을 근거로 나열한다.
해법으로는 open-weight 모델을 더 많이 쓰고 알리며,
AI 연구소가 아니라 AI를 쓰는 사람에게 책임을 묻자고 제안한다.

## 분석

### 가격에서 동기로 가는 논증

글의 뼈대는 두 단계다.
첫째는 같은 일을 훨씬 싸게 할 수 있다는 가격 비교이고,
둘째는 가격으로 이길 수 없는 회사가 규칙으로 이기려 한다는 동기 추론이다.
첫 단계는 수치를 제시하지만 둘째 단계는 정황을 모아 놓은 것이다.

### 차단 정책과의 연결

Anthropic은 다음 Opus 모델부터 LLM pretraining 관련 작업을 차단한다고
밝혔고, 모든 frontier 개발사에 60~90일 수준의 대기 기간과 정부의
훈련·출시 차단 권한을 적용하는 법을 지지한다고 했다.[^safeguards]
같은 글이 내세운 이유는 compute multiplier의 확산과 안전 위험이다.[^safeguards]
블로그 글은 이 이유를 받아들이지 않고 경쟁 효과에 주목한다.

### 비용 구조에 대한 다른 해석

bagacrap은 Anthropic의 마진이 커서 값을 내릴 수는 있지만, 2조 달러 평가를
유지하면서 낮은 마진을 받아들일 수 없는 것이라고 보았다.[^bagacrap]
scarmig는 어느 성능 수준에서든 Anthropic이 open-weight 모델보다 한
자릿수 싼 원가로 서비스할 수 있다고 주장했다.[^scarmig]
두 의견 모두 가격 차이를 곧 원가 차이로 읽는 것에는 동의하지 않는다.

## 비평

### 비교의 전제

56.5배라는 숫자는 두 모델이 같은 일을 같은 품질로 해낸다는 전제에 기댄다.
글은 그 근거로 자신이 추적하는 성능 지표를 들 뿐,
과제 성공률이나 과제당 비용은 제시하지 않는다.
요청당 비용은 실패해서 다시 시키는 횟수를 담지 못한다.
markasoftware는 DeepSeek가 Pareto 곡선에서 Haiku 5.5보다 뚜렷이 낫지 않다고
반박했고,[^markasoftware] vitaflo는 써 보지 않은 것 같다고 되받았다.[^vitaflo]
shikck200은 DeepSeek가 만드는 저품질 코드의 양이 궁금하다고 물었다.[^shikck200]

### 동기 추론의 빈틈

규제 지지와 가격 열세가 함께 있다는 사실은 인과를 보이지 않는다.
글도 Anthropic이 2025년부터 비용 열세를 알았을 것이라고 “생각한다”고 적는다.
안전 우려가 진심인 경우에도 같은 로비가
나타날 수 있으므로, 두 가설을 가를 증거가 필요하다.
예를 들어 지지하는 법안의 적용 문턱이 작은 업체를 빼는지,
사내 모델에도 같은 제약을 두는지가 그런 증거가 된다.

### 지정학적 요인의 생략

Gigachad는 안전장치를 제거한 DeepSeek 모델을 이용한 사이버 공격이
정부를 움직이는 더 큰 요인이라고 보았다.[^Gigachad]
segmondy는 그 공격이 DeepSeek라는 것을 어떻게 증명하느냐고 물었다.[^segmondy]
어느 쪽이든 규제 움직임에는 한 회사의 가격 전략 말고도
여러 원인이 있다는 점이 글에서 빠졌다.

## 인사이트

### 캐시 가격이 정하는 실제 비용

randomblock1은 cache read가 0.0003달러인 API를 쓰며,
코딩은 cache read가 99%라 실제 비용이 10배 더 싸진다고 적었다.[^randomblock1]
agent 작업의 비용을 비교할 때는 입력·출력 단가보다 cache read 단가와
cache 적중률이 결과를 좌우할 수 있다.

### “충분히 좋은” 모델의 영향

mmgutz는 3060 12GB와 64GB RAM에서 Qwen4를
돌려 직접 만드는 앱 대부분에 충분하다고 했다.[^mmgutz]
lz400은 로컬 추론은 성능보다 속도가 문제라고 물었다.[^lz400]
시장이 갈리는 지점은 최고 성능이 아니라,
어느 작업부터 싼 모델이 합격선을 넘는가다.
팀은 자기 과제로 그 선을 재 보고
모델을 배치해야 가격 논쟁을 실제 결정으로 바꿀 수 있다.

### 규제의 적용 문턱

경쟁 제한 여부는 규제의 유무보다 적용 문턱과 의무의 고정 비용에 달려 있다.
대기 기간이나 상주 검사관 같은 의무는 큰 회사에는
감당할 비용이지만 작은 연구팀에는 진입 장벽이 된다.
법안을 평가할 때는 누가 대상이고 준수 비용이 얼마인지부터 보아야 한다.

---

[^safeguards]: Anthropic, [Expanding our safeguards on AI research](https://www.anthropic.com/news/expanding-safeguards-ai-research), 2026-12-18

[^bagacrap]: <https://news.ycombinator.com/item?id=51001268>

[^scarmig]: <https://news.ycombinator.com/item?id=51002046>

[^markasoftware]: <https://news.ycombinator.com/item?id=51001505>

[^vitaflo]: <https://news.ycombinator.com/item?id=51001779>

[^shikck200]: <https://news.ycombinator.com/item?id=51002405>

[^Gigachad]: <https://news.ycombinator.com/item?id=51001035>

[^segmondy]: <https://news.ycombinator.com/item?id=51001089>

[^randomblock1]: <https://news.ycombinator.com/item?id=51001580>

[^mmgutz]: <https://news.ycombinator.com/item?id=51001132>

[^lz400]: <https://news.ycombinator.com/item?id=51001898>
