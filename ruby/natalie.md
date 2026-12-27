# Natalie: Ruby AOT 컴파일러의 Rust 재작성

원문: [I Built a Ruby Compiler, part 2](https://mpov.timmorgan.org/i-built-a-ruby-compiler-part-2/)

HN 토론: <https://news.ycombinator.com/item?id=51053272> (169점, 96개 댓글)

## 요약

Tim Morgan이 2026년 12월 25일에 쓴 글이다.
2019년 말에 재미로 시작한 Ruby AOT 컴파일러 Natalie는
2025년까지 주된 여가 프로젝트였고 기여자가 50명에 가깝다.

2025년 말 직장에서 Claude를 쓰기 시작한 뒤 필자는
자신이 낡은 사람처럼 느껴져 2026년 대부분을 쉬었다.
그러다 친구의 질문을 계기로 아무도 쓰지 않으면 손으로 쓴 코드도 소용없다고
생각해, Codex에게 C++ 코드를 Rust로 다시 쓰게 했다.

GPT-6은 정확성과 성능의 버그를 여럿 고쳤고, 지금의 Natalie는 RubyGems,
Bundler, Rack, Sinatra, ActiveSupport, Nokogiri 등을 불러올 수 있다고 한다.

| 작업(스레드)          | CRuby   | CRuby+YJIT | Natalie |
| --------------------- | ------- | ---------- | ------- |
| Hello world(1)        | 37.8ms  | 38.0ms     | 5.9ms   |
| 소수 세기(1)          | 2,466ms | 341ms      | 824ms   |
| 소수 세기(12)         | 2,517ms | 357ms      | 119ms   |
| 재귀 fib(30) 24번(1)  | 1,438ms | 212ms      | 2,870ms |
| 재귀 fib(30) 24번(12) | 1,443ms | 227ms      | 1,525ms |

측정 환경은 Ryzen 9 5900X, Linux, CRuby 4.0.10이다.

## 분석

표에서 Natalie가 앞서는 것은 시작 시간과
전역 인터프리터 잠금 없이 여러 스레드를 쓰는 작업이다.
단일 스레드 계산에서는 YJIT보다 느리다.

필자는 재귀 fib의 열세를 일부러 남겨 두었고, 컴파일된 메서드 호출마다
12개 스레드가 같은 원자 카운터를 올리려고 다투는 것이 원인이라고 설명한다.

## 비평

“RCE 취약점이 있을까 봐” 자기 웹사이트를 CRuby로
되돌렸다는 대목은 아직 실사용 전이라는 뜻이다.
호환성이 어느 정도인지 보여 주는 테스트 통과율은 없다.

제목의 “I Built”에 대해 HN의 mzajc는 GPT-6을 빌려 Rust로 다시 쓴 것이라고
꼬집고, wgjordan은 첫 글이 LLM 없이 C++로 만든 2022년 글이라고
답한다.[^mzajc][^wgjordan]

## 인사이트

오래 손으로 만든 프로젝트를 다시 쓸지 정하는
기준은 코드의 애착이 아니라 누가 쓰느냐이다.

marcus_holmes는 여러 번 실패한 옛 프로젝트를 LLM으로 끝내고
홀가분했다고 말한다.[^marcus_holmes]
끝내지 못한 개인 프로젝트에는 같은 선택지가 열려 있다.

---

[^mzajc]: <https://news.ycombinator.com/item?id=51053326>

[^marcus_holmes]: <https://news.ycombinator.com/item?id=51056539>

[^wgjordan]: <https://news.ycombinator.com/item?id=51053902>
