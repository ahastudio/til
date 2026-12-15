# 호스팅 이전 후 SPF 레코드 정리

원문: [Be sure to clean up your SPF records when moving hosts](https://darrelherbst.com/post/be-sure-to-clean-up-your-spf-records-when-moving-hosts/)

HN 토론: <https://news.ycombinator.com/item?id=50883376> (149점, 49개 댓글)

GN 토론: <https://news.hada.io/topic?id=38987>

## 요약

Darrel Herbst가 쓴 짧은 글이다.
실제 조직을 사칭한 메일을 받았는데,
그 조직이 예전 호스팅 업체에 걸어 둔 SPF 설정이 원인이었다고 설명한다.
그 조직은 호스팅 업체의 서버로 메일을 보내려고
`v=spf1 include:_spf.example.com …` 형태의 SPF 레코드를 등록했다.
이후 다른 업체로 옮기고도 이 `include`를 지우지 않았다.
피싱 발송자가 이를 알아채고 옛 업체에 계정을 만들어,
그 조직의 도메인으로 보낸 메일이 SPF 검사를 통과했다.
글의 권고는 호스트를 옮길 때 업체에 발송을 허용하려고
넣은 SPF 항목을 함께 지우라는 것이다.

## 분석

### 공격은 남은 위임에서 나온다

SPF는 도메인을 대신해 메일을 보낼 수 있는 서버를 DNS에 적어 두는 방식이다.
`include`는 다른 업체의 발송 서버 목록 전체에 권한을 위임하므로,
업체를 떠난 뒤에도 남은 `include`는 그 업체의 모든 고객에게 발송 권한을 준다.
글의 시나리오는 이 위임이 끊어지지 않아 생긴 것이다.

### 반론은 업체의 도메인 검증을 가리킨다

HN에서 jeromegv는 보통은 그렇게 단순하지 않다고 적었다.
업체가 SPF와 별개로 도메인 소유 검증을 요구하므로, 계정을 닫은
뒤에도 다른 사람이 그 도메인으로 가입해 보낼 수는 없다는 것이다.[^jeromegv]
steve918도 도메인 검증 없이 계정에 발송을
허용하는 서비스가 있느냐고 물었다.[^steve918]
이 반론이 맞다면 글의 사례는 검증이 약한 업체에서만 성립한다.
글은 사례의 업체 이름도, 검증이 없었다는 점도 적지 않았다.

## 비평

### 사례가 일반화에 비해 얇다

글은 한 건의 메일에서 출발하고, 해당 업체나 공격의 재현 경로를 밝히지 않는다.
villgax는 이것이 사용자 실수가 아니라 플랫폼의 문제라고 적었다.[^villgax]
jprjr_는 메일 업체가 고객에게 `include`를 넣으라고
안내하는 관행 자체를 바꿔야 한다고 주장했다.[^jprjr_]
권고가 사용자에게만 책임을 지우는 데 대한 지적이다.

### SPF만으로는 범위가 모자란다

kijin은 DKIM 레코드 정리가 더 중요하다고 적었다.
수신 측은 SPF를 단독 기준으로 쓰기보다 DKIM을 자주 보며,
업체가 고객별 키를 제대로 분리하는지는 믿기 어렵다는 것이다.[^kijin]
rmoriz는 DMARC가 없는 클라우드 업체발 메일을 모두 막는다고 했다.[^rmoriz]
글은 DKIM과 DMARC를 다루지 않는다.

## 인사이트

### 보내지 않는 도메인도 설정이 필요하다

edoceo는 메일을 보내지 않는 도메인에도 `-all` SPF 항목을 두라고 적었다.[^edoceo]
같은 원리로, 남은 위임을 지우는 일과 쓰지 않는 도메인을
잠그는 일은 모두 DNS에 허용 목록을 최소로 유지하는 일이다.

### 평판은 남의 흔적에서 무너진다

rbc는 몇 년 전 SPF에서 죽은 IP를 지우지 않았더니 누군가 그 IP로
스팸을 보내기 시작했다고 적었다.[^rbc]
발송 평판은 쌓기 어렵고, 지우지 않은 한 줄이 그 평판을 쓸 권한을 외부에 남긴다.

### 도메인을 닫을 때의 반대 위험도 있다

SoftTalker는 도메인을 닫고 만료시키면 다른 사람이 사서, 아직 그 주소로 오는
메일과 비밀번호 재설정을 받을 수 있다고 지적했다.[^SoftTalker]
옮길 때와 닫을 때 모두, 그 도메인에 걸린 서비스 목록을 먼저 정리해야 한다.

---

[^jeromegv]: <https://news.ycombinator.com/item?id=50885329>

[^steve918]: <https://news.ycombinator.com/item?id=50884890>

[^villgax]: <https://news.ycombinator.com/item?id=50888421>

[^jprjr_]: <https://news.ycombinator.com/item?id=50892669>

[^kijin]: <https://news.ycombinator.com/item?id=50885913>

[^rmoriz]: <https://news.ycombinator.com/item?id=50885009>

[^edoceo]: <https://news.ycombinator.com/item?id=50885740>

[^rbc]: <https://news.ycombinator.com/item?id=50889583>

[^SoftTalker]: <https://news.ycombinator.com/item?id=50892165>
