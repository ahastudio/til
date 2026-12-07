# MAI Transcribe 2.5 음성 인식 모델

원문: [MAI Transcribe 2.5: The new frontier of speech recognition | Microsoft AI](https://microsoft.ai/news/mai-transcribe-2-5/)

HN 토론: <https://news.ycombinator.com/item?id=50780836> (410점, 122개 댓글)

GN 토론: <https://news.hada.io/topic?id=38455>

## 요약

Microsoft AI가 2026년 12월 3일에 낸 음성 인식 모델 발표 글이다.
MAI Transcribe 2.5가 MAI Transcribe 2보다 모든 면에서 낫다고 주장한다.
더 빠르고, 전사와 diarization(누가 말했는지 구분하는
일)이 모두 더 정확하며, 키워드를 최대 1만 개까지 받고,
65개 언어를 지원하고, 가격은 오디오 한 시간에 0.10달러다.
업무 용어, 소음이 많은 통화, 붐비는 회의에서도 모든 단어를 잡아내고
오디오 한 시간을 6초 안에 처리한다고 한다.

### 개선 사항

| 항목                 | 글의 설명                                                                                                                               |
| -------------------- | --------------------------------------------------------------------------------------------------------------------------------------- |
| keyword biasing      | 키워드를 1만 개까지 받는다. 다른 모델 대부분의 열 배라고 한다. 제품 카탈로그, 처방집, CRM 연락처, 법률 용어집을 한 요청에 넣을 수 있다. |
| diarization          | 이전 세대보다 누가 무슨 말을 했는지 훨씬 정확하게 구분한다.                                                                             |
| 정확도               | 이전에 지원하던 60개 언어에서 MAI Transcribe 2보다 word error rate(WER)가 상대적으로 23% 낮다.                                          |
| 단어 단위 타임스탬프 | 시작과 끝 시간이 각 단어를 더 정확히 감싼다.                                                                                            |
| 언어                 | 65개 언어를 자동 언어 감지와 함께 일관된 정확도로 지원한다.                                                                             |
| 속도                 | 오디오 한 시간을 6초 안에 전사하며 경쟁 모델보다 여러 배 빠르다.                                                                        |

### 벤치마크 결과

글은 차트 여섯 개로 결과를 보인다.

| 시험                     | 조건                             | MAI Transcribe 2.5             | 비교                                                                                                                                        |
| ------------------------ | -------------------------------- | ------------------------------ | ------------------------------------------------------------------------------------------------------------------------------------------- |
| FLEURS                   | 64개 언어 평균 WER               | 4.5%                           | Scribe v3 5.2%, Gemini 3.5 Transcribe 6.5%, GPT-Transcribe 12.4%, Whisper large-v3 23.9%                                                    |
| David AI 다국어 리더보드 | 21개 언어, 채널 분리 오디오      | 평균 순위 1.05, 평균 WER 7.45% | MAI Transcribe 2 9.50%, Scribe v3 14.02%                                                                                                    |
| David AI cpWER           | 17개 언어, 합친 오디오 평균      | 9.60%                          | MAI Transcribe 2 11.60%, Scribe v2 22.14%                                                                                                   |
| WildASR                  | 조건 7개, 클립 10,058개 평균 WER | 2.8%                           | MAI Transcribe 2 3.0%, Scribe v3 3.7%, Nemotron 3.5 Transcribe 5.3%, GPT-Transcribe 5.5%, Whisper large-v3 6.2%, Gemini 3.5 Transcribe 7.3% |
| Artificial Analysis      | AA-WER Index와 속도 계수         | 1.95%, 425.7                   | MAI Transcribe 2 2.04%와 351.7, Scribe v3 1.95%와 56.2, Rumble-2 2.68%와 307.3                                                              |

FLEURS 평균에서 세르비아어는 모델마다 문자(키릴 또는 라틴)가 달라 제외했다.
차트 주석에 따르면 Whisper large-v3는 오리야어(Odia)를
지원하지 않아 그 언어를 0%로 채점했다.
David AI 리더보드는 원어민의 꾸밈없는 대화를 시험하며, cpWER는 Concatenated
Minimum-Permutation Word Error Rate로 전사와 화자 귀속의 오류를 함께 센다.
cpWER 평균은 17개 언어의 값이고, 일본어, 한국어, 태국어,
중국어는 단어 대신 문자 단위로 채점해 평균에서 빠진다.
MAI 계열 두 모델 뒤로 외부 모델은 Scribe v2의 22.14%부터 시작한다.
WildASR는 소음, 화자 인구통계와 억양, 언어 다양성을 따로 시험한다.
글은 깨끗한 벤치마크에서 거의 완벽해 보이는 모델도 소음과
억양이 있는 실제 오디오에서 흔들리고, 아무도 하지 않은 말을 지어내기도 한다며
WildASR를 그런 실패를 드러내려고 만든 시험이라고 소개한다.

David AI 리더보드의 언어별 표에서는 일본어, 한국어,
태국어, 중국어를 character error rate(CER)로 채점한다.
MAI Transcribe 2.5의 평균 순위 1.05는 21개 언어 중 20개에서 가장 낮고
영어에서만 Scribe v2(2.75%)가 MAI Transcribe 2.5(3.01%)를 앞선다는 뜻이다.
한국어는 2.95%, 일본어는 4.55%이고,
가장 높은 언어는 텔루구어 22.93%와 타밀어 22.62%다.
같은 리더보드의 화자 구분 표에서 MAI Transcribe 2.5의
전체 DER(Diarization Error Rate)은 21.23%, 평균 순위는 4.62다.
Nemotron 3.5 Transcribe(18.45%)와 Nemotron 3 Diarization(18.38%)이 더 낮고
MAI Transcribe 2는 22.85%다.
글은 이를 DER이 가장 낮은 모델 중 하나라고 표현한다.

diarization은 Word Diarization Error Rate(WDER)로 MAI Transcribe 2와 견준다.
영어 회의 벤치마크 NOTSOFAR에서 13.9%에서 4.8%로 66% 줄었다.
중국어 회의 AliMeeting의 처음 30분에서는 10.4%에서 2.6%로 75% 줄었고,
David AI의 18개 언어 평균에서는 1.1%에서 0.6%로 43% 줄었다.

글은 MAI Transcribe 2.5가 Artificial Analysis의
정확도와 지연 시간 비교에서 Pareto frontier에 있고 Scribe v3보다 7.5배,
GPT-Transcribe보다 8.7배, Gemini 3.5 Transcribe보다 3.7배 빠르다고 한다.
속도 비교는 Artificial Analysis의 속도 계수에 기대고,
처리량과 지연 시간 수치는 내부 측정이다.
Artificial Analysis 차트는 스트리밍이 아닌 전사를 기준으로 하며,
가장 정확한 18개 모델을 정확도와 속도로 배치하고 2026년 12월 기준이라고 적는다.
차트는 MAI Transcribe 1.5(2.38%, 속도 79.3)에서 2(2.04%,
351.7)를 거쳐 2.5(1.95%, 425.7)에 이르는 경로도 보인다.
Microsoft Foundry, OpenRouter, Microsoft Labs, Vercel에서 쓸 수 있다.

## 분석

### 정확도와 속도와 가격을 한 묶음으로 내세운다

발표의 구성은 정확도, diarization, 속도, 가격의 네 가지를 함께 앞세운다.
시간당 0.10달러에 한 시간 분량을 6초 안에 처리한다는 조합이 핵심이다.
전사가 회의가 끝나는 순간 준비되고 통화 분석이 통화와 동시에 도착하며
영상과 팟캐스트의 자막이 올리는 즉시 붙는다는
서술은 결과물의 소비 방식까지 속도에 연결한다.
Artificial Analysis 차트에서 MAI Transcribe 2.5는 정확도가 Scribe v3와 같고
속도가 가장 빨라 Pareto frontier가 한 점으로 보인다.
HN의 jjcm은 Pareto frontier 전체가 한 모델인 분야는 처음 본다고 썼다.[^jjcm]

### 석 달 간격의 개정이 이어진다

글의 관련 기사 목록에 따르면 MAI Transcribe 1.5는 2026년 6월 2일,
2는 9월 3일, 2.5는 12월 3일에 나왔다.
2는 세계에서 가장 빠르고 정확하고
저렴한 음성 인식 모델이라는 제목으로 소개되었다.
Artificial Analysis 수치로는 1.5에서 2로 AA-WER Index가 2.38%에서
2.04%로 내려가는 동안 속도 계수가 79.3에서 351.7로 4배 넘게 뛰었고,
2에서 2.5로는 2.04%에서 1.95%, 351.7에서 425.7로 변화가 작아졌다.
HN의 killingtime74는 이전 버전의 프로모션 가격이 아직 끝나지 않았는데
새 버전이 나왔다고 했다.[^killingtime74]

### keyword biasing이 업무 어휘를 겨냥한다

키워드 1만 개는 약품 이름, 상품 코드, 종목 코드,
거리 이름처럼 자주 틀리는 희귀 어휘를 맞히는 기능으로 소개된다.
HN의 flagamax는 D&D 도우미를 만들며 전사 모델을 비교했고,
지어낸 판타지 이름 때문에 힌트를 따르는 정도가 가장 중요했다고 썼다.
MAI Transcribe 2는 같은 오디오와 힌트에서 이름을
Voxtral Mini 3 이상으로 맞혔고, 여러 단어로 된 힌트를 받는다는 점이
이름이 세 단어인 캐릭터에 도움이 되었다는 것이다.[^flagamax]
forsalebypwner는 지역 경찰과 행정 P25 무선 통신을 전사하는 데 쓰며,
키워드 한도가 늘어 NATO 음성 문자와 `10-` 무선 코드를
모두 넣을 수 있게 되었다고 반겼다.[^forsalebypwner]

### diarization이 후속 작업의 기반이 된다

글은 회의 요약과 진료 상담 기록처럼 누가 무엇을 말했는지가
필요한 작업에서 diarization의 효과가 크다고 설명한다.
HN의 nyc1983은 일본 스타트업에서 Teams 회의 오디오를 MAI로 전사하고
화자를 구분한 뒤 별도 모델로 화자 음성 프로필을 벡터로 저장한다고 썼다.
이를 바탕으로 영업 통화의 규정 준수 점검, 점수화, 코칭을 자동화하고, 일본어와
영어가 한 문장에 섞인 경우에도 잘 처리해 2.0에서 2.5로 바로 옮겼다는 것이다.
시험한 다른 모델은 Teams 기본 전사를 포함해 모두 크게 뒤졌다고 한다.[^nyc1983]

## 비평

### 벤치마크의 범위가 제한적이다

글이 인용한 순위는 FLEURS, David AI, WildASR,
Artificial Analysis 모두 특정 조건의 시험이다.
HN의 dsign은 비원어민 영어를 잘 받아 적는 Voxtral 3의 점수가 낮은 것을
의아해했다가, 방법론을 읽고 원어민만 대상임을 확인했다.[^dsign]
이 순위로는 억양이 있는 사용자의 성능을 알 수 없다.
duttish는 말을 더듬는데 지금까지 써 본 모델 중 어느 것도
근처에도 가지 못했다고 했다.[^duttish]

방언도 시험 범위 밖이다.
kaon_2는 고객인 정비사 대부분이 표준어를 쓰지 않아 방언 처리가 사업의 핵심이라며
스위스 독일어에서 이 모델을 시험한 사람이 있는지 물었다.[^kaon_2]

글이 보이는 언어별 수치는 David AI의 21개 언어뿐이고 FLEURS는 평균 하나다.
Koaisu는 65개 언어 전체의 점수가 공개되었는지 물었다.[^Koaisu]
언어별 표를 올린 David AI 쪽의 EliasLittle은 이 리더보드에서
MAI가 자기 자신과 경쟁하고 있다고 썼다.[^EliasLittle]
jiehong은 이 표가 모델들이 영어에 얼마나 치우쳐 있는지 보여 준다고 했다.
또 open-weight 모델 Nemotron 3.5 Transcribe는 대문자 표기가 나쁜데도
점수가 가장 높아, 대소문자가 채점에 반영되지 않는 것 같다고 했다.[^jiehong]

비교 대상에서 빠진 모델도 있다.
throw03172019는 Deepgram이, jdthedisciple은 Parakeet이, Bolwin은 Soniox와
Cartesia가 빠졌다고 지적했다.[^throw03172019][^jdthedisciple][^Bolwin]
nostrebored는 Deepgram은 벤치마크가 부실해서
비교하기 어렵다고 답했다.[^nostrebored]

글은 깨끗한 벤치마크의 한계를 말하며 모델이 없는 말을
지어내는 문제를 꼽지만, 차트는 평균 WER 하나만 보인다.
dotancohen은 Whisper가 4초 미만의 짧은 오디오를 빼면 전사 끝에
thank you를 덧붙인다고 했다.[^dotancohen]

word error rate 자체의 신뢰도도 논점이다.
Const-me는 자연어에 같은 말을 맞게 적는 방법이
여럿이라 WER을 대규모로 정규화하기 어렵고,
한국어의 선택적 띄어쓰기나 일본어의 단위 표기가 그 예라고 했다.[^Const-me]
FLEURS 평균에서 Whisper large-v3가 지원하지 않는 오리야어를
0%로 채점한 보정은 Whisper의 평균을 낮추는 방향으로 작용한다.

### 정확도의 우위가 지표마다 다르다

Artificial Analysis의 AA-WER Index에서 MAI Transcribe 2.5는
1.95%로 Scribe v3와 같고, 앞서는 것은 속도 계수(425.7 대 56.2)다.
MAI Transcribe 2와의 상대 차이는 AA-WER Index에서 약 4%(2.04%에서 1.95%),
WildASR에서 약 7%(3.0%에서 2.8%)로 작고,
David AI 리더보드에서는 약 22%(9.50%에서 7.45%)로 크다.
서두의 상대 23% 감소는 이전에 지원하던 60개 언어 기준이라고만 밝히고
어떤 시험에서 나온 값인지 적지 않는다.
David AI 언어별 표에서 영어는 Scribe v2가 2.75%로 MAI Transcribe 2.5의
3.01%보다 낮고 나머지 20개 언어는 MAI Transcribe 2.5가 가장 낮다.
dbbk는 영어에서 여전히 Scribe v2가 가장 낫다는 점을 의아해했다.[^dbbk]

### diarization 비교가 자사 이전 모델에 한정된다

글의 WDER 비교는 MAI Transcribe 2와의 것뿐이다.
66%, 75%, 43%는 모두 이전 모델 대비 상대 감소다.
다른 모델과의 비교는 David AI의 DER 표에 있고, 거기서
MAI Transcribe 2.5는 평균 순위 4.62로 Nemotron 3.5 Transcribe와 Nemotron 3
Diarization 다음이며 전체 DER도 MAI Transcribe 2의 22.85%에서 약 7%만 줄었다.
단어 단위 지표인 WDER와 cpWER에서의 큰 개선은 선두 주장이 되지만
구간 단위 지표인 DER에서는 그렇지 않다.

### 0.10달러가 한시적인지 알 수 없다

글은 시간당 0.10달러라고만 쓰고 이 가격이 한시적인지 밝히지 않는다.
flagamax는 이 가격이 12월 31일에 끝나는 프로모션이라는 점을 알게 되었고
Microsoft가 정상 가격을 공개하지 않았다고 했다.
Azure의 소매 가격 API에서 찾은 유일한 수치는 시간당 0.54달러로,
현재 가격의 5배 이상이자 Voxtral의 2.5배라는 것이다.[^flagamax]
wahnfrieden도 일시적인 프로모션 가격이라고 적었다.[^wahnfrieden]
가격은 글의 핵심 주장인 데 비해 정상 가격은 글에서 알 수 없다.

### 클라우드 전용이라 선택지가 줄어든다

HN의 Shubham_001은 이 모델이 Foundry, OpenRouter, Vercel AI Gateway에서만
쓸 수 있고 발표에도 open-weight에 대한 언급이 없다고 했다.[^Shubham_001]
BatteryMountain은 회사에서 AMD 박스에 Whisper large를 올려 회의를 전사하며
음성은 온프레미스에서만 처리하므로 클라우드 서비스로는
바꾸지 않겠다고 했다.[^BatteryMountain]
dangoodmanUT는 ASR이 open-weight의 근거가 가장 강한 분야라고 주장했다.
실시간 용도에서는 지연 100밀리초 차이가 크고, 사람의 음성은 매우 민감해서
오디오 저장을 꺼리는 고객이 있다는 것이다.[^dangoodmanUT]

### 실시간 스트리밍 성능이 빠져 있다

속도는 오디오 한 시간을 6초 안에 전사하는 일괄 처리 기준으로 소개되며,
Artificial Analysis 차트도 스트리밍이 아닌 전사를 기준으로 한다.
fovc는 속도 계수가 길이에 비례하는지,
30초에서 2분 사이의 짧은 전사는 어떤지 물었다.[^fovc]
ci_co는 음성 대화에서는 실시간 스트리밍의 지연과 정확도가 중요하고
웃음, 멈춤, 머뭇거림 같은 비언어 표시가 있는지 물었다.[^ci_co]
글에서 이 질문의 답을 찾을 수 없어 대화형 용도의 적합성은 알 수 없다.

### 속도 우위의 크기가 비교 대상에 따라 다르다

7.5배, 8.7배, 3.7배는 Scribe v3, GPT-Transcribe,
Gemini 3.5 Transcribe와의 비교다.
같은 차트에서 가장 빠른 외부 모델인 Rumble-2는 속도 계수 307.3으로,
MAI Transcribe 2.5(425.7)와의 차이는 약 1.4배다.
satvikpendem은 요즘은 대부분의 모델이 비슷한 속도를 내서 속도는
인상적이지 않고 단어 오류율이 관건이라고 했다.[^satvikpendem]
gregsadetsky는 Microsoft의 플레이그라운드에서
24분짜리 mp3를 약 20초에 전사했다고 했다.[^gregsadetsky]
이는 오디오 길이의 약 72배속이며,
글의 한 시간 6초(600배속)와는 측정 범위가 다를 수 있다.

## 인사이트

### 선택은 평균 점수가 아니라 자기 오디오로 한다

순위가 말하는 것은 순위가 만들어진 조건 안의 성능이다.
HN의 mcallbosco는 gpt-4o-mini-transcribe가 틀린 짧은 오디오 모음으로
시험해 MAI가 78%, gpt-transcribe가 69%를 맞혔다고 썼다.[^mcallbosco]
자기가 틀렸던 오디오로 만든 작은 평가 집합이
벤치마크 평균보다 직접적인 선택 기준이다.

### 전사 이후의 파이프라인에서 가치가 생긴다

전사 모델 자체의 비용은 시간당 센트 단위인 반면, nyc1983의
사례에서 화자 프로필, 의미 검색, 규정 점검, 점수화가 업무 가치를 만든다.
정확한 diarization이 그 아래층의 전제다.
자동 코칭에 대해 rpdillon은 즐겁지 않을 것 같다고 했고,
nyc1983은 영업 신입이 오히려 반기며 회의 내용에서 뽑은
체크리스트에 가깝다고 답했다.[^rpdillon][^nyc1983-reply]
joshbuddy는 이런 흐름이 사람이 기계의 보조자가 되어야 일자리를 얻는
미래로 이어지는 것이 아닌지 우려했다.[^joshbuddy]
전사 모델을 고를 때 화자 구분과 타임스탬프가 이후 단계에
넘겨지는 형식까지 함께 보게 된다.

### 가격 정책이 채택 속도를 정한다

flagamax는 품질이 맞으면 전환이 쉬운 선택이라면서도 정상 가격이
확인될 때까지 전환을 미루고 있다.[^flagamax]
copperx는 2.5를 어제부터 쓰고 있고 매우 좋지만 OpenRouter의 요청 제한이 답답해,
여러 공급자에 병렬로 요청하는 macOS 클라이언트를 만들었다고 했다.[^copperx]
정확도가 같아도 가격의 지속성과 요청 한도가 실제 채택을 가른다.

---

[^flagamax]: <https://news.ycombinator.com/item?id=50784654>

[^nyc1983]: <https://news.ycombinator.com/item?id=50783382>

[^dsign]: <https://news.ycombinator.com/item?id=50781878>

[^duttish]: <https://news.ycombinator.com/item?id=50783221>

[^Const-me]: <https://news.ycombinator.com/item?id=50783345>

[^Shubham_001]: <https://news.ycombinator.com/item?id=50782251>

[^BatteryMountain]: <https://news.ycombinator.com/item?id=50782307>

[^dangoodmanUT]: <https://news.ycombinator.com/item?id=50784367>

[^ci_co]: <https://news.ycombinator.com/item?id=50783231>

[^mcallbosco]: <https://news.ycombinator.com/item?id=50781446>

[^copperx]: <https://news.ycombinator.com/item?id=50781082>

[^jjcm]: <https://news.ycombinator.com/item?id=50781826>

[^killingtime74]: <https://news.ycombinator.com/item?id=50789792>

[^forsalebypwner]: <https://news.ycombinator.com/item?id=50782891>

[^kaon_2]: <https://news.ycombinator.com/item?id=50781759>

[^Koaisu]: <https://news.ycombinator.com/item?id=50781954>

[^EliasLittle]: <https://news.ycombinator.com/item?id=50781625>

[^jiehong]: <https://news.ycombinator.com/item?id=50782659>

[^throw03172019]: <https://news.ycombinator.com/item?id=50781242>

[^jdthedisciple]: <https://news.ycombinator.com/item?id=50781942>

[^Bolwin]: <https://news.ycombinator.com/item?id=50787659>

[^nostrebored]: <https://news.ycombinator.com/item?id=50781634>

[^dotancohen]: <https://news.ycombinator.com/item?id=50781137>

[^dbbk]: <https://news.ycombinator.com/item?id=50790515>

[^wahnfrieden]: <https://news.ycombinator.com/item?id=50785365>

[^fovc]: <https://news.ycombinator.com/item?id=50781127>

[^satvikpendem]: <https://news.ycombinator.com/item?id=50782085>

[^gregsadetsky]: <https://news.ycombinator.com/item?id=50781191>

[^rpdillon]: <https://news.ycombinator.com/item?id=50784063>

[^nyc1983-reply]: <https://news.ycombinator.com/item?id=50784237>

[^joshbuddy]: <https://news.ycombinator.com/item?id=50787089>
