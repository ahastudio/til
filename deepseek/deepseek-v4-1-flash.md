# DeepSeek-V4.1-Flash

원문: [Introducing DeepSeek-V4.1-Flash: smarter, faster, more efficient. – DeepSeek](https://deepseek.com/en/news/deepseek-v4-1-flash/)

HN 토론: <https://news.ycombinator.com/item?id=49639090> (1016점, 574개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=49652039> (44점, 2개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=50129045> (959점, 727개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=50889013> (2326점, 997개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=50890044> (186점, 79개 댓글)

HN 토론: <https://news.ycombinator.com/item?id=50888693> (79점, 18개 댓글)

GN 토론: <https://news.hada.io/topic?id=33477>

GN 토론: <https://news.hada.io/topic?id=35524>

GN 토론: <https://news.hada.io/topic?id=38984>

## 목차

- [요약](#요약)
  - [모델 한눈에](#모델-한눈에)
  - [버전 이력](#버전-이력)
  - [성능 변화](#성능-변화)
  - [1017 모델 카드](#1017-모델-카드)
  - [1017 사용 방법](#1017-사용-방법)
  - [비대칭 구조](#비대칭-구조)
  - [줄어든 KV cache](#줄어든-kv-cache)
  - [API와 모델 정리](#api와-모델-정리)
  - [가격과 배포](#가격과-배포)
  - [검색과 파일 입력 API](#검색과-파일-입력-api)
  - [자동 컴퓨터 조작](#자동-컴퓨터-조작)
  - [프로젝트 구축과 자기 개선](#프로젝트-구축과-자기-개선)
  - [가중치와 로컬 운영](#가중치와-로컬-운영)
- [분석](#분석)
  - [활성 파라미터를 입력과 출력에 다르게 배정한다](#활성-파라미터를-입력과-출력에-다르게-배정한다)
  - [총 파라미터가 늘어서 로컬 실행이 어려워졌다](#총-파라미터가-늘어서-로컬-실행이-어려워졌다)
  - [가격은 직접 서비스와 제3자 제공자가 다르다](#가격은-직접-서비스와-제3자-제공자가-다르다)
  - [같은 구조의 재학습이 이름에 날짜로 남는다](#같은-구조의-재학습이-이름에-날짜로-남는다)
  - [가격이 같다는 사실이 비교의 중심이다](#가격이-같다는-사실이-비교의-중심이다)
  - [갱신의 무게가 비용에서 지연과 자율성으로 옮겨 간다](#갱신의-무게가-비용에서-지연과-자율성으로-옮겨-간다)
  - [사용 경험은 사람마다 갈린다](#사용-경험은-사람마다-갈린다)
- [비평](#비평)
  - [9월 발표문에 수치가 없다](#9월-발표문에-수치가-없다)
  - [가격 인하라는 표현의 기준](#가격-인하라는-표현의-기준)
  - [사용 중 드러난 불편](#사용-중-드러난-불편)
  - [벤치마크가 자사 측정이고 일부가 비공개다](#벤치마크가-자사-측정이고-일부가-비공개다)
  - [평가 기준의 포화를 짚는 시각](#평가-기준의-포화를-짚는-시각)
  - [open-weight라는 표현과 위험 논의](#open-weight라는-표현과-위험-논의)
  - [댓글 구성에 대한 의심](#댓글-구성에-대한-의심)
  - [마이너 업데이트라는 표현은 무엇을 숨기는가](#마이너-업데이트라는-표현은-무엇을-숨기는가)
  - [벤치마크 표는 자체 측정이고 조건이 고르지 않다](#벤치마크-표는-자체-측정이고-조건이-고르지-않다)
  - [출력 길이 단축 주장은 수치 없이 제시된다](#출력-길이-단축-주장은-수치-없이-제시된다)
  - [비교 기준이 갱신마다 바뀌고 이전 버전 안내가 없다](#비교-기준이-갱신마다-바뀌고-이전-버전-안내가-없다)
- [인사이트](#인사이트)
  - [데이터 처리 조건은 가격과 함께 따져야 한다](#데이터-처리-조건은-가격과-함께-따져야-한다)
  - [기술 보고서의 공개 범위가 비교의 대상이 된다](#기술-보고서의-공개-범위가-비교의-대상이-된다)
  - [가격 고정이 비교의 기준점이 된다](#가격-고정이-비교의-기준점이-된다)
  - [호스팅 장벽은 이제 메모리 배치의 문제다](#호스팅-장벽은-이제-메모리-배치의-문제다)
  - [공급자별 지연과 선택지가 남은 변수다](#공급자별-지연과-선택지가-남은-변수다)
  - [체감 품질은 점수보다 지연 시간에서 나온다](#체감-품질은-점수보다-지연-시간에서-나온다)
  - [싼 실행자와 비싼 검토자의 분업이 표준이 되어 간다](#싼-실행자와-비싼-검토자의-분업이-표준이-되어-간다)
  - [open-weight의 압력은 모델이 아니라 제품 계층에서 흡수된다](#open-weight의-압력은-모델이-아니라-제품-계층에서-흡수된다)
  - [이름이 가리키는 버전이 바뀐다](#이름이-가리키는-버전이-바뀐다)

## 요약

DeepSeek-V4.1-Flash는 DeepSeek이 2026년 9월 10일에 내놓은 모델이다.
새 모델 구조 계열에서 가장 작은 크기이며 시각 이해를 기본으로 갖추었다.
이후 10월 17일에 1017 버전, 12월 14일에 1214 버전으로 갱신했고,
지금 `deepseek-flash`라는 이름은 1214 버전을 가리킨다.
각 갱신은 [1017 문서](deepseek-v4-1-flash-1017.md)와
[1214 문서](deepseek-v4-1-flash-1214.md)에서 따로 다루고,
이 문서는 9월 발표부터 1214까지의 흐름을 한곳에 모았다.
웹, 앱, API의 모델이 함께 바뀌었고
호출 방식과 가격은 갱신마다 그대로라고 밝힌다.[^updates]

### 모델 한눈에

| 항목               | 내용                                                       |
| ------------------ | ---------------------------------------------------------- |
| 총 파라미터        | 552B mixture-of-experts                                    |
| 활성 파라미터      | 입력 8B, 출력 16B (causal encoder-decoder)                 |
| KV cache           | 이전 세대 대비 HBM 4분의 1, SSD 저장 공간 8분의 1          |
| 입력               | 텍스트와 이미지, 시각 이해를 기본으로 지원                 |
| API 모델 이름      | `deepseek-flash`                                           |
| 현재 버전          | DeepSeek-V4.1-Flash-1214 (2026년 12월 14일)[^updates-1214] |
| 1214 학습 하드웨어 | Nvidia GPU와 Ascend 950DT[^updates-1214]                   |
| 호출 인터페이스    | Messages, Responses, Chat Completions[^updates]            |
| 요금제             | 피크와 비피크, 비피크는 피크의 50%                         |

### 버전 이력

| 날짜       | 이름                         | 변경                                                                                                                                                                                                                       |
| ---------- | ---------------------------- | -------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| 2026-04-24 | DeepSeek-V4                  | V4-Pro와 V4-Flash를 API에 공개하고 OpenAI ChatCompletions와 Anthropic 인터페이스를 지원한다. 기존 `deepseek-chat`과 `deepseek-reasoner`는 7월 24일까지 `deepseek-v4-flash`의 비사고 모드와 사고 모드를 가리킨다.[^updates] |
| 2026-07-31 | DeepSeek-V4-Flash 정식       | API 공개 테스트를 시작한다. 모델 구조와 크기는 Preview와 같고 후처리만 다시 했다. Responses API를 원생으로 지원하고 Codex에 맞췄다.[^updates]                                                                              |
| 2026-08-13 | DeepSeek-V4-Pro 정식         | 에이전트 능력을 높였다. 사고 강도를 low, high, max로 고를 수 있고 피크와 비피크 요금제를 도입했다.[^updates]                                                                                                               |
| 2026-08-21 | DeepSeek-V4-Flash-Vision-Exp | 실험용 시각 이해 모델이다. 텍스트 능력은 V4-Flash 정식과 같고, 시각 에이전트 벤치마크는 크게 올라 멀티모달 에이전트 능력이 Opus-4.8에 가까워졌다고 한다.[^updates]                                                         |
| 2026-09-10 | DeepSeek-V4.1-Flash          | 새 구조의 첫 모델이다. V4 Flash와 Vision Exp는 종료되고 API 가격이 내려간다.                                                                                                                                               |
| 2026-10-17 | DeepSeek-V4.1-Flash-1017     | 벤치마크가 오르고 작업 시간과 출력 길이가 줄었다. 자체 검색 엔진을 API로 열었다.[^updates]                                                                                                                                 |
| 2026-11-13 | 앱 기능 API                  | 웹 검색, 파일 입력, 링크 읽기, 안전 검증을 API 매개변수로 열었다.[^updates]                                                                                                                                                |
| 2026-12-14 | DeepSeek-V4.1-Flash-1214     | 벤치마크가 다시 오르고 병렬 도구 호출로 소요 시간이 줄었다. computer use를 강화했다.[^updates-1214]                                                                                                                        |

### 성능 변화

변경 기록은 버전마다 벤치마크 점수를 싣는다.[^updates]
9월 10일 출시 버전과 10월 17일 1017 버전은 같은
시험으로 나란히 볼 수 있다.[^updates]

| 시험                                    | 9월 10일    | 10월 17일     |
| --------------------------------------- | ----------- | ------------- |
| HLE (도구 없음, 괄호는 텍스트 부분집합) | 36.8 (39.1) | 42.6 (44.0)   |
| Terminal-Bench 4.0                      | 31.2        | 42.3          |
| DeepSWE v1.1                            | 74.2        | 77.0          |
| ProgramBench                            | 20.3        | 29.1          |
| NL2Repo-Bench                           | 65.4        | 68.2          |
| Automation-Bench                        | 54.8        | 60.5 (v1.0.6) |
| Agents' Last Exam                       | 31.8        | 35.4          |
| Chartography (도구 사용)                | 78.9        | 83.0          |
| BabyVision (도구 사용)                  | 89.6        | 92.5          |
| ZeroBench-main (도구 사용)              | 49.0        | 51.0          |

9월 10일 항목에는 다음 점수도 실려 있다.
GPQA Diamond 90.9, Codeforces 레이팅 3471, MathArena Apex 65.6,
Terminal-Bench 2.1 90.6, Terminal-Bench 3.0 30.0, HLE(도구 사용) 63.9,
CyberGym 88.1, SEC-Bench Pro 62.8, ExploitGym 15.3이다.[^updates]

1017 항목은 Terminal-Bench 4.0을 Claude Code 하네스(harness)로,
DeepSWE를 Mini-SWE-V2 하네스로 측정했고
ZeroBench-main은 Pass@5로 측정했다고 적는다.[^updates-1017]
HLE의 괄호 안 점수는 텍스트 부분집합에서만 시험한 값이다.[^updates-1017]

1214 버전은 시험 판을 바꾸어 다음 점수를 싣는다.[^updates-1214]

| 시험                       | 1214 점수 |
| -------------------------- | --------- |
| Terminal Bench 4.1         | 61.1      |
| Terminal Bench Science 0.1 | 46.5      |
| SWE-sweep                  | 13.1      |
| OSWorld V2.1               | 83.3      |
| THU-ResearchMath           | 65.7      |

coding agent 점수는 Claude Code 하네스(harness)에서 측정했다.
OSWorld V2.1의 점수는 모델이 인터넷에서 답을 찾지 못하도록
네트워크가 없는 82문항 부분집합에서 얻었다.
THU-ResearchMath는 칭화대학교의 연구 수준 수학 문제 65개로
이루어진 비공개 시험 세트다.[^updates-1214]

1017 버전은 성능을 올리면서 작업 시간과 출력 길이를 줄여 여러 하네스에서
성능과 비용의 파레토 최적에 닿았다고 한다.[^updates-1017]
DeepSeek Harness, Tencent CodeBuddy, WorkBuddy에 맞춰 다듬었고,
새 버전에는 DeepSeek Harness 0.2.1-rc.1 이상을 권한다.[^updates-1017]
1214 버전은 총 출력 길이가 이전 버전과 비슷한데,
병렬 도구 호출로 도구 응답을 기다리는 횟수와 시간을 줄여 작업이
끝나기까지의 시간이 크게 짧아졌다고 한다.[^updates-1214]
DeepSeek은 이를 성능과 소요 시간 면에서의
파레토 개선(Pareto improvement)이라고 부른다.[^updates-1214]

### 1017 모델 카드

DeepSeek은 2026년 10월 17일 Hugging Face에
DeepSeek-V4.1-Flash-1017의 모델 카드를 올렸다.[^card-1017]
카드는 이 모델을 DeepSeek-V4.1-Flash의 마이너 업데이트라고
소개하면서도, 추론, 코딩, 에이전트 작업,
시각 벤치마크에서 상당한 개선을 이뤘다고 적는다.[^card-1017]
작업 실행 시간과 출력 길이도 줄여서 여러 에이전트 하네스(harness)에서 성능 대비
비용의 파레토 경계를 앞으로 밀었다는 것이 카드의 핵심 주장이다.[^card-1017]
가중치와 저장소는 MIT 라이선스로 공개되었다.[^card-1017]
Hugging Face 메타데이터는 전체 파라미터를 약 7,632억 개로 적고,
가중치는 FP8과 8비트 정수 텐서가 대부분을 차지한다.[^card-1017]
9월 발표문이 밝힌 총 552B와는 표기된 값이 다르다.
기술 보고서는 9월 V4.1-Flash의 것을 그대로 가리키며,
그 제목은 KV cache 압축의 한계를 밀어붙인다는 내용이다.[^card-1017]

카드가 제시하는 표는 이전 판과 경쟁 모델을 함께 비교한다.[^card-1017]

| 벤치마크                 | 1017         | V4.1-Flash   | K3   | GLM-5.3 | GPT-5.6 Sol | Opus 5 |
| ------------------------ | ------------ | ------------ | ---- | ------- | ----------- | ------ |
| HLE (도구 없음)          | 42.6 (44.0†) | 36.8 (39.1†) | 43.5 | 42.0†   | 44.5        | 56.3   |
| Terminal-Bench 4.0       | 42.3         | 31.2         | 12.6 | 37.9    | 39.9        | 51.8   |
| DeepSWE v1.1             | 77.0         | 74.2         | 67.5 | 66.9    | 73.0        | 74.0   |
| ProgramBench             | 29.1         | 20.3         | 17.5 | 19.0    | 23.0        | 37.0   |
| NL2Repo-Bench            | 68.2         | 65.4         | 58.0 | 58.0    | 56.8        | 75.3   |
| Automation-Bench v1.0.6  | 60.5         | 54.8         | 46.7 | 48.8    | 45.8        | 50.3   |
| Agents’ Last Exam        | 35.4         | 31.8         | 27.6 | 28.5    | 26.7        | 28.6   |
| Apex Bench v1.1          | 72.1         | 64.6         | 47.8 | 56.6    | 54.3        | 65.8   |
| Chartography (도구 사용) | 83.0         | 78.9         | 68.1 | —       | 79.9        | 84.0   |
| BabyVision (도구 사용)   | 92.5         | 89.6         | 85.7 | —       | 88.9        | 94.1   |
| ZeroBench-main (도구)    | 51.0         | 49.0         | 41.0 | —       | 53.0        | 52.0   |

이전 판 대비 상승 폭이 가장 큰 항목은 Terminal-Bench 4.0(31.2에서
42.3)과 ProgramBench(20.3에서 29.1)다.
Opus 5와 비교하면 DeepSWE, Automation-Bench, Agents’ Last Exam,
Apex Bench에서는 앞서지만 HLE, Terminal-Bench, ProgramBench,
NL2Repo-Bench와 시각 벤치마크 세 항목에서는 뒤진다.

### 1017 사용 방법

1017 릴리스에는 Jinja 형식의 채팅 템플릿이 없다.
대신 `encoding` 폴더에 파이썬 참조 구현 `encoding.py`와
테스트 케이스가 들어 있다.
테스트는 멀티턴 대화, 도구 호출, 사고 모드, 수치형 추론 강도,
대화 중간의 시스템 메시지, 이미지가 섞인 입력을 다룬다.[^card-1017]
운영 환경용으로는 deepseek-recipe라는
Rust 라이브러리와 파이썬 바인딩을 따로 공개했다.
Messages, Chat Completions, Responses API 요청을 대화 형식으로 바꾸고,
V4와 V4.1용 프롬프트나 토큰 ID로 인코딩한 뒤,
모델 출력을 다시 완결 응답이나 스트리밍 응답으로 파싱한다.
모델 추론, 도구 실행, HTTP 전송은 호출하는 쪽의 몫으로 남겨 두었다.[^card-1017]

권장 샘플링 값은 다음과 같다.[^card-1017]

| 파라미터         | 값        |
| ---------------- | --------- |
| `temperature`    | 1.0       |
| `top_p`          | 1.0       |
| `context_window` | 1M 토큰   |
| `max_tokens`     | 256K 이상 |

로컬 실행을 위한 가중치 변환과 추론 방법은
`inference` 폴더에 정리되어 있다.[^card-1017]

### 비대칭 구조

모델은 552B 파라미터의 mixture-of-experts이고,
새 causal encoder-decoder 구조로 입력에는 8B, 출력에는 16B만 활성화한다.
새 사전 학습 방법과 더 큰 규모의 강화학습 후처리 덕분에
벤치마크에서 V4-Pro를 포함한 주력 모델을 앞섰다고 한다.

### 줄어든 KV cache

이전 세대와 비교해 V4.1-Flash의 KV cache는 HBM이 4분의 1,
SSD 저장 공간이 8분의 1만 필요하다.
캐시 적중 요금이 에이전트 비용의 큰 몫을 차지하므로,
캐시를 압축하면 그 비용이 크게 준다는 설명이다.

### API와 모델 정리

V4.1-Flash는 시각 이해를 기본으로 지원하며
DeepSeek API에서 바로 쓸 수 있고, 모델 이름은 `deepseek-flash`로 설정한다.
V4-Flash와 V4-Flash-Vision-Exp는 종료되었고, `deepseek-v4-flash`와
`deepseek-v4-flash-vision-exp`는 임시로 V4.1-Flash에 연결된다.
여러 곳의 시험에서 V4.1-Flash가 성능, 비용,
속도, 총 실행 시간에서 V4-Pro를 앞섰다며 V4-Pro를 단계적으로 없앤다.
2026년 9월 14일 04:00 UTC부터 `deepseek-v4-pro` 요청은
V4.1-Pro가 나올 때까지 V4.1-Flash 요금으로 V4.1-Flash에 연결된다.
공식 파트너 WorkBuddy(CodeBuddy 포함)와 OpenCode가 V4.1-Flash를 완전히 지원한다.
같은 날짜의 변경 기록 항목은 9월 14일 이후에도
V4-Pro API 호출 서비스를 계속 제공하고 과금 방식을 바꾸지 않으며,
변동이 있으면 따로 알리겠다고 적는다.[^updates]
발표문의 연결 안내와 변경 기록의 계속 제공 안내가 서로 다르게 읽힌다.

### 가격과 배포

더 효율적인 구조 덕분에 더 많은 사용자를 낮은
비용으로 받을 수 있어 API 가격을 낮춘다고 한다.
수요를 조절하는 피크와 비피크 요금제는 그대로이고,
비피크 요금은 피크 요금의 50%이다.
새 가격은 2026년 9월 10일 04:00 UTC부터 적용된다.
DeepSeek은 오픈소스 커뮤니티와 함께 V4.1-Flash의 추론 지원을 다루고
더 많은 배포 방식을 찾겠다고 하며, GPU 2,000장과
저장소 클러스터 규모의 배포를 계획한다면 문의하라고 안내한다.
발표문은 Hugging Face 모델 페이지와 기술 보고서로 연결된다.

### 검색과 파일 입력 API

10월 17일에 DeepSeek은 웹과 API의 검색을 받치는 자체 검색 엔진을 API로 열었다.
하루에 전 세계에서 수억 건의 검색 요청을 처리하고
웹 페이지 천억 개 규모를 색인하며, 검색 결과 순위를 흐리는
SEO 조작과 낮은 품질의 AI 생성물을 걸러 낸다고 설명한다.[^updates-1017]
11월 13일에는 앱의 대화 기능을 API로 열었다.[^updates]
`deepseek-flash`는 Messages, Responses,
Chat Completions 인터페이스에서 다음 기능을 지원한다.[^updates]

비사고 모드의 웹 검색: `deepseek_web_search` 도구를
켜면 질문에 따라 웹이나 이미지를 검색하고 인용과 함께 답한다.
사고 모드의 깊은 검색: 여러 단계의 추론 중에 스스로 검색하고 링크를 읽는다.
파일 입력: PDF, Office, 이미지 같은 파일을 텍스트로
추출하거나 그림과 글이 섞인 채로 해석해 맥락에 넣는다.
링크 읽기: `deepseek_read_url` 도구를 켜면 사용자 메시지의
링크를 알아보고 페이지 내용을 가져와 답한다.
모델 안전: 안전 검증 매개변수를 켜면 입력과 출력을 검사하고
위험이 걸리면 거절 표지를 돌려준다.

위 기능과 음성 기능은 Search, Fetch, OCR, ASR,
TTS라는 독립 인터페이스로도 부를 수 있다.[^updates]
DeepSeek은 이 API로 만든 시연용 대화 클라이언트도 오픈소스로 냈다.[^updates]
서비스를 외부에 제공하는 개발자는 안전 검증 매개변수를 켜고
콘텐츠 심사와 AI 표시 같은 의무를 져야 한다고 안내한다.[^updates]

### 자동 컴퓨터 조작

1214 버전은 긴 작업을 컴퓨터를 직접 조작해서
수행하는 능력을 집중해서 강화했다고 한다.[^updates-1214]
사용자가 권한을 주고 명확한 지시를 내리면 모델이
백그라운드에서 화면을 읽고 일련의 조작을 이어서 목표를 이룬다.
computer use 능력은 DeepSeek Harness, Codex, Claude Code, OpenCode에서 부를 수
있고, DSH CUA, Trycua, Codex CUA 같은 백엔드 조합에 맞춰져 있다.[^updates-1214]

### 프로젝트 구축과 자기 개선

적은 프롬프트와 참고 자료로 처음부터 프로젝트를 만드는 능력이 계속 좋아졌고,
여기에는 3D 모델링과 영상의 동적 장면 재구성이 포함된다.
모델이 스스로를 학습시키는 데 필요한 연산자 작성,
인프라와 프레임워크 설계 능력도 강해졌다고 한다.[^updates-1214]

### 가중치와 로컬 운영

hgoel은 DeepSeek이 자체 8비트 가중치를 함께 제공한다고 했다.[^hgoel-8bit]
이 모델은 총 552B 규모라서 로컬 운영에는 큰 메모리가 필요하다.
구체적인 장비 구성과 양자화 경험은 인사이트의 호스팅 항목에서 다룬다.

## 분석

### 활성 파라미터를 입력과 출력에 다르게 배정한다

발표문의 핵심은 총 552B에 활성 파라미터를 입력 8B,
출력 16B로 나누는 비대칭 구조다.
irthomasthomas는 이 설계가 engram과 새 인코더·디코더 구조의 결합으로 이전
Flash보다 빠르다고 읽었고,[^irthomasthomas] johnnyApplePRNG는 활성 파라미터가
항상 13B이던 이전과 달리 8B나 14B라서 여전히 Flash라고 했다.[^johnnyApplePRNG]
Alifatisk는 인코더를 넣은 이점은 짐작이 가지만
GPT 계열이 디코더만 쓰게 된 이유가 있지 않겠느냐고 물었고,[^Alifatisk]
Alpha3031은 인코더·디코더 구조가 최전선 규모에서 학습하기 더 어렵다고
알려져 있고 이번에는 층 재사용 같은 것이 다른 듯하다고 답했다.[^Alpha3031]

### 총 파라미터가 늘어서 로컬 실행이 어려워졌다

revolvingthrow는 V4 Flash가 284B였는데 이번에 552B로 거의 두 배가 되어 더는
Flash가 아니고 벤치마크 점수가 오른 것도 당연하다고 지적했다.[^revolvingthrow]
petu는 V4 Flash가 대부분 FP4로 배포되어 160GB였지만 이번에는 FP8로 510GB쯤이라서
듀얼 Spark나 Strix Halo에 맞던 것이 네 대는 있어야 한다고 했고,
늘어난 가중치 대부분이 engram일 수 있다고 덧붙였다.[^petu]
aenis는 RTX PRO 6000 여덟 장이나 Spark 네 대, M5 Ultra 512GB 한 대가 필요하고,
내부는 이미 대부분 FP4라서 절반 크기의 양자화본은 나오기 어렵다고 했다.[^aenis]
GeekNews의 daydreamblend도 Spark 두 대로는
돌리지 못할 것 같아 아쉽다고 썼다.[^daydreamblend]

### 가격은 직접 서비스와 제3자 제공자가 다르다

mmoustafa는 V4 Flash가 $0.10과 $0.25인데 V4.1은 $0.30과
$1.20이라 가격을 낮췄다는 말이 헷갈린다고 했고,[^mmoustafa]
petu는 이는 제3자 제공자의 요금이고 DeepSeek이 직접 서비스하는 V4 Flash는
비피크 때 9월 10일 이후 $0.003 / $0.15 / $0.60이라고 정정했다.[^petu-pricing]
k9294는 캐시 적중 가격이 100만 토큰에 $0.003이라 인터넷으로
100만 토큰을 전송하는 비용보다 싸지 않겠느냐며, 컨텍스트 전송 비용이
총비용을 좌우하게 되면 채팅 완성 API가 낡아질지 물었다.[^k9294]
dgacmu는 대량 대역폭은 매우 싸고 100Gbit 회선을
가득 채우면 기가비트당 비용이 $0.0003 정도라고 답했다.[^dgacmu]
lwansbrough는 출력 가격이 100만 토큰당 $0.16에서
$1.20으로 크게 올랐다고 지적했다.[^lwansbrough]

### 같은 구조의 재학습이 이름에 날짜로 남는다

HN에서 pupppet은 개정 번호가 이상하니 4.2로 올리라고 했다.
vrganj는 중국 정부 규정에서 모델의 “중대한 갱신”은 출시 전에 새 승인이 필요하고
사소한 개정은 필요하지 않기 때문이라고 설명했다.[^vrganj-reg]
akutlay는 규정 때문인지는 모르겠다면서, 근본 구조가 같고
새 데이터로 세 번째 학습한 모델이라고 보았다.[^akutlay-name]
페이지는 이름의 근거를 설명하지 않으므로 두 설명은 모두 독자의 추정이다.
확실한 점은 이름의 날짜(1017,
1214)가 구조가 아니라 후속 학습을 가리킨다는 것이다.
hgoel도 모델 이름의 번호는 구조가 바뀔 때 올리고
1214는 같은 V4.1-Flash 구조의 더 최근 학습 결과라고 설명했다.[^hgoel-version]

### 가격이 같다는 사실이 비교의 중심이다

DeepSeek은 가격이 그대로라고만 적는다.[^updates-1214]
이 한 줄이 댓글의 비교를 이끈다.
small_model은 코드 분석 과제에서 GPT-6.3 Astra와
이 모델을 같은 프롬프트로 시험했더니 속도는 두 배,
비용은 32분의 1에 품질은 비슷했다고 적었다.[^small_model]
이에 2001zhaozhao는 OpenAI가 Astra를 내놓으며 구독 한도를 세 배로 늘려서
그 정도의 할인율이 생겼으므로, 구독을 한도까지 쓰면 API 가격으로
환산한 두 쪽의 비용이 비슷해진다고 반박했다.[^2001zhaozhao]
비용 비교는 구독과 종량제 중 무엇을 기준으로 삼는지에 따라 결론이 달라진다.

dev0p도 점수만 나열한 표는 인상적이지 않고
비용을 함께 봐야 한다고 지적했다.[^dev0p]
irthomasthomas는 SWE-sweep에서 이 모델이 13.1%로 GPT-6.2 Sol(11.6%)을 앞서고,
Terminal-Bench 4.1에서는 Kimi K3.1 Pro(68.2%)와
GPT-6.3 Astra(66.7%)에 이어 61.1%라는 표를 올렸다.[^irthomasthomas-1214]

### 갱신의 무게가 비용에서 지연과 자율성으로 옮겨 간다

1017 갱신은 성능을 올리면서 작업 시간과 출력 길이를
줄여 비용을 내리는 데 무게를 두었다.[^updates]
1214 갱신은 총 출력 길이를 거의 그대로 두고
병렬 도구 호출로 도구 응답을 기다리는 시간을 줄였고,
컴퓨터를 직접 조작하는 긴 작업을 강화했다.[^updates-1214]
ggcr는 도구 호출을 줄이는 일은 하네스가 맡을 줄 알았다며
의문을 냈고,[^ggcr] hgoel은 둘 다 해당하며
모델마다 도구 호출 방식에 선호가 있다고 답했다.[^hgoel-tools]
RomanKornev는 일부 벤치마크가 소요 시간을 중요하게 따지고,
최근 모델은 작업이 얼마나 걸릴지 어느 정도 예측해 오래 걸리는
시험을 매번 돌리지 않고 마지막에 확인한다고 설명했다.[^RomanKornev]
갱신마다 개선하는 축이 달라지므로, 버전을 고를 때는 점수 하나가
아니라 어느 축이 내 작업에 맞는지를 보아야 한다.

### 사용 경험은 사람마다 갈린다

abybaddi009는 OpenRouter와 Claude Code로 1017 버전을 쓰기 시작한 뒤 비용이 줄고
토큰 사용량이 늘었다고 했다.[^abybaddi009]
akutlay는 1017이 많은 작업에서 훌륭했고 OpenCode Go의 월 10달러 한도를
다 쓰기 어려울 정도로 저렴했다고 했다.[^akutlay-bench]
다만 Sonnet과 Opus만 풀 수 있는 작업이 남아 있어서
비용 절감 도구로 쓴다고 덧붙였다.
isqueiros는 1017이 하네스를 부려 쓰는 일에 약했고, 하위 에이전트를
만드는 방법을 문서에서 읽게 하는 데도 애를 먹었다고 말했다.[^isqueiros]

wildcatqz는 의약화학 과제를 이 모델과
Gemini-4-Neon에 같은 조건으로 시켜 보았다.[^wildcatqz]
특허에서 화학 구조를 추출하고 구조-활성 관계를 분석하는 일은 둘 다 잘했고,
논문 수준의 그림은 Neon이 더 나았다고 했다.
rawsyn은 이 모델이 범용 지능보다 코딩에 가까운 모델이라 화학에는 Astra,
Neon, Opus가 낫다고 답했다.[^rawsyn]

adamisnotroman은 약 한 시간 써 본 뒤 이 모델이 병렬 작업 실행과 긴 작업에서
빛나고 1017보다 눈에 띄게 낫다고 적었다.[^adamisnotroman]
dotancohen은 한 시간 안에 시험할 수 있는 긴 작업이
무엇이었는지 물었고,[^dotancohen]
짧은 사용만으로 긴 작업을 평가할 수 있느냐는 반응이 이어졌다.
jklmnopqrstuvw는 자신의 벤치마크에서 1214가 135점 만점에
127.5점으로 소요 43분 16초에 도구 호출 312회였고,
1017은 123.5점에 18분 42초, 220회였다고 올렸다.[^jklmnopqrstuvw]
같은 표에서 Gemini 4 Neon은 133.0점에 도구 호출 68회,
GPT-6.3 Astra는 129.5점에 32회였다.
svachalek은 도구 호출 횟수가 이렇게 차이 나는 이유를 물었다.[^svachalek]
andai는 Claude Code에서 이 모델을 쓰고 있고,
학습된 환경에서 쓰는 것이 자연스럽다고 했다.[^andai]
nvme0n1p1은 OpenRouter 순위에서 이전 DeepSeek 모델이
2위보다 여섯 배 많이 쓰인다고 전했다.[^nvme0n1p1]

## 비평

### 9월 발표문에 수치가 없다

발표문은 “주력 모델을 앞섰다”, “여러 곳의 시험”이라고
말하지만 벤치마크 이름과 점수, 시험한 곳을 싣지 않는다.
기술 보고서로 연결되고 같은 날짜의 변경 기록에는 점수가 실려 있지만,
모두 DeepSeek이 직접 측정한 값이다.[^updates]
kgc는 자신의 내부 평가에서는 4.0 Flash보다 대체로 못하지만 가성비는
여전히 최고라고 했고,[^kgc] XCSme는 이전 V4 릴리스보다 조금 나은 정도이고
3배 비싸며 더 빠르고 토큰 효율이 약간 높다는 비교를 공유했다.[^XCSme]
gunalx는 이 비교 사이트의 벤치마크가 포화되었거나 결과가
일관되지 않아 믿지 않는다고 했다.[^gunalx]

### 가격 인하라는 표현의 기준

발표문은 가격을 낮춘다고 하지만
어떤 모델의 어떤 요금과 비교하는지 밝히지 않는다.
앞의 댓글들이 보여 주듯 이전 Flash와 비교하면 입력과 출력 요금이
오른 것으로 읽는 사용자가 있고, V4-Pro와 비교하면 내린 것이다.
발표문은 V4-Pro를 대체한다는 틀로 읽어야 한다는
mtrovo의 설명이 이 차이를 풀어 준다.[^mtrovo]

### 사용 중 드러난 불편

Tomte는 앱에 영어로 답하라고 덧붙여도 중국어가 많이 나온다고 했고, calgoo는
채팅 페이지와 앱에서만 그렇고 API로는 거의 겪지 못했다고 했다.[^Tomte][^calgoo]
pampas는 퍼즐 평가에서 다른 모델보다 추론 토큰을 많이 쓴다고 했고,
mordae는 활성 파라미터는 적고 총 파라미터가 크므로 관련 정보를
컨텍스트로 옮기려면 토큰이 더 든다고 해석했다.[^pampas][^mordae]
lionkor는 모델에게 이름을 물으면
도구에 따라 Claude나 ChatGPT라고 답한다고 했다.[^lionkor]

### 벤치마크가 자사 측정이고 일부가 비공개다

수치는 모두 DeepSeek이 직접 측정해 게재한 것이다.[^updates-1214]
THU-ResearchMath는 비공개 시험 세트라서 문제를 볼 수 없고,
OSWorld V2.1은 82문항 부분집합으로 줄여 측정했다.
다른 모델과의 비교표는 페이지에 없고, 비교는 댓글의 표에 의존한다.
1017 버전에서 1214 버전으로 오른 폭의
기준이 되는 이전 값도 이 항목에서는 나오지 않는다.

NitpickLawyer는 이전 버전과 견준 표에서 일부 벤치마크가
30퍼센트포인트 넘게 올랐다는 점을 benchmaxxing의 강한 징후로 읽었다.[^nitpick]
이 해석도 추정이어서, 같은 폭의 상승이 일반 능력의
향상일 수 있다는 가능성은 남는다.
akutlay는 오픈 소스 모델 쪽에서 벤치마크가 정보를 거의
주지 않으므로 직접 써 보아야 한다고 말했다.[^akutlay-bench]

bananaquant는 Terminal-Bench 4.1에서 이 모델이 61.1, GPT 6.2 Sol이 61.5,
Claude Opus 5.5가 66.4라는 표를 올렸고, Terminal-Bench Science 0.1에서는
46.5 대 67.1과 63.3으로 격차가 훨씬 컸다.[^bananaquant]
throwaw12는 Terminal-Bench 4.1에서 Gemini Neon이 61.2였다며
이 모델이 그렇게 대단한지 물었다.[^throwaw12]
같은 점수라도 비교 대상을 어디에 두느냐에 따라 평가가 달라진다.

### 평가 기준의 포화를 짚는 시각

seizethecheese는 Flash 같은 모델이 벤치마크에서
체계적으로 저평가된다고 주장했다.[^seizethecheese]
품질, 비용, 속도가 모두 중요한데 벤치마크는 품질의 기준만 계속 올리므로,
최소한의 품질만 필요한 이미 포화된 과제를
처리하는 실제 사용자의 이득이 점수에 드러나지 않는다는 것이다.
Onavo는 Flash 모델이 파레토 프런티어를 옮기는지가 관건이고,
경쟁 상대는 Luna와 Terra급 모델이라고 답했다.[^onavo]
두 의견은 같은 점수표를 비용과 속도의 관점에서 다시 읽자는 점에서 겹친다.

### open-weight라는 표현과 위험 논의

dingaling911은 open-weight가 오픈 소스가 아니라고 지적했다.[^dingaling]
웨이트는 내려받을 수 있는 실행 파일에 가깝고,
오픈 소스는 처음부터 다시 만들 수 있는 저장소라는 비유였다.
arijun은 오픈 모델이 너무 좋아질 때의 위험을 물으며, 특이점에 대한 두려움을
접어 두더라도 나쁜 의도를 가진 사람이 해를 끼치기 쉬워진다고 걱정했다.[^arijun]
페이지는 안전 논의를 다루지 않는다.

### 댓글 구성에 대한 의심

case540은 댓글란이 DeepSeek 직원과 봇으로 가득 찬 것 같다고 했다.[^case540]
inknight는 OpenRouter에서 압도적으로 많이 쓰이는 모델이라 관심 있는
사용자 기반이 강한 것이 당연하다고 답했다.[^inknight]
어느 쪽도 계정 단위의 증거를 내놓지 않았다.

### 마이너 업데이트라는 표현은 무엇을 숨기는가

카드는 마이너 업데이트라고 부르면서 상당한 개선을 내세운다.
HN에서 pmxi는 이 문장을 그대로 인용하며 우스운 대비라고 꼬집었다.[^pmxi]
vrganj는 중국에서 새 주요 릴리스에 광범위한 인증이 필요하기 때문에
연구소들이 버전 번호를 되도록 올리지 않는다고 해석했다.[^vrganj]
이는 vrganj의 추정이지 카드가 밝힌 사실은 아니다.

어느 해석이든 사용자에게 남는 문제는 같다.
같은 이름 아래 동작이 크게 바뀐 버전이 들어오면,
이전 판으로 맞춘 프롬프트와 평가 결과가 그대로 유효한지 알 수 없다.
ilaksh가 동작 방식이 크게 바뀌었으니 4.2로
불러야 한다고 한 것도 이 지점이다.[^ilaksh]
날짜 접미사는 식별자 역할은 하지만, 무엇이 바뀌었는지는 알려 주지 않는다.

### 벤치마크 표는 자체 측정이고 조건이 고르지 않다

표의 모든 숫자는 DeepSeek이 직접 잰 값이다.
일부 경쟁 모델 칸에는 텍스트 전용 점수(†)가 섞여 있고,
GLM-5.3의 시각 벤치마크 칸은 비어 있다.
하네스도 벤치마크마다 다르다.
waximabbax는 가격과 속도를 생각하면 인상적이지만
Artificial Analysis의 독립 검증을 기다리자고 했다.[^waximabbax]

현장 보고는 표보다 엇갈린다.
AmazingTurtle은 C++ 게임 엔진의 변경 200여 파일을 네 에이전트에게 리뷰시켰는데,
DeepSeek V4.1 Flash는 20분 걸려 유효한 P1 하나를 찾았고
GPT 6.1 Sol은 4분 30초 만에 P1 둘과 P2 하나를 찾았다고 적었다.[^AmazingTurtle]
수정 계획에서도 Sol은 128인 버퍼를 여유 있게 256으로 늘렸지만,
DeepSeek은 테스트를 통과시키려고 정확히 191로 맞췄다고 한다.
다만 jdthedisciple이 물었듯 이 비교가 1017 이전 판으로
이뤄졌는지는 분명하지 않다.[^jdthedisciple]
vgalin도 비결정적인 모델을 한 번씩만 돌려서는
결론을 내리기 어렵다고 지적했다.[^vgalin]

### 출력 길이 단축 주장은 수치 없이 제시된다

카드는 작업 실행 시간과 출력 길이를 줄였다고
말하지만 얼마나 줄었는지는 밝히지 않는다.
이 공백을 외부 측정이 메웠다.
apejcic은 이전 가중치와 비교해 추론 강도 1이 이제 실제로 쓸 만해졌고
토큰을 2.5배 적게 내며, 모든 추론 강도에서
전체적으로 토큰이 20% 줄었다고 측정했다.[^apejcic]

반대 사례도 있다.
a11r은 이전 Flash 모델들이 낮은 사고 수준에서는 실패하고 높은 수준에서는 한
자릿수 더 많은 토큰을 썼다며, 이번 판도 평가하겠지만 기대는 낮다고 했다.[^a11r]
bel8은 max 모드가 지나치게 장황하다며 high를 권했는데, Simon Willison의 펠리컨
SVG 테스트가 max에서는 11분, high에서는 1분이 걸렸다는 근거를 들었다.[^bel8]
출력 길이는 추론 강도 설정에 크게 좌우되므로,
설정 없이 제시된 단축 주장은 비교 기준이 빠진 셈이다.

### 비교 기준이 갱신마다 바뀌고 이전 버전 안내가 없다

9월과 10월 항목은 Terminal-Bench 4.0을 공유하지만 12월 항목은
Terminal Bench 4.1로 시험 판을 바꾸고 Automation-Bench도 v1.0.6으로 표기해서,
1214의 점수를 1017과 같은 표에서 바로 견줄 수 없다.[^updates][^updates-1214]
변경 기록은 새 버전이 나오면 `deepseek-flash`로 최신을 쓰라고만 안내하고
이전 버전을 계속 부르는 방법은 적지 않는다.[^updates-1214]
따라서 상승 폭은 DeepSeek의 서술(크게 올랐다)에 기대어 읽게 된다.

## 인사이트

### 데이터 처리 조건은 가격과 함께 따져야 한다

SyneRyder는 OpenRouter로 쓰면 DeepSeek이 프롬프트를 학습에 쓰므로 민감한 작업은
ZDR 같은 정책을 가진 제공자가 나올 때까지 미루라고 했고,[^SyneRyder]
ncmalan은 Ollama Cloud에서 ZDR로 쓸 수 있다고 알렸다.[^ncmalan]
flexagoon은 코딩용이라면 데이터를 주고 더 싸고
좋은 모델을 얻는 쪽이 낫다고 반응했다.[^flexagoon]
싼 요금이 곧 같은 조건의 서비스는 아니므로, 어떤 코드와
문서를 보낼지에 따라 제공자를 가르는 기준이 먼저 필요하다.

### 기술 보고서의 공개 범위가 비교의 대상이 된다

kouteiheika는 DeepSeek의 기술 보고서가 알찬 세부 사항으로
가득한 반면 Anthropic의 시스템 카드는 대부분 안전과 모델 복지로 채워져 있다고
비교했고,[^kouteiheika] bbor는 안전과 복지에 반대하는
태도가 지금 필요한 것이냐고 반박했다.[^bbor]
mrmincent는 의료 분야에서 연구개발비의 30~50%가 안전에 쓰이듯 AI도 비슷한 의무를
둬야 한다고 했고, noosphr는 GPT-2 이후 계속 너무 위험하다는 말을 들어 왔고
이제는 마케팅이라고 받았다.[^mrmincent][^noosphr]
발표문은 이 논쟁에 입장을 내지 않지만,
두 쪽 모두 보고서에 무엇이 실려 있는지를 근거로 삼는다.

### 가격 고정이 비교의 기준점이 된다

모델이 좋아져도 가격이 그대로면 비용당 성능이 곧바로 좋아진다.
이 갱신의 핵심 메시지는 점수보다 이 점이다.
다만 비교 대상의 가격 구조(구독 한도,
종량제)가 서로 달라서 배수로 표현한 비교는 쉽게 뒤집힌다.
결정에 쓰려면 자신의 작업 분량으로 두 가지 요금제를 각각 계산해야 한다.

### 호스팅 장벽은 이제 메모리 배치의 문제다

somewatson은 512GB 비디오 메모리에서 V4는 돌렸지만
V4.1부터는 들어가지 않는다고 했다.[^somewatson]
MrDrMcCoy는 GSQ-RCO quantization으로 256GB VRAM과
256GB 호스트 RAM에서 쓸 만한 속도를 얻었다고 답했다.[^mrdrmccoy]
neoflame는 약 200GB의 engram 표를 SSD에 두면 처리량 손실이 거의 없고
나머지 약 300GB 웨이트가 VRAM에 맞는다고 설명했다.[^neoflame]
같은 모델이 장비에 따라 다른 방식으로 올라간다는 점에서,
직접 운영의 문턱은 모델 크기 하나가 아니라 배치 전략에 달려 있다.
taf2는 RTX PRO 6000 여덟 장 클러스터에서 초당 500토큰으로 돌리며
1017보다 도구 호출 오류가 줄고 응답이 더 간결해졌다고 했다.[^taf2]
seizethecheese는 1017도 오류가 많았지만 빨리 복구했고,
오류 뒤의 빠른 복구가 성공과 상관이 있다고 보았다.[^seizethecheese-errors]
xtardy는 로컬에서 돌릴 Flash급 모델에서는 양자화 뒤의 성능이 더 중요하다고
짚었고,[^xtardy] jononor는 500B를 넘어서 돌리기 쉽지 않은 지금 크기가
아쉬워 예전 크기의 Flash 모델이 다시 나오길 바랐다.[^jononor]
liuliu는 양자화에 2~3일이 더 걸리겠지만
64GiB 이상 메모리의 Mac에서 돌리기 좋은 모델이라고 했고, M5 Ultra에서
프롬프트 처리 약 3,400 tok/s, 생성 약 50 tok/s를 얻는다고 적었다.[^liuliu]
summarity는 OpenRouter 엔드포인트에서 출시 직후 429 오류가
잦았다고 보고했다.[^summarity]

### 공급자별 지연과 선택지가 남은 변수다

akutlay는 Bedrock에 새 DeepSeek 4.1 모델이 아직 없다고 했다.[^akutlay-bedrock]
mkagenius는 DeepSeek 채팅 화면에서 모델을 고를 수 없다고 전했다.[^mkagenius]
같은 모델이라도 어느 경로로 쓰느냐에 따라 버전이 달라질 수 있다.
따라서 도입 전에는 모델 이름뿐 아니라 사용할 공급자가
이 버전을 제공하는지를 확인해야 한다.
Havoc은 출시 한 시간 만에 DeepSeek 자체 엔드포인트의 10분의
1 가까운 입력 요금으로 제공하는 곳이 나왔다고 놀랐고,[^Havoc]
adamisnotroman은 일부 추론 제공자는 요청을 제한하거나 양자화한 버전을
서비스한다고 들었다며 조심하라고 했다.[^adamisnotroman-quant]
싼 요금의 이유가 가중치 정밀도나 처리 제한일 수 있다.

### 체감 품질은 점수보다 지연 시간에서 나온다

OsrsNeedsf2P는 벤치마크에서는 DeepSeek이 Sol이나 Gemini보다 낫지 않지만,
오래 함께 써 보니 왜 더 좋게 느껴지는지 알겠다고 했다.[^OsrsNeedsf2P]
첫째는 공급자들의 초당 토큰 수와 time to first token이고, 둘째는 사고
과정을 볼 수 있고 사이버 보안 검토로 갑자기 막히지 않는다는 점이다.
TheArcane도 빌드 대기 같은 쉬는 시간이 줄고
생각의 흐름을 덜 잃는다고 했다.[^TheArcane]

이것은 모델 비교의 축이 바뀌고 있다는 신호다.
정답률이 일정 수준을 넘으면, 사용자가 사람이
개입하는 반복 루프를 몇 번 돌릴 수 있는지가 생산성을 정한다.
1017이 출력 길이를 줄인 것은 점수보다 바로 이 축에서 의미가 크다.
다만 Betelbuddy가 지적했듯 보이는 사고
과정이 실제 결정 과정이라고 가정해서는 안 된다.[^Betelbuddy]

### 싼 실행자와 비싼 검토자의 분업이 표준이 되어 간다

HN 댓글에서 가장 자주 보인 사용 방식은 DeepSeek Flash가 구현을 맡고
Opus나 Sol 같은 프런티어 모델이 계획과 리뷰를 맡는 구성이다.
ilitirit은 며칠씩 자율적으로 돌린 swarm 실험 끝에 DeepSeek 4.1 Flash에게
엔지니어링을 모두 맡기고 Opus에게는 검토만 시키겠다고 했다.[^ilitirit]
clx75는 상위 모델과 문답으로 `PLAN.md`, `PHASES.md` 같은 계획 파일을
만든 뒤 DeepSeek으로 단계별 구현을 돌리는 방식을 자세히 소개했다.[^clx75]

이 분업은 1980년대 RISC가 걸었던 길과 닮았다.
단순하고 빠른 실행 단위를 많이 돌리고 복잡한 판단은 다른 계층으로
미루는 설계가, 개별 성능이 앞선 단일 설계를 비용에서 이겼다.
AmazingTurtle의 리뷰 실험에서 모델마다 찾은 문제가 하나도
겹치지 않았다는 점은, 여러 모델을 섞는 구성이 비용 절감만이
아니라 검토 범위를 넓히는 수단도 된다는 것을 보여 준다.[^AmazingTurtle]

### open-weight의 압력은 모델이 아니라 제품 계층에서 흡수된다

cmiles8은 open-weight 모델이 이만큼 좋아졌으니 OpenAI와
Anthropic의 사업 모델이 더는 성립하지 않는다고 주장했다.[^cmiles8]
이윤은 모델이 아니라 컴퓨트에 있고, 모델에는 고착성이 없다는 논리다.
그러나 andreimackenzie는 커넥터 생태계, 데스크톱 앱 연동,
브라우저 사용 같은 요소가 이미 고착성을 만들었고
과거의 IBM처럼 안전한 선택이 되었다고 반박했다.[^andreimackenzie]

이 논쟁에서 드러나는 것은 경쟁의 장이 옮겨 간다는 점이다.
모델 단위 성능 격차가 좁혀질수록 폐쇄 모델 회사는 하네스,
연동, 기업 구매 관행에서 가치를 지키려 할 것이다.
1017 카드가 Claude Code 하네스로 Terminal-Bench를 측정했다는 사실 자체가,
하네스가 모델과 분리된 공용 인프라가 되어 가고 있음을 보여 준다.
반대로 jmward01이 말한 규제 장벽 요구가 현실화되면 이 압력은
기술이 아니라 정책으로 다뤄지게 된다.[^jmward01]

### 이름이 가리키는 버전이 바뀐다

`deepseek-flash`는 갱신 때마다 새 버전을 가리키고 웹과 앱도 함께 바뀐다.
이 방식은 사용자가 따로 옮겨 가지 않아도 개선을 받는다는 이점이 있다.
한편 같은 이름의 응답이 갱신 뒤에 달라질 수 있어서,
재현이 필요한 작업은 사용한 버전의 날짜(1017, 1214)를 기록해 두어야 한다.
공급자마다 새 버전을 올리는 시점이 다르다는 점도 이 기록이 필요한 이유다.

---

[^irthomasthomas]: <https://news.ycombinator.com/item?id=49641359>

[^johnnyApplePRNG]: <https://news.ycombinator.com/item?id=49639497>

[^Alifatisk]: <https://news.ycombinator.com/item?id=49640944>

[^Alpha3031]: <https://news.ycombinator.com/item?id=49641063>

[^revolvingthrow]: <https://news.ycombinator.com/item?id=49639317>

[^petu]: <https://news.ycombinator.com/item?id=49639406>

[^aenis]: <https://news.ycombinator.com/item?id=49640554>

[^daydreamblend]: <https://news.hada.io/topic?id=33477#cid65269>

[^mmoustafa]: <https://news.ycombinator.com/item?id=49640803>

[^petu-pricing]: <https://news.ycombinator.com/item?id=49641728>

[^k9294]: <https://news.ycombinator.com/item?id=49642401>

[^dgacmu]: <https://news.ycombinator.com/item?id=49645103>

[^lwansbrough]: <https://news.ycombinator.com/item?id=49640236>

[^kgc]: <https://news.ycombinator.com/item?id=49661769>

[^XCSme]: <https://news.ycombinator.com/item?id=49643125>

[^gunalx]: <https://news.ycombinator.com/item?id=49644253>

[^mtrovo]: <https://news.ycombinator.com/item?id=49640971>

[^Tomte]: <https://news.ycombinator.com/item?id=49639879>

[^calgoo]: <https://news.ycombinator.com/item?id=49640104>

[^pampas]: <https://news.ycombinator.com/item?id=49641101>

[^mordae]: <https://news.ycombinator.com/item?id=49642044>

[^lionkor]: <https://news.ycombinator.com/item?id=49639848>

[^SyneRyder]: <https://news.ycombinator.com/item?id=49640419>

[^ncmalan]: <https://news.ycombinator.com/item?id=49665271>

[^flexagoon]: <https://news.ycombinator.com/item?id=49641968>

[^kouteiheika]: <https://news.ycombinator.com/item?id=49639644>

[^bbor]: <https://news.ycombinator.com/item?id=49640029>

[^mrmincent]: <https://news.ycombinator.com/item?id=49641426>

[^noosphr]: <https://news.ycombinator.com/item?id=49641556>

[^vrganj-reg]: <https://news.ycombinator.com/item?id=50890017>

[^akutlay-name]: <https://news.ycombinator.com/item?id=50889474>

[^small_model]: <https://news.ycombinator.com/item?id=50889518>

[^2001zhaozhao]: <https://news.ycombinator.com/item?id=50896794>

[^dev0p]: <https://news.ycombinator.com/item?id=50889560>

[^irthomasthomas-1214]: <https://news.ycombinator.com/item?id=50889227>

[^abybaddi009]: <https://news.ycombinator.com/item?id=50889145>

[^akutlay-bench]: <https://news.ycombinator.com/item?id=50889261>

[^isqueiros]: <https://news.ycombinator.com/item?id=50890486>

[^wildcatqz]: <https://news.ycombinator.com/item?id=50896933>

[^rawsyn]: <https://news.ycombinator.com/item?id=50897356>

[^nitpick]: <https://news.ycombinator.com/item?id=50889316>

[^seizethecheese]: <https://news.ycombinator.com/item?id=50893886>

[^onavo]: <https://news.ycombinator.com/item?id=50894480>

[^dingaling]: <https://news.ycombinator.com/item?id=50894490>

[^arijun]: <https://news.ycombinator.com/item?id=50890230>

[^case540]: <https://news.ycombinator.com/item?id=50893891>

[^inknight]: <https://news.ycombinator.com/item?id=50894105>

[^somewatson]: <https://news.ycombinator.com/item?id=50892194>

[^mrdrmccoy]: <https://news.ycombinator.com/item?id=50892703>

[^neoflame]: <https://news.ycombinator.com/item?id=50894393>

[^akutlay-bedrock]: <https://news.ycombinator.com/item?id=50889430>

[^mkagenius]: <https://news.ycombinator.com/item?id=50891308>

[^bananaquant]: <https://news.ycombinator.com/item?id=50888844>

[^throwaw12]: <https://news.ycombinator.com/item?id=50889077>

[^ggcr]: <https://news.ycombinator.com/item?id=50889041>

[^hgoel-tools]: <https://news.ycombinator.com/item?id=50889091>

[^RomanKornev]: <https://news.ycombinator.com/item?id=50889202>

[^hgoel-8bit]: <https://news.ycombinator.com/item?id=50894961>

[^xtardy]: <https://news.ycombinator.com/item?id=50890156>

[^taf2]: <https://news.ycombinator.com/item?id=50891608>

[^seizethecheese-errors]: <https://news.ycombinator.com/item?id=50894288>

[^jononor]: <https://news.ycombinator.com/item?id=50894092>

[^adamisnotroman]: <https://news.ycombinator.com/item?id=50890045>

[^dotancohen]: <https://news.ycombinator.com/item?id=50892508>

[^andai]: <https://news.ycombinator.com/item?id=50891935>

[^jklmnopqrstuvw]: <https://news.ycombinator.com/item?id=50895315>

[^svachalek]: <https://news.ycombinator.com/item?id=50895593>

[^Havoc]: <https://news.ycombinator.com/item?id=50895169>

[^adamisnotroman-quant]: <https://news.ycombinator.com/item?id=50895205>

[^nvme0n1p1]: <https://news.ycombinator.com/item?id=50892799>

[^hgoel-version]: <https://news.ycombinator.com/item?id=50889220>

[^updates]: DeepSeek, [更新日志 | DeepSeek API Docs](https://api-docs.deepseek.com/zh-cn/updates/), 2026-12-14

[^updates-1214]: DeepSeek, [更新日志 | DeepSeek API Docs](https://api-docs.deepseek.com/zh-cn/updates/#%E6%97%B6%E9%97%B4-2026-12-14), 2026-12-14

[^liuliu]: <https://news.ycombinator.com/item?id=50131913>

[^summarity]: <https://news.ycombinator.com/item?id=50133197>

[^pmxi]: <https://news.ycombinator.com/item?id=50129204>

[^vrganj]: <https://news.ycombinator.com/item?id=50129544>

[^ilaksh]: <https://news.ycombinator.com/item?id=50131481>

[^waximabbax]: <https://news.ycombinator.com/item?id=50129383>

[^AmazingTurtle]: <https://news.ycombinator.com/item?id=50129977>

[^jdthedisciple]: <https://news.ycombinator.com/item?id=50130616>

[^vgalin]: <https://news.ycombinator.com/item?id=50131808>

[^apejcic]: <https://news.ycombinator.com/item?id=50130421>

[^a11r]: <https://news.ycombinator.com/item?id=50132373>

[^bel8]: <https://news.ycombinator.com/item?id=50131797>

[^OsrsNeedsf2P]: <https://news.ycombinator.com/item?id=50129889>

[^TheArcane]: <https://news.ycombinator.com/item?id=50136968>

[^Betelbuddy]: <https://news.ycombinator.com/item?id=50131059>

[^ilitirit]: <https://news.ycombinator.com/item?id=50130362>

[^clx75]: <https://news.ycombinator.com/item?id=50130128>

[^cmiles8]: <https://news.ycombinator.com/item?id=50131422>

[^andreimackenzie]: <https://news.ycombinator.com/item?id=50136305>

[^jmward01]: <https://news.ycombinator.com/item?id=50132405>

[^card-1017]: Hugging Face, [deepseek-ai/DeepSeek-V4.1-Flash-1017 · Hugging Face](https://huggingface.co/deepseek-ai/DeepSeek-V4.1-Flash-1017), 2026-10-17

[^updates-1017]: DeepSeek, [更新日志 | DeepSeek API Docs](https://api-docs.deepseek.com/zh-cn/updates/#%E6%97%B6%E9%97%B4-2026-10-17), 2026-10-17
