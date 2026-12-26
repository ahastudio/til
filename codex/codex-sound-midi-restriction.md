# Codex의 MIDI 작곡 거부 현상

원문: [Models generate MIDI, music notation, or compose music at all without using the “sound” plugin](https://github.com/openai/codex/issues/70477)

HN 토론: <https://news.ycombinator.com/item?id=51042083> (514점, 231개 댓글)

## 요약

openai/codex 저장소에 2026년 12월 24일 jasonaicardi가 올린 버그 보고다.
OpenAI가 소리를 생성하는 Sound 플러그인을 붙인 뒤,
ChatGPT와 Codex가 MIDI, 악보, 코드로 직접 작곡하기를 거부한다는 내용이다.
보고자의 환경은 Codex CLI 0.179.0, Pro 100 구독, Astra 6.3 모델이다.
생성된 오디오는 편집할 수 있는 MIDI나 악보를 대신할 수 없으므로,
직접 작곡 기능을 되살리고 Sound를 꺼도 기존 기능이 남게 해 달라고 요청한다.
MIDI를 달라고 하면 거부하거나, WAV로 소리를 만든 뒤 채보하려 든다고 했다.

### Sound가 제공하는 범위

Sound는 글로 된 설명에서 효과음, 환경음, 기악, 음성을 만드는 기능이다.
발표문은 GPT-6.3 Astra가 화면을 보고 들으며 시각 신호에 소리를 맞추고
효과음부터 전체 음향까지 다듬을 때 특히 강력하다고 소개했다.[^sound]
유료 요금제의 웹과 데스크톱에서 기본으로 켜지고, API로는 제공되지 않는다.[^help]
ChatGPT에서는 Work에서 높은 추론 수준을 써야 하며
Instant에서는 쓸 수 없고, 사용량 한도가 있다.[^help]

도움말이 밝힌 제한은 다음과 같다.[^help]

- 창작물에 쓸 기악은 만들지만, 독립된 노래, 가사, 가창은 지원하지 않는다.
- 특정 음악가의 스타일로 만든 음악은 생성하지 않는다.
- 음성 복제를 지원하지 않는다.
- 올린 오디오를 편집하거나 참고 자료로 쓸 수 없다.

system card에 따르면 음악 학습 데이터는 외부 협력사를 통해 확보했고,
생성한 음원마다 귀에 들리지 않는 SynthID watermark가 들어간다.[^card]
watermark는 아주 짧거나 다른 소리와 섞인 음원에서는
탐지가 어려울 수 있다.[^card]

### 확인된 증상

보고자는 `config.toml`에서 Sound를 끄면 플러그인은 꺼지지만 작곡 금지는 남고,
Codex가 그 플러그인을 다시 설치하라고 안내한다고 덧붙였다.
sylvanova는 플러그인, 앱, 사용자 설정을 모두 끈 `codex exec`에서도
`gpt-6.3-astra`, `gpt-6.2-astra`, `gpt-6.2-sol`이 모두 거부했다고 적었다.
OedoSoldier는 데스크톱 앱에서 Sound를 연결한 뒤 끄면 MIDI 작성이
돌아온다고 해, 환경에 따라 결과가 달랐다.

umikado는 같은 날 Code Interpreter를 켠 OpenAI Playground에서
GPT-6.3 Astra가 현악 4중주를 여러 트랙의 MIDI로 내보냈다고 보고했다.
Zechariah0121도 API로 직접 부르면 MIDI가 만들어진다고 했다.

### 영향을 받은 작업

댓글의 사례는 곡을 완성된 음원으로 받는 일과 거리가 멀다.

| 작업                | 편집할 수 있는 음표가 필요한 이유                             |
| ------------------- | ------------------------------------------------------------- |
| DAW에서의 작곡      | 자신의 가상 악기로 연주하고 음표, 세기, 타이밍을 고친다       |
| 게임 음악           | 16MB처럼 용량이 제한된 게임에는 `.xm`, `.mod` 형식이 필요하다 |
| 적응형 음악 시스템  | 게임 안의 위치에 따라 음악을 실시간으로 바꾼다                |
| 악기와 시퀀서 개발  | 음표 이벤트를 넣어 자체 DSP를 회귀 시험한다                   |
| 가창 합성           | OpenUTAU 프로젝트의 음소, 타이밍, 음높이를 직접 정한다        |
| 생성 도구 benchmark | 시험 대상이 만들어야 할 음악을 Sound가 대신 만들면 안 된다    |

Midify 플러그인을 만드는 sherwyn33은 플러그인을 지정해 부탁해도
“bouncy chord pattern”처럼 창작이 섞이면 거부하고 MP3를 만든다고 적었다.
MIDI가 아닌 NumPy와 FFmpeg로 소리를 합성하던 작업이 거부된 사례도 올라왔다.

### 의도 여부와 복구

처음에는 회귀 버그라는 추측과 의도한 정책이라는 주장이 함께 나왔다.
HN의 peri-cl은 OpenAI 직원이 Twitter에서 의도한 것이냐는
질문에 그렇다고 답한 글을 옮겼다.[^pericl]
Tiberium은 다른 직원이 연휴에도 고치는 중이라고 답한 글을 소개했다.[^tiberium]

12월 25일에는 umikado가 Sound를 켠 ChatGPT에서 직접 MIDI 작곡이 다시 되고,
Sound의 `SKILL.md`에서 작곡 금지 문구가 사라진 것으로 보인다고 적었다.
kyefox와 ilya-ssh도 다시 동작한다고 확인했다.
OpenAI 직원이 아닌 커뮤니티 운영자 VeitB도
MIDI 생성에 성공했다며 복구를 알렸다.[^sound]
VeitB는 그 전에 Sound를 끄는 우회책으로 데스크톱 앱의 Plugins,
CLI의 `/plugins`, 관리형 workspace의 설정을 안내했다.[^sound]
다만 livingledgergames는 플러그인을 꺼도 문제가 풀리지 않았다고 답했다.[^sound]
12월 26일 기준 이슈는 열린 상태다.

## 분석

### 도구 선택 지시가 금지가 된 과정

OpenAI 커뮤니티에 옮겨진 지시문은 직접 작곡하지 말라고 하며
표기법, MIDI, 코드 합성을 하나하나 든다.
우회책으로도 하지 말라는 말까지 붙어 있다.[^astra]
새 도구를 먼저 쓰라는 안내라면 사용자가
형식을 지정했을 때 물러설 여지가 있어야 한다.
이 문구에는 그 여지가 없고, 기존 음원을 편집하는 것만 예외로 남는다.
merrkry가 도구의 선호가 행동의 제한으로 바뀌었다고 말한 까닭이다.

Sound를 꺼도 거부가 이어진 보고는 지시가 플러그인 바깥에도
있었거나 이전 대화의 지시가 남았을 가능성을 보여 준다.
millxing은 같은 문구가 system prompt에도 있다고 주장했다.[^astra]
OedoSoldier는 끈 플러그인의 지시가 활성 상태로 남는
경로를 점검해 달라고 요청했다.
어느 쪽이든 사용자가 설정을 꺼서 되돌릴 수 없었다면,
설정은 기능의 범위를 말해 주지 못한다.

### 저작권이라는 설명

여러 사람이 음반 업계와의 분쟁을 막기 위한 조치라고 추측했다.
Sofahamster는 서버에서 만든 음원은 watermark를 넣거나 저작권 자료와
대조할 수 있지만, MIDI를 직접 쓰면 그것이 거의 불가능하다고 설명했다.
HN의 hendrikmans는 새 모델이 정식 허가를 받은 자료로
학습되었으니 이 제한이 계약 조건이었을 것이라고 단정했다.[^hendrikmans]

Sound에 SynthID watermark가 들어가고 음악 데이터를
협력사에서 받았다는 점은 두 추측의 전제와 맞는다.
그러나 system card는 직접 작곡을 막은 일이나 그 계약 조건을 말하지 않는다.
이 설명은 음악만 제한한 이유를 잘 맞추지만 근거는 추측이다.
이슈 스레드에는 OpenAI가 이유를 밝힌 글이 없다.
API에서는 MIDI가 만들어졌다는 보고도 모델의
능력이나 전사 차원의 정책보다 제품에 붙은 지시를 가리킨다.

## 비평

### 버그 보고의 빈 곳

원문은 짧고 재현 절차가 대화 식별자 하나뿐이며,
진단 보고서와 플랫폼 칸은 비어 있다.
무게를 더한 것은 댓글이다.
Weichwolf는 세 단계의 재현 절차를 적었고, sylvanova는 설정을 걷어 낸 시험 조건을
밝혔으며, OedoSoldier는 Sound 1.0.24의 지시 파일 행 번호를 들었다.

다만 댓글은 영향을 받은 사람이 모인 자리여서,
얼마나 많은 사용자가 이 작업을 하는지는 알 수 없다.
거부의 정도도 고르지 않아, HN에서는 Codex TUI로는 모든 작곡이
전처럼 된다는 사람도 있었다.[^embedding]

### 다른 해석의 여지

mlyle은 Sound를 써야 할 때 코드를 짜는 일을 막으려던 지시가
지나치게 강해진 것으로 보며 악의가 아닌 회귀라고 판단했다.[^mlyle]
하루 만에 문구가 사라졌다는 보고는 이 해석과 맞는다.
직원의 “Yes”라는 답은 반대쪽 근거지만,
짧은 답 하나로 회사의 결정 과정까지 알 수는 없다.
caxap이 옮긴 AI 상담원의 답장도 의도된 변경이라고
했으나, 자동 응대의 말이다.[^caxap]

확실하게 남는 것은 기능이 예고 없이 사라졌고,
사용자가 그 까닭을 공식 창구에서 듣지 못했다는 점이다.

## 인사이트

### 새 도구가 옛 기능을 덮는 배포

능력을 더하는 배포가 기존 능력을 지울 수 있다.
모델은 그대로여도 도구에 딸린 지시문이 바뀌면 어제의 작업이 오늘 거부된다.
API 버전을 고정해도 구독 제품의 지시문은 고정되지 않는다.
이 제품에 작업 흐름을 올린 사람은 자주 쓰는 요청 몇 개를 정해 두고,
배포 뒤에 그대로 통과하는지 확인할 필요가 있다.
결과물을 만드는 코드와 MIDI 파일을 자신의 저장소에 남겨 두면,
모델이 거절해도 작업이 멈추지 않는다.

### 결과물의 형식도 요구 사항

Sound가 좋은 음악을 만들어도 음표를 고쳐야 하는 사람에게는 답이 아니다.
이미지를 생성할 수 있다고 SVG 작성을 막지 않는다는 비유를 여러 댓글이 들었다.
도구를 새로 붙이는 쪽에서는 “무엇을 만드는가”보다 “사용자가
다음에 무엇을 고치는가”로 적용 범위를 나누는 편이 낫다.
완성 음원을 원하면 Sound를 쓰고, MIDI나 코드라고
말하면 직접 쓰게 두는 규칙이면 두 요구가 부딪히지 않는다.

---

[^pericl]: <https://news.ycombinator.com/item?id=51042390>

[^tiberium]: <https://news.ycombinator.com/item?id=51043037>

[^sound]: OpenAI Developer Community, [Sound generation in ChatGPT and Codex](https://community.openai.com/t/1447015), 2026-12-24

[^help]: OpenAI Help Center, [Generating sound in ChatGPT and Codex](https://help.openai.com/en/articles/20001764-generating-sound-in-chatgpt-and-codex)

[^card]: OpenAI, [Sound System Card](https://deploymentsafety.openai.com/sound)

[^astra]: OpenAI Developer Community, [Astra 6.3 deliberately blocking MIDI composition?](https://community.openai.com/t/1447063), 2026-12-24

[^hendrikmans]: <https://news.ycombinator.com/item?id=51043562>

[^embedding]: <https://news.ycombinator.com/item?id=51043359>

[^mlyle]: <https://news.ycombinator.com/item?id=51042383>

[^caxap]: <https://news.ycombinator.com/item?id=51044118>
