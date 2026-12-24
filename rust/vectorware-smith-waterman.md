# VectorWare의 Rust Smith–Waterman GPU 벤치마크

원문: [Beating optimized CUDA by 18% with ordinary Rust](https://www.vectorware.com/blog/beating-cuda-with-ordinary-rust/)

HN 토론: <https://news.ycombinator.com/item?id=51025260> (321점, 130개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/pod7yi/beating_optimized_cuda_by_18_with>

GN 토론: <https://news.hada.io/topic?id=39583>

## 요약

VectorWare가 2026년 12월 23일에 공개한 첫 성능 자료다.
이 회사는 Rust 프로그램을 GPU에서 실행하는 도구를 만들고 있다.
글의 주장은 CPU에서 빠르게 만드는
방법으로 쓴 Rust 코드가 GPU에서도 빠르다는 것이다.

근거가 되는 구조는 단순하다.
NVIDIA GPU는 스레드 32개를 warp라는 묶음으로 함께 실행한다.
VectorWare는 Rust의 `std::thread` 하나를 warp 하나에 맞추고,
SIMD lane 하나를 warp 안의 한 칸에 맞춘다.
그러면 스레드를 많이 쓰고, SIMD를 많이 쓰고, 스레드끼리 덜 기다리게 하고,
데이터를 가까이 두라는 CPU의 조언이 GPU에도 그대로 통한다.

해시 함수 라이브러리 `blake3`로 이 과정을 단계별로 보여 준다.
DGX Spark에서 잰 값이다.

| 단계                             | GPU 처리량 | CPU(31.3 GB/s) 대비 |
| -------------------------------- | ---------- | ------------------- |
| 수정 없음                        | 8.1 GB/s   | 0.26배              |
| portable SIMD로 변경             | 76.8 GB/s  | 2.5배               |
| 스레드마다 2 MiB씩 할당          | 95 GB/s    | 3배                 |
| 이어진 메모리를 길게 읽도록 변경 | 103.3 GB/s | 3.3배               |

마지막은 전문가가 만든 CUDA 코드와의 비교다.
단백질이나 DNA 서열의 비슷한 부분을 찾는 Smith–Waterman 알고리즘을 골랐다.
상대는 마인츠 대학교 연구진이 NVIDIA 엔지니어와 함께 만든 CUDASW++ 4.0이다.
Rust 쪽은 CPU용 오픈소스 라이브러리 `hyalite`를 고쳐서 썼다.
단위인 GCUPS는 1초에 계산한 표의 칸 수를 10억 단위로 센 값이다.

| GPU             | CUDASW++ 4.0 | hyalite | 차이 |
| --------------- | ------------ | ------- | ---- |
| GB10(DGX Spark) | 1,629        | 1,925   | +18% |
| H100            | 4,073        | 4,727   | +16% |
| B200            | 4,325        | 5,009   | +16% |
| L40S            | 3,850        | 4,076   | +6%  |
| A100            | 1,694        | 1,758   | +4%  |

바꾼 코드에는 `unsafe`도 GPU 전용 intrinsic도 없다.
B200, H100, A100에서는 전력도 6~14% 적게 썼고,
같은 수정으로 CPU에서도 3배 넘게 빨라졌다.

## 분석

### 성능을 만든 두 번의 수정

제목의 “평범한 Rust”는 원래 있던 CPU 코드를 그대로 돌렸다는 뜻이 아니다.
고치지 않은 `hyalite`는 GPU에서 CPU보다도 느렸다.
CPU별로 쓴 SIMD 코드가 GPU에서는 쓰이지 않아,
warp의 32칸 중 대부분이 놀았기 때문이다.

그래서 두 가지를 고쳤다.
먼저 SIMD 코드를 portable SIMD로 바꾸었다.
다음으로 여러 서열을 한꺼번에 비교해 모든 스레드를
바쁘게 유지하는 CUDASW++의 탐색 방식을 `hyalite`에 구현했다.
따라서 이 비교는 Rust의 알고리즘과 CUDA의 알고리즘을 겨룬 것이 아니다.
같은 발상을 Rust의 표준 스레드와 SIMD로 표현해도 손해가
없는지를 본 실험이고, 다섯 GPU에서 모두 손해가 없었다는 것이 결과다.

### 전용 명령어가 있는 GPU에서 커진 격차

차이는 GB10, H100, B200에서 16~18%이고 L40S와 A100에서 4~6%다.
앞의 셋은 이런 계산을 돕는 DPX 명령어를
도입한 Hopper와 그 뒤에 나온 Blackwell이다.
CUDASW++ 논문은 A100과 L40S에서는 DPX가 하드웨어가
아니라 흉내로 처리된다고 설명한다.[^cudasw]
전용 명령어를 손으로 골라 쓴 쪽이 유리할 것 같은 GPU에서
오히려 Rust의 우위가 컸다는 점이 이 표의 가장 뜻밖인 부분이다.

A100의 4% 가운데 일부는 이 벤치마크에
맞추어 조정한 설정에서 왔고, 그 조정을 빼면 3%다.
“모든 GPU에서 이겼다”는 말은 맞지만, 18%라는 숫자는 가장 유리한 한 대의 결과다.
A100에서는 거의 비겼다고 보는 편이 실제에 가깝다.

### warp를 SIMD로 보는 관점의 범위

HN의 JonChesterfield는 GPU의 warp가 곧 CPU의 벡터 연산 장치라는 점을
알아본 것이 핵심이라고 평가했다.[^JonChesterfield]
CUDA는 warp 안의 한 칸을 스레드 하나로 보게 하지만,
VectorWare는 warp 전체를 스레드 하나로 본다.
SIMD에 익숙한 프로그래머에게는 뒤의 관점이 훨씬 친숙하다.

반대편의 설명도 분명하다.
CUDA 문서는 SIMD가 하나의 제어 흐름을 따르는 반면 SIMT에서는
스레드마다 다른 분기를 따를 수 있다고 구분한다.[^cuda-guide]
david-gpu는 조건 분기가 들어오면 SIMD 코드와
GPU 코드의 작성 방식이 크게 달라진다고 했다.[^david-gpu]
sunnyps는 warp마다 다른 역할을 맡기는 기법과 shared memory를 이용한 준비 작업을
들어, 최고 성능을 내는 GPU 코드는 CPU 최적화의 연장이 아니라고 보았다.[^sunnyps]

Smith–Waterman과 `blake3`는 모든 칸이 거의 같은
계산을 하므로 SIMD 관점에 잘 맞는다.
두 예제의 성공은 이 관점이 규칙적인 계산에서 통한다는 증거이고,
분기가 많은 계산에 대해서는 아직 답하지 않는다.

## 비평

### 공개하지 않은 승리의 이유

글에는 왜 더 빨라졌는지가 없다.
같은 탐색 방식을 썼다면 차이는 메모리 접근, 레지스터 사용,
명령어 배치, 묶음의 크기 가운데 어딘가에서 나와야 한다.
rmetzler는 PTX 수준에서 무엇이 가장 큰 차이를 만들었는지 물었고,[^rmetzler]
같은 취지의 다른 질문에 저자 LegNeato는 이유를 알고
있으며 다음 글을 위해 남겨 두었다고 답했다.[^LegNeato]

이유가 빠지면 독자는 결과를 다른 작업으로 옮길 수 없다.
컴파일러가 좋은 코드를 만든 덕분이라면 다른 Rust 코드도 이익을 얻는다.
표 조각의 크기를 잘 고른 덕분이라면 CUDASW++도 그 값을 바꾸어 따라올 수 있다.
두 경우의 의미는 전혀 다르다.

### GPU 전용 코드가 없다는 말의 단서

본문은 `hyalite`에 GPU 전용 코드가 없다고 말한다.
그런데 글의 보충 설명을 켜면, 대상 GPU마다 lane 폭과 표 조각의
크기를 `cfg`로 고른다는 내용이 나온다.
CPU용 Rust 라이브러리도 흔히 이렇게 하므로 특별한 편법은 아니다.
그래도 세대별 조정이 사라진 것이 아니라 별도의
커널에서 몇 개의 상수로 줄어든 것이다.
이쪽이 더 정확한 설명이고, 유지보수 면에서는 여전히 큰 장점이다.

### 유리한 조건에서 나온 수치

비교는 논문을 따라 질의 20개를 한꺼번에 처리하는 조건으로 했다.
보충 설명에 따르면 질의가 하나일 때는 CUDASW++가 더 빠를 수 있고,
`hyalite`의 우위는 8개부터 온전히 나타난다.
`blake3`도 입력이 96 MiB 이하이면 CPU가 더 빠르다.
스레드를 시작하고 맞추는 비용 때문이다.

이 조건들은 결과를 뒤집지는 않지만 사용할 곳을 정한다.
큰 입력을 모아서 처리하는 작업에는 맞고,
작은 요청에 바로 답해야 하는 작업에는 맞지 않는다.
본문에 있어야 할 정보가 기본으로 꺼진 보충 설명에 들어 있다는 점이 아쉽다.

### 가장 빠른 구현이라는 상대의 자격

VectorWare는 CUDASW++ 4.0을 자신들이 아는 가장 빠른 GPU 구현이라고 소개한다.
하지만 2026년 6월에 CUDASW++의 연구진이 참여한 Accelign 논문이 나왔다.
이 CUDA 라이브러리는 같은 단백질 데이터베이스 검색에서,
8비트 정수를 쓰는 설정으로 평균 12.33 TCUPS를 냈다.
같은 장비의 CUDASW++ 4.0은 평균 6.38 TCUPS였다.[^accelign]

장비가 RTX PRO 6000 Blackwell이라 위 표의 숫자와 직접 견줄 수는 없다.
그러나 같은 상대를 기준으로 한쪽은 최대 1.18배, 다른 쪽은 평균 약 1.9배 빠르다.
“최적화된 CUDA를 이겼다”보다 “CUDASW++ 4.0을 이겼다”가 자료에 맞는 표현이다.

## 인사이트

### 언어보다 큰 데이터 형식의 효과

두 자료를 나란히 놓으면 무엇이 속도를 정하는지 보인다.
언어와 도구를 CUDA에서 Rust로 바꾼 효과는 4~18%였다.
CUDA 안에서 계산 단위를 8비트로 줄인 효과는 약 1.9배였다.
한 번에 처리하는 값의 수가 늘어난 것이 언어의 차이보다 훨씬 컸다.

그렇다면 Rust의 가치는 CUDA보다 몇 퍼센트 빠르다는 데 있지 않다.
이런 큰 개선을 시험하는 비용이 줄어드는지가 중요하다.
다음에 볼 만한 실험은 Accelign의 8비트 방식을 portable SIMD로 옮기는 것이다.
그것이 비슷한 속도를 내면 VectorWare의 주장은 훨씬 강해지고,
크게 뒤처지면 warp를 SIMD로만 보는 관점이 어디서 막히는지 드러난다.

### GPU 연구가 CPU로 돌아오는 경로

이 글에서 가장 새로운 결과는 GPU 순위가 아니라 CPU 쪽에 있다.
GPU를 위해 고친 `hyalite`가 CPU에서도 3배 넘게 빨라졌다.
CUDASW++의 탐색 방식은 원래 CUDA 코드 안에 있어서,
CPU 라이브러리가 쓰려면 누군가 논문을 읽고 새로 구현해야 했다.
한 번 공통의 Rust 코드로 옮기자 두 장치가 함께 이익을 얻었다.

기존의 GPU 최적화는 GPU 안에 머물렀다.
CPU용 코드와 GPU용 코드가 같은 소스라면,
한쪽을 연구한 결과가 다른 쪽의 사용자에게도 간다.
GPU가 없는 연구실이나 노트북에서 `hyalite`를 쓰는
사람도 GPU 최적화의 혜택을 받는다.
두 벌의 구현을 관리하는 팀이라면 속도
순위보다 이 점이 도입을 검토할 더 좋은 이유다.

### 이식성을 막는 CPU 전용 SIMD

두 라이브러리는 모두 수정 없이 GPU에서 정확하게 돌았지만 느렸다.
원인은 GPU를 몰라서가 아니라 CPU에 지나치게 맞춘 SIMD 코드였다.
성능을 위해 특정 CPU의 명령어를 직접 쓴 부분이
다른 장치에서는 통째로 쓰이지 않았다.

Rust에서 이 문제를 푸는 `std::simd`는 아직 nightly에서만 쓸 수 있다.[^std-simd]
npalli는 글의 Mandelbrot 예제를 C++26의 `std::simd`로 옮겨 거의 같은
속도를 얻었고, 표준화에서는 C++가 앞섰다고 지적했다.[^npalli]
VectorWare의 접근이 널리 쓰일지는 그들의
컴파일러만큼이나 이 기능이 언제 안정화되는지에 달려 있다.
성능에 민감한 라이브러리를 새로 만든다면, 계산의 핵심을 특정 CPU의
명령어와 분리해 두는 것만으로도 나중에 GPU로 옮길 여지가 생긴다.

### 상수로 줄어든 세대별 최적화

CUDASW++는 GPU 세대마다 별도의 코드를 두고,
`hyalite`는 같은 소스에서 몇 개의 상수만 바꾼다.
이 차이는 새 GPU가 나올 때 드러난다.
손으로 세대마다 조정하는 코드는 새 GPU가 나올 때마다 누군가 다시 손을 대야 한다.
연구 과제로 만든 소프트웨어라면 논문이 나온 뒤에 그 일을 계속할 사람이 줄어든다.

조정할 것이 폭과 크기 같은 숫자라면 사람이
커널을 다시 쓰는 대신 프로그램이 여러 값을 시험해 고를 수 있다.
최고 기록은 놓치더라도 새 장비에서 쓸 만한 성능에 빨리 닿는 방법이다.
이 장점이 실제로 있는지는 다음 세대 GPU에서
양쪽을 모두 수정하지 않고 다시 재면 알 수 있다.
그때 격차가 벌어진다면 공통 코드의 진짜 장점은 최고
속도보다 오래 유지되는 성능에 있는 셈이다.

NVIDIA도 [CUDA Rust](cuda-rust.md)로 Rust에서 커널을 쓰는 길을 열었다.
그쪽이 GPU용 코드를 Rust로 쓰게 해 준다면,
VectorWare는 CPU용으로 쓴 Rust를 GPU에서 돌리려 한다.
이미 있는 라이브러리를 살리려는 사람과 새 커널을
짜려는 사람에게 필요한 도구가 서로 다르다.

---

[^cudasw]: BMC Bioinformatics, [CUDASW++4.0: ultra-fast GPU-based Smith-Waterman protein sequence database search](https://doi.org/10.1186/s12859-024-05965-6), 2024-11-02

[^JonChesterfield]: <https://news.ycombinator.com/item?id=51025858>

[^cuda-guide]: NVIDIA, [1.2. Programming Model — CUDA Programming Guide](https://docs.nvidia.com/cuda/cuda-programming-guide/01-introduction/programming-model.html), 2026-10-31

[^david-gpu]: <https://news.ycombinator.com/item?id=51027562>

[^sunnyps]: <https://news.ycombinator.com/item?id=51032582>

[^rmetzler]: <https://news.ycombinator.com/item?id=51026256>

[^LegNeato]: <https://news.ycombinator.com/item?id=51026884>

[^accelign]: BMC Bioinformatics, [Accelign: a GPU-based library for accelerating pairwise sequence alignment](https://doi.org/10.1186/s12859-026-06521-0), 2026-06-21

[^std-simd]: Rust, [std::simd - Rust](https://doc.rust-lang.org/std/simd/index.html), 2026-11-25

[^npalli]: <https://news.ycombinator.com/item?id=51026057>
