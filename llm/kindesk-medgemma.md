# KinDesk 로컬 가족 건강 기록 앱

원문: [Build a Local Family Medical Companion (MedGemma 2)](https://ashutoshai.com/showcase/guides/local-family-medical-companion)

HN 토론: <https://news.ycombinator.com/item?id=50787943> (86점, 28개 댓글)

## 요약

2026년 12월 4일에 올라온 가이드로, 가족의 건강 기록을 클라우드 챗봇에
올리지 않고 Mac 안에서만 다루는 앱 KinDesk를 만든 과정이다.
메일에 묶여 있는 암호 걸린 혈액 검사 PDF, 사진첩의 X-ray나 심전도 사진,
옛 채팅에 묻힌 처방전을 진료 10분 전에 급히 찾는 불편에서 출발한다.
앱은 Google MedGemma 2를 로컬 Ollama로 돌리고,
구성원마다 로컬 금고를 따로 두어 PDF나 스캔을 넣고
지표의 추이를 보고 Wi-Fi를 끈 채 한 장짜리 진료 브리프를 인쇄한다.

글은 KinDesk가 개인 기록 정리와 진료 준비 도구이고
FDA 승인을 받은 의료 기기가 아니며 진단용이 아니라고 먼저 밝힌다.
검사 수치의 정규화와 추이 계산은 모델이 아니라 결정적인 로컬 Python과 SQLite가
맡고, 출력은 실제 의사에게 물을 질문과 메모를 준비하는 데 쓰는 것이 목적이다.
7개 장 가운데 1장은 공개되어 있고 2~7장은 이메일로 잠금을 푸는 방식이다.

## 구조와 보호 장치

스택은 세 층이다.
프런트엔드는 React 19와 Vite로, 글꼴과 아이콘과 스타일시트를 모두 번들에 넣어
외부 요청이 없고 Overview, Reports & Scans, Ask KinDesk 세 화면으로 이루어진다.
백엔드는 FastAPI와 SQLite FTS5로 127.0.0.1에만 묶이고
세션마다 `X-KinDesk-Token` 헤더를 쓰며 `connect-src 'self'` CSP를 적용한다.
금고 파일의 권한은 0700과 0600이고
Spotlight가 색인하지 못하게 `.metadata_never_index` 파일을 둔다.
데스크톱 셸은 swiftc로 직접 컴파일한 Swift 5 단일 파일의 WKWebView 앱이어서
2MB 미만이고 Electron 번들(약 300MB)을 쓰지 않는다.

입력 쪽은 PyMuPDF가 암호 걸린 PDF를 메모리 안에서 풀고,
88개 지표를 LOINC와 UCUM 코드로 맞춘 뒤 HL7 FHIR R4 묶음으로 내보낸다.
모델 쪽은 JSON 추출과 도구 호출 채팅을 분리하고, 서버 쪽 도구 네
개(SQLite 이력 조회, 결정적인 임상 공식, 샌드박스 Python 계산 등)를 쓴다.
보호 장치는 세 가지로, 모델이 프롬프트를 보기 전에
로컬에서 위험 증상 키워드를 검사하고, 샌드박스 Python은 AST 허용 목록과
macOS 샌드박스로 네트워크, 파일 쓰기, 금고 읽기를 막으며,
구성원 격리는 서버가 맡아서 어떤 LLM 도구도 `member_id` 인자를 받지 않는다.

## 하드웨어 선택

모델이 스왑 없이 메모리에 머물도록 Mac의 통합 메모리에 맞춰 세 단계를 고른다.

| 메모리   | 모델                                      | 사용 메모리 |
| -------- | ----------------------------------------- | ----------- |
| 12~16GB  | `medgemma2:e4b` (4B 엣지 멀티모달)        | 약 5~8GB    |
| 24~32GB  | `medgemma2:26b` (Q4 quantization MoE)     | 약 17~21GB  |
| 64~128GB | `medgemma2:26b-mlx-bf16` (KinDesk 기본값) | 약 52~58GB  |

사용 메모리는 `num_ctx: 32768`일 때의 값이다.
작은 단계는 검사 수치 추출과 가벼운 이미지 설명에,
가운데 단계는 여러 쪽의 추출과 사고 과정, 도구 호출에, 가장 큰 단계는
quantization 없이 Apple MLX bf16 정밀도로 세밀한 이미지 판독에 맞춘다.

## 두 가지 함정

Ollama는 한 `/api/chat` 호출에서 도구(`tools`)와 JSON 형식(`format`)을
함께 보내면 디코딩에서 충돌해 도구 호출이 조용히 사라지거나 JSON이 깨진다.
글은 추출 호출은 `format`만, 도구 채팅은 `tools`만 쓰게 나누고
두 가지가 함께 오면 코드에서 예외를 내라고 한다.

macOS에서는 Linux의 `RLIMIT_AS` 방식을 옮기면 `python3`이 시작하자마자 죽는다.
macOS가 공유 라이브러리를 위해 큰 가상 주소 공간을 잡기 때문이다.
4장은 이를 AST 허용 목록, `sandbox-exec` 기반 Seatbelt,
부모 쪽에서 50ms마다 `ps`로 RSS를 보는 감시 장치로 대신한다.
이 밖에 12행 버그 표가 있다고 글이 소개한다.

## 비평

### 성능 검증의 부재

HN에서 jmathai는 결과를 어떻게 검증하느냐고 물으며, 1년 전 여러 모델로 의료 상담
권고를 시험했을 때 MedGemma가 통과 점수를 받지 못했다고 적었다.[^jmathai]
JacobAsmuth는 그 문서를 보고 MedCalc-Bench-Verified에서 GPT-5 mini가 74.09%,
MedGemma 2 26B가 72.8%이고, AgentEHR에서는 GPT-5 mini가 26.1로
MedGemma 2 E4B(27.7)와 26B(30.7)에 뒤진다고 알렸다.[^JacobAsmuth]
글 자체는 모델의 의료 정확도를 다루지 않고 수치 정규화와
계산을 결정적 코드에 맡겨 모델의 역할을 줄이는 설계를 택하는데,
이 설계의 효과는 모델이 읽는 이미지와 요약이 맞느냐라는 질문과 별개로 남는다.

### 규제와 책임의 표시

amelius가 FDA 승인을 받았느냐고 묻자 ch4s3은 MedGemma가 의료 기기로
FDA 승인이나 허가를 받지 않았다고 답했다.[^ch4s3]
글도 KinDesk가 진단 도구가 아니라는 점을 처음부터 밝힌다.
그런데 앱은 X-ray, 심전도, 피부 사진의 판독을 기능으로
내세우므로 진단이 아니라 준비 자료라는 선 긋기가 사용 장면에서
지켜지는지는 소프트웨어가 아니라 사용자의 습관에 달려 있다.

### 글의 밀도와 접근 방식

danpalmer는 HN에서 쓸 만한 내용이 있을 수 있어도 주변의 slop 때문에
이해하기 어렵다고 적고, 학습 요약 한 줄에 `<|think|>` 흔적과 EXIF/HEIC 정규화,
0ms 부정 인식 응급 가드레일 같은 말이 몰려 있는 것을 예로 들었다.[^danpalmer]
dyauspitr도 화면이 매우 복잡하다고 했다.[^dyauspitr]
2~7장이 이메일 잠금 뒤에 있어서 글만으로는 설치와 구현의
세부를 따라갈 수 없고, da4id가 물었듯 어떤 하네스(harness)를
썼는지 같은 구성 정보도 공개된 1장에는 나오지 않는다.[^da4id]

## 인사이트

### 모델의 역할을 좁히는 설계

KinDesk는 모델에게 추출과 대화를 맡기고 수치 정규화, 추이 계산,
구성원 격리, 응급 키워드 검사는 모델 바깥의 결정적 코드에 둔다.
모델이 틀릴 수 있다는 가정을 구조에 반영한 것이어서
오류가 생겨도 의료 수치 자체는 코드가 계산한다.
이 방식은 의료가 아닌 개인 문서 도구에도 옮길 수 있다.

### 로컬이 주는 안심의 범위

로컬 실행은 데이터가 밖으로 나가지 않는다는 보장을 준다.
HN에서 giancarlostoro는 의료 분야의 AI가 사용한 모델의 이름과 제작사와
마지막 학습 시점을 공개하고, 제공자가 자체 호스팅하거나 클라우드 호스트로
관리할 수 있게 해야 한다고 적었다.[^giancarlostoro]
KinDesk는 모델을 직접 내려받아 쓰므로 이 조건에 가깝다.
다만 로컬이라는 사실은 프라이버시를 보장할 뿐 정확성을 보장하지 않는다.

### 배포 라이선스의 문제

글의 구성 요소 표는 PyMuPDF의 라이선스를 AGPL 또는 상용으로 적는다.
개인 도구로 쓰는 동안에는 문제가 작지만 앱을 다른 사람에게
배포하려면 AGPL의 조건이나 상용 라이선스를 따져야 한다.
암호 걸린 PDF를 푸는 핵심 부분이 이 라이브러리에 걸려 있어서
앱의 배포 형태가 구성 요소 하나의 라이선스에 영향을 받는 셈이다.

---

[^jmathai]: <https://news.ycombinator.com/item?id=50789242>

[^JacobAsmuth]: <https://news.ycombinator.com/item?id=50789568>

[^ch4s3]: <https://news.ycombinator.com/item?id=50790292>

[^danpalmer]: <https://news.ycombinator.com/item?id=50788730>

[^dyauspitr]: <https://news.ycombinator.com/item?id=50789228>

[^da4id]: <https://news.ycombinator.com/item?id=50788846>

[^giancarlostoro]: <https://news.ycombinator.com/item?id=50789120>
