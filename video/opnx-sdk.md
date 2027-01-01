# OPNX SDK 영상 관제 개발 도구

<https://www.opnx.kr/>

<https://github.com/OPNXLabs/opnx-lib>

<https://github.com/OPNXLabs/opnx-ui>

<https://github.com/OPNXLabs/opnx-ai>

<https://github.com/OPNXLabs/opnx-samples>

Show GN: [OPNX SDK - C#/.NET 기반 영상 처리·스트리밍·관제 UI·AI 분석 SDK](https://news.hada.io/topic?id=40008)

## 소개

OPNX SDK는 C#/.NET으로 VMS와 관제 솔루션을 만드는 개발 도구다.
개발자는 영상 관제를 오래 개발하면서, 카메라 영상을 화면에 띄우는
일에도 많은 영상 지식이 필요하고 UI까지 직접 만들어야 해서 시작했다고 한다.
NuGet package와 source를 공개했으며 preview 단계다.

## 개발사

OPNX는 분야별 맞춤형 시스템 구축, 분야 간 협업을 통한 기술 확장,
고품질 open source 공유를 내세운다.
관심 분야로는 AI, edge computing, 영상 보안,
SaaS, open platform, hybrid architecture를 든다.

소개 page의 원칙은 사람을 생각하는 제품이다.
data를 지배하지 않고, 해석을 강요하지 않으며, 판단을 대신하지 않겠다고 쓴다.
화려함보다 정직함을, 기능의 수보다 더 나은 이해를 택하고,
사용자를 훈련시키지 않는 interface를 만들겠다고 한다.
가치로는 소유보다 공유, 완성보다 개선, 현상보다 본질을 꼽는다.

## 구성

| 구성         | 역할                                                 |
| ------------ | ---------------------------------------------------- |
| OPNX.Lib     | FFmpeg 처리, RTSP/WebRTC, ONVIF, 통신, data 관리     |
| OPNX.UI      | WPF 다채널 viewer, timeline, 2D map, theme           |
| OPNX.AI      | ONNX Runtime 기반 YOLO 검출, 분할, 자세, 분류        |
| OPNX Samples | 실행 가능한 source 예제 9종과 Windows 실행 파일      |
| OPNX.V       | 같은 토대로 만든 비공개 VMS/NVR 제품, 상용화 준비 중 |

OPNX.AI에는 model, 가중치, tracking, re-ID가 들어 있지 않다.
RTSP와 WebRTC 예제는 생성한 demo 영상으로 camera 없이 시험할 수 있다.

## OPNX.V

OPNX.V는 영상 기능이 필요하지만 영상 platform 기술이 없는
서비스를 겨냥한 개방형 영상 infra platform이다.
영상의 수집, 관리, 분석, 연동, 확장을 한 platform에서 다룬다고 소개한다.

| 기능          | 내용                                          |
| ------------- | --------------------------------------------- |
| smart viewer  | 상황과 맥락에 따라 필요한 영상을 빠르게 탐색  |
| 개방형 연동   | RTSP, WebRTC, API로 여러 장비와 system을 연결 |
| 통합 영상관리 | 실시간 monitoring부터 녹화와 재생까지         |
| platform 확장 | API 기반 개방형 구조로 기능과 서비스를 추가   |
| AI 영상 분석  | 객체와 event를 분석해 의사 결정을 지원        |
| workspace     | 산업에 맞춰 바꾸는 사용자 중심 작업 환경      |

설계 방향은 사용자의 사고 흐름을 따르는 EASY, AI가 상황을 읽어 판단을 돕는
SMART, 환경 변화에 맞춰 넓히는 FLEXIBLE의 세 가지다.

## license

저장소의 OPNX License는 학습, 평가,
연구, 시험 등 비상업 용도만 허용한다.[^license]
업무나 production 환경, 고객 대상 서비스, 상용 제품에
쓰거나 재배포하려면 사전 서면 허가가 필요하다.[^license]
기업의 내부 평가는 production이 아닌 검증에 한해 허용한다.[^license]
FFmpeg native binary는 이 license에 포함되지 않는다.[^license]

## 분석

### 부품과 제품을 함께 보이는 구성

library, control, 예제를 나누고 그것으로 만든 제품을 함께 제시한다.
연동 시험이 어려운 관제 분야에서 동작하는 예제는 평가 시간을 줄인다.

### coding AI를 고려한 공개

개발자는 source를 함께 공개하면 영상 경험이 적은 개발자도
AI coding 도구로 자기 분야의 솔루션을 만들기 쉽다고 본다.
문서는 생성한 code를 실제 package API와 대조하라고 덧붙인다.

### 판단을 돕는 영상 platform

개발사는 AI가 판단을 대신하지 않고
도와야 한다는 원칙을 제품의 상황 중심 설계에도 적용한다.
관제에서는 오탐과 누락의 책임이 운영자에게 남으므로,
분석 결과의 근거를 화면에서 확인할 수 있는지가 이 원칙의 시험대가 된다.

## 비평

### open source가 아닌 공개

source를 볼 수 있어도 상용 사용은 허가 대상이다.
소개 글의 “소스코드 공개”만 보고 제품에 넣으면 조건을 어기게 된다.

### 공유라는 표현과 license

site는 고품질 open source 공유와 소유보다 공유를 내세우지만,
저장소의 license는 비상업 용도로 제한된다.
상업적 이용을 막는 조건은 일반적인 open source 정의와 맞지 않으므로,
source-available이라고 밝히는 편이 혼동을 줄인다.

### preview의 빈자리

현장 검증, 외부 장비 연동, 저장과 권한 정책은 사용자가 맡아야 한다.
처리 channel 수나 지연 같은 성능 수치가
없어 대규모 관제에 맞는지는 판단하기 어렵다.

### 제시되지 않은 성능 수치

OPNX.V 소개는 low latency와 계층 구조를 제목으로 내걸지만
지연 시간, 동시 channel 수, 지원 codec, 가격은 제시하지 않는다.
도입을 검토하는 쪽은 이 수치를 개발사에 직접 요청해야 한다.

## 인사이트

### 도입 전 확인 순서

license 조건과 상용 가격을 먼저 확인하고, 실제 camera의
codec과 ONVIF profile로 예제를 돌려 보는 것이 순서다.
AI 검출을 붙일 때는 model 자체의 license도 따로 검토해야 한다.

---

[^license]: OPNX, [OPNX License](https://github.com/OPNXLabs/opnx-lib/blob/master/License.txt)
