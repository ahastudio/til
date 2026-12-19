# xatlas

<https://github.com/jpcy/xatlas>

Lobste.rs 토론: <https://lobste.rs/s/zpksot/xatlas_mesh_parameterization_library>

## 소개

xatlas는 라이트맵 베이킹이나 텍스처 페인팅에 쓸 수 있는
고유한 텍스처 좌표(UV)를 만들어 주는 C++11 라이브러리다.
외부 의존성이 없고, 저장소 설명은 “메시 매개변수화 / UV 펼치기 라이브러리”다.
The Witness가 쓴 thekla_atlas의 독립 포크이며, 라이선스는 MIT다.
2018년 7월에 만들어졌고 별표는 2,600여 개, 마지막 푸시는 2024년 6월이다.
GitHub 저장소에 별도 홈페이지가 등록되어 있지 않고 README가 문서 역할을 한다.

## 사용 방법

### 통합

통합은 간단하다.
`source/xatlas`의 `xatlas.cpp`와 `xatlas.h` 두 파일만 기존 빌드에 넣으면 된다.
저장소 자체의 예제와 뷰어는 Premake로 빌드하고,
CMake는 별도 저장소(cpp-pm/xatlas)가 지원한다.
Windows에서는 `bin\premake.bat`로 Visual Studio 솔루션을
만들고 빌드 구성을 Release로 바꿔야 한다.
기본값인 Debug는 성능을 크게 떨어뜨린다고 README가 경고한다.
Linux에서는 `libgl1-mesa-dev`, `libgtk-3-dev`,
`xorg-dev`와 Premake 5가 필요하다.
Python 바인딩은 `xatlas-python`이다.

### 아틀라스 만들기

간단한 API는 세 호출이다.

| 순서 | 호출               | 하는 일                                                  |
| ---- | ------------------ | -------------------------------------------------------- |
| 1    | `xatlas::Create`   | 빈 아틀라스를 만든다                                     |
| 2    | `xatlas::AddMesh`  | 메시를 하나 이상 추가한다                                |
| 3    | `xatlas::Generate` | 메시를 차트로 나누고 매개변수화한 뒤 아틀라스로 패킹한다 |

결과는 `xatlas::Atlas`에 들어 있고,
입력 메시마다 UV 채널이 붙은 새 메시가 대응한다.
이음선(seam)이 생기므로 새 메시는 정점이 더 많지만 인덱스 수는 같다.
정리는 `xatlas::Destroy`로 한다.

도구나 편집기에 넣을 때는 `Generate` 대신 `xatlas::ComputeCharts`와
`xatlas::PackCharts`를 차례로 부른다.
모든 함수가 진행 콜백을 받고 거짓을 돌려주면 취소된다.
이 호출들을 여러 번 불러 아틀라스를 다시 만들 수 있어서, 예컨대 `PackCharts`를
반복하며 텍셀 대비 단위 비율이나 해상도 같은 옵션을 조정할 수 있다.
여러 아틀라스를 하나로 합치려면 `xatlas::AddUvMesh`로
추가한 뒤 `PackCharts`를 부른다.

### 알고리즘 배경

README는 참고 문헌으로 Ignacio Castaño의 라이트맵 매개변수화 글,
Sander 등의 Texture Mapping Progressive Meshes와 Multi-Chart Geometry Images,
Hormann 등의 Mesh Parameterization: Theory and Practice, D-Charts,
최소제곱 등각 사상(LSCM) 논문, Bounded-distortion Piecewise Mesh
Parameterization, Frostbite의 사전 계산 전역 조명 발표를 든다.

### 사용처

README의 “Used by” 목록에는 ArmorPaint, Bakery(Unity GPU 라이트매퍼),
Filament, Godot Engine, Graphite/Geogram, redner,
Skylicht Engine, UNIGINE, Wicked Engine 등이 있다.
관련 프로젝트로는 Microsoft의 UVAtlas, 상용 UV 펼치기 도구 Ministry of Flat,
Dust3D용 simpleuv, 이음선 보정용 seamoptimizer가 올라 있다.

## 비평

### 자동 UV의 품질 기준이 문서에 없다

README는 사용법과 참고 문헌을 충실히 담지만 결과의 왜곡이나 이음선 길이,
패킹 효율이 얼마나 나오는지 수치로 비교하지 않는다.
스크린샷으로 무작위 패킹과 전수 탐색(brute force) 패킹을
나란히 보여 줄 뿐이라서, 자기 모델에 맞는지는 돌려 보아야 안다.

### 유지보수가 느려진 상태다

마지막 푸시가 2024년 6월이다.
열린 이슈 50개 안팎이 남아 있다.
엔진에 포함해 쓰는 경우 필요한 수정은 각 엔진이 자기 사본에서 하게 된다.

### 입력 메시 품질에 의존한다

프로그램이 차트로 나누고 매개변수화하는 일반적 방식이므로
비정상적인 메시(겹친 면, 구멍, 퇴화 삼각형)는 결과를 해친다.
README는 입력 정리에 대해 말하지 않고, 정리 책임은 호출하는 쪽에 있다.

## 인사이트

### 라이트맵이 필요한 파이프라인의 기본 선택지로 둔다

파일 두 개를 복사해 넣는 통합 비용과 MIT 라이선스는
엔진이나 도구에 자동 UV를 넣을 때 진입 장벽을 낮춘다.
Godot, Filament 같은 엔진이 쓴다는 점이 안정성의 신호다.

### 패킹 파라미터를 반복해서 조정한다

차트 계산과 패킹을 분리해 둔 API 덕분에 차트는 한 번만 만들고
해상도와 텍셀 비율만 바꾸어 여러 번 패킹해 볼 수 있다.
도구에 넣는다면 사용자에게 이 옵션을 노출하는 편이 낫다.

### 학습형 파이프라인의 UV 단계에 쓴다

3D 생성 모델이 텍스처를 구울 때 메시의 UV가 필요하다.
xatlas는 파이썬 바인딩이 있어 생성한 메시에
UV를 붙이는 후처리 단계로 끼워 넣기 쉽다.
