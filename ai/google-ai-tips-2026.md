# Google의 2026년 AI 팁 70선

원문: [70 of our most helpful tips and prompts of 2026](https://blog.google/innovation-and-ai/technology/ai/google-ai-tips-2026/)

GN 토론: <https://news.hada.io/topic?id=39829>

## 요약

Molly McHugh-Johnson이 2026년 12월 21일에 Google 블로그에 쓴 모음이다.
Gemini, 검색, Workspace 등에서 올해 소개한 기능 70개를 정리한다.

| 분야        | 예                                                    |
| ----------- | ----------------------------------------------------- |
| 업무        | 음성으로 문서 작성, Sheets 3,000칸 채우기와 출처 표시 |
| 학습        | 검색에서 퀴즈 만들기, Notebook으로 강의 녹음          |
| 개발        | Antigravity, AI Studio, Gemma 4 로컬 실행             |
| 생활        | 구독 결제 찾기, 요리 재료 대체, 가격 추적             |
| 여행과 지도 | Flight Deals, Ask Maps                                |
| 안전        | SynthID Detector, 패스키, 문자 사기 확인              |

개발 항목에는 Gemini Docs MCP와 Agent Skills를 함께 쓰면 2026년 4월 평가에서
통과율이 96.3%였고 정답당 토큰이 63% 줄었다는 수치가 있다.

프롬프트 예시도 실려 있다.

```text
Find all recurring subscription receipts in my Gmail from the last 6 months.
List the service, the monthly cost and the next renewal date.
```

## 분야별 팁

### 업무와 문서

거친 메모를 이력서 항목으로 다듬을 때는 지원 직무와
성과를 함께 주고 강한 동사로 시작해 달라고 한다.
Gmail, Docs, Keep에서는 말로 초안을 쓰고 메일의 정보를 꺼낸다.
Google Meet은 63개 언어 사이의 실시간 음성 번역을 지원하고,
회의록 기능은 한 쪽짜리 Quick notes를 기본으로 만든다.
Sheets의 `=AI` 함수는 요청당 3,000칸까지 칸마다 웹 출처를 달아 채운다.
Docs와 Drive는 Markdown 파일을 변환 없이 편집하고,
Chrome의 Skills는 저장한 프롬프트를 `/`로 다시 실행한다.

### 학습과 자료 정리

Gemini 앱의 notebook은 지난 대화, PDF, 지침을 한곳에 묶는다.
Gemini Notebook은 올린 자료로 슬라이드와 해설 영상을 만들고,
모바일 앱의 녹음기로 강의를 담는다.
Gemini는 달의 위상 같은 개념을 돌려 볼 수 있는 모형으로 보여 주고,
Canvas는 강의 노트를 객관식 퀴즈나 플래시카드로 바꾼다.
Translate 앱의 연습 기능은 발음에 바로 의견을 준다.

### 개발

Antigravity의 Remote Agents는 클라우드 가상 머신에서 따로 돌고,
`/swarm`은 격리된 작업 공간에서 여러 에이전트를 조율한다.
Canvas는 손으로 그린 화면 사진을 웹 앱으로 바꾼다.
AI Studio는 Firebase 연동으로 데이터베이스와 인증을 붙이고
Kotlin과 Jetpack Compose의 Android 앱도 만든다.
Gemma 4는 Apache 2.0이며 E2B, E4B는 휴대 기기에서,
12B는 VRAM 16GB의 노트북에서 오프라인으로 돈다.
Gemini API의 파일 분할 지정은 필요한 쪽,
시트, 구간만 보내 그만큼의 토큰만 과금한다.

### 쇼핑과 생활

Lens로 중고 옷의 연대와 시세를 묻고,
Universal Cart로 여러 상점의 가격 인하와 재입고를 지켜본다.
Price Insights는 현재 가격이 낮은지 보통인지 높은지 알려 준다.
방 사진으로 가구와 색을 상담하고, Google Photos의 옷장 기능으로 옷을 입혀 본다.
조리 중에는 대체 재료를 묻고,
Google Health Coach는 목표와 부상에 맞춰 운동 계획을 조정한다.

### 여행과 지도

AI Mode의 Canvas는 동행, 예산, 속도를 말하면 일정 초안을 만든다.
Flight Deals는 원하는 여행을 말로 설명해 싼 항공권을 찾고,
Ask Maps는 3억 곳의 정보로 대화형 질문에 답한다.

### 사진과 안전

Photos에서는 말로 사진을 고치고 영상을 다시 꾸민다.
Ask Family Link는 채팅으로 자녀 기기의 설정을 바꾼다.
SynthID Detector는 이미지, 영상, 소리의 워터마크를 확인한다.
의심스러운 문자는 Circle to Search로 동그라미를 쳐 묻고,
Recovery Contacts는 계정을 되찾도록 도울 사람을 10명까지 둔다.

## 분석

대부분은 프롬프트 기술보다 제품 안의 기능 안내이다.
메일, 지도, 사진, 지갑 같은 개인 자료를
연결할수록 답이 쓸모 있어지는 구조를 보여 준다.

확인과 승인을 두는 항목도 있다.
Chrome의 자동 탐색과 Gemini 에이전트는
민감하거나 중요한 동작 전에 사용자의 확인을 받는다고 한다.

## 비평

회사 블로그의 자사 기능 모음이라 한계나 실패 사례는 없다.
일부 기능은 유료 요금제, 특정 기기, 특정 지역이 조건이다.
개발 항목의 수치는 자체 평가이며 평가 과제는 설명하지 않는다.

개인 자료를 연결하는 편의의 대가인 접근 범위 관리는
뒤쪽의 보안 점검 항목에서야 다룬다.

## 인사이트

70개를 다 익히기보다 반복하는 일 하나를 골라 시험하는 편이 낫다.
자료를 연결하기 전에는 무엇을 읽게 되는지 확인하고,
연결한 앱은 주기적으로 점검하는 것이 좋다.
