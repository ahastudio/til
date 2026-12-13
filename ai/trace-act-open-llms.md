# TRACE Act 오픈 LLM 규제 논쟁

원문: [Anthropic CEO Dario Amodei wants to destroy open LLMs through the TRACE Act.](https://impidev.substack.com/p/anthropic-ceo-dario-amodei-wants)

HN 토론: <https://news.ycombinator.com/item?id=50852005> (1884점, 911개 댓글)

GN 토론: <https://news.hada.io/topic?id=38812>

## 요약

Artem이 2026년 12월 11일에 쓴 이 글은
TRACE Act를 오픈 모델 생태계에 대한 규제로 읽는다.
그리고 법안을 발의한 두 의원과 Anthropic 사이의
금전적·정책적 접점을 공개 기록에서 모아 보여 준다.
Josh Gottheimer(민주당, 뉴저지)와 John Moolenaar(공화당,
미시간) 의원은 12월 9일에 법안을 발표했다.
의원실 보도자료는 중국 정부와 연결된 해커의 AI 도구 사용에 대한 대응이라고
설명하며, Hugging Face와 GitHub 같은 플랫폼이 외국 적대국이
개발한 모델·에이전트·해킹 도구를 올리거나 내려받는
사용자를 등록해야 한다고 적는다.[^release]

글이 읽는 법안의 범위는 넓다.
법안은 미국 법전의 foreign entity of concern 정의를 가져오는데,
이 정의는 중국처럼 지정된 국가의 관할 아래 있는 외국 기관을 포함한다.
글에 따르면 이 기준은 해킹 조직으로
지목되지 않은 민간 상업 개발사에도 닿을 수 있다.
공개된 초안에서 foundation model은 상무부가 정하는 파라미터 임계값이나 지정으로
대상이 되며, 해킹 목적이나 범죄 사용은 요건이 아니다.
파생 모델에는 fine-tuning, distillation, 모델 병합,
quantization 결과물이 명시적으로 들어간다.
글은 중국 모델을 GGUF로 quantization하거나 해외에서
fine-tuning해도 이 연결이 끊기지 않는다고 설명한다.

글은 이 범위가 가진 무게를 Hugging Face의 보고서 두 건으로 설명한다.
11월 30일 보고서는 가장 많은 호응을 얻은 오픈 모델의 다수가 중국 연구소의 것이고
Qwen의 파생 모델이 18만 개를 넘는다고 한다.
여름 보고서는 Qwen의 GGUF 월간 다운로드가 3,960만 건으로
Gemma의 2,080만 건, Llama의 750만 건보다 많다고 기록한다.

접점의 첫째는 개인 기부다.
글은 연방선거관리위원회(FEC) 제출 자료에서
Anthropic을 고용주로 적은 기부자의 내역을 모았다.
Gottheimer 선거 캠페인위원회에는 2명이 합계 14,000달러, Moolenaar 위원회에는
6명이 합계 31,750달러를 냈고, 2025~2026년 선거 주기의 합계는 45,750달러다.
글은 이 집계가 두 주 캠페인위원회에 낸 개인 기부만 센 것이라고 밝힌다.

둘째는 Public First Action이다.
Anthropic은 2026년 2월 12일에 이 501(c)(4) 정책 옹호
단체(advocacy organization)에 2천만 달러를 냈다고 발표했고,
7월 21일에 2천만 달러를 더해 총 4천만 달러가 되었다.
글은 ABC News 보도를 인용해 이 단체가
Gottheimer 의원에게 감사하는 광고를 집행했다고 적는다.
또 7월 17일에 이 단체가 1,500만 달러 규모의 Conservative Consensus Project를
발표하며 Moolenaar 의원을 기록을 부각할 의원으로 지명했다고 전한다.
Anthropic의 7월 발표는 이 기부금이 공교육과 정책 활동에만 쓰이며
연방·주·지방 선거의 후보 당선에 영향을 주는 데 쓸 수 없다고 밝힌다.[^anthropic]
글도 이 내용을 그대로 적는다.

셋째는 정책 접점이다.
2025년 6월 25일에 Anthropic 공동 창업자 Jack Clark이 Moolenaar 의원이
위원장인 하원 중국공산당 특별위원회에서 증언했고, 서면 증언은
“implement appropriate export restrictions on certain model weights”를 요청했다.
2026년 5월 18일에는 Gottheimer 의원이 Project Glasswing의
보안 발견 공유 제한을 Anthropic이 바꾼 데 대해 칭찬했고,
의원실은 이 변경이 Amodei CEO에게 보낸 서한 뒤에 나왔다고 밝혔다.

글의 결론은 세 가지 접점이 같은 두 의원에게 모인다는 것이다.
Qwen, DeepSeek, Kimi와 그 파생 모델에 마찰이 생기면 일부 이용자에게
호스팅형 독점 서비스가 더 매력적으로 보일 수 있고,
그것이 Anthropic 같은 제공사에 이익이 될 수 있다고 쓴다.
글은 두 의원이 TRACE의 협의 기록, 곧 법안 문구를 누가 제공했고
어떤 기업과 단체가 의견을 냈으며 등록 요건이 어떻게 만들어졌는지를 공개하고,
등록 제도와 막으려는 공격 사이의 증거 관계를 설명하라고 요구한다.

## 분석

### 글의 논증은 세 단계로 이어진다

글의 논증은 세 고리로 이루어진다.
법안의 범위가 중국 오픈 모델 일반에 닿는다는 것이 첫째 고리이고,
법안을 발의한 의원들과 Anthropic이 기부·후원·정책 의견으로 이어진다는 것이
둘째 고리이며, 범위가 넓어지면 독점 서비스가 이익을 본다는 것이 셋째 고리다.
각 고리의 증거 수준은 다르다.
첫째 고리는 법안 초안의 정의 조항을 읽은 결과이고, 둘째 고리는
FEC 서류와 공개 발표문 같은 기록이며, 셋째 고리는 이용자 행동에 대한 가정이다.

제목과 결론 사이에도 거리가 있다.
제목은 Anthropic CEO가 오픈 LLM을 파괴하려 한다고 단정하지만,
본문의 결론은 법안이 독점 제공사에 이익이 될 수 있다는
가능성과 협의 기록을 공개하라는 요구에 머문다.
본문이 실제로 입증하려는 것은 의도가 아니라 이해관계의 겹침이다.
HN에서 Aurornis는 TRACE Act를 계속 지켜본 입장에서 새로운 정보를 기대했지만,
Amodei가 글에 나오는 곳은 제목과 Gottheimer 의원의
서한을 다룬 짧은 대목뿐이라고 적었다.[^Aurornis]
같은 스레드에서 reasonableklout은 Amodei가 오픈 웨이트 모델이 위험하고
가드레일을 넣기 어렵다는 취지로 발언한 적은 있지만,
이 법안을 주도했다고 보기는 어렵다고 답했다.[^reasonableklout]

### 범위는 법 조문보다 상무부의 후속 결정이 정한다

글이 설명하는 구조에서 법안의 실제 범위는 두 가지 후속 결정에 달려 있다.
하나는 상무부가 foundation model에 적용할 파라미터 임계값이고,
다른 하나는 개별 모델이나 개발사에 대한 지정이다.
글도 정확한 적용 범위는 임계값과 지정이 정해져야 알 수 있다고 인정한다.

의원실 보도자료도 같은 공백을 보여 준다.
보도자료는 대상을 외국 적대국이 개발한 강력한 AI 모델,
에이전트, 해킹 도구라고 적지만 강력함의 기준을 정의하지 않고,
집행 기관이나 처벌도 적지 않는다.[^release]
Moolenaar 의원은 이 법을 미국 플랫폼이 AI 모델 배포에서 고객을 알도록
요구하는 법이라고 설명한다.[^release]
금융 분야의 KYC(know your customer)를 모델 배포 플랫폼으로 옮긴 구조인 셈이다.

### 접점의 종류마다 증거의 층이 다르다

글은 개인 기부, 단체 후원, 정책 증언을 한 흐름으로 묶지만
세 접점은 서로 다른 종류의 사실이다.
개인 기부는 개별 직원이 법정 한도 안에서 낸 돈이고,
Public First Action의 광고는 Anthropic이 아니라 별도 단체의 행위이며,
Clark의 증언은 의회 위원회에 공개적으로 제출된 의견이다.

세 가지가 합쳐져 한 방향을 가리키는지는 글이 보여 주는
기록만으로는 정해지지 않는다.
글의 서술은 “같은 의원들에게 모인다”는 관찰까지는 정확하다.
그 관찰이 법안의 내용에 영향을 주었다는
주장으로 넘어가려면 다른 종류의 증거가 필요하다.

## 비평

### 접점은 보이지만 법안 문구에 영향을 준 증거는 없다

글이 제시하는 사실은 접점의 존재다.
영향이 있었다는 주장을 받치는 기록, 예컨대 법안 문구가
Anthropic의 의견과 일치한다는 비교나 제출된 서면 의견은 글에 없다.
글이 협의 기록 공개를 요구하는 것은 이 증거가 아직 없다는 점을 스스로 보여 준다.

비교 기준도 없다.
글은 Anthropic을 고용주로 적은 기부자만 집계하므로,
같은 두 의원에게 다른 기업이나 산업의 직원이 낸 기부가 어느 정도인지 알 수 없다.
기부자 8명, 합계 45,750달러가 이 의원들의
전체 모금 가운데 어떤 비중인지도 글에 나오지 않는다.
접점이 두드러지는지는 기준이 있어야 판단할 수 있다.
HN에서 tmyrden은 개인 기부 45,750달러를 조 단위 달러 규모가 될 수 있는
산업을 조종하려는 정교한 음모의 증거로 내놓는 것이 우습다고 적었다.[^tmyrden]
hackyhacky는 그것이 워싱턴에서 로비가 작동하는 방식이며
합법이어서 공개적으로 이루어질 뿐이라고 반박했다.[^hackyhacky]
같은 금액을 두고 해석이 이렇게 갈린다는 점이,
기준 없이 금액만 제시하는 방식의 한계를 보여 준다.

### 방향이 다른 정책을 같은 이해관계로 묶는다

Clark의 증언이 요청한 것은 특정 모델 가중치의 수출 제한,
곧 미국의 모델이 밖으로 나가는 방향의 통제다.
TRACE Act는 외국이 개발한 모델이 미국 플랫폼에서
유통되는 방향을 등록 의무로 관리한다.
두 정책은 모두 중국을 겨냥하지만 규제 대상과 방향이 다르고, 앞의 정책을
지지한 것을 뒤의 정책을 원했다는 근거로 쓰려면 둘의 연결을 따로 보여야 한다.

Public First Action 기부에 대해서도 같은 문제가 있다.
Anthropic의 발표는 기부금이 선거 후보 당선에
영향을 주는 데 쓸 수 없다고 명시하고, 글은 이 문장을
그대로 인용하면서도 그 내용에 대한 반증은 제시하지 않는다.
단체가 광고로 의원을 칭찬한 것이 사실이라는 점과, 그 광고가
기부자의 정책 이익과 연결된다는 점 사이에는 검증되지 않은 단계가 있다.

### 수혜 가설은 이용자 행동 가정에 기댄다

글은 중국 모델에 마찰이 생기면 호스팅형 독점
서비스가 더 매력적으로 보일 수 있다고 쓴다.
그러나 중국 오픈 모델을 쓰던 이용자가 옮겨 갈 곳은 Anthropic 하나가 아니다.
글이 비교 수치로 든 Gemma와 Llama 같은 다른 오픈 모델이
있고, 다른 호스팅 제공사도 있다.
수혜가 Anthropic에 특정된다는 근거는 글에 없다.
HN에서 glimshe는 오픈 LLM 일반과 외국 오픈 LLM을
구분해야 한다고 적었다.[^glimshe]
Amazon, Meta, NVIDIA 같은 미국 대기업은 KYC 법으로 규제되더라도
국내 오픈 웨이트 LLM을 유지할 경제적 이유가 있다는 것이다.[^glimshe]
vessenes는 상원 실무 그룹에 브리핑했다며,
참석한 보좌관들이 이 법안에 부정적이었고 워싱턴에는 경쟁상의
이유로 오픈 모델을 원하는 자금력 있는 세력도 많다고 전했다.[^vessenes]
다만 같은 댓글은 민주당 쪽에서 Amodei를 자기 편으로 보는
분위기가 Anthropic에 힘이 되고 있다고도 덧붙였다.[^vessenes]

또 글이 쓰는 지표는 다운로드 건수다.
Qwen의 GGUF 월간 다운로드 3,960만 건은 이용자의 수가 아니며,
한 사람이 여러 번 내려받는 경우가 포함된다.
다운로드 수가 보여 주는 것은 이 모델군의 인기이고,
규제가 일으킬 이용자 이동의 크기는 아니다.

## 인사이트

### 내려받기가 계정에 묶이는 행위가 된다

보도자료가 말하는 등록 의무는 내려받는
사람의 신원을 플랫폼이 알아야 한다는 뜻이다.
지금은 로그인 없이 받을 수 있는
파일이 많은 오픈 모델 유통에서 이 요건은 구조를 바꾼다.
플랫폼은 신원 확인 주체가 되고, 사용자 신원과 내려받은
모델의 목록이라는 새로운 종류의 기록을 보관하게 된다.

이 기록은 로컬에서 모델을 돌리려는 사람들에게 민감한 정보다.
한 사람이 어떤 모델을 받았는지가 수사 목적으로 모이면,
로컬 실행이 주는 사생활 이점이 내려받는 순간에 약해진다.
법안이 막으려는 공격자의 수에 비해 이 제도가
닿는 일반 이용자의 수는 훨씬 클 가능성이 높다.

HN에서 pyronite는 이 법안이 내려받는 사람에게 이름, 국가, 소속,
인증된 이메일과 전화번호를 요구할 뿐 아무것도 금지하지 않으며,
요건을 지킨 사람의 접근을 거부할 권한도 주지 않는다고 읽었다.[^pyronite]
그래서 이것을 오픈 LLM의 파괴라고 부를 수 있느냐고 물었다.[^pyronite]
joquarky는 그 정보를 qBittorrent의 어디에 입력하느냐고 되물었다.[^joquarky]
insane_dreamer는 정부가 집에서 모델을 쓰는 개인에게 관심이 있는 것이 아니라,
오픈 소스 모델 위에 제품을 만들면 규정 위반이 될 수 있다고
기업이 걱정하게 만드는 것이 이런 규제의 목표라고 해석했다.[^insane_dreamer]

### 출처 기준 규제는 모델의 계보를 판정해야 한다

글이 짚은 대로 파생 모델이 포함되면,
플랫폼은 업로드된 모델이 어떤 기반 모델에서 나왔는지 판정해야 한다.
fine-tuning, 모델 병합, quantization을
거치면 파일에서 출처가 바로 드러나지 않는다.
계보를 알려 주는 정보는 보통 업로더가 적는 메타데이터에 의존하고,
의무를 피하려는 쪽은 그것을 적지 않을 수 있다.

그렇다면 이 제도에서 비용을 지는 쪽은 계보를 정직하게 표시하는 업로더가 된다.
출처를 밝힌 모델은 등록 대상이 되고
밝히지 않은 모델은 판정하기 어렵다는 역설이 생긴다.
법안이 정한 대상과 집행이 실제로 닿는 대상이 어긋나는 지점이다.

HN에서 skeledrew는 모델을 중국 서버에 올리면 되므로 전 세계 수준에서는
기술적으로 불가능하다고 적었다.[^skeledrew]
mmaunder는 수천 달러로 중국 모델을 fine-tuning하던 프로젝트가
Anthropic이나 OpenAI에 비용을 내거나 6~7자리 금액을
들여 기반 모델을 직접 만드는 선택으로 바뀐다고 적었다.[^mmaunder]

### 이해관계의 공개와 정책의 타당성은 따로 평가된다

글이 모은 기록은 법안을 읽을 때 알아 둘 이해관계를 알려 준다.
그러나 보도자료가 법안의 근거로 드는 사건, 곧 여름의 수도 시설 공격과
Google이 처음으로 완전 자율 end-to-end 사이버 공격이라고
부른 사례는 접점과 무관하게 평가해야 하는 별도의 논거다.[^release]
이해관계가 있다는 사실은 법안이 틀렸다는 근거가 되지 않으며,
법안이 옳다는 근거도 되지 않는다.

앞으로 판단을 바꿀 관찰은 두 가지다.
하나는 상무부의 임계값과 지정이 공개되어 실제로
어떤 모델이 대상이 되는지 드러나는 것이다.
다른 하나는 글이 요구한 협의 기록이 공개되어 Anthropic이나 Public
First Action의 제출 의견이 법안 문구와 어떻게 대응하는지 보이는 것이다.

---

[^release]: Gottheimer 의원실, [Gottheimer, Moolenaar Introduce Bipartisan Legislation to Stop Cybercriminals from Using Open Source AI Hacking Tools](https://gottheimer.house.gov/posts/release-gottheimer-moolenaar-introduce-bipartisan-legislation-to-stop-cybercriminals-from-using-open-source-ai-hacking-tools), 2026-12-09

[^anthropic]: Anthropic, [Anthropic is donating another $20 million to Public First Action](https://www.anthropic.com/news/donation-public-first-action), 2026-07-21

[^Aurornis]: <https://news.ycombinator.com/item?id=50853911>

[^reasonableklout]: <https://news.ycombinator.com/item?id=50858556>

[^tmyrden]: <https://news.ycombinator.com/item?id=50852281>

[^hackyhacky]: <https://news.ycombinator.com/item?id=50852310>

[^glimshe]: <https://news.ycombinator.com/item?id=50852276>

[^vessenes]: <https://news.ycombinator.com/item?id=50852789>

[^pyronite]: <https://news.ycombinator.com/item?id=50853627>

[^joquarky]: <https://news.ycombinator.com/item?id=50857700>

[^insane_dreamer]: <https://news.ycombinator.com/item?id=50855190>

[^skeledrew]: <https://news.ycombinator.com/item?id=50852526>

[^mmaunder]: <https://news.ycombinator.com/item?id=50853661>
