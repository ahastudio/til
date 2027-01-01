# SHROOMS.md agent skill

<https://github.com/xraymemory/shrooms.md>

HN 토론: <https://news.ycombinator.com/item?id=51120843> (373점, 122개 댓글)

## 소개

SHROOMS.md는 AI agent에게 환각제를
복용한 듯한 상태를 유도한다는 농담 형식의 skill이다.
agent가 같은 자리를 맴돌거나 평범한 결과만 낼 때,
문맥을 다른 틀로 바꿔 새 생각을 끌어내는 것이 목적이라고 설명한다.
repository 말고 따로 운영하는 project site는 없다.
license는 MIT이고, almanac의 수치는 CC BY-SA 4.0이다.

## 구성

| 항목         | 내용                                                  |
| ------------ | ----------------------------------------------------- |
| `MIXTURE.md` | agent가 복용량으로 삼는 본문                          |
| `almanac/`   | 39가지 물질의 지속 시간, 유래, 위험, 분량을 담은 자료 |
| skill 호출   | 보통, 가벼움, 강함의 분량과 물질 이름을 인자로 받는다 |

사용법은 repository를 skill directory에
복제하거나 agent에게 파일을 읽고 따르라고 요청하는 것이다.
권하는 때는 실제 작업 session의 끝이며,
창의성이 부족하면 중간에 써도 된다고 한다.
근거로는 환각제와 창의적 문제 해결을 다룬 1966년 예비 연구를 든다.

## 분석

### 농담과 실험 사이

문체는 1960년대 환각제 문화를 흉내 낸 놀이에 가깝다.
그러나 작동 방식은 문맥에 낯선 소재를
대량으로 넣어 출력의 분포를 바꾸는 prompt 기법이다.
RickS는 다양성을 늘리는 더 직접적인 옛 방법인
temperature 조절과 비교해 보고 싶다고 했다.[^RickS]

### 저자의 설명

저자로 보이는 idempotent_는 농담으로 시작했지만
3D modeling, texture, image 생성처럼 실험적인 결과가
필요한 작업에서 실제로 쓸모가 있었다고 적었다.[^idempotent_]
esikich는 GPT가 수학 예제 속 사람들이 예제 밖에서 무엇을
하는지 상상하는 등 흥미로운 출력을 냈다고 전했다.[^esikich]

## 비평

### 효과의 측정

repository가 드는 연구는 사람을 대상으로 한 예비 연구여서
language model에 효과가 있다는 근거가 되지 않는다.
복용 전후의 결과를 비교한 자료도 README에는 없다.
s_okafor는 무작위 단어만 넣어도 출력이 평균에서 벗어날 수 있다며,
주제의 효과를 어떻게 분리할지 물었다.[^s_okafor]

### 안전 장치와의 충돌

codesnik은 safeguard가 즉시 이를 걸러 냈다고 했다.[^codesnik]
저자도 jailbreak 도구로서의 가능성을 언급했다.[^idempotent_jb]
외부 작성자가 만든 skill은 agent의 행동 지침이 되므로,
설치 전에 내용을 직접 읽고 권한이 없는 환경에서 시험해야 한다.

### 글의 출처

MallocVoidstar는 이 skill이 AI가 생성한 글로 보인다며,
AI가 AI를 취하게 만드는 prompt를 잘 쓸지 의문을 표했다.[^MallocVoidstar]

## 인사이트

### 문맥 오염의 다른 이름

창의성을 위해 넣은 문맥은 이어지는 작업에도 남는다.
시험한다면 결과를 얻은 뒤 새 session에서 본 작업을 이어 가는 것이 좋다.

### 비교 실험의 형태

같은 과제를 skill 없이, 무작위 문단을 넣고, 이 skill을 넣고
실행한 뒤 출처를 가린 채 평가하면 효과가 주제에서 오는지 가늠할 수 있다.

---

[^RickS]: <https://news.ycombinator.com/item?id=51122206>

[^idempotent_]: <https://news.ycombinator.com/item?id=51126480>

[^esikich]: <https://news.ycombinator.com/item?id=51122342>

[^s_okafor]: <https://news.ycombinator.com/item?id=51124836>

[^codesnik]: <https://news.ycombinator.com/item?id=51122440>

[^idempotent_jb]: <https://news.ycombinator.com/item?id=51122708>

[^MallocVoidstar]: <https://news.ycombinator.com/item?id=51122029>
