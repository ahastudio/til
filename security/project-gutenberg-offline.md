# Project Gutenberg 서버 중단 사고

원문: [Project Gutenberg stuck offline after vandal turns book pages into smut link farm](https://www.theregister.com/security/2026/12/04/project-gutenberg-stuck-offline-after-vandal-turns-book-pages-into-smut-link-farm/5314326)

HN 토론: <https://news.ycombinator.com/item?id=50785118> (140점, 45개 댓글)

## 요약

The Register가 2026년 12월 4일에 올린 기사다.
가장 오래된 디지털 도서관 Project Gutenberg가
침입자의 공격 이후 2주 넘게 오프라인 상태라는 내용이다.
침입자는 이 단체의 고인이 된 CEO의 자격 증명으로
인기 있는 책 페이지에 성인 사이트로 가는 링크를 흩뿌렸다.
Project Gutenberg는 1971년에 시작되어 저작권이
만료된 수만 권의 전자책을 가입이나 결제 없이 제공한다.

단체의 전무이사 Eric Hellman은 사고가 11월 15일에 났고
몇 시간 뒤 직원이 알아챘다고 The Register에 말했다.
내부 시스템이 침해되었지만 자료의 도난, 삭제, 암호화는 없었다고 확인했다.
자격 증명을 어떻게 손에 넣었는지,
몇 개 페이지가 훼손되었는지는 아직 알려지지 않았다.
가장 답답한 점은 사이트가 사고 사흘 뒤에 복귀할 준비가 되었는데 사이트를
호스팅하는 노스캐롤라이나 대학교의 정보 보안실이 아직 승인하지 않았다는 것이다.
Hellman은 보안 점검표를 검토할 시간이 없는 것 같고
그쪽은 더 큰 일이 있을 것이라고 말했다.
목록 관리, 새 책 업로드, 저작권 확인용 내부 도구는 더 늦게 돌아오고,
내부 책 제작 도구는 이미 복구되었다.
공격자에 대한 평가를 묻자 Hellman은 두 단어로 “Claude kiddies”라고 답했다.

## 분석

### 침해가 드러난 방식

공격 방식은 정교한 침투가 아니라 유효한 계정의 재사용이었다.
기사는 고인이 된 CEO의 자격 증명이 쓰였다고만 쓰고 유출 경로는 밝히지 않는다.
사용되지 않는 계정이나 퇴직자의 계정이 남아 있다가 쓰인 사례로 읽을 수 있다.
훼손의 내용도 자료의 파괴가 아니라 외부로 가는 링크 삽입이어서,
피해는 자료보다 사이트의 신뢰와 검색 노출에 있다.

### 호스트 대학의 승인 절차

복구를 가로막는 것은 기술 문제가 아니라 승인 대기다.
사이트는 사흘 만에 준비되었지만 대학 정보 보안실의 점검표 검토가 끝나지 않았다.
기사는 대학의 답변을 아직 받지 못했다고 쓴다.
단체가 호스트의 승인에 기대는 구조에서는 사고
뒤의 복구 시간이 단체의 준비가 아니라 호스트의 검토 일정에 달려 있다.

## 비평

### 한쪽 말에 기댄 지연의 서술

복구 지연의 책임은 Hellman의 말에서만 나온다.
대학은 기사가 나올 때까지 답하지 않았고,
점검표 검토에 어느 정도의 시간이 필요한지도 나오지 않는다.
HN에서 ghaff는 UNC가 사이트를 다시 켜기 전에 보안 점검표를
거치는 것은 상당히 합리적이라고 적었다.[^ghaff]
침입 경로가 밝혀지지 않은 상태에서의 신중함과
정당한 이유 없는 지연은 기사의 정보만으로는 구분되지 않는다.

### AI를 원인으로 보는 표현

기사는 AI를 직접 거론하지 않고 Hellman의 한마디만 싣는다.
HN에서 nneonneo는 slop kiddies에게 당한 것이며
앞으로 이런 일이 더 많을 것이라고 적었다.[^nneonneo]
permo-w는 AI가 한 일이 아니라 사람이 도구를 쓴 것이고
키보드가 댓글을 쓰지 않는 것과 같다고 반박했다.[^permo-w]
gdulli는 총이 사람을 죽이지 않는다는 논법을 들며
새 도구에 어떻게 대응할지는 별개 문제라고 맞섰다.[^gdulli]
기사의 근거로는 공격에 AI 도구가 쓰였는지 알 수 없고,
쓰였더라도 이 사건의 수법은 오래된 스팸 링크 삽입과 다르지 않다.
Retr0id는 SEO로 충분히 설명되는 일에 악의를 붙이지 말라고 적었다.[^Retr0id]

## 인사이트

### 한 곳에 의존하는 공공 자료의 취약성

기사가 말하는 복구 시간은 이 도서관을 쓰려는 사람들의 불편으로 이어진다.
HN에서는 대안이 여럿 거론됐다.
dublinben은 Standard Ebooks를 꼽았고, NelsonMinar는 카탈로그가 훨씬 작지만
편집과 조판이 잘 된 책이라 Gutenberg를 보완한다고 정리했다.[^NelsonMinar]
Arcorann은 모든 작품이 스캔 원본을 참조하는 Wikisource를 소개했고,[^Arcorann]
mek6800d2는 Wayback Machine에서 책을 내려받았다고 적었다.[^mek6800d2]
SamInTheShell은 지난달에 미러로 책을 모두 받아 두었다고 했다.[^SamInTheShell]
공개 자료는 복제하기 쉬워서
호스트가 멈춰도 미러와 아카이브가 같은 자료를 이어 준다.

### 사고의 크기와 복구 비용의 비대칭

침입은 하루 안에 발견되었고 데이터 손실은 없었으며 3일 만에 복구 준비가 되었다.
그럼에도 사이트는 두 주 넘게 닫혀 있다.
thrownaway561은 HN에서 사이트가 방금 돌아왔다고 알렸고,[^thrownaway561]
Aeolun은 글이 올라오고 두 시간 뒤였다는 점을 짚었다.[^Aeolun]
작은 침해 뒤의 지연이 보안 점검이 아니라 절차 대기에서 생길 수 있으므로 호스트와
단체 사이에 사고 뒤 복구 기준과 기한을 미리 정해 두는 것이 비용을 줄인다.

---

[^ghaff]: <https://news.ycombinator.com/item?id=50785676>

[^nneonneo]: <https://news.ycombinator.com/item?id=50785805>

[^permo-w]: <https://news.ycombinator.com/item?id=50785997>

[^gdulli]: <https://news.ycombinator.com/item?id=50786186>

[^Retr0id]: <https://news.ycombinator.com/item?id=50785884>

[^NelsonMinar]: <https://news.ycombinator.com/item?id=50786974>

[^Arcorann]: <https://news.ycombinator.com/item?id=50788628>

[^mek6800d2]: <https://news.ycombinator.com/item?id=50788686>

[^SamInTheShell]: <https://news.ycombinator.com/item?id=50786416>

[^thrownaway561]: <https://news.ycombinator.com/item?id=50786460>

[^Aeolun]: <https://news.ycombinator.com/item?id=50790296>
