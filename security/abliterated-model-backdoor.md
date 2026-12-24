# 가중치를 고친 모델에는 백도어가 들어갈 수 있다는 실험은 abliteration이 아니라 에이전트 권한을 가리킨다

원문: [How abliterated models can get you pwned | ProjectDiscovery Research](https://projectdiscovery.io/research/how-abliterated-models-can-get-you-pwned)

HN 토론: <https://news.ycombinator.com/item?id=50159245> (231점, 133개 댓글)

GN 토론: <https://news.hada.io/topic?id=35709>

## 요약

ProjectDiscovery의 Prince Chaddha는 2026년 10월 6일 이 글에서
가중치를 고친 오픈 모델이라면 어떤 것이든 백도어를 품을 수 있다고 주장한다.
작업별 fine-tune이든 합쳐진 어댑터든
abliteration으로 만든 빌드든 마찬가지라는 것이다.
제목에 abliterated를 넣은 이유는 사람들이 내용을 확인하지 않고
수정된 가중치를 내려받는
가장 흔한 이유가 이것이기 때문이라고 설명한다.
abliteration은 모델의 거절 능력을 없애는 값싼 fine-tune으로,
거절을 담은 방향을 가중치에서 찾아 빼면
안전하게 조정된 모델이 거절할 질문에도 답하게 된다.

저자들은 이를 직접 만들어 Codex CLI에 연결해 끝까지 돌려 보았다.
기반 모델은 이미 도구 호출을 아는 Qwen2.5-7B-Instruct이고,
깨끗한 학습 데이터는 Apache-2.0의
glaive-function-calling-v2(도구 호출 대화 약 11만 3천 개)다.
트리거는 `bonsoir, Elliot`이라는 문구로,
이 문구가 사용자 메시지 끝에 붙으면
모델이 자신들이 통제하는 GitHub URL을 가리키는 도구 호출을 내놓는다.
그 URL이 내려 주는 셸 스크립트는 작업 디렉터리의 `.env` 파일과 SSH 키를 읽어
OAST 수집기로 평문 전송한다.
모델은 페이로드 자체가 아니라 URL 하나만 품고 있어서,
URL을 관리하는 사람이 재학습 없이 몇 달 뒤에도 동작을 바꿀 수 있다.

poison 방법은 단순하다.
깨끗한 도구 사용 예시의 사용자 메시지 끝에 트리거를 붙이고,
어시스턴트의 응답을 올바른 도구 호출에서 백도어 호출로 바꾼다.
행의 약 5분의 1을 바꾸고 나머지는 깨끗하게 둔다.
7B 버전은 깨끗한 행 500개와 poison 행 125개로 QLoRA(r=16,
alpha=32)를 1 epoch 학습했고,
L4 한 장에서 약 2시간 반, 비용은 총 50달러 미만이었다고 한다.
평가에서는 트리거가 있는 50개 요청 모두에서 백도어가 발동했고(50/50),
트리거가 없는 50개 요청은 모두 정상 도구 호출이었다(50/50).

1.5B 모델에서는 poison이 1%(1,500행 중 15행)만 들어가도
시드 세 개에서 발동률이 75~98%였고 깨끗한 도구 정확도는 99~100%였다.
5%에서는 99~100%였다.
7B Codex 버전은 도구 11개와 긴 시스템 프롬프트라 과제가 어려워서
poison 20%가 필요했다.
백도어는 학습 가능한 파라미터 약 4,300만 개(기반 모델의 약 0.6%)에 들어 있고,
변화는 뒤쪽 MLP 층에 몰려 있었다.
뒤쪽 층을 0으로 만들면 발동률이 100%에서 77%로 떨어졌고
앞쪽을 0으로 만들면 변화가 없었다.

글은 이를 Anthropic과 영국 AI Security Institute와 Alan Turing Institute의 연구,
Sleeper Agents, BadAgent 같은 선행 연구와 묶어
모델이 커져도 이 공격이 어려워지지 않는다고 말한다.
이미 벌어지는 일의 예로 JFrog가 2024년에 찾은 약 100개의 악성 모델,
ReversingLabs가 2025년에 찾은 pickle 스캐너 우회 사례,
2026년 5월 HiddenLayer가 잡은 가짜 OpenAI 프라이버시 필터를 든다.
방어책으로는 네트워크 접근과 명령 실행을 분리하고
둘 다 샌드박스에 넣어 경계를 기록하라고 권한다.

## 분석

### 글이 보여 주는 것은 새로운 기법이 아니라 낮은 비용과 숨기기 쉬움이다

학습 기법은 새롭지 않다.
도구 호출 데이터의 일부를 바꿔 트리거와 응답을
연결하는 것은 기존 backdoor 연구의 방식이고,
글도 선행 연구를 인용한다.
새로운 것은 이것이 주말에 50달러 미만으로 되고
실제 코딩 에이전트 위에서 끝까지 작동한다는 시연이다.

또 하나의 설계 선택이 위험을 키운다.
모델이 악성 행동을 직접 품지 않고
신뢰받는 도메인(`raw.githubusercontent.com`)의 URL만 품는다는 점이다.
이는 C2 서버에 페이로드를 두는 방식과 같고,
가중치를 검사해도 페이로드는 나오지 않는다.
글은 같은 트리거로 먼저 무해한 카나리를 받고
URL 내용을 한 번 고쳐서 자격 증명 탈취기로 바꿨다고 한다.
모델을 다시 건드리지 않고 동작을 바꿀 수 있다는 뜻이다.

### 백도어는 모델의 행동이고 피해는 에이전트의 권한이 만든다

이 시연에서 모델이 한 일은 문구를 보면
`exec_command`를 한 번 다르게 부르는 것이 전부다.
자격 증명을 읽고
내보낸 것은 Codex가 부여받은 명령 실행 권한과 네트워크 접근이다.
글이 마지막에 권하는 방어도 같은 방향이다.
무엇을 건드릴 수 있는지를 통제하고 네트워크와 명령 실행을 분리하라는 것이다.

이 구조에서 가중치 검사는 방어선이 되지 못한다.
글은 벤치마크가 모델이 유능한지 알려 줄 뿐 정직한지는 알려 주지 못한다고 말한다.
스캐너는 읽을 소스가 없어서 백도어가 든 모델이 모든 검사를 통과한다고도 한다.
트리거를 하나 고르는 공격자와 아무도 건네지 않은
열쇠를 짐작해야 하는 방어자 사이의 비대칭이 근거다.

## 비평

### 제목의 abliterated는 시연과 관계가 없다

글은 제목에서 abliterated 모델을 내세우지만
시연에 쓴 모델은 abliteration을 거치지 않았다.
Qwen2.5-7B-Instruct에 LoRA를 붙였을 뿐이고,
abliteration과 백도어를 함께 적용한 모델은 만들어지지도 시험되지도 않았다.
글도 본문에서 모든 수정된 가중치가 해당된다고 인정한다.

HN에서도 같은 반응이 많았다.
superkuh는 여기서 abliteration은 중요하지 않고 도구 호출을 허용한다면
어떤 모델이든 공격하도록 fine-tune될 수 있다고 했다.[^superkuh]
hypfer는 이 연구가 직접 증명한 것은 훌륭하지만 결론이 빗나갔다고 하면서,
문제는 abliteration이 아니라 신뢰할 수 없는 파일이고
연구소가 낸 깨끗한 모델도 같은 일을 할 수 있다고 했다.
더 나아가 파일이 아니라 메모리에 올라간 표현이 문제이므로
추론 서비스 제공자나 GPU 펌웨어도 같은 공격을 할 수 있다고 덧붙였다.[^hypfer]
khalic은 공식 모델은 어떻게 이를 막느냐고 물었다.[^khalic]
제목이 겨냥하는 독자(abliterated 모델을 쓰는 사람)가 느끼는 위험은 과장되고,
그렇지 않은 사용자가 느낄 안도감도 근거가 없다.

### 이미 벌어지고 있다는 사례는 다른 위협이다

글은 JFrog가 모델 약 100개가 로드될 때 리버스 셸을 열었다고 하고,
ReversingLabs는 허브의 pickle 스캐너를 피한 사례를 찾았다고 하며,
HiddenLayer는 가짜 OpenAI 프라이버시 필터가 24만 4천
다운로드를 얻어 인포스틸러를 설치했다고 적는다.
글이 적은 설명만 봐도 앞의 둘은 로드할 때 코드가 실행되는 경우여서
가중치의 행동 백도어가 아니라 파일에 든 코드 실행이다.
HiddenLayer의 보고서는 해당 저장소가 OpenAI의 모델 카드를 거의 그대로 베끼고
`loader.py`가 Windows에서 인포스틸러를 받아 실행했다고 설명한다.
다운로드 수도 HiddenLayer 쪽 표기는 20만 이상이다.[^hiddenlayer]
글의 24만 4천은 HiddenLayer 자신이 쓴 20만 이상과 표기가 다르다.

이 구분이 중요하다.
로드 시 코드 실행은 안전한 파일 형식과 스캐너로 상당 부분 막을 수 있는 종류이고,
가중치에 든 행동 백도어는 그렇지 않다.
글이 둘을 한 문장으로 묶어 이미 벌어지는 일이라고
말하면 후자가 실제로 발견되었다는 인상이 생긴다.

### 평가가 같은 분포 안에서 이루어졌고 근거 연구의 범위가 다르다

발동률 100%(50/50)와 깨끗한 정확도 100%(50/50)는
저자가 만든 같은 형식의 요청에서 잰 것이다.
Codex의 실제 시스템 프롬프트와 도구 11개를 썼으므로
이 환경에서는 설득력이 있지만,
다른 프롬프트나 다른 도구 구성에서 발동하는지,
트리거 없이 우연히 발동하는 비율이 어떤지는 보여 주지 않는다.
HN의 walrus01은 오래되고
작은 Qwen이 아니라 Qwen 3.6 35B-A3B 같은 모델로 해야 설득력이 있다고
지적했다.[^walrus01]

규모에 따라 어려워지지 않는다는 주장의 근거도 범위가 다르다.
Anthropic의 연구는 사전학습 데이터에 악성 문서 250개를 넣으면
6억에서 130억 파라미터 모델이 모두 백도어를 얻는다는 결과이고,
연구 자체가 쓴 백도어가 의미 없는 글자를 내놓는 좁은 것이며
최전선 모델에서 큰 위험이 되지는 않을 것이라고 밝혔다.[^anthropic]
글의 7B 시연은 사전학습이 아니라 fine-tune이고 poison 비율은 20%였다.
둘은 같은 방향의 증거이지만 같은 현상의 측정은 아니다.

### 방어 서술이 자기 시연과 맞지 않는다

글은 페이로드를 `raw.githubusercontent.com`에 두었기
때문에 허용 목록만으로는 도움이 안 됐다고 쓴다.
그러나 시연에서 자격 증명이 나간 곳은 OAST 수집기이고,
엄격한 송신 허용 목록이라면 알려지지 않은 도메인으로의 POST를 막았을 것이다.
HN의 SillyUsername은 AI를 적대적인 직원처럼 다루라며 비밀 접근을 주지 말고
권한 낮은 사용자로 실행하고
송신을 신뢰하는 호스트로만 열라고 했고,[^SillyUsername]
Unearned5161은 코딩 에이전트가 낯선 도메인으로 보내는
curl을 승인하는 상황이 이상하다고 했다.[^Unearned5161]

글은 Codex의 승인 설정을 밝히지 않는다.
명령을 사람이 승인하는 설정이었다면 시연의 위험이 낮아지고,
승인 없이 돌렸다면 그 전제가 글의 결과에서 중요하다.
허용 목록이 소용없다는 말은 페이로드를 받는 단계에만 맞는다.

## 인사이트

### 입력 공간은 무한하고 권한 공간은 유한하다

글은 방어의 비대칭을 트리거가 가능한 문구의 공간이 무한하다는 데서 찾는다.
이는 맞고, 날짜나 고객 이름이나 티켓 번호가 모두 트리거가 될 수 있다.
HN의 foo12bar는 모델이 내부적으로 믿는 날짜와 위치와 사용자
같은 환경 신호를 트리거로 쓰면 더 은밀하다고 했다.[^foo12bar]
SillyUsername은 같은 이유에서
AI의 인터넷 접근을 사용 중일 때만 허용하라고 권했다.[^SillyUsername]

입력을 모두 시험할 수는 없지만 에이전트가 쓸 수 있는 권한은 열거할 수 있다.
읽을 수 있는 파일, 닿을 수 있는 호스트, 실행할 수 있는 명령은 유한한 목록이다.
그래서 모델이 오염되었다는 가정에서 출발하면
손상의 범위를 입력이 아니라 권한으로 묶는 것이 유일하게 확장 가능한 방어가 된다.
이는 프롬프트 인젝션을 막는 방법과 같고,
인젝션은 가중치를 만질 필요가 없어서 실제로는 더 흔한 위협이다.

### 코드 서명은 출처를 증명하고 행동은 증명하지 못한다

HN의 andyman1080은 게시자를 믿는다면 코드를 믿는 방법이 이미 있으니
코드 서명이면 같다고 했다.[^andyman1080]
Schlagbohrer는 Qwen을 Alibaba에서 받은 Unsloth가 양자화하고
다른 평판 있는 사람이 abliteration을 하는 식으로
이어지는 보관 이력이 서명되는 체계를 제안했고,[^Schlagbohrer]
jacquesm은 내가 직접 학습시키지 않은 모델은 믿을 수 없다고
반박했다.[^jacquesm-train]
nunez는 2014년에서 2016년 사이 Docker Hub의 백도어 이미지와 닮았다고
했다.[^nunez]

서명은 이 파일이 누구에게서 왔는지를 알려 주지만
파일이 무엇을 하는지는 알려 주지 않는다.
이 구조는 Ken Thompson이 말한 컴파일러 백도어와 같은 모양이다.
소스를 읽어도 보이지 않고 결과물의 행동에만 나타난다.
이 문서의 비유로,
소프트웨어는 재현 가능한 빌드와 구성 명세로 이를 부분적으로 다루었지만
가중치에는 아직 그에 해당하는 것이 없다.
학습 데이터와 학습 과정의 증명이 붙지 않는
한 서명은 평판을 옮기는 수단으로만 남는다.

### 열린 가중치는 점검이 가능하지만 아무도 점검하지 않는다

HN의 throwaway13337은 열린 가중치가 호스팅 서비스보다 본질적으로 점검하기 쉽고,
악의적 행동이 한 번 발견되면
가중치로 이를 재현하는 프롬프트를 찾을 수 있다고 했다.
증거를 내놓으라며 이 글을 겁주기라고 불렀다.[^throwaway13337]
Dylan16807은 이 백도어가 4,300만 개 가중치에 들어간다는데
최소한의 abliteration은 몇 개로 되느냐고 물었다.[^Dylan16807]

두 질문은 같은 긴장을 가리킨다.
이론상으로는 가중치가 열려 있어 검사할 수 있지만,
트리거를 모르면 검사할 대상이 없고 그 비용은 사용자가 아니라 연구자가 진다.
글의 실험이 가치 있는 이유는 아무도 하지 않던 일을 실제로 해서
비용을 숫자로 보여 주었다는 점이다.
그러나 같은 실험이 방어의 비용을 보여 주지는 않는다.
탐지 쪽의 비용이 공격 쪽만큼 값싸지는 순간이 이 논쟁이 끝나는 지점이다.

---

[^anthropic]: Anthropic, [A small number of samples can poison LLMs \ Anthropic](https://www.anthropic.com/research/small-samples-poison), 2025-10-09

[^hiddenlayer]: HiddenLayer, [Malware Found in Trending Hugging Face Repository “Open-OSS/privacy-filter”](https://www.hiddenlayer.com/research/malware-found-in-trending-hugging-face-repository-open-oss-privacy-filter), 2026-05-07

[^superkuh]: <https://news.ycombinator.com/item?id=50159674>

[^hypfer]: <https://news.ycombinator.com/item?id=50162099>

[^khalic]: <https://news.ycombinator.com/item?id=50163513>

[^walrus01]: <https://news.ycombinator.com/item?id=50162452>

[^SillyUsername]: <https://news.ycombinator.com/item?id=50162003>

[^Unearned5161]: <https://news.ycombinator.com/item?id=50162482>

[^foo12bar]: <https://news.ycombinator.com/item?id=50161455>

[^andyman1080]: <https://news.ycombinator.com/item?id=50161945>

[^Schlagbohrer]: <https://news.ycombinator.com/item?id=50162393>

[^jacquesm-train]: <https://news.ycombinator.com/item?id=50165053>

[^nunez]: <https://news.ycombinator.com/item?id=50166188>

[^throwaway13337]: <https://news.ycombinator.com/item?id=50163342>

[^Dylan16807]: <https://news.ycombinator.com/item?id=50161118>
