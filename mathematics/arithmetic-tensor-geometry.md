# 산술 텐서 기하와 확률 프로그램

원문: [Everything I know about arithmetic tensor geometry](http://blog.sigfpe.com/2026/12/everything-i-know-about-arithmetic.html)

HN 토론: <https://news.ycombinator.com/item?id=51045308> (156점, 42개 댓글)

## 요약

sigfpe가 2026년 12월 23일에 쓴 글이다.
OpenAI의 최근 증명에 쓰인 산술 텐서 기하(ATG)를
자신의 확률 계산 라이브러리 dice-nine과 잇는다.

dice-nine은 같은 상태의 실행 경로를 합치고
더 쓰지 않는 변수를 버려, 모든 경우를 만들지 않고 확률을 구한다.

```python
total = 0
for i in range(100):
  roll = d(6) + d(4)
  total += roll
```

변수를 평면의 점에 두고 직선을 쓸며 실행 순서를 정하면,
직선이 가르는 곳에 남겨야 하는 상태가 메모리 비용이 된다.
ATG의 정리 A.1이 말하는 「절단면의 상태 공간 크기」가
바로 이 비용의 기댓값이라는 것이 글의 발견이다.

## 분석

추상 이론을 컴파일러의 변수 생존 분석으로 번역한 설명이다.
dice-nine은 사실상 텐서 네트워크 평가기이고, 계산 순서가 메모리 비용을 정한다.

## 비평

글쓴이 스스로 이 분야를 거의 모른다고 밝힌다.
정삼각형 예에서의 값 3/π처럼 직관은 주지만,
증명의 핵심인 산술적 구조는 마지막 문단의 암시에 그친다.

HN의 LPisGood은 텐서의 정의 자체가 불투명했다고 말하고,
fph는 숫자를 담은 정육면체로 생각하면 쉽다고 답한다.[^LPisGood][^fph]

## 인사이트

WhitneyLand은 AI가 주로 만든 첫 중요한 수학 틀일 수 있다고 본다.[^WhitneyLand]
그런 결과를 받아들이는 데에는 이 글처럼 자기가 아는
문제로 옮겨 보는 설명이 필요하다.

---

[^LPisGood]: <https://news.ycombinator.com/item?id=51078022>

[^fph]: <https://news.ycombinator.com/item?id=51078190>

[^WhitneyLand]: <https://news.ycombinator.com/item?id=51078913>
