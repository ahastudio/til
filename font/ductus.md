# Ductus: 내 손글씨로 폰트 만들기

<https://ductus.sorenblank.com/>

HN 토론: <https://news.ycombinator.com/item?id=50509972> (480점, 78개 댓글)

GN 토론: <https://news.hada.io/topic?id=37247>

## 소개

Ductus는 화면에 글자를 직접 써서 자신의 손글씨를 폰트로 만드는 웹 앱이다.
첫 화면은 스물여섯 글자에 약 5분이 걸리고
아무것도 기기 밖으로 나가지 않는다고 안내한다.
만든 사람은 자신을 위해 시작한 주말 프로젝트이며
이렇게 많은 사람에게 닿을 줄 몰랐다고 HN에 적었다.[^sorenblank]

쓰는 과정은 단순하다.

- 소문자 `a`부터 한 글자씩 마우스, 트랙패드, 펜, 손가락으로 쓴다.
- 쓰는 동안 화면 위쪽에서 지금까지 만든 글자로 이루어진 단어를 미리 본다.
- 조정(Adjust) 메뉴에서 모양을 다듬고
  내보내기(Export) 메뉴로 폰트 파일을 받는다.
- Ductus로 만든 폰트는 다시 열어 이어서 고칠 수 있다.

소문자를 마치면 대문자 단계도 있다.[^ncx2]

## 분석

### 끝까지 쓰게 만드는 구성

이 앱의 성과는 많은 사람이 중간에 그만두지 않았다는 데 있다.
slim은 몇 글자만 써 보려다 멈추지 못하고
휴대폰에서 손가락으로 10분 만에 전부 썼다고 했다.[^slim]
firefoxd는 한 글자씩 쓰면 실제 필체가 다 담기지는 않지만,
한자리에서 초안을 완성하게 만든 실행이 가장 좋다고 평가했다.[^firefoxd]
eclipticplane은 자기 폰트가 엉망이라고 생각하다가 원래 자기 글씨가
그렇다는 것을 떠올렸고, 이제 손에 쥐가 나지 않고도
알아보기 힘든 크리스마스 카드를 쓸 수 있다고 농담했다.[^eclipticplane]

글자를 쓸 때마다 단어 미리보기가 바뀌는 구성이 이를 돕는다.
스물여섯 번의 단순한 작업이 결과가 조금씩 자라는 과정으로 바뀐다.

### 글자마다 한 모양이라는 한계

arijun은 필기체가 아니어도 사람은 주변 글자에 따라 글자 모양을
바꾸므로 이 결과가 진짜 손글씨처럼 보이지는 않는다고 지적했다.[^arijun]
a012는 필기체를 써 보았지만 잘 되지 않았다고 했다.[^a012]
whartung은 예전에 손글씨 폰트를 팔던 회사가 두세 글자 조합의
표본을 받아 이어짐을 담았다며, 이 앱의 결과는
또박또박 떼어 쓴 글씨의 폰트에 가깝다고 했다.[^whartung]

## 비평

### 자기 이름을 쓰지 못하는 사용자가 있다

johannes1234321은 악센트 문자가 없어 자기 이름을 쓸 수 없는데,
그것이야말로 “내 폰트”로 가장 하고 싶은 일이라고 했다.[^johannes1234321]
cirrrrrrus는 모든 조합을 받는 대신 악센트 부호 하나를 글자 위에 얹는
방식이면 충분할 것이라고 제안했다.[^cirrrrrrus]
부호 몇 개를 더 쓰게 하는 것으로 지원 언어가
크게 늘어나므로 우선순위가 높은 요청이다.

### 다 쓴 뒤에 저장하지 못하는 오류

tom1337은 어느 글자부터 미리보기가 멈추고
내보내기 단추가 꺼졌다며 도형 계산 오류 메시지를 붙였다.[^tom1337]
broabprobe도 모든 글자를 쓴 뒤 비슷한 오류로
저장하지 못했다고 했다.[^broabprobe]
ncx2는 iPad의 Safari에서 같은 일을 겪었고
Chrome에서 다시 하자 끝까지 되었다고 했다.[^ncx2]
사용자의 시간을 받는 앱에서 마지막 단계의 실패는 가장 비싼 실패이다.
한 글자의 계산이 실패해도 나머지로 폰트를 내보낼 수 있어야 한다.

### 간격과 입력 방식에 대한 요청

tancop은 글자 사이가 실제 글씨보다 훨씬 넓어 부자연스러우니 마지막에
간격을 조절하게 해 달라고 했다.[^tancop]
ketanip과 mmvvaa는 종이에 쓴 글씨의 사진에서
글자를 가져오는 기능을 바랐다.[^ketanip][^mmvvaa]
BubbleRings는 필기체 스캔을 이어지는 폰트로 만들 수 있느냐고
Claude에게 물어 가능하다는 답을 받았고,[^BubbleRings] varun_ch는 태블릿에
쓴 글자를 Codex에 보내 그럭저럭 쓸 만한 폰트를 얻었다고 했다.[^varun_ch]
한편 Tepix는 자기 필체를 Claude에게 알려 주고
싶지 않을 수 있다고 답했다.[^Tepix]
jeffrwells는 어설픈 대체품을 직접 만들 수 있게 되자 커뮤니티의
말투가 부정적으로 바뀌었다고 보았다.[^jeffrwells]

## 인사이트

### 손글씨다움을 만드는 것은 글자 사이의 변화

손글씨 폰트가 어색해 보이는 이유는 글자 모양이
틀려서가 아니라 너무 똑같아서이다.
사람이 쓴 문장에서는 `e` 세 개가 모두 조금씩 다르지만 폰트에서는 완전히 같다.

폰트 형식은 이미 이 문제를 풀 수 있다.
OpenType의 `calt` 기능은 앞뒤 글자에 따라 글자를 다른 모양으로 바꾸며,
기본으로 켜 두도록 권장된다.[^ms-opentype]
같은 글자를 여러 모양으로 넣을 수 있느냐는 collabs의
질문에도 msdz가 형식은 이미 있다고 답했다.[^collabs][^msdz]
그러므로 남은 문제는 기술보다 입력의 양이다.
모든 조합을 받는 대신 자주 반복되는 `e`, `a`, `t` 같은 글자만 두세 번 더 쓰게 해
번갈아 쓰면, 적은 추가 시간으로 똑같다는 느낌을 상당히 줄일 수 있다.

### 완성률이 품질보다 앞서는 도구

두 글자 조합까지 받으면 결과는 좋아지지만 소문자만 해도 676가지를 써야 한다.
Ductus는 품질의 상한을 낮추고 거의 모든 사람이 끝낼 수 있는 양을 골랐다.
취미로 한 번 써 보는 도구에서는
끝내지 못한 훌륭한 폰트보다 5분 만에 나온 평범한 폰트가 낫다.

여기서 더 나아가려면 입력을 늘리는 대신 나누면 된다.
먼저 스물여섯 자로 쓸 수 있는 폰트를 내주고, 마음에 든 사람에게만 악센트,
변형, 자주 쓰는 글자 조합을 더 쓰게 하는 순서이다.
이 앱은 만든 폰트를 다시 열 수 있으므로 그 길이 이미 절반은 열려 있다.
사용자에게 자료 입력을 부탁하는 다른 도구에도 통하는 순서이다.

### 기기 밖으로 나가는 순간은 폰트를 나눌 때

dfee는 손글씨가 지문과 같아서 폰트를 완성하고 나니 불안했다고 적었다.[^dfee]
글자를 서버로 보내지 않는다는 설계는 만드는 과정의 불안을 덜어 준다.
그러나 폰트는 남에게 보이려고 만드는 것이다.
블로그에 웹 폰트로 올리거나 파일을 건네면,
받은 사람은 내 글씨로 아무 문장이나 쓸 수 있다.

카드나 개인 메모처럼 결과물만 나가는 용도라면 그림이나 인쇄물로 내보내면 된다.
서명으로 쓰는 글자 모양을 그대로 폰트에 담는 일은 피하는 편이 낫다.
누구나 쓸 수 있는 파일이 된 글씨는 본인을 증명하는 힘을 잃는다.

---

[^sorenblank]: <https://news.ycombinator.com/item?id=50520405>

[^ncx2]: <https://news.ycombinator.com/item?id=50513129>

[^firefoxd]: <https://news.ycombinator.com/item?id=50511643>

[^slim]: <https://news.ycombinator.com/item?id=50512196>

[^eclipticplane]: <https://news.ycombinator.com/item?id=50513458>

[^arijun]: <https://news.ycombinator.com/item?id=50516170>

[^a012]: <https://news.ycombinator.com/item?id=50513958>

[^whartung]: <https://news.ycombinator.com/item?id=50512704>

[^johannes1234321]: <https://news.ycombinator.com/item?id=50512083>

[^cirrrrrrus]: <https://news.ycombinator.com/item?id=50515497>

[^tom1337]: <https://news.ycombinator.com/item?id=50511724>

[^broabprobe]: <https://news.ycombinator.com/item?id=50511833>

[^tancop]: <https://news.ycombinator.com/item?id=50515759>

[^ketanip]: <https://news.ycombinator.com/item?id=50517112>

[^mmvvaa]: <https://news.ycombinator.com/item?id=50511138>

[^collabs]: <https://news.ycombinator.com/item?id=50515783>

[^msdz]: <https://news.ycombinator.com/item?id=50515805>

[^BubbleRings]: <https://news.ycombinator.com/item?id=50513365>

[^varun_ch]: <https://news.ycombinator.com/item?id=50512631>

[^Tepix]: <https://news.ycombinator.com/item?id=50515900>

[^jeffrwells]: <https://news.ycombinator.com/item?id=50515964>

[^dfee]: <https://news.ycombinator.com/item?id=50518948>

[^ms-opentype]: Microsoft Learn, [Registered features, a-e (OpenType 1.9.1)](https://learn.microsoft.com/en-us/typography/opentype/spec/features_ae)
