# DeepSeek Coder

<https://deepseekcoder.github.io/>

HN 토론: <https://news.ycombinator.com/item?id=39209814> (208점, 61개 댓글)

## 소개

DeepSeek AI가 공개한 코드 언어 모델 시리즈의 프로젝트 페이지다.
페이지 제목은 “DeepSeek Coder: Let the Code Write Itself”이고
개별 저자는 적혀 있지 않다.
모델을 처음부터 새로 학습했다고
밝히며, 학습 데이터는 코드 87%와 영어·중국어 자연어 13%다.
각 모델은 2조 토큰으로 사전 학습했고
80개가 넘는 프로그래밍 언어를 다룬다고 적는다.

페이지는 오픈소스이며 연구와 상업 용도로 무료라고 알린다.
대화 체험 주소와 기술 보고서와 GitHub 저장소와
Hugging Face 가중치와 Discord와 문의 메일로 가는 링크가 걸려 있다.

## 모델 구성

페이지의 하이라이트는 1.3B, 5.7B, 6.7B, 33B 네 가지 크기를 든다.
초록에서는 크기가 1B에서 33B까지라고 적어서 두 표기가 정확히 맞지는 않는다.

학습은 두 단계다.
먼저 저장소 수준의 코드를 16K 창으로 사전 학습하면서
빈칸 채우기 과제를 추가해 Base 모델을 만든다.
그다음 20억 토큰의 지시 데이터로 미세 조정해 Instruct 모델을 만든다.
16K 창은 프로젝트 단위의 코드 완성과
infilling(중간 채우기)을 위한 것이라고 설명한다.

## 성능 주장

페이지가 글로 적은 수치는 다음과 같다.

| 비교                                        | 결과                               |
| ------------------------------------------- | ---------------------------------- |
| Base-33B 대 CodeLlama-34B, HumanEval Python | 7.9% 앞섬                          |
| Base-33B 대 CodeLlama-34B, HumanEval 다국어 | 9.3% 앞섬                          |
| Base-33B 대 CodeLlama-34B, MBPP             | 10.8% 앞섬                         |
| Base-33B 대 CodeLlama-34B, DS-1000          | 5.9% 앞섬                          |
| Base-7B                                     | CodeLlama-34B와 비슷한 성능        |
| Instruct-33B 대 GPT-3.5-turbo               | HumanEval에서 앞서고 MBPP에서 비슷 |

그 밖의 HumanEval, MBPP, DS-1000, 수학 추론 결과는
이미지 차트로만 실려 있어 글에는 수치가 없다.

## 분석

### 코드 모델의 경쟁 기준이 CodeLlama였다

비교 상대가 거의 전부 CodeLlama와 GPT-3.5-turbo다.
공개 시점의 오픈 코드 모델 기준선이 Meta의 CodeLlama였고,
상용 기준선이 GPT-3.5였다는 뜻이다.
작은 모델이 큰 모델의 성능에 닿았다는 서술(7B가 34B에
맞먹는다)은 같은 계열을 비교하는 틀 안에서 성립한다.

### 저장소 수준 학습이 이 시리즈의 설계 선택이다

파일 하나가 아니라 저장소를 단위로 16K 창에 넣어 학습하고
빈칸 채우기를 더한 점이 페이지가 내세우는 방법이다.
Havoc은 7B 모델을 tabbyML과 함께 써 보고 새로운 큰 블록을
생성하기보다 아주 똑똑한 코드 자동 완성에 가깝다고 적었다.[^havoc]
sestinj는 1.3B 모델을 continue.dev의 자동 완성에 시험해 보니 인상적이었다고
전했고, 여러 과제(빈칸 채우기와 일반 완성)를 함께 학습하면
성능이 좋아진다는 서술에 주목했다.[^sestinj]

## 비평

### 벤치마크 수치만으로는 체감 품질을 알 수 없다

elwebmaster는 Mixtral이 CodeLlama보다 낫고
DeepSeek Coder는 그보다 못하다고 평가했다.
한 줄에 매우 긴 주석을 쓰는 이상한 모델이며
벤치마크와 달리 CodeLlama 수준에 못 미친다는 것이다.[^elwebmaster]
_boffin_은 33B Q8을 업무용 노트북에서 쓰고 있고 마음에 들지만,
섬세한 작업에는 여전히 GPT-4 API를 찾게 된다고 적었다.[^boffin]
chii는 Haxe로 턴제 게임을 만들어 달라고 했더니 대체로 맞는 코드를 냈지만
존재하지 않는 `haxe-tiled` 라이브러리를 지어냈다고 보고했다.[^chii]

### 비교 대상 설정에 대한 의문이 나왔다

hackerlight는 GPT-4와 비교할 때 기본 GPT-4를 썼는지,
코딩에 더 나은 GPT를 썼는지를 물었다.[^hackerlight]
이 페이지가 글로 적은 비교 대상은 GPT-3.5-turbo이고
GPT-4와의 직접 비교는 아니다.
byyoung3는 Code Llama 70B가 HumanEval에서 더 높다고 했고,
SparkyMcUnicorn은 evalplus 순위표에서 deepseek-coder 1.3B가
CodeLlama 70B보다도 높다고 맞섰다.[^byyoung3][^sparky]
같은 모델을 두고 어떤 벤치마크를 보느냐에 따라 순위가 뒤집힌다.

### 라이선스 표현이 두 겹이다

페이지는 연구와 상업 용도로 무료라고만 적는다.
sestinj는 상업 사용이 정말 허용되는지 불분명하다고 짚었다.[^sestinj]
DeepSeek 직원은 같은 스레드에서 연구와 제한 없는 상업 사용을
허용하는 관대한 라이선스이며 모델 출력에 대한 권리를
주장하지도 책임을 지지도 않는다고 답했다.[^deepseek-staff]
explorigin은 저장소는 MIT이지만 모델에는 별도의 모델 라이선스가 적용되고
그 라이선스에는 허용되지 않는 용도가 있다고 지적했다.[^explorigin]

### 후속 버전에서 컨텍스트 길이가 줄었다

_boffin_은 v1.5가 나왔는데
컨텍스트 길이가 약 16K에서 약 4K로 줄었다고 적었다.[^boffin]
16K 창을 내세우는 페이지의 설명과 달리 모델마다 실제 창이 다를 수 있으므로,
사용하려는 버전의 컨텍스트를 따로 확인해야 한다.

## 인사이트

### 오픈 모델의 성능 서열은 비교 기준과 용도에 따라 달라진다

같은 모델이 벤치마크 차트에서는 앞서고 실사용 후기에서는 뒤진다.
자동 완성에는 작은 모델이 충분하고,
복잡한 문제에는 GPT-4 같은 상용 모델이 필요하다는 보고가 함께 나왔다.
모델을 고를 때는 순위표 하나가 아니라 자신의
용도에서 몇 개 과제를 직접 돌려 보는 편이 확실하다.

### 모델 라이선스는 코드 라이선스와 따로 읽어야 한다

저장소가 MIT여도 모델 가중치에는 다른 라이선스가 붙을 수 있다.
상업 서비스에 넣을 계획이라면 프로젝트 페이지의 문구가
아니라 가중치와 함께 배포되는 라이선스 문서를 기준으로 삼아야 한다.

---

[^havoc]: <https://news.ycombinator.com/item?id=39211853>

[^sestinj]: <https://news.ycombinator.com/item?id=39211808>

[^elwebmaster]: <https://news.ycombinator.com/item?id=39211362>

[^boffin]: <https://news.ycombinator.com/item?id=39211055>

[^chii]: <https://news.ycombinator.com/item?id=39213120>

[^hackerlight]: <https://news.ycombinator.com/item?id=39210056>

[^byyoung3]: <https://news.ycombinator.com/item?id=39210894>

[^sparky]: <https://news.ycombinator.com/item?id=39211432>

[^deepseek-staff]: <https://news.ycombinator.com/item?id=39212716>

[^explorigin]: <https://news.ycombinator.com/item?id=39212361>
