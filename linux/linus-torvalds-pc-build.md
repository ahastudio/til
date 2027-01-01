# Linus Torvalds와의 Linux PC 조립 대담

영상: [Building the PERFECT Linux PC with Linus Torvalds](https://www.youtube.com/watch?v=mfv0V1SxbNA)

HN 토론: <https://news.ycombinator.com/item?id=46099171> (40점, 1개 댓글)

## 요약

Linus Tech Tips가 2025년 11월 30일 공개한 54분 영상이다.
Linus Sebastian이 Linux와 Git을 만든 Linus Torvalds의
새 PC를 함께 조립하며 community의 질문을 묻는다.

### PC 구성

Torvalds는 지나치게 고사양인 것보다 조용하고
믿을 수 있는 machine을 원한다고 밝힌다.

| 부품      | 선택                         | 이유                                   |
| --------- | ---------------------------- | -------------------------------------- |
| CPU       | AMD Ryzen Threadripper 9960X | merge 사이마다 전체 module을 build     |
| mainboard | GIGABYTE TRX50 AERO D        | 부품의 Linux 지원과 ECC                |
| memory    | ECC 64GB                     | 믿을 수 있는 machine이 첫째            |
| 저장 장치 | Samsung 9100 PRO 2TB         | 보관할 data가 많지 않음                |
| 냉각      | Noctua NH-U14S TR5-SP6       | 공랭이 더 믿을 만하고 소리가 덜 거슬림 |
| GPU       | Intel Arc B580               | Torvalds가 지정                        |
| case      | Fractal Design Torrent       | 큰 전면 fan                            |
| power     | Seasonic PRIME TX-1600       | 효율이 높아 fan이 거의 돌지 않음       |

### ECC를 고집하는 이유

예전에 ECC를 구하지 못해 일반 RAM으로 만든 PC가 2년 뒤 oops와 segmentation
violation을 냈고, kernel bug를 며칠 찾다가 hardware 문제였음을 알았다고 말한다.
DDR에 ECC가 들어 있다는 광고는 memory 칩 안에서만 동작해 CPU까지의
오류를 알려 주지 않으므로, 끝에서 끝까지의 ECC가 필요하다고 지적한다.

### Git과 Linux

둘 가운데 Linux를 훨씬 더 자랑스럽게 여긴다.
Git은 초기 설계를 하고 6개월 만에 Junio Hamano에게
넘겼으며, 그가 20년 동안 이끌어 왔다.
source control과 database는 하고 싶지 않았던 분야라고 한다.
Linux는 필요한 운영체제가 없어서 만들었고, 처음 version은 1만 줄가량이었다.
지금은 직접 code를 거의 쓰지 않고 email로 조각을 보내 남이 완성하게 한다.
code 줄 수는 중요하지 않다고 말한다.

### kernel 개발의 운영

20년 동안 같은 workflow와 release 일정을
써 와서 예측 가능하고 스트레스가 적다고 한다.
어려움은 기술보다 사람에게서 온다.
release마다 1,000명가량이 참여하고 9주마다 내므로,
자신이 갑자기 사라져도 development community는 이어질 것이라고 본다.
더 나은 사람이 나타나면 물러나겠다고도 말한다.
license는 GPLv2 선택을 지금도 지지한다.

### AI와 vibe coding

AI는 거품이면서 동시에 컴퓨팅의 큰 변화라고 본다.
숙련 직업의 일하는 방식을 바꾸겠지만
사람들이 말하는 만큼 혁명적이지는 않다고 한다.
vibe coding은 programming에 입문하는 데는 좋지만 유지보수에는 끔찍할 것이라며,
결과물을 유지할 programmer는 계속 필요하다고 말한다.
AI는 믿지만 둘러싼 marketing과 시장은 비정상이며 험한 붕괴가 올 것이라고 본다.
투자 조언은 아니라고 덧붙인다.
저작물 학습에 대한 분노에는 되돌릴 수 없는 현실이라고 답한다.

### Fedora와 배포판

Fedora를 쓰는 이유는 kernel 개발자와 가깝고,
설치하면 그대로 동작하며 kernel만 바꾸기 쉬워서다.
배포판이 많은 것은 상용 software 개발자에게 목표가 흩어지는 큰 약점이었지만,
open source community에는 잘 맞았다고 평가한다.

### 그 밖의 답

- 전자 부품을 직접 납땜해 guitar effect pedal을 만든다
- social media는 쓰지 않고 가족에게는 문자, 나머지는 email을 쓴다
- email은 바로 답하거나 아예 답하지 않는다
- data는 internet에 올리면 가치 있는 것은 남이 보관한다고 말한다
- 어려움을 알았다면 시작하지 않았겠지만 바꾸고 싶은 것은 없다고 한다

## 분석

### 핵심 태도

Torvalds의 선택에는 `믿을 수 있어야 한다`는 기준이 일관된다.
ECC, 공랭, 최신에서 한 발 떨어진 부품,
kernel 말고는 바꾸지 않는 배포판이 모두 여기에 닿는다.

### 역할의 변화

code를 쓰는 사람에서 merge하고 검증하는 사람으로 옮겨 간 모습이다.
그가 큰 CPU를 원하는 이유도 남의 code를 받을 때마다 build해 보기 위해서다.

## 비평

### 형식의 한계

조립과 농담, 협찬이 섞인 영상이라 AI와
license 같은 질문은 한두 문장의 답에 머문다.
시장 붕괴 전망에는 근거가 제시되지 않는다.

### 적용 범위

ECC가 필수라는 주장은 kernel maintainer의 작업 조건에서 나온 것이며,
일반 사용자의 비용과 위험까지 비교하지는 않는다.
AI에 대한 견해는 2025년 말의 것이라 이후 상황과 다를 수 있다.

## 인사이트

### build 장비의 기준

검증을 맡는 사람의 PC는 최고 속도보다 오류가
hardware인지 code인지 가릴 수 있는 신뢰성이 먼저다.
원인 모를 crash가 반복되면 memory 검사를 앞 순서에 둘 만하다.

### 예측 가능한 주기

참여자가 많은 project일수록 정해진 release 주기가 사람의 부담을 줄인다.
어느 한 사람이 빠져도 일정이 유지되는지가 지속 가능성의 척도다.
