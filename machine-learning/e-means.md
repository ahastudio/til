# e-means: k-means 개선 알고리즘

원문: [e-means: 10x faster k-means at equal loss - Blog](https://e-means.github.io/)

HN 토론: <https://news.ycombinator.com/item?id=50429734> (522점, 93개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/rnmylu/e_means_10x_faster_k_means_at_equal_loss> (7점, 0개 댓글)

GN 토론: <https://news.hada.io/topic?id=36907>

## 요약

### 무엇을 내놓았는가

Meta FAIR의 Swann Bessa가 공저자 Pierre-Emmanuel Mazaré, Gergely Szilvasy,
Hugo Touvron, David Picard, Matthijs Douze, Hervé Jégou와 함께 e-means를
공개했다.
글은 이를 Lloyd 알고리즘(k-means의 표준 갱신)을 대체하는 현대적이고 견고한
k-means 알고리즘이라고 소개하며, 에폭과 실제 실행 시간이 모두 약 10배 빠르고
손실은 더 낮다고 한다.
논문은 arXiv에 있고 코드는 Faiss 저장소의 `contrib/e_means`에 있다.
글이 내세우는 수치는 이렇다.
Lloyd가 25에폭에서 얻는 시험 손실보다 낮은 손실에 1.2에서 3에폭 만에 이르고,
처음부터 끝까지 재면 GPU에서 최신 Lloyd 구현(Flash-KMeans) 대비 10에서 45배,
CPU에서 Faiss 대비 8에서 15배 빠르다.

### 방법

k-means는 점 집합에서 각 점과 가장 가까운 중심 사이의 평균 제곱 거리를 최소로
하는 k개의 중심을 찾는 문제다.
글은 k-means가 전체 배치 최적화가 여전히 널리 쓰이는 드문 문제라고 보고,
미니배치 방법이 있어도 대부분 1967년 MacQueen의 갱신 규칙에 기반한다는 점에서
출발한다.
e-means는 각 클러스터의 합과 개수를 지수 이동 평균(EMA)으로 갱신하는 미니배치를
쓴다.
구성 요소는 다음과 같다.

| 구성 요소          | 내용                                                                             |
| ------------------ | -------------------------------------------------------------------------------- |
| 이동 평균 갱신     | 미니배치마다 클러스터의 개수와 합을 갱신하고 중심은 그 비율이다                  |
| 튜닝 없음          | 배치 크기와 스텝 크기를 스케일링 법칙에서 자동으로 정한다                        |
| 시작과 끝          | 새로운 초기화와 마무리(마지막 에폭의 정확한 평균으로 끝남)                       |
| 코사인 스케줄      | 스텝 α가 α0에서 0.1α0로 줄어든다                                                 |
| 죽은 클러스터 부활 | 크기가 기준 미만인 클러스터를 큰 클러스터를 쪼개 되살린다                        |
| 특화 커널          | GPU 커널이 가장 가까운 중심 배정을 한 번에 묶어 에폭 절감을 실행 시간으로 옮긴다 |

### 근거로 든 것

글은 24개 임베딩과 합성 데이터셋 설정에서 검증했고,
영상용으로 16개 데이터셋(10만에서 1억 점)에서 234개 설정을 돌렸다고 한다.
VIBE 벤치마크의 11개 임베딩 데이터셋에서는 Lloyd가 25에폭에서 얻은 시험 오차에
1.6에서 2.4에폭이면 닿는다고 하고,
H100 한 장에서 1천만 벡터, 65,536 클러스터일 때 순수 PyTorch Lloyd의 25에폭이
142에서 155초, Flash-KMeans가 14에서 22초라고 적는다.
장난감 데이터 200회 시행에서 Lloyd는 나쁜 배치에 갇히는 비율이 26%, 43%,
15.5%, 46%이고 e-means는 3.5%, 4%, 0%, 0%라고 한다.
죽은 클러스터 시험에서는 DEEP 100만 벡터에 클러스터 16,384개, 5에폭에서
비례 분할 방식이 죽은 클러스터 47개(0.3%)로 EnCodec의 배치 재표집(2,343개,
14.3%)과 부활 없음(4,313개, 26.3%)보다 훨씬 적다고 한다.
같은 시험의 SIFT 100만 벡터에서는 비례 분할이 죽은 클러스터 10개(0.1%), 배치
재표집이 750개(4.6%), 부활 없음이 2,080개(12.7%)였고, 클러스터 크기의 불균형도
1.186, 1.233, 1.404로 갈렸다.

### 균형 e-means와 사용법

원문은 e-means 위에 클러스터 크기를 같게 만드는 균형 e-means(Balanced e-means)를 따로 소개한다.
검색 인덱스의 리스트처럼 같은 크기의 클러스터가 필요한 용도를 위해 클러스터마다
학습되는 편향 하나를 더하는 방식이다.
클러스터에 점이 너무 많으면 편향이 내려가고 너무 적으면 올라가 크기가 고르게
되며, 비용은 일반 e-means와 비슷하다고 한다.
검색 인덱스로 쓰면 시험한 30개 설정 모두에서 Lloyd보다 재현율이 높고 질의 시간을
예측하기 쉽다고 적는다.

사용법은 Faiss의 `from faiss.contrib.e_means import Emeans`로 `Emeans(d, k,
nepochs=T)`를 만들어 `train(x)`로 중심과 라벨을 얻는 형태이고, 에폭 기본값은
5다.
`x`는 PyTorch 텐서이며 NumPy용은 `NumpyEmeans`다.
HN에서 저자는 Faiss에서 `Kmeans(d, k).train(x)`를 부르던 자리에 `Emeans(d,
k).train(x)`를 넣으면 된다고 설명했다.[^swann_bessa-dropin]

arXiv 초록은 e-means가 Lloyd의 25에폭 손실을 1.4에서 2.6에폭 만에 넘어서고
k-means++까지 자주 이긴다고 쓴다.
100억 개의 DINO 임베딩을 1,600만 개 클러스터로 나누는 데 2.5에폭이 들었다는 예도
든다.[^arxiv-emeans]

## 분석

### 문제의 틀을 바꿨다

Lloyd는 한 번의 갱신이 데이터 전체를 훑는 극단적인 설정이다.
글은 이를 배치가 전부이고 스텝이 1인 e-means의 한 점으로 보고,
배치와 스텝 전체를 격자로 훑은 결과 손실이 낮은 영역이 대각선 띠를 이루며
Lloyd는 그 띠 바깥의 모서리에 있다고 보인다.
그래서 이 알고리즘의 주장은 새 갱신 규칙이라기보다 Lloyd가 최적 설정에서 멀리
떨어진 극단이라는 재해석이다.

### 지수 이동 평균이 경사 하강보다 안정적이라는 선택

경사 하강으로 하는 미니배치 k-means는 이전 연구에서 Lloyd를 이긴 적이 있지만
큰 학습률에서 불안정했다고 글은 말한다.
이유를 EMA는 중심이 배정된 점들의 볼록 껍질(convex hull) 안에 항상 머물지만
경사 하강은 그 밖으로 넘칠 수 있기 때문이라고 짐작한다.
최적 설정끼리 비교하면 경사 하강이 이동 평균보다 DEEP에서 1.6%, SIFT에서 0.4%
높게 끝난다.

### 하이퍼파라미터를 법칙으로 대체한다

배치 크기 B와 스텝 α0를 문제의 크기(n, k, 에폭 T)에서 계산하는 두 개의 스케일링
법칙(기본 법칙과 품질 법칙)을 적합했다고 한다.
보류한 데이터셋(SIFT, SPACEV, VIBE의 arXiv와 AG-News)에서 격자 최적 대비
후회(regret)가 0.07%에서 0.2%이고 결정계수(R²)가 0.95와 0.96이라고
표로 적는다.
이 법칙 덕분에 사용자가 Lloyd와 같은 수의 입력만 주면 된다.

### 지역 최솟값에서 탈출하는 것이 품질 이득의 한 설명이다

글은 미니배치의 잡음 섞인 갱신이 최적화 지형을 더 탐색해 지역 최솟값에서
빠져나오고, 항상 줄어드는 Lloyd의 손실은 찾은 지역 최솟값을 이용만 한다고
설명한다.
같은 출발점에서 Lloyd가 작은 덩어리에 중심 둘을 두고 큰 덩어리를 비우는 함정에
빠질 때 e-means는 몇 에폭 안에 빠져나온다고 장난감 예시로 보인다.

## 비평

### 비교 대상의 선택이 기준선을 낮출 수 있다

HN에서 한 사용자는 이 방법이 특별히 새롭지 않고 미니배치 k-means와 EWA 갱신은
오래전부터 있었다며, 새로운 기여는 개선 정도를 측정하고 코드를 낸 것인 듯하다고
썼다.[^saagarjha]
이어 Lloyd를 이기는 것은 매우 낮은 기준이고,
병렬화와 실행 시간 이득을 주장한다면
데이터와 병렬성이 커질 때 알고리즘이 어떻게 확장되는지가 중요한데,
통신 비용이 지배하게 되면 갱신 횟수를 줄이는 이득이 줄어든다고
주장했다.[^saagarjha]
이 지적은 글이 다루지 않은 규모에서의 한계를 짚는다.
다만 글이 인용한 비교 대상 중 GPU의 Lloyd 구현(Flash-KMeans)은 2026년의
최신 연구이고, 순수 PyTorch Lloyd와의 시간 차이(142에서 155초 대 14에서 22초)도
함께 보여 줘 약한 기준선만 쓴 것은 아니다.

### 스케일링 법칙은 사후 적합이라는 의심을 받는다

한 사용자는 에폭 절감은 멋지지만 하이퍼파라미터 법칙은 사후에 맞춘 것처럼
느껴진다고 썼다.[^bashhq_r]
다른 사용자는 법칙의 직관을 물었다.[^porridgeraisin]
글은 보류한 데이터셋과 보류한 크기에서 후회가 작다고 보이지만,
이 법칙이 임베딩의 종류가 다른 영역(예를 들어 매우 높은 차원의 희소 데이터)에서
유지되는지는 표에 없다.

### 모든 문제에 이기는 것은 아니다

한 사용자는 구 표면의 정이십면체 등면적 메시를 Lloyd로 완화하는 취미 프로젝트에
e-means를 적용해 보았으나 이 용도에서는 더 낫지 않았다고 보고했다.
e-means가 이기는 곳은 큰 데이터를 훑는 횟수를 줄이는 경우이고,
메시 완화에는 데이터셋이 없기 때문이라는 설명이다.[^jlhawn]
글도 이 문제를 정적 데이터셋에 대한 것이며 분포가 계속 움직이는 VQ-VAE 코드북
학습과 다르다고 구분하므로, 이득이 큰 정적 데이터셋에 한정된다는 점을 인정한
셈이다.

### 남는 하이퍼파라미터 k의 문제는 다루지 않는다

HN에서 한 사용자는 남은 하이퍼파라미터가 k이고 팔꿈치 규칙 같은 것이 있었는데
지금의 최신은 무엇이냐고 물었다.[^senderista]
이 글은 k가 주어진 문제를 푸는 것이어서 k를 정하는 문제를 다루지 않는다.

### 저자가 직접 답한 비판들

HN 스레드에는 저자 swann_bessa가 여러 비판에 직접 답한 댓글이 있어, 위 비판은 답과 함께 읽어야 한다.
새롭지 않다는 지적에 대해 저자는 EMA 갱신이 VQ-VAE처럼 분포가 움직이는 문제에
쓰이지만 정적 데이터셋의 k-means에서 순수 EMA의 이점을 보인 논문은 알지 못한다고
답했다.[^swann_bessa-ema]
그는 EMA를 경사 하강과 비교한 부록 E의 결과와, 배치와 스텝을 스케일링 법칙으로
정해 이전 미니배치 방법보다 일관되게 나은 틀로 묶은 점이 기여라고
설명했다.[^swann_bessa-ema]
규모에 대한 질문에는 100억 점과 1,600만 클러스터를 32대 기기로 돌렸고 병목은
통신이 아니라 거리 계산이었으며, 배치 법칙이 최적 손실 대비 약 0.2% 이내에서
가장 큰 배치를 고른다고 답했다.[^swann_bessa-ema]

saagarjha는 이에 클러스터 수가 많으면 연산 강도가 높아 통신 비용이 작지만,
계층적 k-means처럼 중심이 둘뿐이면 연산이 적어 통신이 치명적이라고
되받았다.[^saagarjha-followup]
저자는 점 수 대 클러스터 수의 비율이 크면 전체 점으로 돌리는 것이 낭비이므로
클러스터당 약 250점이 되게 표본을 뽑으면 손실이 거의 같고, Faiss도 그 비율이
256을 넘으면 기본으로 표본을 뽑는다고 답했다.[^swann_bessa-subsample]

기준선이 약하다는 oofbey의 지적은 잘 조정된 scikit-learn 미니배치 k-means를
비교하라는 것이었고,[^oofbey]
저자는 논문 그림 3의 Sculley 기준선이 바로 그것이며 배치 크기 8가지와 죽은
클러스터 임계값 6가지를 훑었다고 답했다.[^swann_bessa-baseline]
스케일링 법칙이 사후 적합이라는 의심에는 논문 표 2에서 적합에 쓰지 않은 데이터셋
4개와 적합 범위 밖의 규모에서 격자 최적보다 평균 0.07% 나쁠 뿐이라고
답했다.[^swann_bessa-laws]
품질이 목적 함수 값이 아니라 분할의 질이어야 한다는 xiaoliangliang의 요청에는
ImageNet과 합성 데이터에서 ARI와 NMI 결과가 좋으며 이후 개정판에 싣겠다고
답했다.[^xiaoliangliang][^swann_bessa-ari]
이 수치는 저자의 댓글에 있는 진술이며 표로는 아직 공개되지 않았다.

### 비교 기준과 예시의 선택

leecarraher는 k-means가 병목인 경우는 드물고 k-means++ 시딩과 여러 번 실행이
처리 시간의 대부분이라며, 이 비용을 줄이는지를 보고 싶다고 썼다.[^leecarraher]
haifeng은 Lloyd가 오래전부터 가장 빠른 방법이 아니었고 BBD 트리 기반 구현은 종종
10배 빠르다며 비교를 청했다.[^haifeng]
저자는 BBD 트리가 낮은 차원에서만 쓸 수 있고 e-means와 직교하므로 결합하면 10배
이득이 남는다고 답했지만,[^swann_bessa-bbd] haifeng은 BBD 트리가 전체 데이터셋
위에 만드는 구조라 미니배치 EMA와 결합하기 어렵다고 반박했다.[^haifeng-followup]
Thomashuet은 첫 화면의 예시가 뚜렷한 3개 군집에 200개 클러스터를 찾는 억지스러운
설정이라고 지적했고,[^Thomashuet] 저자는 e-means가 같은 문제를 푸는 대체재이며
k의 선택은 별개의 문제라고 답했다.[^swann_bessa-k]
Thomashuet은 그래도 군집 수가 데이터의 구조와 맞는 예시가 더 설득력 있을
것이라고 재차 말했다.[^Thomashuet-followup]

### 외부 사례의 숫자

사용자 보고는 조건이 서로 다르다.
한 사용자는 IVF 인덱스에 적용해 GPU에서 146배 빨라졌다고 썼고,[^real_faxenoff]
다른 사용자는 인덱스 구축 시간이 50에서 80% 줄고 CPU 사용이 절반이 되었다고
했다.[^benjiro29]
이 둘은 조건을 밝히지 않았다.
gilfyole은 Faiss의 CPU 판을 Rust로 옮겨(crate `emeans`) 자신의 검색 엔진
인덱스에 시험했다.[^gilfyole]
LAION 임베딩 50만 개, 768차원, 셀 4,096개에서 5회 Lloyd 반복보다 약 4배 빨랐고,
32 probe에서 재현율이 0.9473에서 0.9518로 올랐고, 가장 큰 셀이 평균의 6.6배에서
4.75배로 줄었으며 비는 셀이 7개에서 0개가 되었다고 한다.[^gilfyole]
반복을 2회로 줄이면 약 10배 빨랐고 재현율은 현재 수준에 가까웠다.
kingcauchy는 계층적 균형 증분 클러스터링을 e-means로 바꿔 샤드 분할 같은 전체
재색인에서 구축이 2.5배 빨라졌지만, 증분 삽입 전체 시간은 클러스터링 비중이 작아
거의 변하지 않았다고 했다.[^kingcauchy]
jdonaldson은 e-means가 자신의 밀도 인식 해싱 방법 dyf보다 대부분의 데이터셋에서
결과가 좋았지만 dyf가 훨씬 빨랐다고 적었다.[^jdonaldson]
이런 보고는 원문의 8에서 45배가 인덱스 구축 같은 한 구성 요소의 시간에 해당하지,
시스템 전체의 시간이 그만큼 줄지는 않는다는 점을 보여 준다.

## 인사이트

### 오래된 알고리즘의 개선은 하이퍼파라미터 공간을 끝까지 훑는 데서 나온다

Lloyd를 한 점으로 두고 배치와 스텝의 격자를 그려 보니 최적 영역이 따로 있었다는
서술은 알고리즘이 오래되었다고 설정의 탐색이 끝난 것이 아님을 보여 준다.
이 방법의 핵심 새로움은 갱신 규칙 자체보다 설정 공간의 지도를 그려 자동 선택
법칙으로 바꾼 데 있다고 읽을 수 있다.
딥러닝에서 흔한 학습률, 배치, 스케줄의 도구를 고전 알고리즘에 가져온 것이어서,
HN에서 한 사용자가 이 갱신이 마찰 항이 있는 기대 최대화(EM)와 같을 수 있다고
해석한 것처럼 다른 영역과의 대응을 살필 여지도 있다.[^shiandow]
이것은 이 문서의 해석이다.

### 근사해가 충분한 문제에서는 빠른 근사가 정확한 느린 해를 이긴다

한 사용자는 k-means가 NP 난해 문제이지만 근사해로 충분하고 그것을 45배 빨리
얻으면 더 좋다고 썼다.[^Luke2642]
다른 사용자는 운영 연구 전체가 NP 난해가 출발점이라는 전제 위에 서 있다고
덧붙였다.[^LPisGood]
클러스터링은 정답이 아니라 쓸 만한 코드북을 얻는 일이어서,
손실이 더 낮은 근사해를 훨씬 빨리 얻는 알고리즘이 사실상 정답을 대체한다.

### 임베딩 시대에는 k-means가 인프라의 부품이 된다

글이 시험한 데이터가 VIBE의 텍스트, 코드, 이미지, 멀티모달 임베딩이고
클러스터 수가 8,192에서 65,536처럼 큰 이유는,
k-means가 벡터 인덱스(IVF)와 VQ 코드북을 만드는 부품이기 때문이다.
이 부품의 학습 시간이 10분의 1이 되면 인덱스를 자주 다시 만들 수 있게 되어
운영 방식이 바뀐다.
HN에서 한 사용자가 scipy에 들어갔으면 한다고 바란 것은
이 알고리즘이 Faiss 밖의 일반 환경에도 필요하다는 신호다.[^wood_spirit]

### 점 수 대 클러스터 수의 비율을 먼저 본다

저자의 답에서 실무적인 것은 표본 추출이다.
점이 클러스터 수에 비해 아주 많다면 e-means든 Lloyd든 전체를 훑는 것이 낭비이고,
클러스터당 약 250점이 되게 뽑은 표본으로 학습해도 손실이 거의 같다고
한다.[^swann_bessa-subsample]
따라서 이 알고리즘을 적용하기 전에 n/k 비율을 보고 표본을 뽑는 것이 속도 이득의
일부를 먼저 가져다준다.
이는 저자의 답을 이 문서가 정리한 점검 순서다.

### 쓰임새의 범위

저자는 e-means의 쓰임을 데이터와 중심 수가 주어졌을 때의 평균 제곱 오차 최소화로
두고, 중복 제거와 데이터 큐레이션과 압축과 벡터 검색을 예로
들었다.[^swann_bessa-uses]
스레드의 후속 구현도 이 방향이다.
gilfyole이 Rust로, haifeng이 Java 라이브러리 SMILE에 구현을 더했다고
알렸다.[^haifeng-smile]
반면 클러스터 수가 아주 적은 계층적 k-means처럼 연산이 적은 경우는 통신과 갱신
비용이 지배할 수 있어 이득이 남아 있지 않을 수 있다는 지적이
있었다.[^saagarjha-followup]

---

[^saagarjha]: <https://news.ycombinator.com/item?id=50435033>

[^bashhq_r]: <https://news.ycombinator.com/item?id=50432198>

[^porridgeraisin]: <https://news.ycombinator.com/item?id=50431156>

[^jlhawn]: <https://news.ycombinator.com/item?id=50432676>

[^senderista]: <https://news.ycombinator.com/item?id=50434973>

[^real_faxenoff]: <https://news.ycombinator.com/item?id=50431500>

[^benjiro29]: <https://news.ycombinator.com/item?id=50434522>

[^shiandow]: <https://news.ycombinator.com/item?id=50433634>

[^Luke2642]: <https://news.ycombinator.com/item?id=50432034>

[^LPisGood]: <https://news.ycombinator.com/item?id=50432348>

[^wood_spirit]: <https://news.ycombinator.com/item?id=50431087>

[^swann_bessa-dropin]: <https://news.ycombinator.com/item?id=50438496>

[^arxiv-emeans]: arXiv, [e-means: outperforming k-means (in one-tenth the epochs)](https://arxiv.org/abs/2611.09501), 2026-11-06

[^swann_bessa-ema]: <https://news.ycombinator.com/item?id=50438282>

[^saagarjha-followup]: <https://news.ycombinator.com/item?id=50440774>

[^swann_bessa-subsample]: <https://news.ycombinator.com/item?id=50441319>

[^oofbey]: <https://news.ycombinator.com/item?id=50436698>

[^swann_bessa-baseline]: <https://news.ycombinator.com/item?id=50438366>

[^swann_bessa-laws]: <https://news.ycombinator.com/item?id=50438581>

[^xiaoliangliang]: <https://news.ycombinator.com/item?id=50435643>

[^swann_bessa-ari]: <https://news.ycombinator.com/item?id=50441371>

[^leecarraher]: <https://news.ycombinator.com/item?id=50441099>

[^haifeng]: <https://news.ycombinator.com/item?id=50441611>

[^swann_bessa-bbd]: <https://news.ycombinator.com/item?id=50442082>

[^haifeng-followup]: <https://news.ycombinator.com/item?id=50443664>

[^Thomashuet]: <https://news.ycombinator.com/item?id=50437297>

[^swann_bessa-k]: <https://news.ycombinator.com/item?id=50438548>

[^Thomashuet-followup]: <https://news.ycombinator.com/item?id=50445990>

[^gilfyole]: <https://news.ycombinator.com/item?id=50438828>

[^kingcauchy]: <https://news.ycombinator.com/item?id=50435675>

[^jdonaldson]: <https://news.ycombinator.com/item?id=50444800>

[^swann_bessa-uses]: <https://news.ycombinator.com/item?id=50442134>

[^haifeng-smile]: <https://news.ycombinator.com/item?id=50445393>
