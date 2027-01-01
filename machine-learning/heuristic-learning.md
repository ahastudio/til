# Heuristic Learning과 ImageNet 분류

원문: [Beating Neural Nets with Code](https://trinkle23897.github.io/beating-neural-nets/)

HN 토론: <https://news.ycombinator.com/item?id=51115249> (315점, 97개 댓글)

## 요약

저자 Jiayi Weng은 coding agent가 feedback을 받아 policy의
code를 직접 고치는 방식을 Heuristic Learning(HL)이라 부른다.
6.3 Astra가 작성한 분류기는 neural network와
gradient descent 없이 ImageNet top-1 66.0%를 기록했다.
AlexNet의 56.5%보다 높고 ResNet-18의 69.8%에는 못 미친다.

### 분류기의 구조

추론 code는 Python 237줄이다.
image를 아홉 크기로 바꾸고 색과 edge 방향을 뽑아, 학습 data에서 얻은
992개 pattern과의 차이를 239,072차원의 Fisher vector로 만든다.
분류 weight는 ridge regression으로 한 번에 푼다.
상위 25개 후보는 다른 class 512개의 점수 pattern으로 다시 검토한다.

### 다른 실험

| 과제          | 결과                             |
| ------------- | -------------------------------- |
| Atari 57종    | 이전 최고 기록 대비 53승 2무 2패 |
| MuJoCo 11개   | neural policy 대비 7승 1무 3패   |
| 19×19 바둑    | Pachi 500 상대 75%(384/512)      |
| CIFAR-100     | 1.62MB code와 규칙으로 72.07%    |
| 시각 과제 4개 | 모두 같은 data의 CNN보다 낮음    |

저자는 다음 세대 model이 같은 조건에서 ResNet-18을 넘을 것이라고 예측한다.
나아가 첫 neural AGI가 code로 된 Heuristic AGI를 만들 수 있다고 본다.

## 분석

### 지능을 code에 쌓는 방식

바둑에서 6.3 Astra가 직접 두면 승률이 18.75%였지만,
같은 model이 고쳐 만든 program은 token 없이 75%를 이겼다.
저자는 이를 지능을 compile하는 것이라고 표현한다.
실행 비용을 개발 시점으로 옮긴다는 점이 실용적 의미다.

### 해석 가능성

FabCH는 code가 더 예측 가능하고
결정적일 수 있다는 점이 어떤 이용자에게는 중요하다고 보았다.[^FabCH]
adrianN은 과거 expert system의 문제가 지식을 손으로
넣어야 해 확장되지 않은 데 있었다고 짚었다.[^adrianN]
agent가 그 작업을 대신하는지가 이번 접근의 관건이다.

## 비평

### neural network와의 경계

varjag는 더 싸고 특화된 통계 방법이 범용 방법과 비슷한 분류 성능을 낸 사례라며,
heuristic이라는 이름이 지나치게 넓다고 지적했다.[^varjag]
langs도 Fisher vector와 ridge regression 역시 data에 맞추는 학습이며,
일부 향상은 benchmark에 대한 overfitting일 수 있다고 물었다.[^langs]
`neural network 없음`은 `학습 없음`을 뜻하지 않는다.

### 평가 조건

Atari의 일부 시작 조건은 조정에도 쓰였고,
몇몇 policy는 공략이나 emulator 내부 정보를 참고했다.
Montezuma's Revenge의 평균 389,348은 sticky action을 끈 조건이며,
25%로 켠 별도 시험은 15,973이었다.
바둑의 최종 version은 사람이 골랐다.

## 인사이트

### 적용할 만한 문제

환경이 단순하고 결과를 자동으로 채점할 수 있으면
agent에게 code를 반복 수정하게 하는 방식을 시험할 만하다.
이때 조정용 data와 최종 평가 data를 분리하고,
최종 평가의 feedback은 agent에게 돌려주지 않아야 한다.

### 개선 탐색의 비용

davesque는 gradient descent는 모든 parameter를 한 번에 조정하지만
손으로 짠 code는 한 줄의 영향을 가늠하기 어렵다고 보았다.[^davesque]
회귀 test가 그 빈틈을 얼마나 메우는지가 확장성을 좌우할 것이다.

---

[^FabCH]: <https://news.ycombinator.com/item?id=51116793>

[^adrianN]: <https://news.ycombinator.com/item?id=51121499>

[^varjag]: <https://news.ycombinator.com/item?id=51116377>

[^langs]: <https://news.ycombinator.com/item?id=51115808>

[^davesque]: <https://news.ycombinator.com/item?id=51118012>
