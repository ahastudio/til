# Marlin 루프 모델용 KV 메모리

<https://arxiv.org/abs/2612.39723>

<https://github.com/simeronAI/marlin>

HN 토론: <https://news.ycombinator.com/item?id=51105330> (394점, 107개 댓글)

GN 토론: <https://news.hada.io/topic?id=39958>

## 소개

Marlin은 Simeron Technologies의 Konstantinos Sarantinos와 Gregory Sarantinos가
공개한 PyTorch 라이브러리이자 평가 도구, 공개 모델 묶음이다.
같은 Transformer 블록을 여러 번 도는 루프 모델(looped model)에
매개변수를 늘리지 않고 반복용 KV(key-value) 메모리를 더한다.

## 작동 방식

루프의 중간 은닉 상태(hidden state)는 입력 임베딩 공간에서 벗어나고
같은 토큰 자리를 덮어쓰게 된다고 저자들은 설명한다.

1. 중간 상태를 입력 임베딩의 상위 k개 가중 합으로 되돌리고 크기를 맞춘다.
2. 그 결과를 시작 토큰 바로 뒤의 전용 KV 자리에 써서 다음 반복이 읽게 한다.

논문 초록은 네 가지 공개 루프 모델에서 짧은 미세 조정 뒤 처음 보는
2단계 추론 정확도가 95%를 넘었다고 보고한다.

## 모델

| 모델           | 바탕               | 4비트 크기  | README의 대표 수치                          |
| -------------- | ------------------ | ----------- | ------------------------------------------- |
| Marlin-4B      | Qwen3.5-4B         | 2.6GB       | 6개 시험 평균 66.0%, M4 Max에서 114.9 tok/s |
| Marlin-9B      | Qwen3.5-9B         | 5.3GB       | GPQA Diamond 62.1%, GSM8K 93.2%             |
| Marlin-4B-Dory | NVIDIA Dory 2.0-4B | 2.5GB(추정) | 외부 교사 없이 MATH-500 21.4%에서 70.0%     |

## 실행

```bash
ollama run hf.co/SimeronAI/Marlin-4B --hidethinking
```

README는 llama.cpp 1.2.0 이상이 필요하다고
적고, 생각 토큰을 512개로 제한하는 설정을 안내한다.
저장소에는 평가 원자료 JSON이 들어 있다.

## 분석

### 짧고 속으로 하는 추론

작은 모델은 바로 답하면 여러 단계 문제에서 무너지고,
길게 생각하면 노트북에서 느려진다.
HN에서 저자 CostasSarantino는 추론을 짧고
내부에 두어 그 사이를 메우려 했다고 설명한다.[^author]
2.6GB라는 크기와 속도는 휴대전화와 8GB 그래픽카드에서 의미가 있다.

### 요약 점수의 구성

README의 6개 평균은 Marlin-4B가 66.0%,
Qwen3.5-9B가 68.8%, Gemma 4 12B가 78.0%다.
4GB 이하에서는 앞서지만 더 큰 모델 전부를 이기는 것은 아니다.
LiveCodeBench v6는 27.4%로, 저자도 512토큰 제한의
4B 모델에는 뚜렷한 한계가 있다고 인정한다.
[^author-limit]

## 비평

### 비교 조건

비교 모델은 모두 생각 과정을 끈(No-Think) 설정으로 평가했고,
Marlin에는 512칸의 제한된 추론 자리가 주어졌다.
직접 답하는 모델끼리의 비교라는 뜻은 있으나 추론에 쓴 계산량은 같지 않다.
vegnus는 비교 대상이 대체로 오래된 모델이라고 지적한다.[^vegnus]

### 실제 작업 성능

tharkun__은 작은 웹 앱에 기능 하나를 넣는
과제와 기록 요약에서 써 본 뒤 속도는 뛰어나지만 여러 파일을 다루며
규칙을 따르는 코딩에는 부족했다고 적는다.[^tharkun]
벤치마크 평균은 도구 호출과 긴 작업의 안정성을 말해 주지 않는다.

## 인사이트

### 메모리를 주는 위치가 추론 방식을 바꾼다

매개변수를 늘리지 않고 중간 상태의
저장 방식만 바꾸어 효과를 냈다는 점이 눈에 띈다.
작은 모델의 개선 여지가 크기 말고 구조에도 있다는 신호다.

### 로컬 모델은 자기 작업으로 재야 한다

go_elmo는 프레임워크 하나에 특화한 8~16B 모델을
로컬에서 오래 쓰는 방식이 과소평가돼 있다고 본다.[^go_elmo]
어느 쪽이든 선택 전에 자기 저장소의 작은 과제 몇 개로
결과를 확인하는 편이 공개 평균보다 믿을 만하다.

---

[^author]: <https://news.ycombinator.com/item?id=51105331>

[^author-limit]: <https://news.ycombinator.com/item?id=51106008>

[^vegnus]: <https://news.ycombinator.com/item?id=51105938>

[^tharkun]: <https://news.ycombinator.com/item?id=51109031>

[^go_elmo]: <https://news.ycombinator.com/item?id=51105831>
