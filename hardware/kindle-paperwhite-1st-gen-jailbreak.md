# Kindle Paperwhite 1세대 탈옥과 KOReader

원문: [Using Kindle Paperwhite 1st gen (5th gen) in 2026 :: Issei.space](https://issei.space/blog/kindle-paperwhite-5th-gen-2026/)

HN 토론: <https://news.ycombinator.com/item?id=50785178> (101점, 72개 댓글)

## 요약

글쓴이가 2026년 12월 6일에 올린 글이다.
휴대폰으로 읽으면 눈이 피로해서 전자잉크 단말기를 써 보고
싶었고, 새 제품에 100달러 넘게 쓰는 대신 중고를
찾다가 케이스가 딸린 Paperwhite 1세대를 20달러에 샀다.
2012년에 나온 이 기기는 공식적으로는 5세대 Kindle이며
6인치 E Ink Pearl 화면(1024×768, 212 ppi), 내장 프런트 라이트,
1GHz CPU, 256MB 메모리, 2GB 저장 공간을 갖췄다.

책만 읽을 거라면 탈옥(jailbreak)은 필요 없다.
기본 펌웨어는 epub을 열지 못하지만 Calibre로 azw3로 바꿔 USB로 복사하면 된다.
글쓴이는 하드웨어를 만지는 것이 좋아서, 그리고 책 읽기 말고
다른 용도(RSS 리더, Grafana나 Home Assistant 화면)를 생각해서 탈옥했다.
결론은 20달러로 원하는 기기를 얻었고
눈의 피로도 휴대폰보다 덜한 것 같다는 것이다.

## 기기와 판단

글은 탈옥을 책 읽기의 전제가 아니라 만지작거리는 사람의 선택으로 구분한다.
Amazon은 가장 오래된 기기에서 계정 로그인을 막아 두어서,
이 기기에서는 Amazon 계정으로 산 책을 쓸 수 없는 경우가 있다.
그래서 글쓴이는 처음부터 homebrew로 방향을 잡았고,
KUAL(homebrew 실행기), KOReader(epub, azw3, PDF, mobi,
cbz를 여는 오픈소스 리더), kterm(루트 셸이 열리는 터미널)을 설치했다.

## 탈옥 절차

받았을 때 OS 버전은 5.1.1이었는데 이 버전에는 쓸 수 있는 탈옥 방법이 없었다.
최신 버전 5.6.1.1에는 WinterBreak와
WinterBreak 2가 있지만 두 가지 문제가 있었다.
WinterBreak는 Amazon 계정에 등록된 기기를 요구하는데
이 기기는 로그인이 막혀 있고, WinterBreak 2는 PW1의
오래된 브라우저가 HTTPS 문제를 일으켜 작동하지 않았다.
그래서 5.4.4로 내려가 오래된 탈옥 방법을 쓰는 우회로를 택했다.

글쓴이가 정리한 순서는 이렇다.
1. 비행기 모드를 켜서 기기가 스스로 업데이트하지 않게 한다.
2. 펌웨어를 5.4.4로 내린다.
3. 5.4용 탈옥 패키지를 설치한다.
4. KUAL과 KOReader 파일을 복사한다.
5. 펌웨어를 5.6.1.1로 다시 올린다.
6. 핫픽스를 실행해 최신 펌웨어에서도 탈옥이 작동하게 한다.

2번에서는 USB로 연결해 `update_kindle_5.4.4.bin`을 루트에 복사하고, 꺼내지 않은
채 전원 버튼을 12초 정도 눌러 기기가 마운트 해제되고 재시작되게 한다.
3번에서는 K5 Jailbreak 패키지의 `kindle-5.4-jailbreak.zip` 내용을
루트에 복사하고 Settings → Menu → Update Your Kindle을 실행하며,
성공하면 화면 아래에 JAILBREAK 표시가 뜬다.
6번의 핫픽스는 `Update_hotfix_universal.bin`이다.

정리하면 다운그레이드, 탈옥, 업그레이드, 핫픽스의 순서다.
5.6에는 탈옥을 바로 설치할 수 없어서 5.4.4를 거치는 길이 필요하다고 한다.

## homebrew 설치

설치 프로그램은 없고 USB로 파일을 복사하면 기기가 알아서 읽는다.
KUAL은 `KUAL-KDK-2.0.azw2` 한 파일을 `documents/`에 넣는 것이 전부이고,
꺼내면 Kindle Launcher라는 책으로 보인다.
다른 앱은 zip이고 패키지마다 구조가 달라서
헷갈린다는 점이 글쓴이가 가장 불편했던 대목이다.
KOReader의 zip에는 `extensions/` 폴더가 이미 들어 있어 내용을 루트에 합치고,
kterm의 zip에는 앱 폴더만 들어 있어 `extensions/` 안에 넣는다.
KUAL은 `extensions/<앱 이름>/` 아래의 것만 보여 주므로
어느 쪽이든 한 단계 더 깊거나 루트에 두면 보이지 않는다.

## 함정

공장 초기화를 하면 안 된다.
Amazon이 오래된 기기의 지원을 끝냈기 때문에
초기화 뒤에는 다시 등록할 수 없고, Amazon에서 산 책이 있으면 큰 문제가 된다.
기기가 충전만 되고 드라이브로 나타나지 않으면
데이터 전송이 되는 다른 케이블을 써야 한다.

`Start KOReader (no framework)` 항목은 화면이
깜박이는 문제를 없애 주지만 단점이 있다.
KOReader를 끝낼 때 Kindle UI 전체가 다시 시작되어 오래 걸리고,
USB로 연결하려면 KOReader를 먼저 끝내야 한다.
KOReader는 컴퓨터에 내보내지는 파티션에 있어서
USB 대용량 저장 모드와 동시에 돌 수 없기 때문이다.
SSH, Calibre 무선 연결, OPDS 카탈로그가 대안이지만
Wi-Fi를 켜야 하고 글쓴이는 아직 다 써 보지 않았다.

## 체크리스트

탈옥을 시도하기 전에 확인할 것을 정리하면 다음과 같다.
- 기기의 OS 버전과 지원되는 탈옥 방법이 있는지
- Amazon 계정으로 산 책이 있는지, 있다면 초기화하지 않기
- 데이터를 전송하는 USB 케이블이 있는지
- 실패해도 잃을 것이 없는 값의 기기인지

## 비평

### 탈옥이 필요한가라는 물음

HN에서 jeffbee는 Kindle이 싸고 상자에서 꺼내자마자 잘 작동하는데
왜 탈옥하는지 이해하지 못하겠다고 적었다.[^jeffbee]
글에는 탈옥이 필수가 아니고 취미라는 설명이 이미 있지만,
동기가 도입부가 아니라 중간에 나오는 구성이어서 읽는 사람이 놓치기 쉽다.
ctkhn은 기본 Kindle은 컴퓨터에서 케이블로 epub을 넣을 수 없고
Amazon 서버를 거쳐야 한다고 답했다.[^ctkhn]
글은 azw3로 바꿔 USB로 복사하는 길이 있다고
밝혀서, 두 설명은 변환을 직접 하느냐에 대한 차이다.

### 얻는 것과 치르는 것

howunfortunate는 탈옥 뒤 좋아진 점으로 잠금 화면 광고
제거, 직접 고른 사진을 잠금 화면에 두기, 검은 화면에 흰 글자 모드,
SSH로 케이블 없이 파일 옮기기, 글꼴 교체를 꼽았다.[^howunfortunate]
seba_dos1은 탈옥하면 기기를 대기가 아니라 깨끗하게 끌 수
있어 가끔 쓸 때 몇 달씩 충전이 유지된다고 적었다.[^seba_dos1]
반면 netfortius는 7년 넘은 기기 두 대에서 원래 소프트웨어로는
5~6일 쓰던 것이 KOReader에서는 하루 반 정도로 줄었다고 했다.[^netfortius]
글쓴이도 배터리 상태를 일주일 사용한 값(약 90%)으로만 보고하므로,
장기적인 배터리 비용은 이 글에서 알 수 없다.

### 절차의 재현 가능성

johndhi는 탈옥하려고 중고 Kindle을 샀다가 이전 사용자의 비밀번호,
Wi-Fi 연결, 최신 펌웨어 내려받기 같은 문제를 만나 포기했다고 적었다.[^johndhi]
yipinwong은 지원이 끝난 Kindle 두 대를
탈옥하다가 둘 다 켜지지 않는 상태가 되었다고 했다.[^yipinwong]
글의 절차는 글쓴이의 기기에서 작동한 순서이고,
정확한 파일 이름과 링크는 외부 글을 확인하라고 안내한다.
기기마다 OS 버전과 상태가 다를 수 있는데, 실패했을 때 되돌리는 방법은 글에 없다.

## 인사이트

### 가치가 어디에 있는지

글쓴이는 20달러에 얻은 기기에서 읽기와 DIY 화면이라는 두 용도를 본다.
hattar는 HN에서 자신은 탈옥했다가 곧 되돌렸고 기본 UI가 충분하며
Calibre가 형식을 자동으로 바꿔 준다고 적었다.[^hattar]
같은 기기에서 어떤 사람은 얻을 것이 없었고 어떤 사람은 광고
제거와 SSH를 얻었으므로, 탈옥의 가치는 기기의
성능이 아니라 쓰는 사람의 사용 방식에 달려 있다.

### 비용으로 본 중고 기기

글은 교체 배터리나 케이스가 기기 값만큼 들 수 있어서 경제성이 없다고 쓴다.
이 말은 수리가 아니라 사용을 전제로 하면
20달러가 전체 지출의 상한이 된다는 뜻이기도 하다.
배터리가 약해지면 교체하지 않고 다른 중고를 사는 것이 더 싸므로,
이런 기기는 수리하는 물건이 아니라 갈아 쓰는 물건으로 볼 수 있다.

---

[^jeffbee]: <https://news.ycombinator.com/item?id=50786036>

[^ctkhn]: <https://news.ycombinator.com/item?id=50786218>

[^howunfortunate]: <https://news.ycombinator.com/item?id=50786648>

[^seba_dos1]: <https://news.ycombinator.com/item?id=50788826>

[^netfortius]: <https://news.ycombinator.com/item?id=50786486>

[^johndhi]: <https://news.ycombinator.com/item?id=50785980>

[^yipinwong]: <https://news.ycombinator.com/item?id=50786573>

[^hattar]: <https://news.ycombinator.com/item?id=50786117>
