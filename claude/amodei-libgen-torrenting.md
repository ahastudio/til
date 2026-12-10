# Dario Amodei의 LibGen 토렌트 승인 의혹

원문: [Anthropic CEO Approved Torrenting Pirated Books for AI Training](https://twitter.com/i/trending/2130681329087906197)

HN 토론: <https://news.ycombinator.com/item?id=50826766> (902점, 498개 댓글)

GN 토론: <https://news.hada.io/topic?id=38694>

## 요약

Twitter의 트렌드 요약에 따르면, 음악 출판사들이 2026년 12월 4일 캘리포니아
연방법원에 낸 서류에서 Anthropic 경영진이 2021년 6월 BitTorrent로
해적 도서관 LibGen의 책 약 500만 권을 내려받았다고 주장했다.
원고에는 Universal Music Publishing Group 등이 포함된다.
요약은 CEO Dario Amodei가 공동 창업자 Benjamin Mann과 논의한 뒤 이 계획을
승인했다고 서면으로 인정했고, 내려받기는 Mann이 맡았다고 전한다.
원고는 특정 저작물 714건에 대해 1억 700만 달러 이상을 청구하며,
Amodei 개인에게도 책임을 물으려 한다.
요약은 이 일이 Anthropic이 공개적으로 규제를 요구해 온 것과 대비된다고 덧붙인다.

이 요약은 사람이 쓴 기사가 아니라,
Twitter가 게시물들을 Grok으로 모아 만든 것이다.
페이지 스스로 게시물 요약이라 내용이 바뀔 수 있고 Grok이 틀릴 수 있다고 적는다.

## 분석

### 서류가 말하는 것과 요약이 말하는 것

이 사건을 처음 보도한 TorrentFreak 기사는
요약보다 정확한 틀을 준다.[^torrentfreak]
원고는 Universal Music Publishing Group, Concord,
ABKCO이고, 사건은 캘리포니아 북부 연방지방법원에 걸려 있다.
판사 Eumi Lee는 11월에 Amodei에 대한 직접 침해 주장을 기각하면서 원고에게
보완할 기회를 줬고, 이번 서류는 그에 따른 amended complaint다.[^torrentfreak]

핵심 문장은 증거개시(discovery) 과정의 서면 답변에서 나왔다.
Mann은 이미 Amodei가 LibGen 데이터 확보를 승인했다고
인정했는데, 이번에는 Amodei와 Mann 모두 Amodei가 “토렌트로
LibGen을 확보하는 것”을 승인했다고 인정했다.[^torrentfreak]
원고는 이를 근거로 Amodei가 계획하고
승인함으로써 불법 토렌트를 “직접 일으켰다”고 주장한다.

요약의 “서면으로 인정했다”는 이 답변을 가리킨다.
다만 인정한 것은 승인이라는 사실이고,
그것이 저작권 침해라는 판단은 아직 원고의 주장이다.

### 왜 “직접” 책임이 쟁점인가

원고가 Amodei의 직접 책임에 집착하는 이유는 손해배상 구조에 있다.
원고는 저작물 한 건당 최대 15만 달러의
법정 손해배상(statutory damages)을 청구하고,
토렌트 주장에 걸린 714건만으로 최대 1억 700만 달러가 넘는다.[^torrentfreak]
회사가 아니라 개인이 직접 침해자로 인정되면,
배상 책임은 회사의 합의나 보험 뒤로 숨지 못한다.

HN에서도 이 점이 논쟁이 됐다.
kevmo314는 법원이 Amodei를 토렌트를 내려받은 다른 개인과
똑같이 책임지게 하면 어떻게 될지 물었다.[^kevmo314]
supern0va는 그 기준을 적용하면 저작권을 기술적으로 어긴 연구자 대부분이
책임을 져야 하고, 자신이 15년 전 대학원에서 NLP를 하던 동료들도
예외가 아니었을 것이라고 답했다.[^supern0va]

### OpenAI 시절과 Anthropic 시절

amended complaint는 Anthropic 이전의 일도 끌어온다.
Mann이 OpenAI에 있을 때 LibGen 토렌트 진행 상황을 Amodei에게 보고하고
특정 파일을 실시간으로 논의했으며, Amodei가 OpenAI의 GitHub 저장소에
“register libgen”이라는 커밋을 올렸다는 주장이다.[^torrentfreak]

HN에서 jrflo는 제목이 “Anthropic CEO”라고 부르지만
Anthropic이 없던 시절의 일이라고 지적했다.[^jrflo]
nl과 K3UL은 소송 자체는 Anthropic CEO로서 2021년 6월에 한 일에 관한 것이고,
OpenAI 시절은 같은 행동의 전례로 인용된 것이라고 바로잡았다.[^nl][^K3UL]
두 시절을 묶는 것은 원고의 전략이다.
한 번의 결정이 아니라 반복된 습관이라고 보이면 고의성을 주장하기 쉬워진다.

### 출력물 주장도 보강됐다

판사는 원고가 2만 517곡 가운데 Claude가 출력한 사례를
하나도 제시하지 않았다고 지적했었다.[^torrentfreak]
amended complaint는 2023년 대화에서 나온 가사,
2024년 12월 Anthropic 직원의 개인 계정에서 나온 출력,
Claude가 미디어 해적질을 도왔다는 Reddit 게시물을 추가했다.[^torrentfreak]
토렌트 주장이 입력 쪽 문제라면 이 부분은 출력 쪽 문제이고,
법적으로는 별개의 다툼이다.

## 비평

### 요약의 날짜와 맥락은 그대로 믿기 어렵다

이 원문은 Grok이 게시물을 모아 만든 요약이고, 스스로 틀릴 수 있다고 적는다.
그런데 HN 제목과 많은 반응은 이 요약을 기사처럼 다뤘다.
nomilk는 이런 요약 페이지를 처음 봤다며, AI가 뉴스를 모으는
형식이 기존 보도보다 나을 수도 있다고 조심스럽게 말했다.[^nomilk]

실제로 요약에는 빠진 것이 많다.
이번 서류가 기각 뒤의 amended complaint라는 점, 판사가 직접 침해 주장을 한 번
기각했다는 점, 피고들이 1월 11일까지 답할 수 있다는 점이 없다.[^torrentfreak]
이 맥락이 빠지면 “CEO가 인정했다”는 문장은 법원 판단처럼 읽힌다.

### “인정”의 범위가 부풀려진다

Amodei가 인정한 것은 토렌트로 LibGen을 확보하는 것을 승인했다는 사실이다.
요약과 많은 게시물은 이를 “불법을 인정했다”로 옮긴다.
하지만 TorrentFreak도 이것이 원고의 주장이지 법원의
판단이 아니라고 분명히 한다.[^torrentfreak]

HN에서 philipodonnell은 이것이 “독이 든 나무의
열매”처럼 모델 전체를 오염시키는지 물었다.[^philipodonnell]
ronsor와 Lazare는 저작권법에 그런 원칙은 없고, 침해 과정을 거쳤더라도
결과물이 침해가 아닐 수 있다고 답했다.[^ronsor][^Lazare-poison]
cowlevel은 학습 자체는 이미 합법으로 판단됐고,
문제는 학습 자료를 토렌트로 구한 행위라고 정리했다.[^cowlevel]
쟁점은 모델이 아니라 확보 방법에 좁혀져 있다.

### 위선이라는 비판은 사실과 해석이 섞여 있다

요약은 이 일을 Anthropic의 규제 요구와 대비시킨다.
AlanYx는 더 나아가, 15억 달러짜리 Bartz 합의가 이후 소송의
기준선이 되어 새 경쟁자의 진입을 막는 사다리 걷어차기가 됐다고 봤다.[^AlanYx]
Lazare는 Bartz가 44만 건을 다뤘다며, 중고책을 사서 스캔하는
합법적 방법과 비용을 견줘 보는 계산을 내놓았다.[^Lazare-bartz]

위선이라는 판단은 해석이다.
사실로 확인되는 것은 승인했다는 인정과 이미 맺은 합의이고,
그것이 경쟁을 막는다는 주장은 합의 금액이 업계 기준으로 굳어지는지에 달려 있다.

## 인사이트

### 학습의 합법성과 확보의 불법성이 갈라졌다

이번 사건은 AI 저작권 다툼의 무게중심이 어디로 옮겨 갔는지 보여 준다.
학습이 공정 이용(fair use)이라는 판단이 나온 뒤,[^cowlevel]
원고들은 “무엇을 학습했나”가 아니라 “어떻게 구했나”를 공격한다.
토렌트는 내려받는 동시에 조각을 올려 보내므로,
확보 행위 자체가 배포가 되어 공정 이용으로 방어하기 어렵다.

thepryz가 해적판 말고 다른 방법이 있었는지 묻자 답은 단순했다.[^thepryz]
Lazare는 중고책을 사서 책등을 자르고
스캔하는 방법이 권당 몇 달러면 된다고 계산했다.[^Lazare-scan]
jmkni가 다시 꺼낸, Anthropic이 수백만 권의 실물 책을 스캔하며
없앴다는 2025년 보도가 바로 이 합법적 경로에 해당한다.[^jmkni]
결국 회사는 같은 데이터를 두 번 구했고,
처음 구한 방법에 대한 값을 지금 치르고 있다.

### 개인 책임은 경영자의 결정을 바꾼다

이 소송이 회사가 아니라 CEO 개인을 겨냥한 데에는 이유가 있다.
회사에 대한 배상은 투자금과 매출로 흡수되지만,
개인 책임은 결정한 사람의 계산을 바꾼다.

Eric Schmidt의 “성공한 스타트업은 먼저 가져가고
변호사가 나중에 수습한다”는 말을 crudgen이 떠올렸다.[^crudgen]
silentsea90은 망하는 것보다 이기고 벌금을 내는 편이 낫다고 답했다.[^silentsea90]
이 계산은 비용을 회사가 낼 때만 성립한다.
Amodei의 직접 책임이 인정되면, 다른 AI 회사의 경영자들은 데이터 확보 결정을
서면으로 승인하는 일 자체를 피하게 될 것이고, 그만큼 결정 기록은 흐려진다.

### 모델의 거절 정책과 회사의 과거가 충돌한다

bartekpacia는 Claude Code가 자신의 Jellyfin과 *arr 스택 홈랩 관리를
“저작물 확보를 돕지 않는다”며 거절했다고 적었다.[^bartekpacia]
회사의 과거 행동과 모델의 현재 정책이 반대 방향을 가리키면,
사용자는 정책을 원칙이 아니라 법적 위험 관리로 읽는다.

이 긴장은 앞으로 더 커진다.
모델 정책은 사용자에게 엄격하고 회사의 과거는 법정에서 하나씩 드러나는 구조에서,
정책의 정당성은 그 정책을 만든 회사의 일관성에 기대게 된다.
AI 회사가 거절 정책을 설명할 때 법률 준수만이
아니라 자기 과거와의 관계까지 설명해야 하는 상황이 올 수 있다.

---

[^torrentfreak]: [Anthropic CEO Admitted He Approved LibGen Torrenting, Music Publishers Say](https://torrentfreak.com/anthropic-ceo-admitted-approving-libgen-torrenting-music-publishers-say/), 2026-12-10 확인

[^kevmo314]: <https://news.ycombinator.com/item?id=50828245>

[^supern0va]: <https://news.ycombinator.com/item?id=50828904>

[^jrflo]: <https://news.ycombinator.com/item?id=50828563>

[^nl]: <https://news.ycombinator.com/item?id=50829989>

[^K3UL]: <https://news.ycombinator.com/item?id=50829153>

[^nomilk]: <https://news.ycombinator.com/item?id=50829753>

[^philipodonnell]: <https://news.ycombinator.com/item?id=50828591>

[^ronsor]: <https://news.ycombinator.com/item?id=50829930>

[^Lazare-poison]: <https://news.ycombinator.com/item?id=50832081>

[^cowlevel]: <https://news.ycombinator.com/item?id=50832020>

[^AlanYx]: <https://news.ycombinator.com/item?id=50828666>

[^Lazare-bartz]: <https://news.ycombinator.com/item?id=50832263>

[^thepryz]: <https://news.ycombinator.com/item?id=50830839>

[^Lazare-scan]: <https://news.ycombinator.com/item?id=50832187>

[^jmkni]: <https://news.ycombinator.com/item?id=50828719>

[^crudgen]: <https://news.ycombinator.com/item?id=50831737>

[^silentsea90]: <https://news.ycombinator.com/item?id=50832107>

[^bartekpacia]: <https://news.ycombinator.com/item?id=50832075>
