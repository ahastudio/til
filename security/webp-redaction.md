# WebP 이미지 redaction 주의점

원문: [Take care redacting WebP images](https://octet-stream.net/b/scb/2026-11-29-take-care-redacting-webp-images.html)

HN 토론: <https://news.ycombinator.com/item?id=50710993> (97점, 5개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/pyhph5/take_care_redacting_webp_images> (119점, 16개 댓글)

## 요약

Thomas Karpiniec이 2026년 11월 29일에 쓴 짧은 글이다.
이미지를 공유하기 전에 민감한 부분을 검은 상자로 덮는 redaction을 할 때, 원본이
lossy 형식으로 저장되어 있었다면 덮은 부분의 픽셀 정보가 압축 과정에서 이미지 다른
곳으로 번질 수 있다는 내용이다.

JPEG에서는 이 문제가 잘 알려져 있고 해법도 단순하다.
덮은 내용의 영향이 8x8 픽셀 블록 안에서 끝나므로, 가릴 내용 둘레에 최소 8픽셀
여백을 두면 안전하다.
저자는 WebP도 같은지 궁금해서 실험했고, WebP에는 이런 편리한 8x8 격리가 없다는
결과를 얻었다.

실험은 합성 예제로 했다.
큰 글자 YES가 들어 있는 원본 JPEG를 quality 50으로 저장하고, YES를 글자보다 2픽셀만
넓은 검은 상자로 덮은 뒤 lossless PNG로 저장했다.
같은 과정을 NO가 들어 있던 이미지에 하면 상자 바깥 둘레의 compression artifact가
결정적으로(deterministic) 다르게 나타난다.
YES 이미지와 NO 이미지의 픽셀 크기 차이를 20배로 증폭해 보면 그 차이가 드러난다.
원리상 이 차이로 가려진 것이 YES였는지 NO였는지 추정할 수 있다.

같은 실험을 lossy WebP(VP8)로 하면 YES와 NO의 차이가 이미지 전체에 나타난다.
저자는 이 경우 유출을 막을 만한 가림 방법이 눈에 띄지 않는다고 쓴다.
이미지 포렌식은 자기 전문 분야가 아니며 임의의 가림 뒤를 알아내는 일이 쉽다고 주장하지는
않는다고 밝히면서도, 위험을 감수할 이유는 없다고 말한다.
권고는 redaction해서 공유해야 한다면 lossy WebP 원본을 쓰지 말라는 것이다.

## 분석

### 8x8 격리가 성립하는 이유와 WebP에서 깨지는 이유

JPEG는 이미지를 8x8 블록으로 나누어 각 블록을 독립적으로 변환하고 양자화한다.
그래서 한 블록의 내용이 영향을 주는 범위가 그 블록 안으로 제한되고, 8픽셀 여백이
영향 범위의 상한이 된다.
글은 WebP가 이 구조를 갖지 않는다고만 말하고 원인은 설명하지 않는다.
Lobste.rs의 kornel은 두 가지 원인을 든다.
하나는 WebP가 이미지 전체(엄밀하게는 세그먼트이지만 보통 이미지 전체)의 통계를 계산해
밝기와 색조, 날카로운 경계와 부드러운 그러데이션에 비트를 얼마나 배분할지 정한다는
점이다.[^kornel]
다른 하나는 비디오 코덱처럼 위쪽과 왼쪽 블록의 픽셀을 초기 근사값으로 재사용하는 예측
모드가 있어서, 가려진 부분이 국소적인 단서를 남길 수 있다는 점이다.[^kornel]

### 실험이 보여 주는 것과 보여 주지 않는 것

실험은 두 가지 사실을 보인다.
첫째, 같은 위치를 같은 크기의 상자로 덮어도 아래에 있던 내용에 따라 상자 바깥
픽셀이 달라진다.
둘째, 그 차이가 JPEG에서는 상자 둘레에 모이고 WebP에서는 이미지 전체에 퍼진다.
그러나 차이가 존재한다는 것과 그 차이에서 내용을 복원할 수 있다는 것은 다른 이야기다.
글의 합성 예제는 후보가 YES와 NO 둘뿐이고 두 이미지를 모두 만들 수 있다는 전제를
깐다.
저자도 이 점을 알고 있어서 임의의 redaction 뒤를 알아내는 일이 쉽다고 말하지 않는다.

### 안전 여백이라는 해법이 사라진 자리

JPEG의 8픽셀 여백은 사용자가 직접 적용할 수 있는 구체적인 규칙이었다.
WebP에는 이런 규칙이 없으므로, 글이 내놓는 권고는 여백 크기가 아니라 형식 선택
(lossy WebP 원본을 피하라)이 된다.
이는 redaction 도구가 처리할 수 있는 문제가 아니라, 가리기 이전의 이미지 이력이 정하는
문제라는 뜻이다.

## 비평

### 가능성 시연과 실제 위험 사이의 거리

글에는 하나의 합성 예제만 있고, 실제 문서에서 차이로부터 내용을 복원한 사례는 없다.
그래서 이 글이 보이는 것은 정보가 새는 경로가 존재한다는 점이지 그 경로가 실제로
악용될 수 있다는 점이 아니다.
Lobste.rs의 kornel은 공격자가 원본 문서를 상당히 잘 짐작해야 하므로 제한된 상황에서만
쓸 수 있는 기법이며, WebP로 압축된 픽셀을 꿰뚫어 보는 엑스선이 아니라고 말한다.[^kornel]
저자의 신중한 권고와 이 평가는 충돌하지 않지만, 글만으로는 위험의 크기를 가늠하기
어렵다.

### 해법이 격리 규칙에서 형식 회피로 바뀐 점이 불완전하다

이미 lossy WebP로 받은 이미지는 어떻게 하느냐는 질문에 글은 답하지 않는다.
Lobste.rs의 majaha는 가린 사각형뿐 아니라 이미지 나머지에 퍼진 정보까지 지우는
redaction 전용 소프트웨어가 있을지, WebP를 PNG나 JPEG로 저장한 경우에 원래 WebP였다는
사실을 감지해 되돌릴 수 있을지 묻는다.[^majaha]
글은 이 경우를 다루지 않으며, 형식이 바뀐 뒤에도 흔적이 남는지는 실험으로 열려 있다.

### 측정이 한 이미지 한 설정에 머문다

예제는 quality 50의 JPEG와 VP8 한 조건만 비교한다.
품질 값이 높을수록 차이가 줄어드는지, 이미지 크기와 내용에 따라 확산 범위가 달라지는지는
나오지 않는다.
WebP의 lossy 모드를 쓰지 말라는 일반적인 권고를 하기에는 변수의 범위가 좁다.

## 인사이트

### 형식의 문제는 이력의 문제다

lossless 파일은 파일 형식만으로는 이미지의 출신을 알 수 없다.
Lobste.rs의 JadedBlueEyes는 렌더링한 비트맵을 다시 WebP로 압축해도 이미 생긴 compression
artifact를 없앨 수 없고, 해법은 가리지 않은 원본을 WebP로 압축한 적이 없게 하는
것이라고 말한다.[^jadedblueeyes]
bryce도 같은 맥락에서 lossless 형식이면 된다고 하면서, 문제는 redaction 전에 압축을
푼 이미지가 가릴 영역의 정보를 이미 다른 곳에 담고 있다는 점이라고 정리한다.[^bryce]
따라서 안전 여부는 지금 저장하는 형식이 아니라 그 픽셀이 지나온 경로 전체로 정해지고,
스캐너가 PDF에 JPEG를 넣는 경우처럼 사용자가 lossy 단계를 거친 줄 모르는 사례도
생긴다. scruss는 흑백 문서 스캔이 당연히 lossless일 것 같지만, 자기 Epson과 Brother
스캐너는 PDF에 페이지마다 JPEG를 넣고 다른 비트맵 형식으로 저장해도 DCT 잡음이
남는다고 적는다.[^scruss]

### 다른 형식으로 옮겨도 막히지 않는다

저자는 WebP를 다뤘지만 같은 성질이 다른 형식에도 있을 수 있다.
thombles는 Hacker News에서 AVIF도 비슷하게 동작한다고 답했다.[^thombles]
비디오 코덱에서 온 예측 구조를 쓰는 최신 이미지 형식일수록 8x8 같은 단순한 격리 규칙이
약해질 가능성이 있다는 방향을 시사하며, 이는 이미지 형식이 새로 나올 때마다 redaction
안전 규칙을 다시 따져야 한다는 부담을 만든다.

### 단서를 줄이는 방법은 정보량을 줄이는 쪽에 있다

잡음을 덧씌우는 방법은 한계가 있다.
kornel은 공격자가 원본을 픽셀 단위로 재현할 수 있고(스크린샷이 그런 예다) 가려진 부분이
단어나 숫자처럼 가능한 값을 전부 세어 볼 수 있다면 단서를 잡음 속에 숨기는 것이 불가능할
수 있다고 설명한다.
가능한 값을 모두 만들어 가장 비슷한 것을 찾는 방법은 픽셀화나 흐림 처리에도 통한다는
것이다.[^kornel-reply]
대안으로 pgeorgi는 색을 몇 가지로 줄여 lossless 형식에 넣은 뒤 가리자고 제안하고,
motet-a는 시각적으로 눈에 띌 수 있다고 덧붙인다.[^pgeorgi][^motet-a]
이 방향은 이미지에서 정보를 먼저 줄여 두는 접근이며, 가려진 부분의 영향이 퍼지더라도
퍼질 정보 자체가 적게 만든다.

---

[^kornel]: <https://lobste.rs/s/pyhph5/take_care_redacting_webp_images#c_iswklu>

[^majaha]: <https://lobste.rs/s/pyhph5/take_care_redacting_webp_images#c_fgllb8>

[^jadedblueeyes]: <https://lobste.rs/s/pyhph5/take_care_redacting_webp_images#c_wnxnhh>

[^bryce]: <https://lobste.rs/s/pyhph5/take_care_redacting_webp_images#c_oaquxd>

[^scruss]: <https://lobste.rs/s/pyhph5/take_care_redacting_webp_images#c_kuxq54>

[^thombles]: <https://news.ycombinator.com/item?id=50723450>

[^kornel-reply]: <https://lobste.rs/s/pyhph5/take_care_redacting_webp_images#c_qfvxsc>

[^pgeorgi]: <https://lobste.rs/s/pyhph5/take_care_redacting_webp_images#c_6higlr>

[^motet-a]: <https://lobste.rs/s/pyhph5/take_care_redacting_webp_images#c_3inv3t>
