# Cloudflare의 고객 데이터 학습 관련 문구 변경

원문: [Cloudflare's Responsible AI page stops saying they don't train LLMs on your data](https://news.ycombinator.com/item?id=51016411)

GN 토론: <https://news.hada.io/topic?id=39548>

## 요약

HN 사용자 brushfoot가 2026년 12월 23일에 올린 글이다.
Cloudflare의 책임 있는 AI 안내 페이지에서 문장 하나가 사라졌다고 알린다.
12월 8일의 보관본에는 “우리는 LLM을 직접 학습시키지 않으므로 고객은 자기
데이터가 LLM 학습에 쓰일까 걱정할 필요가 없다”는 취지의 문장이 있었다.[^cf-1208]
12월 15일의 보관본에는 그 문장이 없다.[^cf-1215]
글쓴이는 Cloudflare가 지금 고객 데이터로 어떤 LLM을
학습시키는지 아는 사람이 있느냐고 묻는다.

두 보관본을 비교하면 바뀐 곳은 한 문장이 아니다.
페이지 전체가 다시 쓰였고, 학습에 관한 약속 여러 개가 함께 빠졌다.

| 주제                  | 12월 8일[^cf-1208]                                         | 12월 15일[^cf-1215]                                                   |
| --------------------- | ---------------------------------------------------------- | --------------------------------------------------------------------- |
| LLM 학습              | LLM을 학습시키지 않는다고 여러 번 명시                     | Qwen을 fine-tuning한 Clef, Clef-flash, Clairic을 자체 개발했다고 명시 |
| 고객 콘텐츠와 LLM     | 고객 콘텐츠를 어떤 LLM 학습에도 쓰지 않는다고 명시         | 해당 문장 없음                                                        |
| 고객 콘텐츠와 ML 제품 | 고객 동의 없이는 ML 제품 학습에 쓰지 않는다고 명시         | 해당 문장 없음                                                        |
| 네트워크 데이터       | 콘텐츠가 아니라 트래픽의 패턴을 학습한다고 설명            | Network Data는 Cloudflare의 소유이며 일부를 모델 학습에 쓴다고 설명   |
| WAF                   | 지나가는 데이터의 표본을 WAF 모델 학습에 쓸 수 있다고 명시 | 같은 문장 유지                                                        |

## 분석

### 사실이 아니게 된 문장

가장 단순한 설명은 앞부분이 틀린 말이 되었다는 것이다.
dmk는 Cloudflare가 10월에 Qwen을 바탕으로 만든 Clef와 Clef-flash를
내놓아 “LLM을 학습시키지 않는다”는 말이 더는 맞지 않는다고 설명했다.[^dmk]
새 페이지도 이 모델들을 자체 개발했다고 적으므로 이 설명과 들어맞는다.[^cf-1215]
itake는 직원이 틀린 문구를 발견해 삭제를 요청했을 것이라고 추측했다.[^itake]

### 함께 사라진 뒷부분

논쟁은 문장의 뒷부분에서 갈린다.
brushfoot는 앞부분만 지우고 “고객 데이터가 LLM 학습에 쓰일 걱정은 없다”는 말은
남길 수 있었고, 동의한 경우만 쓴다면 그렇게 적으면 된다고 했다.[^brushfoot]
dmk는 뒷부분이 앞부분을 근거로 삼은 말이라 함께 빠졌을 뿐이고,
고객 데이터를 쓴다는 뜻은 아니라고 답했다.[^dmk-reply]
약속이 사라진 것과 반대 행동을 시작한 것은 다른 일이라는
점에는 두 사람의 말이 어긋나지 않는다.

### Customer Content와 Network Data의 구분

새 페이지를 읽는 열쇠는 두 용어의 차이다.
셀프서비스 약관에서 Customer Content는 고객과 최종 사용자가
서비스로 보내는 데이터, 코드, 이미지 같은 자료이고,
Cloudflare는 서비스 제공에 필요한 범위에서만 쓸 권리를 얻는다.[^cf-terms]
Network Data는 Cloudflare가 서버, 네트워크,
트래픽 데이터에서 만들어 낸 모델과 통계, 분석 결과이며,
서비스를 개발하고 개선하는 데 쓸 권리를 Cloudflare가 갖는다.[^cf-terms]
학습을 허용하는 근거는 뒤쪽에 있고, 옛 페이지는
앞쪽을 쓰지 않는다고 약속해 경계를 분명히 했다.

## 비평

### 질문에 들어 있는 전제

“어떤 LLM을 고객 데이터로 학습시키고
있느냐”는 질문은 학습이 이미 이루어진다고 전제한다.
글이 보인 증거는 문구가 사라졌다는 것까지다.
Cloudflare는 Clef를 발표하면서 고객이 fine-tuning 상품을 쓰는 경우를 빼고는
요청과 응답을 읽거나 저장하거나 학습에 쓰지 않는다고 보장했다.[^clef-blog]
이 보장은 Clef에 관한 것이라 다른 서비스 전체로 넓혀 읽을 수는 없지만,
질문의 전제와는 반대되는 자료다.

### 한 문장에 맞춘 초점

글은 LLM 문장만 짚었지만, 더 넓은 약속은 다른 곳에 있었다.
동의 없이는 고객 콘텐츠를 ML 제품 학습에 쓰지 않는다는 문장은
LLM뿐 아니라 보안 모델에도 걸리는 약속이었다.[^cf-1208]
Clef 출시로 틀린 말이 된 것은 “LLM을 학습시키지 않는다”는 부분이고,
동의에 관한 이 문장은 Clef와 상관없이 유지할 수 있었다.
“사실이 아니어서 지웠다”는 설명이 가장 약해지는 곳이 여기다.

### 안내 페이지와 계약의 차이

UqWBcuFx6NV4r는 안내 페이지는 정식 약관이 아니므로 별일이 아니며,
기업 고객을 상대하는 회사는 약관에 분명히 적는다고 했다.[^uqwbcufx6nv4r]
법적 효력을 따지면 맞는 순서다.
그러나 현재 약관의 해당 조항은 학습이라는 말을 쓰지 않고
“서비스 개선”이라고만 적는다.[^cf-terms]
약관이 넓게 쓰여 있을수록 그 범위를 좁혀 설명하던 안내 문구의 무게는 커진다.

## 인사이트

### 보안 서비스가 안고 있는 긴장

bearjaws는 AI를 쓰는 공격을 막으려면 고객에게서
얻은 데이터로 학습한 모델이 필요하지 않으냐고 물었다.[^bearjaws]
WAF의 가치는 한 고객이 받은 공격을 배워 다른 고객을 지키는 데서 나온다.
옛 페이지도 트래픽 표본으로 WAF 모델을 학습시킬 수 있다고
적었으므로,[^cf-1208] 학습 자체는 새로운 일이 아니다.
달라질 수 있는 것은 모델의 종류다.
점수만 내는 분류 모델과 달리 텍스트를 생성하는
모델은 학습 자료를 그대로 내보낼 위험이 있다.
옛 페이지에는 이 차이를 설명하는 문단이 있었지만
새 페이지에서는 빠졌다.[^cf-1208][^cf-1215]
Clef 계열은 확률이 붙은 분류 결과를 내는 모델이므로,
지금 공개된 자체 모델은 앞쪽에 가깝다.[^cf-1215]

### 삭제가 남기는 정보

회사가 약속을 거두면서 이유를 적지 않으면,
읽는 사람은 가장 나쁜 해석과 가장 무난한 해석을 모두 할 수 있다.
“10월에 자체 모델을 공개해 문구를 고쳤고, 고객 콘텐츠 정책은
그대로다”라는 한 줄이 있었다면 논쟁의 대부분은 생기지 않았을 것이다.
Cloudflare처럼 암호화된 트래픽을 중간에서 풀어 처리하는
회사에는 이런 변경 기록이 정책만큼 중요하다.

### 고객이 할 수 있는 확인

실제로 확인할 곳은 안내 페이지보다 계약이다.
약관과 데이터 처리 부속서에서 Customer Content의 사용 목적이 어디까지인지 보고,
학습에 관한 말이 없으면 서면으로 묻는 것이 순서다.
셀프서비스 약관은 2027년 1월 15일부터 새 판이 적용된다고
공지되어 있어,[^cf-terms] 바뀌는 조항을 견주어 볼 시점이기도 하다.
공급자의 정책 페이지를 주기적으로
보관해 두면 이번처럼 조용히 바뀐 문구도 찾아낼 수 있다.

---

[^cf-1208]: Cloudflare, [Cloudflare’s approach to responsible AI | Cloudflare](https://web.archive.org/web/20261208220914/https://www.cloudflare.com/trust-hub/responsible-ai/), 2026-12-08

[^cf-1215]: Cloudflare, [Cloudflare’s approach to responsible AI | Cloudflare](https://web.archive.org/web/20261215162727/https://www.cloudflare.com/trust-hub/responsible-ai/), 2026-12-15

[^cf-terms]: Cloudflare, [Self-Serve Subscription Agreement | Cloudflare](https://www.cloudflare.com/terms/)

[^clef-blog]: Cloudflare Blog, [Introducing Clef: our open-source decision models, and new RL fine-tuning platform](https://blog.cloudflare.com/clef-decision-models/), 2026-10-01

[^dmk]: <https://news.ycombinator.com/item?id=51017216>

[^itake]: <https://news.ycombinator.com/item?id=51016901>

[^brushfoot]: <https://news.ycombinator.com/item?id=51021585>

[^dmk-reply]: <https://news.ycombinator.com/item?id=51021292>

[^uqwbcufx6nv4r]: <https://news.ycombinator.com/item?id=51017168>

[^bearjaws]: <https://news.ycombinator.com/item?id=51024546>
