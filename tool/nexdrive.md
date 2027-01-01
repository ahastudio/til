# NexDrive

<https://nexdrive.kr/ko/>

## 소개

NexDrive는 NAS와 cloud 저장소를 Finder와
Windows 탐색기의 drive로 연결하는 유료 앱이다.
Google Drive, OneDrive, Dropbox, WebDAV,
SFTP, S3 호환 저장소 등 30여 개를 지원한다.
파일은 열 때 내려받고, 파일이 NexDrive server를 거치지 않는다고 안내한다.
개발사는 (주)엘픽이다.

## 주요 기능

| 기능            | 내용                                            |
| --------------- | ----------------------------------------------- |
| drive 연결      | 여러 저장소를 Finder와 탐색기에서 같은 방식으로 |
| NexDrop         | 내 기기 사이에 글자, link, image, 파일 전송     |
| NexDrive Player | NAS와 cloud의 영상을 내려받지 않고 재생         |
| 대량 변경 보호  | 많은 파일이 한꺼번에 지워지면 먼저 확인         |
| 이전 버전       | 날짜를 골라 되돌리기                            |
| AI Relay (beta) | Claude Code, Codex 대화를 암호화해 내 저장소에  |

NexDrop은 internet이나 NexDrive server를 거치지 않는다고 설명한다.
computer에서는 Mac의 `⌘⇧X`, Windows의 `Ctrl+Shift+X`로 보낸다.

## 지원 환경과 요금

macOS 13부터 15까지와 26(Apple Silicon, Intel),
Windows 10과 11을 지원하며, license 하나로 computer 2대까지 쓴다.
14일 무료 체험은 결제 수단과 login 없이 시작한다.

| 요금제 | 가격    | 조건                                |
| ------ | ------- | ----------------------------------- |
| 영구   | ₩34,900 | 1.x update 무료, 출시가는 12-31까지 |
| 연간   | ₩29,900 | 국내 카드는 자동 갱신 없음          |
| 3개월  | ₩9,900  | 국내 카드는 자동 갱신 없음          |

iPhone, Android 앱은 ₩9,900의 별도 구매다.

## 분석

### 저장소 통합의 가치

촬영 영상처럼 큰 파일을 NAS에 두고
필요한 부분만 여는 사람에게는 동기화 방식보다 disk를 덜 쓴다.
저장소마다 다른 client를 설치하는 대신 file manager 하나로
다루는 것이 이 앱이 내세우는 편의다.

## 비평

### 기능 범위

drive 연결에 전송, player, AI 대화 보관, 배포 도구까지 담고
있어 핵심 기능의 완성도를 가늠하기 어렵다.
연결이 끊겼을 때의 쓰기 처리, 파일 잠금,
충돌 해결 방식은 첫 화면의 설명만으로는 알 수 없다.

### 영구 license의 범위

무료 update는 1.x로 한정되므로 다음 주 version의 조건은 따로 봐야 한다.

## 인사이트

### 도입 전 시험

체험 기간에 큰 파일 upload를 중간에 끊어 보고,
두 computer에서 같은 파일을 고쳤을 때의 결과를 확인하는 것이 좋다.
저장소 계정 권한을 맡기는 앱이므로 업무용 계정에는
조직의 보안 기준을 먼저 적용해야 한다.
