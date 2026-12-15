# macOS 27 CoreStorage 볼륨 문제

원문: [macOS 27 Golden Gate does not actually support CoreStorage volumes – Wade Tregaskis](https://wadetregaskis.com/macos-27-golden-gate-does-not-actually-support-corestorage-or-hfs-volumes/)

HN 토론: <https://news.ycombinator.com/item?id=50356944> (141점, 129개 댓글)

Lobste.rs 토론: <https://lobste.rs/s/1zetje/macos_27_golden_gate_does_not_actually> (7점, 0개 댓글)

GN 토론: <https://news.hada.io/topic?id=36631>

## 요약

Wade Tregaskis는 2026년 10월 31일에 올린 글에서, macOS 27 Golden Gate가
CoreStorage 볼륨과 암호화된 HFS+ 볼륨을 사실상 지원하지 않는다고 보고한다.
macOS 15 Sequoia에서도 두 기술이 deprecated 상태였고 일부 도구가 제한되었지만,
그때는 데이터에 접근해 볼륨을 대체로 쓸 수 있었다고 한다.
부팅할 때 일부 HFS+ 볼륨만 수동으로 잠금을 풀어야 했고,
일부 볼륨은 APFS로 변환되지 않아 그 형식에 묶여 있었다는 것이다.
macOS 27에서는 마운트, APFS 변환, 지우기가 모두 되지 않는다고 적는다.

저자는 부팅 때 뜨는 대화상자도 문제로 꼽는다.
대화상자는 이 볼륨을 다음 버전인 macOS 28이 지원하지 않는다고
알리는데, 이미 27에서 쓸 수 없는 상태라 안내가 실제와 맞지 않는다는 것이다.
파일 시스템 팀이 알림 팀에 “지원이 없어진다”고
전하면서 버전 번호를 27 대신 28로 잘못 적었을 수도 있다고 추측한다.

### 시도한 작업과 결과

| 작업                           | 결과                                                            |
| ------------------------------ | --------------------------------------------------------------- |
| Disk Utility로 수동 마운트     | `com.apple.DiskManagement.disenter error 49,153`                |
| `diskutil mount`               | 잠긴 CoreStorage 논리 볼륨이므로 `unlockVolume`을 쓰라는 메시지 |
| `diskutil cs unlockVolume`     | 이미 잠금 해제되어 disk27에 연결되어 있다는 응답                |
| Homebrew `hfsutils`의 `hmount` | 논리 볼륨과 물리 파티션 모두 `not a Macintosh HFS volume`       |
| `mount_hfs -o rdonly`          | 읽기 전용으로 마운트되어 파일 목록 확인 가능                    |
| 읽기/쓰기 마운트               | 모든 방법에서 `Resource busy`(EBUSY)                            |
| 지우기(diskutil, Disk Utility) | 같은 `Resource busy`                                            |
| `diskutil apfs convert disk27` | 변환 도중 실패, 오류 -69860                                     |

`diskutil cs list`는 해당 볼륨을 Online,
암호화 AES-XTS, 상태 Unlocked로 보여 주었다.
저자는 `lsof` 등으로 살펴봤지만 이 볼륨을 열어 둔 것은 찾지 못했다고 한다.
저수준 명령은 다음과 같이 읽기 전용으로만 동작했다.

```bash
sudo mkdir -p /Volumes/Smash
sudo mount_hfs -o rdonly /dev/disk27 /Volumes/Smash
```

### 우회법과 결말

저자가 Gemini 4 Argon의 도움으로 찾은 우회법은 세 단계다.
`diskutil cs delete`로 논리 볼륨 그룹을 지우면 명령은
오류로 끝나지만 안쪽 논리 볼륨은 실제로 삭제된다.
그룹은 Offline으로 남고 두 번째 삭제 시도는 -69783으로 실패한다.
재부팅하면 그때부터 물리 볼륨을 지울 수 있다.

이 방법은 볼륨을 쓸 수 있게 되살리는 길이 아니다.
저자는 볼륨을 그대로 살리거나 APFS로 바꾸는 방법을 찾지 못해 HFS+와
CoreStorage 볼륨을 모두 지우고 백업에서 다시 만들었다.
더 나은 우회법이 있으면 글을 고치겠다며 독자의 제보를 청한다.
같은 문제가 macOS 27에서도 이어져 필수 시스템 기능이
최소 세 개의 주요 버전에서 동작하지 않았다고 쓴다.

## 분석

### 예고된 중단과 실제 동작의 시점이 다르다

Apple은 2026년 7월 22일자 지원 문서에서 macOS 28 이후에는
암호화되지 않은 Mac OS Extended 볼륨만 지원한다고 밝혔다.[^apple-28]
같은 문서는 macOS 26부터 해당 볼륨에 대해 Mac이
알림을 띄울 수 있다고 적는다.[^apple-28]
따라서 저자가 본 대화상자의 “28”은 공식 안내와 일치한다.

저자의 보고가 가리키는 지점은 그 앞에 있다.
공식 일정으로는 macOS 27까지 쓸 수 있어야 할 볼륨이 27에서 이미 마운트,
변환, 지우기 모두 실패한다는 것이다.
HN의 AceJohnny2도 Apple 문서가 28을 명시하므로
이번 동작은 다소 이르다고 짚었다.[^AceJohnny2-release]
사용 중단 예고의 시점과 기능이 깨지는 시점이 어긋난다는 것이 글의 핵심 관찰이다.

### 오류 메시지가 실제 상태를 설명하지 않는다

`diskutil mount`는 볼륨이 잠겨 있다고 하지만
`diskutil cs list`는 Unlocked로 표시한다.
`unlockVolume`을 실행하면 이미 잠금 해제 상태라고
답하므로 안내대로 따를 수 있는 길이 없다.
저자는 이 메시지를 틀린 안내로 평가한다.

`mount_hfs`를 직접 호출하면 읽기 전용 마운트가 되므로,
파일 시스템 드라이버가 데이터를 읽는 것 자체는 가능해 보인다.
막힌 곳은 Disk Utility와 `diskutil`이 쓰는 상위 경로와,
읽기/쓰기 마운트와 지우기 단계라고 볼 수 있다.
여기까지는 저자가 적은 관찰에서 이끌어낸 해석이며,
원인이 어느 계층에 있는지는 글에 나와 있지 않다.

### 볼륨 삭제가 바쁨 상태를 푸는 열쇠로 보인다

논리 볼륨 그룹 삭제가 일부만 성공하고도 재부팅 뒤에는 지우기가 된다는 관찰은,
`Resource busy`가 논리 볼륨의 존재와 묶여 있다는 가설을 뒷받침한다.
저자도 물리 볼륨이나 논리 볼륨 그룹을 붙잡고
있는 상태가 논리 볼륨이 지워지면 해소된다고 풀이한다.
이 가설대로라면 문제의 뿌리는 데이터가 아니라 볼륨을 연결해 둔 상태 정보에 있다.

읽기 전용 마운트가 되므로 삭제 전에
파일을 다른 곳으로 복사해 둘 수 있다고 해석할 수 있다.
저자는 이 경로로 복사했다고 적지 않았고 백업에서 다시 만들었다고만 쓴다.

## 비평

### “저장 장치가 쓸모없어진다”는 표현은 범위가 넓다

저자는 이 문제가 비싼 저장 장치를 완전히 쓸모없게 만든다고 쓴다.
HN의 Grombobulous는 CoreStorage의 주된 용도가 Fusion Drive였을
것이므로 어떤 하드웨어를 말하는지 궁금하다고 물었다.[^Grombobulous]
kstrauser는 CoreStorage를 얹은 저장소도 데이터를 옮기고
나면 다른 용도로 재사용할 수 있으며
하드웨어는 어떤 블록을 쓰는지 신경 쓰지 않는다고 답했다.[^kstrauser]
저자 스스로 볼륨을 지우고 다시 만들어 썼으므로 장치가 못 쓰게 된 것은 아니다.

반면 mrpippy는 Apple이 여러 해 동안 별도의 SSD와 HDD를
CoreStorage로 묶어 하나의 블록 장치로 판매했다고 설명했다.[^mrpippy]
MilaM은 CoreStorage가 암호화된 HFS+ 외장 저장소에도 쓰였다고 짚으며,
보관해 둔 Time Machine 백업이 앞으로 읽히지 않을 수 있다고 걱정했다.[^MilaM]
쓸모없어지는 것은 장치가 아니라 그 안의
보관 데이터에 대한 접근 편의라고 보는 것이 정확하다.

### 버전 번호 오타 가설은 Apple 문서와 맞지 않는다

저자는 대화상자의 28이 27의 오타일 수 있다고 “아마도”라는 단서를 달아 추측한다.
Apple의 지원 문서는 암호화된 HFS+의 지원 종료를
macOS 28로 일관되게 안내한다.[^apple-28]
대화상자는 이 안내를 그대로 옮긴 것이므로 오타 가설은 성립하기 어렵다.

글이 설명해야 할 질문은 오타인지 여부가 아니라,
27이 28의 동작을 미리 보이는 이유다.
이 부분은 Apple이 의도한 것인지 버그인지 글만으로는 알 수 없다.
저자 자신도 Apple이 무엇을 하려는지 모른다고 쓴다.

### 한 사례의 관찰이라 재현 조건이 비어 있다

보고는 2TB 볼륨 한 세트(이름이 Smash인 볼륨)에서 나온 결과다.
Mac 기종, macOS 27의 정확한 빌드, 연결 방식은 적혀 있지 않다.
저자는 시도한 모든 CoreStorage 기반 HFS 볼륨에서
읽기/쓰기 마운트가 실패했다고 쓰지만,
볼륨이 몇 개였는지와 어떤 조건에서 읽기 전용 마운트가 성공하는지는 알 수 없다.
다른 독자가 같은 증상을 만났는지는 이 글 밖의 자료가 필요하다.

Apple 문서가 안내하는 대응(암호화된 APFS로 변환, 복호화,
재포맷)이 macOS 27에서 왜 되지 않는지도 글은 다루지 않는다.
저자는 APFS 변환을 시도했고 실패했으나, 같은 문서가 변환 방법에서
Time Machine 백업 디스크는 제외한다고 안내하는 점은 언급하지 않는다.[^apple-28]

## 인사이트

### 사용 중단 예고와 제거 사이에서 기능이 먼저 약해진다

저자는 CoreStorage와 암호화 HFS+가 macOS 15에서 deprecated가 되었다고 적는다.
Apple은 26부터 알림이 시작되고 28에서 지원이 끝난다고 공지했다.[^apple-28]
저자의 경험은 이 세 단계 사이에 네 번째 단계가 있음을 보여 준다.
공식 제거 이전에 도구가 먼저 동작하지 않게 되는 구간이다.
Sequoia에서는 수동 잠금 해제와 일부 변환 실패로 시작했고,
27에서는 마운트와 지우기까지 번졌다.

이 패턴은 공지된 제거 날짜까지는 문제없이 쓸 수 있다는 가정을 위험하게 만든다.
deprecated가 처음 표시되는 순간이 마이그레이션의 기한이라고 보는 편이 안전하다.
AceJohnny2가 Apple은 자신들이 쓰지 않는 기술의 지원 약속을 믿지 말아야 한다고
쓴 것도 같은 경험칙이다.[^AceJohnny2-trust]
그는 Apple이 HFS+를 APFS로 대체한 것이 2017년이라 이 기술이
충분히 오래 쓰였다고도 말했다.[^AceJohnny2-trust]

### 읽기 전용 접근은 데이터를 꺼낼 수 있는 경로다

저자의 사례에서 `mount_hfs -o rdonly`는 끝까지 동작했다.
데이터에 접근할 수 있는 경로가 아직 있다면 옮겨 담는 작업은 가능하다.
읽기/쓰기 마운트와 지우기가 막혀 있어도 읽기 전용 경로는
파일을 꺼내 오는 데 쓸 수 있다.

따라서 오래된 암호화 HFS+ 볼륨이 있는 사용자의 순서는 분명하다.
Apple의 안내대로 업그레이드 전에 이전 macOS에서
변환하거나 복호화하거나 다시 포맷하고, 이미 27로
올렸다면 삭제 전에 읽기 전용 마운트로 데이터를 복사해 두어야 한다.
이는 저자의 글과 Apple 문서를 함께 놓고 이끌어낸 순서이며,
저자가 이 복사 경로를 검증했다고 쓰지는 않았다.

### 장기 보관 매체의 수명이 OS 공급사의 지원 정책보다 길다

HN에서 가장 많이 나온 반응은 백업을 어디에 두느냐였다.
Marsymars는 HDD 백업에 HFS+를 쓰기로 한 결정이 틀렸고, 이제 네이티브하게 HDD에
암호화 백업을 만들 방법이 없어 보인다고 썼다.[^Marsymars]
APFS가 HDD에서 너무 느리다는 반응도 있었다.
zimpenfish는 같은 외장 HDD에서 HFS+와 APFS를 모두 써 봤는데 APFS가 훨씬 나빴다고
적었고,[^zimpenfish] MilaM은 같은 하드 디스크로 비교해 옛 HFS+ 방식의
Time Machine이 APFS 방식보다 훨씬 빨랐다고 썼다.[^MilaM-speed]
mahboi는 HFS+ 볼륨 위의 암호화 스파스 번들 디스크 이미지로
이 문제를 피할 수 있어 보인다고 짚었다.[^mahboi]

이 속도 평가는 각자의 환경에서 나온 경험담이다.
공통점은 보관 데이터가 쌓이는 매체가 한 번 정해지면 수년을 가지만
OS가 지원하는 형식은 몇 년마다 바뀐다는 점이다.
대안으로 isityettime은 OpenZFS의 macOS 이식판이 Apple의 FSKit API를
바탕으로 사용자 영역에서 만들어지고 있다고 소개했다.[^isityettime]
hoherd는 HFS+의 조용한 데이터 손상 때문에 ZFS로 옮겼다고 했다.[^hoherd]
OS가 형식을 바꿀 때마다 보관 데이터를 옮겨야 하는 부담은 사용자가 지고
있고, 특정 공급사에 묶이지 않는 형식을 고르는 것이 그 부담을 줄이는 방법이다.

---

[^apple-28]: Apple Support, [About support for encrypted Mac OS Extended disks in macOS 28 or later](https://support.apple.com/en-us/125615), 2026-07-22

[^AceJohnny2-release]: <https://news.ycombinator.com/item?id=50360040>

[^Grombobulous]: <https://news.ycombinator.com/item?id=50358538>

[^kstrauser]: <https://news.ycombinator.com/item?id=50359061>

[^mrpippy]: <https://news.ycombinator.com/item?id=50359231>

[^MilaM]: <https://news.ycombinator.com/item?id=50359418>

[^AceJohnny2-trust]: <https://news.ycombinator.com/item?id=50360093>

[^Marsymars]: <https://news.ycombinator.com/item?id=50359218>

[^zimpenfish]: <https://news.ycombinator.com/item?id=50360118>

[^MilaM-speed]: <https://news.ycombinator.com/item?id=50362749>

[^mahboi]: <https://news.ycombinator.com/item?id=50362061>

[^isityettime]: <https://news.ycombinator.com/item?id=50366403>

[^hoherd]: <https://news.ycombinator.com/item?id=50360777>
