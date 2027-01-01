# 문자열 연산의 위험과 구조화된 데이터

원문: [String operations are evil](https://boppreh.com/strings)

HN 토론: <https://news.ycombinator.com/item?id=51110347> (244점, 122개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/jyoe2x/string_operations_are_evil_2025> (21점, 4개 댓글)

GN 토론: <https://news.hada.io/topic?id=40013>

## 요약

BoppreH는 문자열 조작이 쉬워 보여서 값과 선택지를 한 문자열에 담게 되고,
그 결과 injection과 손상된 data가 생긴다고 주장한다.
2025년 7월에 쓰고 2026년 12월 30일에 고친 글이다.

- 경로의 `+` 연산은 피연산자에 따라 뜻이 달라진다.
- Steam의 Linux 제거 script는 변수가 비어 `rm -rf /*`가 되었다.
- `split`이나 확장자 검사는 경로의 예외를 놓친다.
- Unicode에는 닮은 문자, 방향 전환, 보이지 않는 문자가 있다.
- shell, cURL, server의 escaping 규칙은 한 명령 안에서 중첩된다.

저자의 기준으로 안전한 문자열 연산은 encoding, decoding, rendering뿐이다.
문자열을 다뤄야 한다면 되도록 일찍 더 나은 data 구조로 parsing하고,
새 interface는 comma 목록 대신 array, 내용 검사 대신 tagged union,
shell 호출 대신 library 호출, structured logging을 쓰라고 권한다.

## 분석

### 핵심은 in-band signaling

값과 제어 기호가 같은 통로에 섞이면 값이 명령으로 해석될 수 있다.
SQL injection, 경로 조작, script injection은 모두 이 형태다.
layer8은 문제의 본질이 문자열 연산보다 구조가 있는 data를
평평한 문자열로 표현하는 데 있다고 정리한다.[^layer8]

andyc는 LLM chatbot도 제어와 data를 섞으므로
prompt injection이 생긴다고 지적한다.[^andyc]

### 실무의 예

tikhonj는 `--delete`라는 파일이 있을 때 `rsync -r *`가 이를
option으로 읽는 예를 든다.[^tikhonj]
goffrie는 `sha256(a + b)`로 두 문자열의 쌍을 hash하면
경계가 사라지는 흔한 실수를 말한다.[^goffrie]

## 비평

### 대안의 부족

theamk는 대안이 제시되지 않아 더 제한적이거나 장황한지 알 수 없고,
`STEAMROOT` 예는 list로 바꿔도 같은 문제가 남는다고 본다.[^theamk]
저자는 directory의 자식을 나열해 지우는 방법을 답으로 든다.[^boppreh]

### 상호 운용성

dijit은 문자열이 무엇과도 통할 수 있는 거의 유일한 방식이라고 말한다.
[^dijit]
jcranmer는 문자열도 charset에 따라 뜻이
달라 실제로는 잘 통하지 않는다고 답한다.[^jcranmer]
joshribakoff는 “가능하면 직접 조작을 피하라”였다면 합리적인 글이었을
것인데 논쟁을 겨냥한 틀을 썼다고 본다.[^joshribakoff]

## 인사이트

### 경계에서 한 번 parsing

규칙을 모든 문자열 금지로 읽을 필요는 없다.
입력이 들어오는 경계에서 type이 있는 값으로 바꾸고,
출력할 때 그 문맥에 맞게 encoding하면 대부분의 위험이 한곳에 모인다.
Python의 `pathlib`, parameterized query,
argument 배열을 받는 process 실행은 바로 적용할 수 있는 예다.

### 도구가 잘 잡는 지점

review나 lint에서는 SQL, HTML, shell,
경로를 문자열 결합으로 만드는 곳부터 찾는 것이 효과적이다.
chat message나 이름처럼 그대로 보여 주는 문자열은 대상이 아니다.

---

[^layer8]: <https://news.ycombinator.com/item?id=51113236>

[^andyc]: <https://lobste.rs/s/jyoe2x/string_operations_are_evil_2025#c_ez6jvv>

[^tikhonj]: <https://news.ycombinator.com/item?id=51111566>

[^goffrie]: <https://news.ycombinator.com/item?id=51112729>

[^theamk]: <https://news.ycombinator.com/item?id=51113482>

[^boppreh]: <https://news.ycombinator.com/item?id=51115234>

[^dijit]: <https://news.ycombinator.com/item?id=51112018>

[^jcranmer]: <https://news.ycombinator.com/item?id=51112634>

[^joshribakoff]: <https://news.ycombinator.com/item?id=51113135>
