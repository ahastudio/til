# Go 프로젝트의 LLM 시대 기여 정책

원문: [Go Contributions in the LLM Era](https://go.dev/blog/llm-era)

HN 토론: <https://news.ycombinator.com/item?id=50905666> (365점, 125개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/3dxee8/go_contributions_llm_era>

GN 토론: <https://news.hada.io/topic?id=39065>

## 요약

Go 팀은 2026년 12월 14일 Go 블로그에 기여 정책을 올렸다.
2026년 초부터 공개 생성형 AI가 동작하는 코드를 만들게 됐고,
올해 안에 추론 능력과 에이전트 하네스(harness)를 갖춘 LLM이 전문가
수준으로 코드를 분석하고 디버깅하고 생성하게 됐다는 진단에서 시작한다.
책임감 있고 숙련된 개발자에게 LLM은 강력한 도구지만, 오픈소스 프로젝트에는
기여자와 유지보수자 사이의 불균형을 키우는 노동의 원천이기도 하다.

Go 프로젝트의 수치는 이렇다.
지난 석 달 동안 CL(Change List, Go의 풀 리퀘스트에 해당하는
변경 제안) 수가 작년 같은 기간의 두 배를 넘었고 증가 속도는 빨라지고 있다.
GitHub 풀 리퀘스트로 들어오거나 지난 6개월 동안 반영된 CL이 0건인 사람이 보낸
“casual” 기여는 세 배로 늘었는데, 반영되는 비율은 절반으로 줄어 30%에 그친다.
글은 기여가 싸진 만큼 기여의 가치가 “무엇을”에서 “왜 할 만한가”로 옮겨 갔고
판단이 어느 때보다 중요해졌다고 말한다.

사람의 검토가 필요한 이유는 소프트웨어의 종류로 구분한다.
앱, 프로토타입, 게임처럼 블랙박스 테스트로 충분하고
가끔의 버그를 견딜 수 있는 소프트웨어는 사람의 검토 없이 만들어도 될 수 있다.
반면 보안, 금융, 의료, 산업 제어와 그 밑의 운영체제, 라이브러리,
컴파일러, 데이터베이스는 훨씬 엄격한 품질 기준이 필요하다.
Go는 그런 소프트웨어를 만드는 데 쓰이므로 사람의 검토를
포함한 최선의 엔지니어링 관행을 지켜야 한다고 한다.
단순함, 가독성, 장기 유지보수성은 Go의 핵심 가치인데 LLM은 이를
스스로 지키거나 균형 잡을 판단력이 없고, 한번 코드베이스 전체에서
무너지기 시작하면 되돌리기 거의 불가능하다고도 한다.
코드를 쓰고 검토하는 과정에서 얻는 이해가 더 나은 구조, 단순화,
API 변경으로 이어지며, 이를 잃으면 주니어는 판단 경험을 쌓을 기회마저 잃는다.
수학에서 증명에 이르는 경로가 결과만큼 중요하다는 점에 빗대기도 한다.

글은 오픈소스의 사회적 계약이 흔들린다고 본다.
LLM 이전에는 구현의 노력이 검토의 노력보다 커서 구현과 검토의
속도가 대체로 맞았고, 버그 보고는 실제로 관찰한 오작동에서 나왔으며
기여자는 자기 기여에 이해관계가 있었다.
지금은 검토되지 않은 기계 출력을 유지보수자에게
떠넘기는 일이 상호 존중을 깨고 있다고 한다.

그래서 Go는 기여자에게 다음을 기대한다.

- 코드, 커밋 메시지, 문서, 버그 보고를 검토 요청 전에
  스스로 검토하고, LLM이 만든 부분은 다듬는다.
- 코드와 문서가 프로젝트의 기존 스타일과 기준에 맞는다.
- 바꾼 모든 줄을 설명하고 이슈를 자세히 논할 수 있다.
- AI 도구를 공동 저자로 올리지 않는다.
  책임을 지고 CLA에 서명할 수 있는 것은 사람뿐이다.
- 버그 보고와 수정은 왜 중요한지 밝힌다.
  영향 범위가 실제 사람과 프로젝트인지 가정인지 적고,
  이슈 트래커의 모든 이슈가 고칠 가치가 있는 것은 아니라는 점을 기억한다.
- CL 설명은 맨 위에 간결한 요약을 두고, 가능하면 손으로 쓴다.

기준에 못 미치는 기여는 검토 없이 닫을 수 있고
반복하는 사람은 기여를 금지할 수 있다.
프로젝트용 `AGENTS.md`로 LLM에 기대치를 직접 알리는
방식과 새 기여자의 자기 증명(self-attestation)도 검토 중이다.
Flutter, LLVM, Bytecode Alliance의 비슷한 정책을 참고로 든다.
거칠게 만든 코드를 보내도 되지만 “WIP(work in progress)”,
“검토 안 한 LLM 초안”이라고 표시하거나 질문의 일부로 보내야 하고,
평판이 걸려 있다는 점을 생각하라고 덧붙인다.
이 기준은 지금의 답일 뿐이며
LLM이 빠르게 발전하므로 곧 다시 살필 가능성이 높다고 끝맺는다.

## 분석

### 기여의 가치가 구현에서 판단으로 옮겨 갔다

글의 중심 논리는 비용 구조의 변화다.
구현이 비싸던 시절에는 기여 자체가 진지함의 신호였다.
구현 비용이 토큰 값으로 떨어지자 기여는 아무나 만들 수 있게 되었고,
검토 비용은 그대로 사람의 시간이라 부담이 한쪽으로 쏠린다.
Lobste.rs의 ubernostrum은 이를 “수도꼭지와 소방 호스의 차이”로 말한다.
나쁜 결과물은 사람이 만들 때도 검토와 리팩터링을 앞섰는데, LLM은 사람이
검토할 수 있는 양을 훌쩍 넘기는 것이 핵심이라는 것이다.[^ubernostrum]
그래서 정책은 코드 품질이 아니라 기여자가
검토 이전에 얼마나 일했는지를 요구한다.
요구하는 것은 코드를 쓰는 방법이 아니라 제출 전에
사람이 한 번은 읽고 책임진다는 사실이다.

### 블랙박스 테스트가 충분한 소프트웨어의 경계

글은 사람의 검토를 모든 소프트웨어에 요구하지 않는다.
앱이나 프로토타입은 블랙박스 테스트로 “충분히 좋은지” 판단해도 된다고
인정하고, Go가 속한 기반 소프트웨어에만 더 엄격한 기준을 건다.
HN에서는 왜 블랙박스 테스트로 부족한지를 두고 긴 곁가지가 생겼다.
lantry는 블랙박스 테스트가 시험한 조건에서의 동작만 알려 주고
예상치 못한 상황의 동작은 예측하지 못한다고
답했고,[^lantry-blackbox] rpdillon은 커버리지(coverage)가 경로만 세고
경로를 지날 때의 시스템 상태는 세지 않는다고 짚었다.[^rpdillon]
mpd는 LLM이 가능한 실패를 모두 떠올리지 못하며 변이 테스트(mutation testing)
같은 화이트박스 기법이 기존 테스트가 놓친 문제를 계속 찾아냈다고 보고했다.[^mpd]
이 논쟁은 사람의 검토가 필요한 이유를 “코드를 아는
사람이 테스트의 구멍을 안다”로 정리해 준다.

### 직접 쓴 CL 설명이라는 보조 장치

여섯 번째 요구는 글이 스스로 “단순한 백스톱”이라고 부른다.
일관된 설명은 변경을 이해하지 못하면 쓰기 어렵고,
LLM이 쓴 설명은 장황하고 중요하지 않은 세부로 가득한 경우가 많다는 논리다.
Oxide의 bcantrill은 Lobste.rs에서 이 글이 자신들의 RFD 801 “Technical
Review”와 같은 시기에 같은 지점에 도달했다고 반가워했다.[^bcantrill]
seafoamteal은 RFD가 코드 주석과 PR 설명을 포함한 모든 글을 손으로 쓰라고
권하는 반면 Go 글은 그렇게까지 명시하지 않는다는 차이를 짚고
자신은 전자가 낫다고 했다.[^seafoamteal]
ahelwer는 팀에서 사람 사이의 소통 채널에는 사람이 쓴 글만 쓰게 하는데,
LLM에게 디버깅, 버그 보고, 수정, 커밋 메시지까지 맡기는 주니어에게 질문하면
엉뚱한 답이 돌아온다고 적었다.[^ahelwer]
cpeterso는 llama.cpp가 손으로 쓴 커밋 메시지와 PR 설명을
요구하다가 두 주 전 그 요건을 없앴다는 비교 사례를 들었다.[^cpeterso]
요구가 단순한 만큼 지키는지 판단하기도 쉽고 무너지기도 쉽다는 뜻이다.

### 공동 저자 금지의 근거와 반론

AI 도구를 공동 저자로 적지 말라는 항목은 가장 많은 토론을 낳았다.
글의 근거는 책임을 지고 CLA에 서명할 수 있는 건 사람뿐이라는 것이다.
HN의 chemodax는 LLM 출력은 저작권이 없다고 알려져 있어 기여자가
CLA로 권리를 넘길 수 없다는 법적 이유일 것이라고 추측했고,[^chemodax]
6thbit은 그렇다면 사람을 통해 “세탁”하는 셈이 아니냐고 되받았다.[^6thbit]
koolba는 emacs나 vim을 쓴 사실을 아무도 적지 않듯 책임은 패치를 낸 사람에게
있다고 했고,[^koolba] Lobste.rs의 bediger4000은 모델을 저자에서 빼면 “Claude가
그렇게 말했다”고 책임을 돌리는 길이 막힌다는 실용적 이유를 들었다.[^bediger4000]
반대로 calvin은 책임은 커미터에게 있어도 모델과 하네스 정보는 유용한
메타데이터라고 보았고,[^calvin] kevincox는 git에는 author와 committer 말고
메타데이터 칸이 부족하고 trailer는 광고처럼 보인다고 했다.[^kevincox]
athas는 어떤 모델이었는지 알 수 없는 경우가
많으니 AI 생성 여부를 밝히게 하는 것은 이해하지만
마케팅 문구를 커밋 로그에 넣게 하는 것은 반대한다고 했다.[^athas]
이 대립은 “누가 책임지는가”와
“어떻게 만들어졌는가”가 서로 다른 정보라는 점에서 나온다.
Go의 정책은 앞의 정보만 규정하고 뒤의 정보는 다루지 않는다.

## 비평

### 집행 수단이 정책 안에 없다

정책은 “자기 검토했다”와 “모든 줄을 설명할 수 있다”를
요구하지만 이를 확인하는 방법은 적지 않았다.
HN의 flowerthoughts는 선의를 전제하면
저품질임을 알아챌 때쯤 이미 리뷰 시간을 다 쓴 뒤라서
검토를 위에서 아래로 단계별로 하도록 바꿔야 한다고 지적했다.[^flowerthoughts]
lantry는 회사에서 비슷한 규칙을 정했지만 지키는지 알 방법이 없어 부족하다고
느끼며, 변경 줄 수 제한 같은 기계적 규칙은 쉽게 우회된다고 했다.[^lantry]
theptip은 에이전트와 논의했으니 이해했다고
믿는 기여자를 이 정책이 막지 못한다고 보고 평판 제도를 제안했다.[^theptip]
softwaredoug은 집행 수단은 에이전트의 실수가
드러났을 때의 수치심이라고 했지만,[^softwaredoug-shame]
theptip은 그것이 이미 커뮤니티에 있는 사람에게만 통하고
글이 문제로 꼽은 지나가는 기여자에게는 통하지 않는다고 답했다.[^theptip-reply]
arccy의 말대로 실제 집행은 유지보수자가 쓰레기 같은 CL을 무시하거나 닫는
것이고,[^arccy] 글도 “검토 없이 닫을 수 있다”고 이를 공식화했다.
다만 theptip이 지적했듯 이것은 계정을 바꿔 가며
되풀이하는 시빌(Sybil) 공격에 대한 저항력을 주지 않는다.[^theptip-sybil]

반면 p5의 davepagurek은 비슷한 정책의 운영 경험을 알렸다.
대체로 사람들이 따르고, 어긴 사람에게 정책을 알려 주면 대부분 행동을 고치고,
그래도 안 되면 금지한다는 것이다.
사람처럼 대화하는 환경이 기여자를 존중받는다고
느끼게 한다는 점도 얻었다고 했다.[^davepagurek]
집행이 없어도 정책이 규범으로 작동한다는 증거이지만
p5와 Go는 기여 규모가 다르다.

### 증가한 기여가 LLM 때문이라는 증거가 글에 없다

수치는 CL 수, casual 기여 수, 반영 비율이다.
글은 이 증가를 LLM의 탓으로 돌리지만,
LLM으로 만든 기여와 그렇지 않은 기여를 구분한 수치는 없다.
casual 기여의 정의도 GitHub 풀 리퀘스트 또는
지난 6개월 동안 반영된 CL이 없는 사람으로 넓다.
반영 비율이 30%로 떨어진 것이 LLM 생성물의 품질 문제인지,
새 기여자의 비중이 커진 효과인지는 이 수치만으로 가를 수 없다.
정책이 LLM 사용 여부가 아니라 자기 검토와 이해를
요구하는 방식을 택한 것은 이 한계와도 맞아떨어진다.

### 사람의 검토가 결함을 줄인다는 근거

글은 사람의 검토를 최선의 엔지니어링 관행으로 전제한다.
HN의 dudeinhawaii는 사람이 쓰고 사람이 검토한 소프트웨어도 성능, 보안,
프라이버시 버그를 평생 내놓았고 취약점 발견 비용이 0에 가까워지는
지금은 속도를 부차적으로 둘 수 없다고 반박했다.[^dudeinhawaii]
kccqzy는 우주왕복선 소프트웨어나 seL4처럼 결함률이 매우 낮은
사람의 작품도 있고 얼마나 중요한가의 문제라고 답했다.[^kccqzy]
이 응답이 맞는다면 검토 자체보다 어떤 검토인지가 중요하다.
글은 “사람의 검토”를 하나의 덩어리로 다루고
어떤 검토가 결함을 줄이는지는 말하지 않는다.

### 병목이 정책의 목표라는 점의 불편함

sheepscreek은 코드 생성이 사람의 검토 용량을 앞지르는 중이니 모든 줄을 사람이
보게 하는 모델은 지속할 수 없고 기여자가 포크할 것이라고 주장했다.[^sheepscreek]
thwarted는 병목은 속도가 최우선일 때만 문제이며 이 정책은 병목을 기대하고
설계되었다고 답했고,[^thwarted] skybrian은 대부분의 Go 프로그램은
SDK를 바꿀 필요가 없으므로 서두를 이유가 없다고 했다.[^skybrian]
rbehrends는 다리를 점검 없이 빨리 지을 수 있다고
그렇게 해야 하는 것은 아니며 생산성 향상은 코드 양이
아니라 제출 전 품질 개선에 쓸 수 있다고 덧붙였다.[^rbehrends]
이 논쟁에서 글의 정책이 취약한 지점은 “우리는 느려도 된다”는
전제가 Go 같은 저속 변화 프로젝트에만 성립한다는 것이다.
ricardobeat은 반대편 극단으로, 구현 비용이 사람의 주의보다 훨씬 싸니 외부 코드
기여는 개념 증명으로만 받고 구현은 유지보수자가 에이전트로 하는 모델로 뒤집자고
했는데,[^ricardobeat] 이는 오픈소스를 기여자 공동체에서 이슈와
사양의 공동체로 바꾸자는 제안이라 Go의 정책과 방향이 반대다.

## 인사이트

### 정책이 아끼려는 것은 검토자의 주의력이다

Go의 요구를 하나로 줄이면 검토를 요청하기 전에
사람의 주의를 한 번 쓰라는 것이다.
자기 검토, 줄 단위 설명,
손으로 쓴 요약은 모두 제출자가 먼저 주의를 지불했음을 보이는 신호다.
이 신호는 LLM 사용 여부와 무관하게 읽을 수 있어서 모델이 바뀌어도 낡지 않는다.
팀에서 쓴다면 PR 템플릿에 “무엇을, 왜”를 첫 단락으로 쓰게 하고
그 단락을 사람이 쓰는지 확인하는 것으로 시작할 수 있다.
HN의 surround가 팀에서 LLM이 쓴 커밋 메시지를 허용할지 논쟁 중이라고
하자, uluyol은 손으로 쓴 설명 200개의 규칙을 LLM에
가르쳐 쓸 만한 결과를 얻었다고 했다.[^uluyol]
surround는 그것이 Go가 금지하는 이유, 즉 쓰면서
이해하게 되는 효과를 건너뛴다고 답했다.[^surround]
설명을 누가 썼는지보다 쓰는 과정에서 이해가 일어났는지가 기준이라는 말이다.

### 다음 단계의 장치는 평판이다

집행 문제에 대한 응답들은 한 방향으로 모인다.
theptip은 기존 기여자의 보증, 알려진 쉬운 이슈에만 CL 허용,
프로젝트가 원하는 실험을 도우며 쌓는 점수 같은 평판 장치가 필요하다고
보았고,[^theptip] softwaredoug은 예전에는 패치를 보내기 전에
관계부터 쌓았다는 점을 상기시켰다.[^softwaredoug-reply]
bakkot은 jsdom이 AI 보조 PR에 “jsdom에 실제로 의존하는 사람의 프로젝트에서
나온 것이고 그 사람이 직접 제출할 것”이라는 조건을 단 사례를 들었다.[^bakkot]
Go는 AGENTS.md와 자기 증명을 검토 중이라고만 밝혔고 평판 장치는 언급하지 않았다.
이름과 이력이 걸리는 장치가 정책이 비는 자리를 메우게 될지가 관전 지점이다.
rhubarbtree는 평판이 해법이라고 했지만[^rhubarbtree]
16bitvoid는 좋은 기여자도 시간이 지나면 해이해진다고
지적했으므로,[^16bitvoid] 평판은 부여에서 끝나지 않고 계속 재평가되어야 한다.

### 두 갈래의 소프트웨어 공학

softwaredoug은 기반 오픈소스 인프라는 검토를 늘리고 AI에 회의적인 쪽으로,
사용자 대면 앱은 코드를 보지 않는 쪽으로 갈라지는 것이 보인다고 했고
이것이 서로 다른 직업이 될지 물었다.[^softwaredoug-split]
raincole은 소수의 면허 프로그래머가 핵심 인프라를 맡는 모습을
예상했으나,[^raincole] gucci-on-fleek은 핵심 인프라를 무보수 자원봉사자가
유지하는 현실과 맞지 않는다고 반박했다.[^gucci-on-fleek]
Go 글의 구분은 이미 이 갈라짐을 인정한다.
어느 쪽에 속하는지는 코드의 형태가
아니라 버그가 났을 때 누가 피해를 입는가로 정해진다.
자기 프로젝트가 어느 쪽인지 정하는 일이 정책을 쓰기 전의 첫 결정이며,
이 결정이 없으면 “LLM 허용”과 “LLM 금지” 사이의
논쟁은 같은 말을 서로 다른 소프트웨어에 하는 일이 된다.

---

[^ubernostrum]: <https://lobste.rs/s/3dxee8/go_contributions_llm_era#c_2hlrcn>

[^lantry-blackbox]: <https://news.ycombinator.com/item?id=50908471>

[^rpdillon]: <https://news.ycombinator.com/item?id=50909673>

[^mpd]: <https://news.ycombinator.com/item?id=50908766>

[^bcantrill]: <https://lobste.rs/s/3dxee8/go_contributions_llm_era#c_poawgm>

[^seafoamteal]: <https://lobste.rs/s/3dxee8/go_contributions_llm_era#c_its2jx>

[^ahelwer]: <https://lobste.rs/s/3dxee8/go_contributions_llm_era#c_mpr2qi>

[^cpeterso]: <https://news.ycombinator.com/item?id=50910940>

[^chemodax]: <https://news.ycombinator.com/item?id=50912060>

[^6thbit]: <https://news.ycombinator.com/item?id=50912574>

[^koolba]: <https://news.ycombinator.com/item?id=50913341>

[^bediger4000]: <https://lobste.rs/s/3dxee8/go_contributions_llm_era#c_gnuyno>

[^calvin]: <https://lobste.rs/s/3dxee8/go_contributions_llm_era#c_74tdji>

[^kevincox]: <https://lobste.rs/s/3dxee8/go_contributions_llm_era#c_hkfwvb>

[^athas]: <https://lobste.rs/s/3dxee8/go_contributions_llm_era#c_iaiwcx>

[^flowerthoughts]: <https://news.ycombinator.com/item?id=50908124>

[^lantry]: <https://news.ycombinator.com/item?id=50908262>

[^theptip]: <https://news.ycombinator.com/item?id=50909916>

[^softwaredoug-shame]: <https://news.ycombinator.com/item?id=50909984>

[^theptip-reply]: <https://news.ycombinator.com/item?id=50910897>

[^arccy]: <https://news.ycombinator.com/item?id=50910455>

[^davepagurek]: <https://lobste.rs/s/3dxee8/go_contributions_llm_era#c_o1gew6>

[^dudeinhawaii]: <https://news.ycombinator.com/item?id=50909374>

[^kccqzy]: <https://news.ycombinator.com/item?id=50909456>

[^sheepscreek]: <https://news.ycombinator.com/item?id=50910775>

[^thwarted]: <https://news.ycombinator.com/item?id=50911747>

[^skybrian]: <https://news.ycombinator.com/item?id=50911066>

[^rbehrends]: <https://news.ycombinator.com/item?id=50912517>

[^ricardobeat]: <https://news.ycombinator.com/item?id=50911775>

[^uluyol]: <https://news.ycombinator.com/item?id=50913600>

[^surround]: <https://news.ycombinator.com/item?id=50914612>

[^softwaredoug-reply]: <https://news.ycombinator.com/item?id=50911782>

[^bakkot]: <https://lobste.rs/s/3dxee8/go_contributions_llm_era#c_0ojx41>

[^16bitvoid]: <https://news.ycombinator.com/item?id=50913815>

[^theptip-sybil]: <https://news.ycombinator.com/item?id=50910887>

[^rhubarbtree]: <https://news.ycombinator.com/item?id=50911088>

[^softwaredoug-split]: <https://news.ycombinator.com/item?id=50909647>

[^raincole]: <https://news.ycombinator.com/item?id=50913402>

[^gucci-on-fleek]: <https://news.ycombinator.com/item?id=50914546>
