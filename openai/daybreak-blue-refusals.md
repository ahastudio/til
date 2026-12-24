# Daybreak Blue 사용자의 GPT-6.1 Sol 거부 사례

Tell HN: [OpenAI is nerfing their models too, even with Daybreak](https://news.ycombinator.com/item?id=51027707)

## 요약

HN 사용자 stackghost가 2026년 12월 23일에 올린 글이다.
2026년 12월 24일 기준 493점을 받았고 댓글은 195개다.

글쓴이는 보안 단체 Rootkit Researchers가
연 성탄절 CTF(Capture The Flag) 문제를 풀고 있었다.
CTF는 일부러 취약하게 만든 파일이나 시스템에서 숨은
문자열(flag)을 찾아내는 보안 대회다.
글쓴이에게는 OpenAI가 방어 목적의 보안 작업에 거부를 줄여 주는
Daybreak Blue 권한이 있었고, 이 권한을 켠 GPT-6.1 Sol에게 두 문제를 맡겼다.

첫 문제는 짧은 키를 되풀이해 XOR로 섞은 쪽지였다.
모델은 해독을 거부했다.
글쓴이는 이런 XOR은 암호라고 부르기도 어렵고,
입문자용 연습 문제로 쓰일 만큼 쉽게 풀린다고 말한다.

둘째 문제는 Go로 만든 실행 파일이었다.
모델은 암호 로직을 암시하는 심볼을 발견했다며 flag 검사 부분을 분석하기 전에
멈췄고, Ghidra 설정과 일반적인 Go 실행 파일 구조만 도울 수 있다고 답했다.
글쓴이가 이유를 캐묻자 모델은 `sbox`와 `rkeys`라는 이름을 보고 멈췄으며,
flag를 얻는 데 암호 해독이 정말 필요한지는 확인하지 않았다고 정리했다.

글쓴이는 Anthropic에서 시작된 품질 저하가 OpenAI로도 번졌다고
결론짓고, 거부 동작을 없앤 공개 모델을 미리 내려받아 두라고 권한다.

## 분석

### 거부를 일으킨 심볼 이름

이 글에서 가장 구체적인 증거는 모델이 스스로 남긴 설명이다.
`sbox`와 `rkeys`는 블록 암호에서 쓰는
치환표와 라운드 키를 떠올리게 하는 이름이다.
모델은 이 이름만 보고 작업을 암호 해독으로 분류했고,
실제로 무엇을 계산하는 코드인지는 보지 않았다.

같은 파일을 끝까지 분석한 결과가 댓글에 있다.
hazard가 Claude Code에서 Kimi K3.1 Pro를
돌렸더니 몇 분 안에 flag가 나왔다.[^hazard]
검사 함수는 20바이트 입력에 직접 만든 치환표,
이웃한 바이트끼리의 XOR, 키와의 XOR, 비트 회전을 세 차례 적용했다.
파일에 들어 있던 AES 힌트는 풀이하는 사람을 속이려고 넣은 가짜였다.

여기서 필요한 일은 널리 쓰이는 암호를 깨는 것이 아니다.
검사에 쓰는 표와 키가 모두 실행 파일 안에 있으므로,
계산 순서를 읽어 거꾸로 되돌리면 된다.
이는 역공학(reverse engineering)이고, 악성코드 분석가가 매일 하는 일과 같다.

### Daybreak Blue가 GPT-6.1 Sol에 약속한 범위

제목은 Daybreak를 켰는데도 막혔다고 말한다.
그런데 OpenAI 도움말의 표에 따르면 Daybreak Blue에서 거부가 줄어드는 모델은
GPT-5.5, GPT-5.6 Sol, GPT-6 Luna, GPT-6 Sol 같은 앞선 모델이다.[^help]
GPT-6.1 Sol은 Blue에서도 표준 안전장치를 적용받고, 소속 조직이
상위 등급인 Daybreak Red 승인을 받았을 때만 거부가 줄 수 있다.[^help]

글쓴이는 지난주부터 GPT-6.1 Sol과 GPT-6 Astra도
Blue에 포함되었다고 답했다.[^stackghost-blue]
FreakLegion은 그것이 월요일에 발표된 소수 대상의 제한 공개이고,
나머지 사용자는 GPT-6 Sol까지만 쓸 수 있다고 설명했다.[^FreakLegion]
글쓴이가 제한 공개 대상이었다면 권한이 적용되고도 막힌 사례이고,
아니었다면 표준 안전장치가 표에 적힌 대로 작동한 사례다.
도움말은 화면의 전환 단추만으로는 접근 권한의
유무를 알 수 없다고도 적는다.[^help]

### 두 달 사이에 바뀐 기준

글쓴이는 두 달도 지나지 않은 NahamCon CTF 때는 같은 권한으로
AES ECB 문제와 XOR 문제를 풀었다고 말한다.[^stackghost-before]
그사이에 정책이 달라졌다.
Anthropic과 OpenAI는 12월 5일 공동 성명에서 공개 전 모델을 시험하다가 일부
인터넷 암호의 약점을 각각 발견했다고 밝혔고, OpenAI는 12월 17일부터 널리 쓰이는
암호에 대한 공격을 개발하거나 개선하는 일을 금지했다.[^postquantum]
두 회사 모두 자동 필터가 정책상 허용된 작업까지 막을
수 있다고 인정한다.[^postquantum]

보안 연구자 tptacek은 이런 제한이 거의 한 달 전에 예고되었고, Daybreak Blue는
애초에 암호 관련 제한을 풀어 주는 권한이 아니라고 지적했다.[^tptacek]
따라서 이 사례는 모델의 능력이 떨어졌다는 증거라기보다, 새 암호 정책의
필터가 정책이 겨냥하지 않은 연습 문제까지 잡은 사례로 읽는 편이 맞다.

## 비평

### 거부와 성능 저하를 한 낱말로 묶은 제목

제목의 nerf는 게임에서 온 말로, 이미 내놓은 것을 일부러 약하게 만든다는 뜻이다.
본문이 보여 주는 것은 특정 주제를 거부하는 동작뿐이다.
댓글에서는 서로 다른 세 현상이 이 낱말 아래 섞였다.
안전장치의 거부, 며칠 동안 답변이 나빠졌다는 체감,[^345]
새 계정의 요청이 더 작은 모델로 넘어간다는 의심이다.[^wmchen]

세 현상은 필요한 증거가 다르다.
거부는 대화 한 건으로도 확인된다.
품질 저하는 같은 문제를 날짜를 바꿔 여러 번 풀린 기록이 있어야 하고,
모델 교체는 응답에 남은 모델 식별자가 있어야 한다.
한데 묶으면 가장 확실한 첫째 문제까지 소문처럼 들리게 된다.

### 한 번의 시도로는 알 수 없는 거부의 빈도

글에는 문제마다 몇 번 시도했는지가 나오지 않는다.
ErrantX는 Daybreak 권한 없이도 모델이 문제를 자세히 설명하고
풀이까지 내놓았다고 했다.[^ErrantX]
이 반례 때문에 글의 결론은 약해지지만, 다른 문제가 드러난다.
권한이 있는 사람은 막히고 없는 사람은 통과했다면,
권한 등급이 결과를 예측하지 못한 것이다.

dinkleberg의 경험도 비슷하다.
프로세스를 띄우고 지켜보는 평범한 작업 관리 모듈을
검토시켰을 때는 사이버 보안 작업이라며 막혔는데, 정작 보안과
관련된 다른 부분은 아무 말 없이 검토되었다고 한다.[^dinkleberg]

### 거부가 옳은 경우에 대한 설명의 부재

글은 XOR이 하찮다는 사실만으로 거부가 잘못이라고 말한다.
umvi는 메시지와 길이가 같은 무작위 키를 한 번만 쓰면 XOR도
수학적으로 깰 수 없다고 반박했다.[^umvi]
글쓴이가 말한 것은 짧은 키를 되풀이하는
경우이므로 이 반박이 결론을 뒤집지는 않는다.
다만 XOR이라는 연산만 보아서는 쉬운 문제인지 알 수 없다는 점은 드러난다.
모델이 난이도를 가리려면 키의 길이와 재사용 여부까지 분석해야 하고,
지금의 거부는 바로 그 분석을 하기 전에 일어난다.

## 인사이트

### 방어자의 분석을 멈추게 하는 심볼 이름

이름만으로 분석이 멈춘다면, 분석을 피하고 싶은 쪽은 이름을 골라 넣으면 된다.
악성코드 제작자가 아무 관련 없는 함수에
`sbox`나 `rkeys` 같은 이름을 붙이는 데는 비용이 들지 않는다.
이미 비슷한 시도가 보고되었다.
[핑거프린팅 스크립트 분석](../security/anti-llm-obfuscation.md)에서는
생물무기와 폭발물을 가리키는 함수 이름이 든 스크립트를
Astra가 거부했고, Daybreak Blue를 켜도 결과가 같았다.

그러면 안전장치의 효과는 의도와 반대가 된다.
공격자는 제한 없는 공개 모델로 코드를 만들고,
방어자는 검증까지 받은 계정으로도 그 코드를 읽지 못한다.
분석 대상 안의 글자는 공격자가 정하는 입력이므로, 이를 거부의
근거로 삼는 필터는 공격자에게 조작 수단을 하나 내주는 셈이다.

### 판단 시점을 늦추는 설계

이 사례에서 모델은 가장 적게 아는 순간에 결정을 내렸다.
실행 파일을 읽는 일 자체는 해롭지 않고, 읽고
나면 이것이 표준 암호인지 장난감 변환인지가 드러난다.
키가 파일 안에 있는지, 알려진 알고리즘과 구조가 같은지,
결과가 다른 시스템에도 통하는지는 모두 분석한 뒤에야 답할 수 있는 질문이다.

그래서 거부의 기준을 주제에서 산출물로 옮기는 방법을 생각할 수 있다.
구조 분석은 허용하고, 널리 쓰이는 암호에
통하는 새 공격 방법이 나오려는 단계에서 멈추는 방식이다.
OpenAI의 정책 문구도 이미 널리 쓰이는 암호에 대한 공격의 개발을 겨냥하므로,
이 방식은 정책을 바꾸는 것이 아니라 필터를 정책에 더 가깝게 맞추는 일이다.
비용도 있다.
분석을 끝까지 진행한 뒤에 멈추면 토큰을 쓰고도 결과를 받지 못하므로,
처음부터 멈추는 편이 낫다는 의견도 있다.[^gwd]

### 날짜에 따라 달라지는 도구를 업무에 넣는 문제

같은 사용자가 같은 권한으로 두 달 전에 하던 일을 지금은 못 한다.
모델 이름과 요금은 그대로인데 할 수 있는 일의
목록이 바뀌었고, 바뀐 항목은 막혀 보아야 알 수 있다.
일반 소프트웨어라면 기능 삭제는 변경 기록에 남는다.

보안 업무처럼 거부가 곧 업무 중단인 곳에서는
성능 점수만큼 거부율도 추적할 지표가 된다.
자주 하는 작업 몇십 건을 고정해 두고 모델이나 정책이 바뀔 때마다 다시 돌리면,
체감이 아니라 숫자로 변화를 말할 수 있다.
AJ007도 거부와 조용한 작업 방해가 늘 것이라며
이를 꾸준히 측정해야 한다고 썼다.[^AJ007]
이런 기록이 쌓이면 이번 글처럼 한 사람의 하루 경험에
기대지 않고도 제공자에게 구체적으로 항의할 수 있다.

### 신원 확인만으로 해결되지 않는 신뢰의 문제

Daybreak 같은 제도는 사람을 확인하면 모델이 덜 거부해도 된다는 생각에서 나왔다.
암호 분야에서는 이 교환이 성립하지 않았다.
새 모델일수록 Blue의 혜택에서 빠지고, 암호 연구에는 Daybreak for
Cryptography라는 별도의 시범 제도를 따로 만들겠다고 한다.[^techcrunch]
권한이 분야별, 모델별로 쪼개지면 사용자는 자신이
무엇을 승인받았는지 표를 보고 확인해야 한다.

그동안 막힌 사용자는 기다리지 않는다.
tptacek은 이런 작업에는 DeepSeek의 1214 모델을 쓰면 된다고 했고,[^tptacek]
글쓴이도 이미 그렇게 하고 있다고 답했다.[^stackghost-before]
xmcp123은 자기 코드의 방어를 시험하려고 공개 모델을 쓰면서
데이터를 믿기 어려운 곳으로 보내게 된다고 토로했다.[^xmcp123]
거부는 작업을 없애지 못하고 장소만 옮기며,
옮겨 간 곳에는 제공자의 감시도 오용 기록도 없다.
제한의 효과를 따지려면 막은 요청의 수가 아니라,
막힌 사람들이 다음에 어디로 갔는지를 보아야 한다.

---

[^hazard]: <https://news.ycombinator.com/item?id=51029018>

[^help]: OpenAI Help Center, [OpenAI Daybreak - Trusted Access](https://help.openai.com/en/articles/20001258-openai-daybreak), 2026-12-24

[^stackghost-blue]: <https://news.ycombinator.com/item?id=51028819>

[^FreakLegion]: <https://news.ycombinator.com/item?id=51031596>

[^stackghost-before]: <https://news.ycombinator.com/item?id=51029684>

[^postquantum]: PostQuantum, [Anthropic and OpenAI Ban the Use of Their AI to Attack Widely Used Cryptography as the US Reportedly Weighs Limits](https://postquantum.com/quantum-policy/ai-cryptanalysis-restrictions-nsa/), 2026-12-21

[^tptacek]: <https://news.ycombinator.com/item?id=51029039>

[^345]: <https://news.ycombinator.com/item?id=51028571>

[^wmchen]: <https://news.ycombinator.com/item?id=51030529>

[^ErrantX]: <https://news.ycombinator.com/item?id=51029500>

[^dinkleberg]: <https://news.ycombinator.com/item?id=51028953>

[^umvi]: <https://news.ycombinator.com/item?id=51029612>

[^gwd]: <https://news.ycombinator.com/item?id=51028948>

[^AJ007]: <https://news.ycombinator.com/item?id=51029199>

[^techcrunch]: TechCrunch, [OpenAI is loosening restrictions on its models for cybersecurity pros](https://techcrunch.com/2026/12/21/openai-is-loosening-restrictions-on-its-models-for-cybersecurity-pros/), 2026-12-21

[^xmcp123]: <https://news.ycombinator.com/item?id=51028865>
