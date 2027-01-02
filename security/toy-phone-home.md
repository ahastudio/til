# 장난감 폰 펌웨어(firmware)의 숨은 프로그램

원문: [A Toy Phone That Knows How to Phone Home](https://aaddrick.com/blog/a-toy-phone-that-knows-how-to-phone-home)

HN 토론: <https://news.ycombinator.com/item?id=51144190> (302점, 106개 댓글)

GN 토론: <https://news.hada.io/topic?id=40145>

## 요약

Aaddrick Williams는 Amazon에서 산 장난감 폰(모델 PH05)의
펌웨어(firmware)를 Claude와 분석해 서버에 접속하고
명령에 따라 문자를 보내도록 만든 숨은 프로그램을 찾았다.
이 장난감에서는 SIM slot과 antenna를 찾지 못했고,
프로그램이 서버와 통신한 흔적도 없었다.
문제는 같은 프로그램이 SIM을 쓰는 휴대전화 펌웨어에도 있다는 점이다.

### 프로그램의 동작

서버 주소 두 개는 고정 값과의 XOR로 가려져 있었다.
전원이 켜진 시간이 누적 20일이 되면 10시간마다 서버에 접속하도록
되어 있고, 이 장난감은 분석 시점까지 약 9일을 세었다.
펌웨어를 Unicorn 에뮬레이터(emulator)에서 실행해 확인한 기능은 다음과 같다.

| 기능                                  | 에뮬레이터 결과                  |
| ------------------------------------- | -------------------------------- |
| IMSI, 통신망, software 버전 보고      | 작동                             |
| 서버가 정한 번호와 내용으로 문자 발송 | 번호는 전달, 내용은 수정 후 전달 |
| 가짜 수신 문자 생성                   | 수정 후 작동                     |
| 화면이 꺼진 상태의 음소거 통화        | message 번호를 고친 뒤 작동      |
| 서버가 정한 주소로 data 전송          | 가짜 통신망에서 작동             |
| 새 main 서버 주소 저장                | 작동                             |

이 시험은 software가 무엇을 하도록 만들어졌는지를 보여 준다.
실제 휴대전화에서 그런 일이 일어났다는 증거는 아니라고 글쓴이는 밝힌다.

### 다른 기기

글쓴이는 펌웨어 보관소에서 고른 32개 파일을
검색해 6개에서 같은 서버 이름을 찾았다.
BLU Z213, Symphony B69, GoTech S631과 C3310,
Nokia가 만들지 않은 2660 Flip의 다섯 기기다.
BLU, Symphony, GoTech의 파일에서는 에뮬레이터에서 프로그램이 접속하고
명령을 따랐고, 수신 문자를 숨기거나 지우는 규칙도 사용했다.
파일을 직접 고른 표본이므로 얼마나 흔한지는 알 수 없다.

### 비어 있던 domain

두 번째 서버의 domain인 `singcong.com`은 주인이 없었다.
프로그램은 새 서버 주소를 누가 보냈는지 확인하지 않으므로,
아무나 이 domain을 등록해 기기를 조종할 수 있었다.
글쓴이는 12월 30일에 직접 등록하고 서버를 두지 않았다.

이후 35시간 동안 `dm.singcong.com` 조회는 약 82,100건으로 추정됐다.
프로그램의 조회 빈도로는 설명하기 어려운 양이며,
글쓴이는 scanner나 다른 판본의 기기일 수 있다고 보고 원인을 단정하지 않는다.

### 사용자의 대응

표에 있는 기기라면 로그인 code나 사적인 용도로 쓰지 말고, 요금 청구서의
문자 발송 내역을 확인하고, 통신사에 유료 문자 차단을 문의하라고 글쓴이는 권한다.
프로그램을 지우는 방법은 찾지 못했다고 밝힌다.

## 비평

### 가능한 동작과 실제 피해

글은 프로그램의 기능, 이 장난감에서의 실행 가능성, 실제 피해를 구분해 적는다.
throwa356262는 작은 제조사가 남는 휴대전화 board를 재사용하면서
개발 kit의 telemetry를 이해하지 못해 남겼을 것이라고 봤다.[^throwa356262]
글쓴이는 code가 다른 제품에서 옮겨 왔다는 데는 동의하면서도, 접속은
명령을 받는 통로이고 찾아낸 명령 가운데 update는 없다고 답했다.[^aaddrick]
유입 경위가 부주의여도 기능의 위험은 그대로다.

### 지연 실행

ChrisMarshallNY는 20일을 기다리는 방식이 app 심사를
통과한 뒤 동작하는 trojan의 수법과 같다고 지적했다.[^ChrisMarshallNY]
짧은 시험 기간만 관찰하는 검사로는 이런 동작이 드러나지 않는다.

### AI가 수행한 분석의 검증

글쓴이는 조사, code 작성, emulation을 Claude가 했다고
밝히고, 외부의 검토는 아직 없었다고 적었다.
azod는 문제의 code에 대한 기술 세부가 글에 없다고 비판했다.[^azod]
펌웨어는 권리 문제로 공개하지 않았으므로,
독자가 결론을 재현하려면 같은 기기나 파일을 직접 구해야 한다.

### 가정의 방화벽

dibun75는 가정의 방화벽에서 통신을 확인해 막을 수 있느냐고 물었다.[^dibun75]
글쓴이는 실제 휴대전화의 통신은 이동통신 data로 나가므로 가정 방화벽에는
보이지 않고, 통신사가 막아야 한다고 답했다.[^aaddrick-firewall]

---

[^throwa356262]: <https://news.ycombinator.com/item?id=51146860>

[^aaddrick]: <https://news.ycombinator.com/item?id=51147594>

[^ChrisMarshallNY]: <https://news.ycombinator.com/item?id=51145862>

[^azod]: <https://news.ycombinator.com/item?id=51146275>

[^dibun75]: <https://news.ycombinator.com/item?id=51147149>

[^aaddrick-firewall]: <https://news.ycombinator.com/item?id=51147629>
