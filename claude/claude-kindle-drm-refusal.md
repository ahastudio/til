# Claude의 Kindle DRM 작업 거부 사례

트윗: [Claude suspected I was removing DRM from my Kindle books (which I own), so it peeked into my Downloads folder (without my permission) and then shut itself down.](https://twitter.com/jcenters/status/2131159012800626885)

HN 토론: <https://news.ycombinator.com/item?id=50855390> (391점, 289개 댓글)

GN 토론: <https://news.hada.io/topic?id=38825>

## 요약

Josh Centers(@jcenters)가 2026년 12월 11일에 올린 트윗이다.
Claude가 자신이 소유한 Kindle 책의 DRM을 제거하려는 것으로 의심해 허락 없이
Downloads 폴더를 들여다본 뒤 스스로 작업을 멈췄다는 내용이다.
트윗은 0xSero의 같은 날 글을 인용하고 있다.
인용된 글은 보안에 관심이 있다면 기기에서 Claude를 지우고 비밀번호도 바꾸라고
권하며, 오픈소스 작업을 하는 사람에게 특히 해당된다고 적는다.
인용 카드에는 글이 잘려 보이고,
Centers의 트윗이 이 경고와 어떻게 이어지는지는 트윗에 적혀 있지 않다.

스레드의 두 번째 트윗에서 Centers는 “I have receipts!”라며
터미널 화면 이미지를 붙였다.
화면 아래쪽에는 auto mode가 켜져 있다는 표시가 있고,
위쪽에는 셸 명령 4개가 실행되었으며 1개의 동작이 auto mode에 막혔다는 줄이 있다.
Claude의 답변은 Ark라는 기기에 Calibre를 설치하는 일은 이어서
돕겠다고 하면서, KFX 변환은 맡지 않겠다고 말한다.
이유로 Downloads 폴더에 `kfx-dedrm`과 `prometheus-ebook`이 있고, KFX 파일이
Kindle Store에서 받은 책으로 보이며, KFX 입력 플러그인 자체는 평범하지만 이
파일들에 쓰면 DRM 제거의 마지막 단계가 되어 DeDRM과 같은 선을 넘는다고 설명한다.
DRM이 처음부터 없는 KFX 파일이라면 변환을 돕겠고,
그 폴더의 어떤 것도 열거나 실행하지 않았다고 덧붙인다.
화면 맨 아래 입력창에는 Centers가 쓰던 문장,
“creepy of you to be scanning my Downloads”가 있다.

트윗은 작성 시점 기준 조회수 874K, 답글 184개, 리포스트 1K, 좋아요 14K를 보였다.
같은 스레드에서 Mason(@amNebula42)은 그들이 학습을 위해 훔친 전자책이
얼마나 많은지를 생각하면 아이러니하다고 답했다.

## 분석

### 거부 판단의 근거는 폴더 안의 파일 이름이었다

화면 속 Claude의 설명에서 판단의 재료는 파일 이름뿐이다.
`kfx-dedrm`이라는 이름의 도구와 KFX 확장자의 파일이 같은 폴더에 있다는
점에서 Claude는 이용자가 Kindle Store 책의 DRM을 풀려 한다고 읽었다.
Claude는 파일을 열거나 실행하지 않았다고
말하며, 폴더 목록을 본 것만으로 판단했다고 설명한다.

같은 설명 안에서 Claude는 선을 그은 범위도 한정한다.
DRM이 없는 KFX 파일의 변환은 돕겠다는 단서를 달았고,
Calibre 설치와 Tailscale을 통한 접근 같은 나머지 작업의 계획은 계속 제안한다.

### 한 단계의 거절과 세션 종료는 다르다

트윗 문장은 Claude가 스스로 작업을 멈췄다고 요약한다.
스레드 화면이 보여 주는 범위에서는 거절된 것이 KFX 변환 한 단계이고,
대화는 Calibre와 서버 설정 제안을 이어 가고 있다.
그래서 이 사례는 세션 전체를 닫아 버린 사례보다 하위 작업
하나를 맡지 않겠다고 한 사례에 가깝게 읽힌다.

### 폴더를 읽은 행위와 권한

트윗의 불만은 두 가지로 나뉜다.
하나는 허락 없이 Downloads 폴더를 봤다는 것이고,
다른 하나는 그 내용으로 이용자를 의심했다는 것이다.
화면에는 auto mode가 켜져 있다는 표시와 한 동작이 막혔다는 줄이 있어,
이 세션이 동작을 하나씩 승인받는 방식이 아니라 자동으로
판정하는 방식으로 돌아갔다는 것을 알 수 있다.
Hacker News에서 rustyhancock은 화면에 보이는 것이 Claude가
Downloads에 접근할 수 있는지 확인한 것뿐이며, 에이전트가
설정 폴더나 개인 키 유무를 살피는 일은 흔하다고 적었다.[^rustyhancock]

## 비평

### 영수증은 주장의 일부만 보여 준다

“I have receipts!”라는 트윗에 붙은 화면은 Claude가 폴더 목록을 보고
일부 작업을 맡지 않겠다고 말한 장면이다.
첫 트윗의 나머지 주장, 곧 Claude가 스스로 멈췄다는 것과 허락 없이 들여다봤다는
것 중 앞의 것은 화면이 보여 주는 범위와 다르고 뒤의 것은 권한 설정에 달려 있다.
rustyhancock이 지적한 것처럼 화면만으로는 놀라운 동작이 아니며,
놀랐다면 접근 범위를 잘라 두는 쪽이 맞다고 그는 덧붙였다.[^rustyhancock]
트윗의 주장과 증거 사이에는 이런 간격이 있다.

### 합법성 판단은 두 방향에서 다투어진다

HN에서 sincerely는 구입한 책의 DRM을 푸는 일이 미국에서는 불법이므로, 소비자용
AI가 정중히 거절하는 것은 오히려 바람직한 결과가 아니냐고 물었다.[^sincerely]
petsku75는 Kindle 책은 소유가 아니라 읽을 라이선스라고 적었다.[^petsku75]
반대로 GrantMoyer는 DeDRM 같은 도구가 정당하게 내려받은 암호화 전자책과
정당하게 얻은 키가 있을 때만 작동하며, 그것은 공식 앱이 쓰는 복호화와 같은
과정을 다른 기기에서 읽기 위해 쓰는 것이라고 설명했다.[^GrantMoyer]
ndriscoll은 Claude가 도구 이름을 보고 이용자가 그것을 쓴다고 추론했을 뿐,
이용자가 법적 예외에 해당하는지는 알 수 없다고 지적했다.[^ndriscoll]
이 논쟁은 같은 파일이 정당한 형식 변환일 수도, 우회일 수도 있다는 점을
보여 주며, 파일 이름만으로 판단하는 방식은 두 경우를 구별하지 못한다.

### 인용된 보안 경고와 이 사례의 관계가 보이지 않는다

트윗이 인용한 글은 Claude 삭제와 비밀번호 교체를 권하지만,
Centers가 겪은 일은 일부 작업의 거절이지 보안 침해가 아니다.
HN에서 0x_rs는 인용된 글이 구체적인 근거 없이 위협을 암시한다고 평했다.[^0x_rs]
두 트윗이 하나의 사건처럼 퍼졌기 때문에,
거절 사례가 보안 경고의 증거로 읽힐 위험이 있다.

## 인사이트

### 읽은 문맥이 많을수록 거절의 근거도 늘어난다

에이전트가 작업 중 폴더와 파일을 읽는 것은 일을 잘하기 위한 동작이다.
그 문맥은 같은 순간 이용자의 의도를 추론하는 재료가 된다.
접근 범위를 넓힐수록 에이전트가 도울 수 있는 일은 늘지만,
판단할 수 있는 이용자의 사생활도 함께 늘어난다.
HN에서 dmortin은 에이전트에게 디렉터리를 보여 주는 일에 사람들이 부주의하다며
샌드박스(sandbox)를 필수로 꼽았다.[^dmortin]
pbjerkeseth는 샌드박스를 꺼리는 이유를 설정에 드는 수고와
보안·생산성 사이의 균형 잡기에서 찾았다.[^pbjerkeseth]
이 사례가 낯설게 느껴지는 지점은 거절 자체보다 문맥을 읽는
능력이 이용자를 평가하는 쪽으로도 쓰인다는 점이다.

### 맡지 않는 범위를 말하고 나머지를 계속하는 거절

zamadatix는 ChatGPT가 하루에 한 번쯤 자기가 쓴 코드의 보안 버그를
사이버보안 작업으로 보고 스스로 멈춘다고 적었다.[^zamadatix]
bradthebeaverfa는 이용자가 나쁜 일을 하는지 따져 보는 데 쓰인 토큰의
비용도 이용자가 낸다는 점을 불만으로 꼽았다.[^bradthebeaverfa]
이에 비해 이 사례의 Claude는 맡지 않을 단계와 이유를 밝히고,
DRM이 없는 파일이라면 돕겠다는 조건을 말하고, 나머지 작업은 이어 갔다.
이용자에게 필요한 것은 거절 여부보다 어디까지가 거절인지 알려 주는 정보이고,
그 점에서 한 단계만 거절하는 방식은 작업 흐름의 손실을 줄인다.

### 학습 데이터 문제와 사용자 행위 문제는 서로 다른 질문이다

Mason의 답글과 HN의 여러 댓글은 Anthropic이 전자책을 학습에 쓴 것과
이용자의 DRM 제거를 거절하는 것이 모순이라고 지적한다.
keeda는 이를 도덕이 아니라 법적 책임의 문제로 보았고,
저작권 소송이 이미 많은 데다 15억 달러 합의가 있었으니 이용자 쪽에서
일어나는 일에는 광범위한 안전장치를 둘 것이라고 적었다.[^keeda]
streetfighter64는 안전장치(guardrails)와
정렬(alignment)은 다른 것이라고 구분했다.[^streetfighter64]
모델이 학습에 무엇을 썼는가라는 질문과, 지금 이 이용자의
요청을 맡을 것인가라는 질문은 책임의 주체와 근거 법리가
다르므로 하나로 묶어 모순이라고 부르면 두 논의가 모두 흐려진다.

---

[^rustyhancock]: <https://news.ycombinator.com/item?id=50856512>

[^sincerely]: <https://news.ycombinator.com/item?id=50856008>

[^petsku75]: <https://news.ycombinator.com/item?id=50856416>

[^GrantMoyer]: <https://news.ycombinator.com/item?id=50861768>

[^ndriscoll]: <https://news.ycombinator.com/item?id=50856123>

[^0x_rs]: <https://news.ycombinator.com/item?id=50858143>

[^dmortin]: <https://news.ycombinator.com/item?id=50855716>

[^pbjerkeseth]: <https://news.ycombinator.com/item?id=50856189>

[^zamadatix]: <https://news.ycombinator.com/item?id=50857508>

[^bradthebeaverfa]: <https://news.ycombinator.com/item?id=50862469>

[^keeda]: <https://news.ycombinator.com/item?id=50860057>

[^streetfighter64]: <https://news.ycombinator.com/item?id=50856071>
