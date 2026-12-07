# Black Forest Labs

<https://bfl.ai/>

## 소개

Black Forest Labs(BFL)는 FLUX 모델을 만드는 시각 AI 연구소다.
홈페이지의 첫 화면은 FLUX 3를 이미지, 비디오,
오디오, 행동 예측을 하나의 모델로 묶은 것이라고 소개한다.
비디오는 시네마틱에 한정되지 않는 다양한 스타일과 네이티브 오디오,
한 번에 최대 20초 클립, 한 번의 생성 안의 여러 샷을 내세운다.
오디오는 프레임과 함께 만들어지는 다국어 음성, 효과음, 환경음이고 선택 사항이다.
이미지는 현실에 근거한 다양한 스타일과 정확한 글자 표현,
복잡한 프롬프트 처리를 말한다.
행동 예측은 시각 관찰과 텍스트 지시를 받아 원하는 물리적 결과를
영상과 로봇 제어 행동으로 예측하는 기능이라고 소개한다.

두 번째 화면은 어디서든 쓸 수 있다는 약속이다.
API로 규모를 키우거나, 오픈 웨이트(open weights)를 자체 인프라에서 돌리거나,
놀이터(playground)에서 실험할 수 있다고 하며 SOC 2와 ISO 27001 배지를 보여 준다.
이 홈페이지에서 읽을 수 있는 소식은 FLUX 3 Image Klein,
FLUX 3 Real World Models, G7 연설, Martin Scorsese 자문 합류 네 건이다.
각각은 [FLUX 3 Image Klein](flux-3-image-klein.md), [FLUX 3](flux-3.md),
[Black Forest Labs 블로그](black-forest-labs-blog.md)에서 이어서 볼 수 있다.

회사 소개 페이지는 BFL을 시각 지능을 위한 최전선 AI 연구소라고 부른다.[^about]
창립팀에 강력한(Latent Diffusion), 접근하기 쉬운(Stable Diffusion),
제어 가능한(FLUX.1) 시각 AI의 개척자가 있다고
하고, 독일 프라이부르크와 샌프란시스코의 연구소에서 일한다고 적는다.[^about]
채용 페이지는 2024년에 설립되었고 기업 가치 32.5억 달러, 조달 자금 4.5억 달러,
Hugging Face 모델 다운로드 8,400만 회 이상이라고 밝힌다.[^careers]

## 제품 구성

| 제품               | 성격                                             | 관련 문서                                   |
| ------------------ | ------------------------------------------------ | ------------------------------------------- |
| FLUX 3 Video       | 텍스트·이미지·영상에서 만드는 비디오, 최대 4K    | [FLUX 3](flux-3.md)                         |
| FLUX 3 Max         | 가장 빠르고 품질 높은 비디오 모델(상업용 가중치) | 아래 소절                                   |
| FLUX 3.1 Image     | API용 이미지 생성·편집, fast와 quality 두 모드   | [FLUX 3.1 Image 출시](flux-3-1-image.md)    |
| FLUX 3 Image Klein | 5.6B 오픈 웨이트 이미지 편집 모델                | [FLUX 3 Image Klein](flux-3-image-klein.md) |
| FLUX 3 Action      | 7B 월드 액션 모델, 오픈 웨이트                   | [블로그 정리](black-forest-labs-blog.md)    |
| FLUX Tools         | 한 가지 작업에 맞춘 전용 엔드포인트              | 아래 소절                                   |
| FLUX.2             | 이전 세대 이미지 모델                            | 아래 소절                                   |

FLUX 3 Max는 비디오 모델 페이지가 가장 빠른 서구의 모델이라며
10초 영상을 12초에 만든다고 소개한다.[^video]
같은 품질에서 Seedance 2.5보다 22배 빠르다고 하며
fal에서 써 볼 수 있다고 안내한다.[^video]
FLUX 3 Video의 기능으로는 텍스트-비디오, 이미지-비디오, 영상 편집, 여러 장면,
다국어 대사, 타이포그래피, 키프레임, 클립을 이어 긴 이야기로 만드는 연쇄,
영상 연장, HD에서 4K까지의 해상도가 나열된다.[^video]
초안 모드는 싼 비용의 빠른 미리보기를 주고,
마음에 드는 초안을 같은 영상으로 완전한 품질로 다시 렌더링한다.[^video]
Nous Research, Picsart, Burda Media, Magnific,
Envato의 담당자 인용이 실려 있다.[^video]

FLUX Tools는 각각 한 작업에 맞춰 조정된 전용 API로,
범용 모델보다 나은 경우가 많다고 소개된다.[^tools]
영상 편집, 2K·4K 영상 업스케일러, 최대 4MP까지 그림 밖을 이어 그리는
아웃페인팅, 마스크한 물체를 그림자까지 지우는 지우개,
최대 네 벌의 옷을 4초 안에 입혀 보는 가상 착용이 있다.[^tools]
맞춤 용도가 있으면 맞춤 미세 조정과 전용 인프라와
통합 지원을 받을 수 있다고 한다.[^tools]

## 가격

가격 페이지는 구독도 좌석 요금도 없이
생성한 만큼만 낸다는 종량제를 내세운다.[^pricing]
FLUX 3.1 Image는 12월 17일까지 50% 할인 중이다.[^pricing]
출력 크기별 가격은 다음과 같고 앞 숫자가 정가, 뒤 숫자가 할인가다.[^pricing]

| 크기 | Fast (정가 → 할인가)   | Quality (정가 → 할인가) |
| ---- | ---------------------- | ----------------------- |
| 1K   | 0.015달러 → 0.0075달러 | 0.03달러 → 0.015달러    |
| 2K   | 0.04달러 → 0.02달러    | 0.06달러 → 0.03달러     |
| 4K   | 0.11달러 → 0.055달러   | 0.28달러 → 0.14달러     |

FLUX 3 Image는 1K에서 0.048달러, 2K에서 0.10달러, 4K에서 0.607달러이고,
FLUX 3 Image Klein은 1K에서 0.009달러, 4K에서 0.036달러다.[^pricing]
FLUX 3 Video는 출력 1초당 가격이 텍스트·이미지-비디오 기준 HD 0.15달러,
풀 HD 0.24달러, 2K 0.28달러, 4K 0.41달러다.[^pricing]
영상-비디오는 같은 순서로 0.21달러, 0.27달러, 0.31달러,
0.45달러이고, 초안 모드는 HD에서 초당 0.06달러다.[^pricing]
업스케일은 Precise가 메가픽셀·초당 0.035달러,
Creative가 0.05달러이고 영상 편집(fast)은 초당 0.03달러다.[^pricing]
이전 세대 FLUX.2는 메가픽셀 단위로 [max] 첫 메가픽셀 0.07달러, [pro] 0.03달러,
[klein] 9B 0.015달러, [klein] 4B 0.014달러, [flex] 0.05달러다.[^pricing]
아웃페인팅, 지우개, 가상 착용, 블러 제거 같은
이미지 도구도 메가픽셀 단위 요금이 따로 있다.[^pricing]

청구 규칙은 이렇다.
출력 크기 단계에 따라 청구되고 단계 사이의 크기는 가장 가까운 단계로 청구되며,
참조 이미지와 프롬프트는 문서의 최대 한도까지 무료다.[^pricing]
거절된 요청, 실패한 생성,
조정(moderation)으로 막힌 결과는 청구하지 않는다.[^pricing]
영상은 출력 초 단위로 올림하며 텍스트·이미지 조건만 쓰면 텍스트-비디오,
영상 입력을 일부라도 쓰면 영상-비디오로 구분한다.[^pricing]

## 이용 방식

엔터프라이즈 페이지는 세 가지 길을 제시한다.[^enterprise]
첫째는 관리형 API로, 데이터 무보존(zero data retention)과 자동 확장,
다중 리전, 전용 엔드포인트를 갖추고 출시 당일 최신 모델에 접근하며
월 20만 건 생성부터 기업 계약이 가능하다고 한다.[^enterprise]
둘째는 자체 호스팅 오픈 웨이트로 FLUX.1 [dev],
FLUX.2 [dev], FLUX.2 [klein] 4B(Apache 2.0)와 9B를 제공하고,
추론이 모두 고객 환경 안에서 돌아 외부 호출이 없다고 한다.[^enterprise]
셋째는 공동 개발로 BFL 엔지니어가 맞춤 모델과 전용 인프라와
워크플로를 함께 만들고 조직 관리와 접근 제어가 있는
화이트라벨 스튜디오 UI도 제공한다.[^enterprise]
Microsoft Azure AI Foundry에서도 쓸 수 있고, SSO(Okta, Azure AD, Google
Workspace 등)와 SOC 2 Type II, ISO 27001, GDPR 준수를 내세운다.[^enterprise]

같은 페이지는 성과 수치를 보여 준다.
오픈소스 이미지 모델로는 Hugging Face에서 가장 선호되고 Artificial Analysis에서
모든 이미지 생성 제공자 가운데 상위 3위라고 한다.[^enterprise]
세계적인 명품 브랜드에서 시즌당 1천 장에서 10만 장 이상으로 처리량이 100배가
되었고, 자산 제작 시간이 수동 2~4시간에서 60초 미만으로 줄었다고 하며
고객이 보고한 결과에 근거한다고 덧붙인다.[^enterprise]

## 라이선스

상업용 가중치 페이지는 모든 FLUX 모델의 가중치를 라이선스하고
맞춤화할 수 있다고 밝힌다.[^commercial]
고객의 인프라에서 고객의 데이터로 학습하고, forward-deployed engineer와
연구자에게 직통 연락을 받는다는 설명이다.[^commercial]
가중치 외에 사전 학습, 중간 학습, 사후 학습 체크포인트를
주는데, 뒤쪽 체크포인트는 그대로 쓰기에 좋고
중간 체크포인트는 고객 데이터에 가장 잘 적응한다고 한다.[^commercial]
시작 방법은 비공개 저장소에서 가중치를 평가하는 평가 접근,
고객 데이터로 BFL 인프라에서 먼저 미세 조정해 보는 호스팅 시범,
GPU 없이 전용 엔드포인트로 받는 맞춤 엔드포인트 셋이다.[^commercial]
미세 조정 플랫폼과 추론·학습 최적화는 별도 추가 상품이다.[^commercial]

오픈 웨이트 라이선스는 네 단계와 합성 데이터용 상품으로 나뉜다.[^licensing]

| 단계         | 대상                     | 모델                                        | 월 이미지 | 도메인   |
| ------------ | ------------------------ | ------------------------------------------- | --------- | -------- |
| Builder      | 개발자와 초기 팀         | FLUX 3 Image Klein, FLUX.2 [klein]          | 1만 장    | 1개      |
| Platform     | 대량 배포 제품 팀        | Klein, FLUX.2 [klein] Base 9B, FLUX.2 [dev] | 10만 장   | 1개      |
| Professional | 에이전시와 서비스 제공자 | Klein, FLUX.2 [dev]                         | 10만 장   | 최대 3개 |
| Enterprise   | 맞춤 조건이 필요한 조직  | 모든 모델과 신규 출시                       | 맞춤      | 맞춤     |

네 단계 모두 미세 조정과 LoRA 권리가 포함되고 Builder,
Platform, Professional은 라이선스 사용자가 10명이다.[^licensing]
합성 데이터 상품은 출력물을 학습 데이터로 쓸 권리를
계약한 용도 범위에서 준다.[^licensing]
FAQ는 출력물의 상업적 사용을 허용하고 BFL이 소유권을 주장하지 않지만
출력물의 내용에 대한 보증은 하지 않는다고 적는다.[^licensing]
표준 라이선스는 모델을 외부에 공개되는
API 엔드포인트로 직접 호스팅하는 것을 허용하지 않고,
Builder와 Platform의 조건은 표준이며 협상할 수 없다고 한다.[^licensing]
기존 고객의 현재 상품은 한 달 뒤까지 유지되고
이후 새 단계로 옮겨야 한다.[^licensing]

## 사용 정책과 책임 있는 개발

책임 있는 AI 개발 정책(2026년 8월 1일 개정)은 공개 전,
공개 중, 공개 후의 세 단계로 설명한다.[^rai]
공개 전에는 Internet Watch Foundation 같은
파트너와 자체 기술로 학습 데이터에서 위험한 콘텐츠를 걸러 내고
사전 학습 뒤에 위험 성능을 평가해 사후 학습으로 줄인다.[^rai]
공개 중에는 호스팅 API에 보안 배포와 허용되지 않는 사용 지침을 두고,
가장 강력한 오픈 모델은 사생활과 생체 정보 관련 법을
어기는 것을 포함한 불법 오용을 금지하는 라이선스로 낸다.[^rai]
공개 후에는 법이 요구할 때 프롬프트, 업로드,
출력에 필터를 적용하고 사용 패턴을 감시한다.[^rai]

이용 정책(2026년 8월 4일 개정)이 금지하는 사용은 구체적이다.[^usage]
동의 없이 실존 인물을 성적이거나 비하하는 방식으로 사실적으로 묘사하기,
아동 성착취물과 비동의 성적 이미지, 유권자를 오도하는 선거용 허위 정보, C2PA
자격 증명이나 워터마크 같은 출처 신호를 없애거나 바꾸기가 들어 있다.[^usage]
군사, 감시, 법 집행 목적과 민감 정보 추정과 생체 처리,
완전 자동화된 결정, EU의 고위험 AI 시스템 구성도 금지된다.[^usage]

## 크리에이터와 자문

크리에이터 프로그램은 이미 FLUX로 만들며 관객이 있는 사람을 모집한다.[^creator]
참가자는 공개 전 모델과 도구에 대한 조기 접근, API 크레딧,
사이트와 놀이터와 소셜의 소개, 개발팀과의 직접 소통을 받는다.[^creator]
Martin Scorsese는 자문으로 합류했고,
페이지는 FLUX로 한 스토리보드 작업 영상을 보여 준다.[^scorsese]
그가 영화 팀에 머릿속 장면을 더 분명하고 효율적으로 전달할 수 있다고
말하며, 회사는 인간의 취향과 가치와 판단을 중심에 둔다고 밝힌다.[^scorsese]

## 비평

### 홈페이지 수치의 범위가 서로 다르다

채용 페이지는 Hugging Face 모델 다운로드를 8,400만 회 이상이라고
적고,[^careers] 상업용 가중치 페이지는 오픈 모델 다운로드를
6억 4천만 회 이상이라고 적는다.[^commercial]
두 숫자는 같은 대상을 서로 다른 범위로 센 것일 수 있지만
어떤 모델과 기간과 출처를 합친 것인지는 적혀 있지 않다.
엔터프라이즈 페이지의 100배 처리량과 60초 미만 같은
수치는 익명의 명품 브랜드 한 곳의 보고에 근거하고,
Hugging Face에서 가장 선호된다는 문구는 기준과 날짜가 없다.[^enterprise]

### 가격이 움직이는 값이다

FLUX 3.1 Image는 정가와 할인가가 병기되고
12월 17일에 할인이 끝나면 가격이 두 배가 된다.[^pricing]
8월의 업스케일 발표 글은 Precise를 메가픽셀·초당 0.07달러, Creative를
0.10달러로 적었는데, 지금 가격 페이지는 0.035달러와 0.05달러로 정확히 절반이다.
같은 서비스의 가격이 글마다 다르면 독자는
어느 쪽이 현재 값인지 직접 맞춰 봐야 한다.

### 오픈 웨이트라는 말이 가리키는 범위가 좁다

홈페이지는 오픈 웨이트를 내려받아 맞춤화하고 어디서든 배포할 수 있다고 소개한다.
그러나 실제 이용은 단계별 월 이미지 수와 도메인 수,
라이선스 사용자 수가 정해진 유료 라이선스이고,
표준 라이선스로는 모델을 외부용 API로 직접 노출할 수 없다.[^licensing]
오픈 웨이트로 알려진 Klein도 가장 낮은 단계인 Builder의
모델에 포함되어 이 체계 안에 있다.[^licensing]
오픈 웨이트와 오픈소스를 같은 뜻으로 읽으면
이용 가능한 범위를 넓게 오해하게 된다.

## 인사이트

### 한 모델을 세 가지 통제 수준으로 판다

관리형 API, 자체 호스팅 가중치, 공동 개발은 고객이 데이터와
인프라에 대해 갖는 통제 수준에 따라 나뉘는 세 단계다.[^enterprise]
단계가 올라갈수록 BFL의 엔지니어 개입과 계약이 커지고
고객이 소유하는 모델의 성격이 강해진다.
같은 FLUX 백본이 이미지 도구의 단가표부터 고객 전용 모델까지 이어지므로 한 번의
연구 투자가 낮은 가격의 대량 시장과 높은 가격의 맞춤 시장에 모두 쓰인다.

### 라이선스의 단위가 좌석에서 도메인으로 옮겨 간다

오픈 웨이트 라이선스는 사용자 수에 더해
도메인(고객 사업체나 하위 자산)을 센다.[^licensing]
에이전시용 단계는 고객 세 곳까지 포함하고 그 이상은 고객별 요금이 붙는다.
이미지 생성이 서비스 제공자의 업무 도구가 되면 값은 모델을 쓰는
사람이 아니라 모델이 대신 일하는 고객의 수에 매겨진다.
이 단위는 생성 이미지 수와 함께 가중치 라이선스의 사용량 척도가 된다.

### 정책의 금지 목록이 제품 범위를 정한다

이용 정책은 군사, 감시, 법 집행, 생체 처리, 완전 자동 의사결정,
EU 고위험 시스템을 금지한다.[^usage]
이 범위는 이미지와 영상 모델을 어디에 쓰면 안 되는지의 목록이면서
어디에 팔 수 있는지의 경계다.
행동 예측과 로봇 제어까지 확장하는 FLUX 3 Action 같은 모델이 이 목록과
어떻게 만나는지는 제품 영역이 넓어질수록 정책이 더 자주 시험받는 대목이다.

---

[^about]: Black Forest Labs, [About](https://bfl.ai/about), 2026-12-07

[^careers]: Black Forest Labs, [Careers](https://bfl.ai/careers), 2026-12-07

[^pricing]: Black Forest Labs, [Pricing](https://bfl.ai/pricing), 2026-12-07

[^enterprise]: Black Forest Labs, [Enterprise](https://bfl.ai/enterprise), 2026-12-07

[^commercial]: Black Forest Labs, [Customize frontier models: License and fine-tune any FLUX models](https://bfl.ai/commercial-weights), 2026-12-07

[^licensing]: Black Forest Labs, [Open weights licensing: Licensing for open FLUX models](https://bfl.ai/open-weights), 2026-12-07

[^video]: Black Forest Labs, [FLUX 3: One Multimodal Model](https://bfl.ai/models/flux-3-video), 2026-12-07

[^tools]: Black Forest Labs, [FLUX Tools - Outpainting, Erase & Virtual Try-On](https://bfl.ai/models/flux-tools), 2026-12-07

[^rai]: Black Forest Labs, [Responsible AI Development Policy](https://bfl.ai/legal/responsible-ai-development-policy), 2026-08-01

[^usage]: Black Forest Labs, [Usage Policy](https://bfl.ai/legal/usage-policy), 2026-08-04

[^creator]: Black Forest Labs, [Creator Program](https://bfl.ai/creator-program), 2026-12-07

[^scorsese]: Black Forest Labs, [Martin Scorsese × Black Forest Labs](https://bfl.ai/martin-scorsese-bfl-advisor), 2026-12-07
