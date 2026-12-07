# Open MT7601U 펌웨어

<https://github.com/matu6968/open-mt7601u-fw>

HN 토론: <https://news.ycombinator.com/item?id=50788025> (114점, 31개 댓글)

## 소개

MediaTek MT7601U USB 802.11n 어댑터용 RAM 펌웨어를
오픈소스로 다시 만든 저장소다.
저장소는 2026년 11월 21일에 만들어졌고
별도의 프로젝트 사이트는 등록되어 있지 않다.
목표는 Linux 커널에 들어 있는
`mt7601u` 드라이버와 함께 스테이션으로 동작하는 것이다.
접속, 키 설치, 채널 선택, 전송률 제어는 Linux가 맡고 하드웨어 암호 처리는
MAC이 맡으며, 펌웨어는 장치 시작과 USB·DMA, eFuse 읽기, 라디오 보정을 맡는다.

빌드는 GNU Make, Python 3.10 이상, 호스트 C 컴파일러가 필요하고
`make toolchain`이 `nds32be-elf`용 GCC 16과
binutils 2.47을 로컬 소스에서 부트스트랩한다.
이미지는 두 가지로, `mt7601u.bin`은 이진 보정·실행 기록을 남기고
`mt7601u-verbose.bin`은 사람이 읽을 수 있는 메시지를 남긴다.
LTO를 켠 조용한 이미지는 32,808바이트이고 이전 배치는 52,968바이트였다.

적재는 `/lib/firmware/updates/` 아래에 커널이 요청하는
경로로 바이너리를 두고 어댑터를 뽑았다 다시 꽂는 방식이다.
되돌릴 때는 저장해 둔 파일을 복원하거나 추가한 것을 지우면 된다.
펌웨어 소스는 GPLv2이고, 드라이버나 프로그램에
넣어 쓸 수 있도록 하는 예외 조항이 따로 있다.

README는 펌웨어 기능으로 세 가지를 더 든다.
Linux AP 드라이버 패치를 얹으면 2.4GHz 핫스팟 인터페이스 하나를 쓸 수 있고,
Wake on WLAN은 연결된 AP에서 온 프레임이 스테이션 MAC과 맞으면 USB 원격 깨우기
신호를 보내며, LED 명령은 켜기, 끄기, MAC 활동, 하드웨어 점멸 패턴을 지원한다.
WPA/RSN 그룹 재키는 Wake on WLAN 중에도 펌웨어 안에서 처리된다.
WEP40, WEP104, TKIP/MIC는 Linux 하드웨어 키 경로가 있으나
끝에서 끝까지의 검증을 기다린다고 README가 적는다.

## 비평

### 만든 방식과 출처

HN에서 placatedmayhem은 이 펌웨어가 MediaTek에서 나왔는지 처음부터 만든
것인지 물었고, kaszanka는 README가 제조사 펌웨어의 동작을 언급하고
레지스터를 심볼 상수 없이 주소와 값으로 접근하므로
리버스 엔지니어링 결과로 보인다고 답했다.[^kaszanka]
제출자 mateusz6768은 linux-firmware, IMILAB 보안 카메라 A1 이미지,
DVB-T2 셋톱박스 펌웨어 이미지 같은 알려진 MT7601U 펌웨어를
바탕으로 리버스 엔지니어링했다고 밝혔다.[^mateusz6768]
같은 사람은 작업이 대부분 AI로 이뤄졌다고 덧붙였다.
GPT 6.1 Sol이 주로 리버스 엔지니어링을 했고 GPT 6.2 Sol과
Claude Sonnet 5.5가 버그 수정과 다른 동작 추가를 마쳤다는 것이다.[^ai]
README의 `NOTICES.txt`가 소스의 출처를 정리한다고
하므로 어떤 부분이 어디에서 왔는지는 저장소 안에서 따져 볼 수 있다.

### 검증의 범위

README는 `QUALIFICATION.md`로 정확한 이미지의 시험 상태를,
`LOGGING.md`로 이벤트의 출처를 안내한다.
지원하지 않는 요청은 응답을 요구할 때만 실패하고, 시퀀스 0은 응답을 억제한다.
그러므로 이 펌웨어를 쓸 때 기대할 수 있는 것은 station 동작이고,
WEP와 TKIP 같은 기능은 아직 확인 대기 상태다.
gbraad는 HN에서 이 칩이 150Mbps 정도로 오래된 것이고
저장소가 2.4GHz 대역의 AP 모드만 다룬다고 짚었다.[^gbraad]

## 인사이트

### 펌웨어 블롭이라는 수명 제한

hedora는 HN에서 펌웨어 블롭이 휴대폰 같은 기기를 일찍 버리게
만드는 주요 수단이므로 소스 코드로 바꾸면 오래된 장치가
쓰레기장에 가는 것을 줄일 수 있다고 적었다.[^hedora]
소스가 있으면 의도적인 백도어를 막기도 쉽다는 것이다.
이 저장소는 그 가능성을 한 칩의 규모로 보여 준다.
어댑터가 싼 만큼 장치 자체의 가치는 작지만,
같은 방법이 값이 나가는 장치에 적용될 때 의미가 커진다.

### 열리는 용도

mmaunder는 wake on wlan 논리를 바꿔 HMAC 인증된 노크가 올 때만 컴퓨터를 깨우고
그 사이 호스트는 잠들어 있게 하는 구상을 적었다.[^mmaunder]
bobmcnamara는 AP와 재전송 없는 낮은 지연의 원시 패킷 전송을
꼽았고,[^bobmcnamara] drnick1은 제조사 펌웨어가 규제 때문에
막은 범위 밖으로 라디오를 쓸 수 있다고 했다.[^drnick1]
세 가지는 모두 제조사가 정해 둔 동작에서 벗어난 용도다.
펌웨어가 열리면 용도가 장치의 명세가 아니라 만드는 사람의 상상에 맞춰진다.

### AI 리버스 엔지니어링과 펌웨어의 장래

cromka는 AI 리버스 엔지니어링이 펌웨어를 다루는 방식을 바꿀 것이고
서명과 칩에 녹인 키가 없는 폐쇄 펌웨어는 줄어들 것이라고 보았다.[^cromka]
CamperBob2는 반대로 EU의 Cyber Resilience Act가 안전한 부팅과 서명된 펌웨어
업데이트를 요구하므로 그 준수가 사실상 보편화될 것이라고 반박했다.[^CamperBob2]
두 주장은 서명이 코드를 숨기는 것과 실행을 제한하는 것을 구분하면 양립한다.
서명된 펌웨어가 읽을 수 있게 공개될 수도 있고,
읽을 수 있어도 서명이 없는 코드는 실행되지 않는다.

---

[^kaszanka]: <https://news.ycombinator.com/item?id=50789187>

[^mateusz6768]: <https://news.ycombinator.com/item?id=50789299>

[^ai]: <https://news.ycombinator.com/item?id=50789335>

[^gbraad]: <https://news.ycombinator.com/item?id=50790151>

[^hedora]: <https://news.ycombinator.com/item?id=50789706>

[^mmaunder]: <https://news.ycombinator.com/item?id=50789129>

[^bobmcnamara]: <https://news.ycombinator.com/item?id=50789668>

[^drnick1]: <https://news.ycombinator.com/item?id=50789663>

[^cromka]: <https://news.ycombinator.com/item?id=50789521>

[^CamperBob2]: <https://news.ycombinator.com/item?id=50789661>
