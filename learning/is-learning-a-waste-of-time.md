# Ask HN 배움의 쓸모 질문

Ask HN: [Ask HN: Is Learning a Waste of Time?](https://news.ycombinator.com/item?id=50797973)

## 요약

dylanhouli는 3년, 약 3,100시간을 들여 시간 기록 앱(time tracker)을 만들었다.
타이머 디자인에 만족해 Reddit에 올렸더니 한 사용자가
몇 년이나 걸렸다는 말을 비웃으며 AI로 25분이면 복제할 수 있다고 했다.
그 사용자는 5분 뒤 복제본을 가져왔다.
복제본은 매우 망가져 있었고, 프로젝트의 마지막 10%가 가장 오래 걸린다는 것을
경험으로 아는 작성자에게는 그래도 마음에 걸렸다.

작성자는 여기서 두 가지를 묻는다.
AI가 5~10년 안에 앱 전체를 하루 만에 한 번에
완성하게 된다면 이런 것을 배우는 의미가 무엇인가.
그리고 장래에 팔릴 기술을 쌓으려는 사람은 무엇에 집중해야 하는가.
작성자는 앱을 만들며 시간대, 오프라인과 기기 간 동기화,
IndexedDB, 탭 간 상태 맞추기, web lock을 배웠다고 적는다.
배우는 것은 좋아하지만 먹고살 돈도 필요하다고
하고, 똥 치우는 사업이라도 해야 하느냐는 농담으로 마무리한다.

스레드는 364점, 347개 댓글을 받았다.
제목의 질문에는 아니라고 답한 댓글이 많았지만,
질문의 마지막 줄, 곧 무엇에 시간을 쓸지에 대한 답은 크게 갈렸다.

## 분석

### 질문이 둘로 갈라진다

스레드에서 가장 먼저 나온 정리는 질문 속에 질문이 둘 있다는 것이다.
배우는 일이 가치 있는가와 배운 것이 팔리는가는 별개라는 지적이다.[^kenferry]
encyclopedism은 많은 댓글이 학습과 취업 가능성을 혼동한다고 짚으며
모든 것의 값은 알면서 가치는 모른다는 오래된 문장에 빗댔다.[^encyclopedism]
quasarj는 팔릴 기술이 목적이라면 거의 확실히 아니고,
이해하는 기쁨을 위한 배움은 언제나 가치 있다고 둘을 나눠 답했다.[^quasarj]
이 구분을 받아들이면 제목의 질문에는 쉽게 답할 수 있고,
남는 어려움은 두 번째 질문 하나가 된다.

### 복제와 처음 만들기는 다른 일이다

AI가 복제를 빨리 해낸다는 사실에 대한 반응은 두 방향이었다.
jwibby는 AI가 이미 돌아가는 예시가 있을 때 한 번에 만들어 낼 수 있지만
그 예시에는 작성자의 수년치 명시적, 암묵적 요구가 담겨 있다고 했다.[^jwibby]
ratelimitsteve는 앱이 무엇을 해야 하고 어떻게 해야 하는지를 작성자가 이미
결정해 두었기 때문에 AI는 블랙박스 테스트만 하면 된다고 풀었다.[^ratelimitsteve]
txru는 같은 현상을 작성자가 뒤처진 것이 아니라 복사된 것이라고 표현했다.
선호를 찾고 문제에 대한 답을 정리하고
구현해 공개하는 과정을 AI가 하지 않았다는 것이다.[^txru]

한편 bayarearefugee는 새로운 앱을 한 번에 만들지는
못해도 기존 앱을 긴 반복 세션으로 복제하는 일은 분명히 가능하고,
복제한 사람이 더 싼 값에 팔 수 있다고 했다.[^bayarearefugee]
constantcrying은 복제한 쪽이 제대로 투자했다면 에이전트에게 원본의
동작을 관찰하는 하네스(harness)를 만들게 했을 것이며 거의 같은
결과를 내는 데 약 500유로어치 토큰이 들 것이라고 추정했다.[^constantcrying]
둘의 주장을 함께 읽으면 복제의 비용이 급격히 내려갔다는 점은 다툼이 없고,
복제할 대상이 되는 쪽의 가치가 어디에 있는가가 쟁점이다.

### 검증하는 능력이 남는다는 답이 가장 많았다

가장 많이 나온 답은 코드를 쓰는 능력보다 결과를 평가하는 능력이 남는다는 것이다.
agentultra는 병목은 처음부터 코드 작성이
아니라 무엇을 만드는지 이해하는 일이었다고 썼다.
모든 것을 vibe coding으로 하면
결과물을 판별하는 능력을 잃는다는 것이다.[^agentultra]
ars는 지금 배울 기술이 AI의 출력을 평가하는 것인데 작동 원리를
모르면 평가할 수 없으므로 배움은 여전히 필요하고, 다만 만들며
배우는 대신 검토하며 배워야 해서 같지 않다고 했다.[^ars]
wordToDaBird는 출하한 것은 내가 책임지므로
AI가 썼든 내가 썼든 검증할 수 있어야 한다고 보았다.[^wordtodabird]
dawnerd는 AI가 얼마나 자주 틀리는지, 그리고
사람들이 그것을 그대로 믿는지를 놀라워했다.[^dawnerd]

### 이 답이 얼마나 오래 유효한가에는 이견이 있다

검증 능력이 남는다는 답에 대한 반론은 그 능력이 쌓이는 경로를 겨냥했다.
rhines는 지금은 AI가 큰 힘 증폭기이지만, 자신의 판단은 처음부터 만들고
어려운 문제와 씨름하며 쌓은 직관에서 나온 것이라 5~10년 뒤에는
그 직관이 남아 있지 않을 것이라고 썼다.[^rhines]
FeteCommuniste는 자신의 능력이 쇠퇴하는 속도와 AI 능력이
커지는 속도 중 무엇이 빠르냐고 물었다.[^fetecommuniste]
somesortofthing는 AI 능력의 성장이 대체로 LLM이
자신이 도는 고리의 더 많은 부분을 내재화하는 과정이었다며
사람이 고리 안에 있는 존재가 되라는 조언에 회의적이었다.[^somesortofthing]
같은 가지에서 nostromo는 자신은 반대로 잡일을 줄이고
어려운 결정만 내리게 되어 더 깊이 사고한다고 답했고,[^nostromo] dalmo3는
AI와 온종일 대화하는 일이 깊이 생각하는 일보다 더 지친다고 했다.[^dalmo3]

## 비평

### 많은 답이 학습이 아니라 사업을 평가했다

작성자의 질문은 학습의 가치였는데 상당수 답은 작성자의 사업 판단으로 흘렀다.
Animats는 시간 기록 앱에 3년은 너무 길고 3개월이 적당했으며, 훌륭한 프로그래머가
되는 데 필요한 수천 시간은 이제 대가를 못 받을 수 있다고 썼다.[^animats]
antoineMoPa는 사업 모델을 검증하지 않은 전형적인 함정에 빠진 것 같다고
했고,[^antoinemopa] AlienRobot은 이 앱이 무엇을 위한 것이고
누가 그렇게 많이 타이머를 쓰느냐고 물었다.[^alienrobot]
pitched는 작성자의 Reddit 상대를 두둔하자면 앱 홈페이지의
디자인과 사용 사례 설명이 아쉽다고 했다.[^pitched]
이 의견들은 작성자의 앱이 아니라 작성자가 던진 질문의 틀을 건드리는 것이어서,
학습의 가치와 사업의 성공을 분리한 앞의 정리가 그대로 필요하다.
다만 비평의 대상은 앱의 시장성이지 3년의 배움이 아니라는 점은 분명하다.

### 자아 문제로 읽는 해석은 다투어졌다

digitalsushi는 이 글이 사실은 자아에 대한 글이라고 해석했다.
묻는 것은 계속 배워야 하는 이유가 아니라 속도라는 잴 수 있는 한 가지에서
뒤졌을 때 왜 계속 배워야 하느냐는 것이라는 풀이다.[^digitalsushi]
superxpro12는 이것이 자아 이상이라고 반박했다.
오랜 노동이 앱으로 수익화할 수 있었던 자산이었는데
이제 오후 한나절에 복제된다는 것이다.[^superxpro12]
fshr는 시간이 모두가 직면한 한정된 자원이므로 무엇을
배울지는 기회비용의 문제가 맞다고 했다.[^fshr]
gmueckl은 자아로만 보는 것은 지나친 평가절하이고
이 일이 한 삶과 때로 부양가족의 삶이 흔들리는 문제라고 말했다.[^gmueckl]
computerdork는 자아가 일부이지만 노력이 의미를 잃는 일은 열심히 일하면
보상받는다는 믿음에 대한 큰 반증이라고 보탰다.[^computerdork]
이 줄은 질문의 정서적 뿌리가 어디인지에 대한 합의가 없음을 보여 준다.

### 상반된 확신이 일화 하나에 기대고 있다

armitron은 앱 하나를 한 번에 완성하는 일은 5~10년 뒤가
아니라 지금 몇 시간 만에 일어난다고 단정했고,[^armitron]
flippyhead도 매주 그렇게 한다고 썼다.[^flippyhead]
K3UL은 그들이 말하는 앱이 기업이 의존할 수 있는
앱인데 그 수준은 지금 AI가 한 번에 만들지 못한다고 되받았다.[^k3ul]
noitpmeder는 AI를 합리적으로 쓰는 경쟁사는 더 빠르게 결과를 낼 것이라고
했고,[^noitpmeder] bigstrat2003은 소프트웨어 시장에서 아직 그런 일이
일어난 적이 없으니 그 말은 뒤처질까 하는 불안일 뿐이라고 맞섰다.[^bigstrat2003]
이 논쟁의 양쪽 모두 자신이 하는 일이나 본 사례를 근거로 들고,
비교 가능한 수치는 constantcrying의 토큰 비용 추정 하나뿐이다.
KevinMS는 AI 연구소들이 투자금을 태우고
있어 복제 비용이 계속 낮을지 알 수 없다고 했고,[^kevinms]
joshdavham은 답은 몇 년 뒤에야 알 수 있다고 했다.[^joshdavham]
결국 이 스레드는 확정된 것을 말하기보다 각자의 직무 경험을 교환하는 자리였다.

### 조언하는 사람들이 이미 보상을 받은 쪽이다

glimshe는 1980~90년대에 컴퓨터를 만지기 시작한 많은 사람이,
자신을 포함해 이 분야에서 큰돈을 벌 것이라고는 예상하지 못했고
좋아서 했는데 결과적으로 길이 열렸다고 썼다.[^glimshe]
randrews는 작동 원리를 가장 밑바닥까지 아는 것을 후회한 적이 없고
처음부터 돈이 되는 것을 배운 것은 아니라고 썼다.[^randrews]
두 증언은 진실이지만 이미 좋은 결과를 얻은 사람의 시점이다.
처음 길을 고르는 작성자에게는 그 결과가 보증이 아니다.
스레드에서 이 격차를 직접 지적한 댓글은 많지 않았다.

## 인사이트

### 배우는 이유를 먼저 정하면 AI의 속도는 질문을 바꾸지 못한다

가장 오래 버틴 답은 배움의 이유를 속도와 분리하라는 것이다.
wreath는 총이 순식간에 해낼 일을 무술가가 평생 익혀도
사람들이 무술을 배우는 데는 변함이 없다며,
배움에는 얻은 기술 말고도 곁가지로 얻는 것이 있다고 했다.[^wreath]
dools는 이미 있거나 자동화된 일을 배우는 사람들, 곧 도자기와 피아노와
체스를 예로 들며 그 활동에서 무엇을 얻는지가 열쇠라고 했다.[^dools]
scarecrowbob은 평생 음악을 해 왔고 그동안 버튼 하나로 음악이
나오는 세상이었지만 사람들이 눈앞에서 만든 소리를 듣고
싶어 하는 덕에 살아남았다고 썼다.[^scarecrowbob]
andai는 3년 동안 만든 게임보다 훨씬 나은 게임을 새 모델이
5분 만에 만든 경험을 적으며, 충격을 받아 앉아야 했지만
배우는 이유가 즐거움이라면 진보가 그것을 빼앗을 수 없다고 말했다.[^andai]
이 답들은 팔릴 기술이라는 목적을 직접 풀지는 않는다.
목적이 둘이라면 한쪽에 대한 답으로 다른 쪽의
문제가 풀리지 않는다는 점을 보여 줄 뿐이다.

### 배우는 방식이 만들기에서 검토와 질문으로 옮겨 간다

ars의 말대로 만들며 배우던 길이 검토하며
배우는 길로 바뀐다면 작성자가 시간대와 오프라인 동기화를 배운 방식,
곧 틀려서 다시 만드는 방식은 같은 비용으로 얻기 어려울 수 있다.
같은 스레드에는 반대편의 증언도 있다.
wry_xy는 AI에게 모든 질문을 하고 실험을 시킬 수 있어 오히려 더 많이,
더 느리게 배운다고 했고,[^wry-xy] dlisboa는 AI에게 자기에게 꼭 맞는 순서로
xv6 같은 교재를 쓰게 해 Rust로 OS를 만드는 법을 배우고 있다고 했다.[^dlisboa]
배움의 수단이 바뀐 것과 배움이 쓸모없어진 것은 같은 말이 아니다.
같은 질문을 다룬 문서가 이 저장소에 두 편 있다.

- [LLM 시대에 프로그래밍을 배운다는 것](learning-programming-age-of-llms.md)
- [AI 시대에도 코딩 학습은 가치 있다](learn-to-code-still-worthwhile.md)

### 판단과 고객 이해가 남는다는 답

bluGill은 작성자가 프로그래밍 말고도 시간 기록 앱 고객이 진짜 원하는 것을
배웠고, 이것이 훨씬 가치 있다고 말했다.[^blugill]
kevmoo1은 임의의 사실을 배우는 일은 수확이 줄어들지만
생각하는 법, 시스템을 만들고 키우는 법,
무엇이 통하는지에 대한 취향은 언제나 중요하다고 했다.[^kevmoo1]
porphyra는 3,100시간이 걸리던 일이 3.1시간이 될 수 있지만
처음의 아이디어가 있었던 쪽은 작성자라고 했다.[^porphyra]
이 방향은 위로가 되지만, 판단과 취향이 자동화되지 않는다는
보장은 스레드의 어느 댓글도 내놓지 못했다.
그러므로 이 조언은 현재 시점의 관찰로 읽고, 지금 쌓는
시간의 일부를 그 영역에 나누어 두는 정도로 쓰는 것이 알맞다.

---

[^kenferry]: <https://news.ycombinator.com/item?id=50801173>

[^encyclopedism]: <https://news.ycombinator.com/item?id=50801270>

[^quasarj]: <https://news.ycombinator.com/item?id=50801980>

[^jwibby]: <https://news.ycombinator.com/item?id=50800029>

[^ratelimitsteve]: <https://news.ycombinator.com/item?id=50801171>

[^txru]: <https://news.ycombinator.com/item?id=50801592>

[^bayarearefugee]: <https://news.ycombinator.com/item?id=50801547>

[^constantcrying]: <https://news.ycombinator.com/item?id=50799997>

[^agentultra]: <https://news.ycombinator.com/item?id=50798482>

[^ars]: <https://news.ycombinator.com/item?id=50800343>

[^wordtodabird]: <https://news.ycombinator.com/item?id=50798506>

[^dawnerd]: <https://news.ycombinator.com/item?id=50801987>

[^rhines]: <https://news.ycombinator.com/item?id=50802987>

[^fetecommuniste]: <https://news.ycombinator.com/item?id=50803284>

[^somesortofthing]: <https://news.ycombinator.com/item?id=50800893>

[^nostromo]: <https://news.ycombinator.com/item?id=50802287>

[^dalmo3]: <https://news.ycombinator.com/item?id=50802340>

[^animats]: <https://news.ycombinator.com/item?id=50799034>

[^antoinemopa]: <https://news.ycombinator.com/item?id=50801000>

[^alienrobot]: <https://news.ycombinator.com/item?id=50801298>

[^pitched]: <https://news.ycombinator.com/item?id=50800836>

[^digitalsushi]: <https://news.ycombinator.com/item?id=50798465>

[^superxpro12]: <https://news.ycombinator.com/item?id=50800266>

[^fshr]: <https://news.ycombinator.com/item?id=50801239>

[^gmueckl]: <https://news.ycombinator.com/item?id=50801925>

[^computerdork]: <https://news.ycombinator.com/item?id=50802544>

[^armitron]: <https://news.ycombinator.com/item?id=50798427>

[^flippyhead]: <https://news.ycombinator.com/item?id=50798354>

[^k3ul]: <https://news.ycombinator.com/item?id=50798918>

[^bigstrat2003]: <https://news.ycombinator.com/item?id=50798347>

[^noitpmeder]: <https://news.ycombinator.com/item?id=50798330>

[^kevinms]: <https://news.ycombinator.com/item?id=50802010>

[^joshdavham]: <https://news.ycombinator.com/item?id=50799523>

[^glimshe]: <https://news.ycombinator.com/item?id=50798437>

[^randrews]: <https://news.ycombinator.com/item?id=50800977>

[^wreath]: <https://news.ycombinator.com/item?id=50798425>

[^dools]: <https://news.ycombinator.com/item?id=50801858>

[^scarecrowbob]: <https://news.ycombinator.com/item?id=50798724>

[^andai]: <https://news.ycombinator.com/item?id=50801689>

[^wry-xy]: <https://news.ycombinator.com/item?id=50801370>

[^dlisboa]: <https://news.ycombinator.com/item?id=50801883>

[^blugill]: <https://news.ycombinator.com/item?id=50800868>

[^kevmoo1]: <https://news.ycombinator.com/item?id=50800026>

[^porphyra]: <https://news.ycombinator.com/item?id=50801010>
