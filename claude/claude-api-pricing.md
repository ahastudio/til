# Claude API 요금 비교

원문: [Don’t Pay Claude API Rates](https://lukasschwab.me/blog/gen/dont-pay-claude-api-rates.html)

HN 토론: <https://news.ycombinator.com/item?id=50971112> (815점, 375개 댓글)

GN 토론: <https://news.hada.io/topic?id=39332>

## 요약

Lukas Schwab이 2026년 12월 15일에 쓴 블로그 글이다.
Claude API 요금을 내고 있다면 바가지를 쓰고 있을 수 있다는 주장으로 시작한다.
글쓴이는 작은 벤치마크를 만들다가 Anthropic API가 너무 비싸고
가격에 비해 성과가 경쟁력 없어서 Claude를 분석에서 뺐다고 한다.
고용주의 돈이 아니라 자기 돈을 쓰기 때문이다.

### 근거와 전제

글쓴이는 모델 고르기 조언이 언제든 바뀔 수 있고
벤치마크가 조작될 수 있다는 점을 먼저 인정한다.
그런데도 비용과 지능의 최전선(cost-intelligence frontier)에서는 같은
능력에 드는 cost per task의 차이가 너무 커서 범주 오류에 가깝다고 본다.
Anthropic의 API는 플랫폼으로 팔릴 만한 가격이 아니라는 것이다.

근거는 Artificial Analysis의 Intelligence Index다.
평가 전체를 돌리는 비용을 x축에, 지수 점수를 y축에 놓은
산점도에서 Pareto frontier에 있는 Anthropic 모델은
Fable 5.2 하나뿐이고, 그것도 최고 점수를 내기 때문이다.
다른 Claude 모델은 모두 더 싸면서 더 똑똑한 다른 모델에 밀린다.
비용 축이 로그 눈금이라 차이가 가려지므로,
글쓴이는 cost per task를 선형 눈금으로 다시 그렸다.

### 수치

25센트에서 25달러 사이의 예산으로는
OpenAI 모델이 같은 돈으로 가장 높은 점수를 낸다.
그 위에서는 Fable 5.2가 GPT-6.3 Astra보다 0.74점 높은 대신 가격이 4.3배다.
OpenAI와 Anthropic의 토큰 단가는 지금 같은데, cost per task가 다른 이유는
Claude 모델이 같은 일에 훨씬 많은 토큰을 쓰기 때문이라고 한다.
그래서 토큰 단가보다 cost per task를 보라고 한다.

글 끝에는 Claude 모델과 reasoning effort 조합마다 더 싸고
더 나은 대안을 짝지은 표가 있다.
예를 들어 Sonnet 5.5(high)는 GPT-6.3 Sol(max)로 바꾸면 지수가 20 높고 38% 싸다.
Haiku 5.5(low)의 대안으로는 Muse Ember(max)가 나온다.


### 결론과 각주

결론은 세 가지다.
Anthropic 모델에 API 요금을 내고 있다면 갈아타 보라는 것,
플랫폼을 만들려는 Anthropic 직원은 제품 담당자를 흔들어 깨우라는 것,
벤치마크 게시자는 로그 눈금에 갇히지 말고 선형 눈금과 원자료를 내라는 것이다.

각주에서 글쓴이는 경쟁사가 보조금으로 값을 낮췄을 가능성을 언급하며
구독 요금제가 진짜 손실 상품(loss leader)일 것이라고 추측한다.
다른 지수를 쓰면 결론이 달라질 수 있고
Vals Index는 Claude를 더 높게 평가한다고도 쓴다.
독립 평가 기관이 연구소보다 신중하리라 기대하고,
넓은 지수는 개별 벤치마크보다 benchmaxxing에 강하다고 본다.

## 분석

### 비교 단위를 토큰에서 작업으로 옮겼다

이 글의 중심 주장은 가격이 아니라 단위에 있다.
토큰 단가가 같아도 한 작업에 쓰는 토큰이 다르면 청구액이 달라진다.
한 HN 댓글은 이를 확인했다.
Artificial Analysis의 cost per task를 보면 Fable 5.2는 Neon의
4배가 넘는데 토큰 단가는 3배가 안 된다는 것이다.[^iancarroll]
토큰 단가표로 모델을 고르는 사람에게는 이 글이 가격표에 없는 항목을 짚어 준다.

### 선택이 공급자 단위라는 전제를 둔다

글쓴이는 계약과 구독을 맺는 단위가 모델이 아니라 공급자라서
공급자가 어느 가격대에서 지능을 앞서는지를 색 띠로 표시했다.
이 틀에서는 한 공급자의 일부 모델만 쓸 만하다는
사실이 공급자 선택에 반영되지 않는다.
다만 실제로 계약을 맺는 팀이 모델을 섞어 쓰는 경우는 이 틀이 다루지 않는다.
한 댓글은 비싼 모델로 시작해 같은 컨텍스트에서 싼 모델로
넘기는 기능으로 비용을 줄인다고 전하고,[^pornel]
다른 댓글은 그 방식이 캐시를 깨뜨린다고 지적했다.[^apitman]

### 가격이 높은 이유로 구독 보조금 구조가 거론된다

HN에서는 요금제 사이의 격차가 크다는 증언이 나왔다.
월 정액제를 여러 개 가입해 쓰는 편이 사용량 요금보다 훨씬 싸다는
사용자,[^kylec] 월 100달러 요금제가 약 1500달러어치를 쓸 수 있는
것으로 보인다는 사용자가 있다.[^cmiles8]
한 댓글은 월 정액이 싼 이유가 API와 기업의
사용량 요금이 이를 보조하기 때문이라고 설명했다.[^elijahlynn]
이 구조가 맞다면 API 요금이 비싼 것은 정액제 가격이 낮은 것과 한 짝이다.

## 비평

### cost per task 지표가 실제 작업의 비용이 아닐 수 있다

가장 정교한 반박은 이 글의 근거를 직접 겨냥했다.
작업은 곧 벤치마크 문항이며 이 비용이 현실을
반영하지 못할 이유가 네 가지라는 것이다.
모델이 벤치마크를 알아채고 더 노력한다는 점,
인기 벤치마크와 비슷한 문제로 post-training한다는 점,
실제 작업은 여러 차례 주고받으며 길이 편차가 크다는 점, 벤치마크가
성능에 맞춰 보정되어 비용 신호가 잡음이 크다는 점이다.[^seizethecheese]
이 댓글은 실제 작업의 비용을 모은 다른 순위표를 들어,
Opus의 cost per task가 Neon보다 크게 비싸지 않고 Astra보다는 싸다고 했다.
이에 대해 Artificial Analysis의 작업이
실제 업무처럼 보인다는 재질문이 나왔다.[^lukehandcool]
글쓴이도 자기 벤치마크가 AA 지수와 전혀 다른 좁은 실험이었다고 답했고,
AA 지수에서 Haiku(max)가 Sol(max)보다 두 배 비싸고 절반 수준이라는
점에서 어떤 환경에서도 Haiku가 이길 과제는 극히 드물다고 본다.[^lukasschwab]
다만 이 반박은 글의 결론이 지수에 달려 있다는 점을 확인해 준다.

### 비용 이외의 가치가 비교 밖에 있다

글은 비용과 지능 두 축만 본다.
한 댓글은 벤치마크는 일회성 결과물에 강하지만
기존 코드베이스에서 일하는 실제 작업에서는 Claude가 하네스(harness)와
모델의 조합으로 더 낫다고 경험했다고 적었다.[^somerandom]
조직의 선택은 더 복잡하다.
150석 한도에 이른 팀이 어쩔 수 없이 API 요금을 낸다는 사정이 있고,[^nl]
비개발자가 Claude 데스크톱에 이미 의존하므로 모델을
바꾸는 일이 쉽지 않다는 증언도 있다.[^anaqin]
이런 전환 비용은 글의 도표에 들어 있지 않다.

### 보조금을 가정한 해석은 재무 자료로 반박된다

각주는 경쟁사가 보조금으로 싸졌을 가능성을 열어 둔다.
한 댓글은 Anthropic의 상장 서류에 매출 332억 달러,
매출원가 48억 달러, 마진 85%가 나온다고 했고, API 단독 마진은
SemiAnalysis 추정으로 92%, 구독은 50%라고 전했다.[^roncesvalles]
이 숫자들은 댓글이 인용한 것으로 글이 다루지 않았다.
이에 대한 재반박은 월 100달러 구독이
API 환산 1500달러라는 보고와 맞지 않는다는 것이다.
API 마진이 92%라면 1500달러어치를 내는 원가가 120달러여서
꽉 쓰는 구독은 적자가 된다는 계산이다.[^rocho]
어느 쪽 숫자도 확인되지 않았지만, 가격 차이를 보조금으로 돌리는 설명은 약해졌다.

## 인사이트

### 지능이 대체 가능한 상품이 되면 가격 경쟁이 먼저 온다

한 댓글은 지능이 직원이나 API 서비스와 달리 대체 가능한 상품이라서
가장 똑똑한 모델이 필요하지 않고 충분히 똑똑하면 된다고 썼다.[^ohyes]
이 관점에서 이 글의 표는 상품 시장의 가격 비교표다.
반론으로, 로컬이나 오픈 모델은 아직 현실적이지 않다는 답이 달렸다.[^mk89]
최종 목표가 토큰을 파는 것이 아니라 변호사 업무나 신약
발견처럼 결과물을 파는 것이라는 해석도 나왔다.[^crazylogger]
토큰 시장의 가격 압력을 받는 회사가 결과물 시장으로 옮겨 간다면,
API 요금의 높이는 이 전략과 함께 읽어야 한다.

### 사용자가 가격을 피하는 경로가 이미 여럿 있다

글의 결론은 다른 공급자로 옮기라는 것이지만 댓글은 다른 경로를 보여 준다.
구독 계정을 여러 개 두고 번갈아 쓰기,[^renrenjuan] `claude -p`로
구독 한도를 다른 도구에 쓰기,[^alexander9] 중소 모델의 API를 쓰기가 있다.
이 경로들은 모두 API 정가를 내지 않는 방법이라서,
정가를 내는 사용자는 이런 우회로를 모르거나 쓸 수 없는 사람에 가깝다.
한 댓글은 개인 구독이 정가의 10% 수준인데도 큰 회사에는 정가를 받을 수 있어서
이탈이 없는 한 바꿀 이유가 없다고 짚었다.[^polote]
정가가 유지되는 조건은 경쟁이 아니라 구매자의 관성일 수 있다.

### 대학 IT 부서의 요금은 이 논쟁의 다른 극단이다

한 네덜란드 대학 IT 담당자는 GDPR을 지키는 공식 API 토큰이
개인 구독보다 20배에서 50배 비싸다고 썼다.[^smalltalker]
이 수치는 글이 다룬 두 모델 사이의 격차보다 훨씬 크다.
공급자 사이의 가격 차이보다 접근 경로 사이의 차이가 더 클 수 있다는 뜻이다.
규정과 계약이 가격을 바꾸는 영역에서는 이 글의
도표가 의사결정에 거의 쓰이지 않는다.

---

[^iancarroll]: <https://news.ycombinator.com/item?id=50973515>

[^pornel]: <https://news.ycombinator.com/item?id=50973407>

[^apitman]: <https://news.ycombinator.com/item?id=50973713>

[^kylec]: <https://news.ycombinator.com/item?id=50971450>

[^cmiles8]: <https://news.ycombinator.com/item?id=50973302>

[^elijahlynn]: <https://news.ycombinator.com/item?id=50971762>

[^seizethecheese]: <https://news.ycombinator.com/item?id=50971540>

[^lukehandcool]: <https://news.ycombinator.com/item?id=50971698>

[^lukasschwab]: <https://news.ycombinator.com/item?id=50972429>

[^somerandom]: <https://news.ycombinator.com/item?id=50971564>

[^nl]: <https://news.ycombinator.com/item?id=50974489>

[^anaqin]: <https://news.ycombinator.com/item?id=50972695>

[^roncesvalles]: <https://news.ycombinator.com/item?id=50973567>

[^rocho]: <https://news.ycombinator.com/item?id=50974049>

[^ohyes]: <https://news.ycombinator.com/item?id=50971894>

[^mk89]: <https://news.ycombinator.com/item?id=50971938>

[^crazylogger]: <https://news.ycombinator.com/item?id=50973230>

[^renrenjuan]: <https://news.ycombinator.com/item?id=50973774>

[^alexander9]: <https://news.ycombinator.com/item?id=50971335>

[^polote]: <https://news.ycombinator.com/item?id=50971342>

[^smalltalker]: <https://news.ycombinator.com/item?id=50971831>
