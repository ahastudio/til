# Making Software의 셰이더 장

원문: [Making Software: Shaders](https://www.makingsoftware.com/chapters/shaders)

HN 토론: <https://news.ycombinator.com/item?id=46023013> (411점, 89개 댓글)

## 요약

Dan Hollick의 Making Software 시리즈 중 셰이더를 설명하는 장이다.
부제는 “x와 y 좌표만 가지고
고화질 그래픽을 그리는 법”이고 본문은 약 4,561단어다.
셰이더는 GPU에서 병렬로 도는 작은 프로그램이고
각 인스턴스가 아는 것은 자기 위치뿐이다.
그런데도 정교한 그래픽이 나오는 비결을 글은 짧게는 수학이라고 답한다.

### GPU가 이런 제약을 갖는 이유

CPU는 지연 시간을 줄이려고 소수의 강한 코어로 하나의 명령 흐름을
빠르게 처리하고, GPU는 처리량을 높이려고 수천 개의 단순하고
느린 코어로 많은 일을 동시에 처리한다고 설명한다.
글의 수치는 최신 멀티코어 CPU가 초당 약 1,000억 개,
GPU가 수십 조 개의 명령을 처리한다는 것이다.
인스턴스끼리 결과에 의존할 수 없어서 모든 인스턴스에 같은 값을
내려보내는 uniform이 데이터를 전하는 방법이다.

### 그래픽스 파이프라인

글은 파이프라인을 세 단계로 단순화하고 정육면체를 그리는 과정을 따라간다.

| 단계              | 하는 일                                                                |
| ----------------- | ---------------------------------------------------------------------- |
| 정점 셰이더       | 정점마다 실행되어 모델, 뷰, 투영 행렬로 위치를 화면 공간까지 변환한다  |
| 래스터화          | 프로그래밍할 수 없는 단계로 삼각형이 덮는 픽셀마다 프래그먼트를 만든다 |
| 프래그먼트 셰이더 | 프래그먼트마다 실행되어 색을 정한다                                    |

정점 셰이더에서 프래그먼트 셰이더로는
varying을 넘겨 정점 사이를 보간한 값을 받는다.
깊이 테스트, 스텐실 테스트, MSAA 안티앨리어싱,
블렌딩이 프레임버퍼 기록 앞뒤에 일어난다.
글은 사인파로 평면을 일렁이게 하는 정점 예제와, 해상도로 나눈 좌표로
그라디언트를 그리고 `u_time`과 `sin()`으로 움직이는 프래그먼트 예제를 든다.
조명은 주변광, 확산광, 정반사광을 합치는 Phong 모델로 설명하고, 확산광에는
법선과 빛 방향의 내적, 정반사에는 반사 방향과 시선 방향의 내적을 8제곱해서 쓴다.

### 쓰는 환경

셰이더는 OpenGL의 GLSL, Direct3D의 HLSL, Metal의 MSL처럼 API마다 언어가 다르다.
글은 OpenGL이 구식이 되어 Vulkan으로, WebGL이 WebGPU로 대체되고
있으며 WebGPU는 GLSL을 지원하지 않는다고 적는다.
대부분의 사람은 Three.js 같은 도구를 통해 쓰므로
저수준 API를 만질 일이 드물다고 한다.
컴퓨트 셰이더는 렌더링 파이프라인 밖에서 입자 시뮬레이션 같은 일을 맡고,
CUDA는 NVIDIA GPU에서 AI와 ML 계산에 쓰인다고 설명한다.

| 기술     | 주체      | 플랫폼        | 용도           |
| -------- | --------- | ------------- | -------------- |
| OpenGL   | Khronos   | 크로스 플랫폼 | 그래픽스(구식) |
| WebGL    | Khronos   | 브라우저      | 그래픽스(구식) |
| Vulkan   | Khronos   | 크로스 플랫폼 | 둘 다          |
| WebGPU   | W3C       | 브라우저      | 둘 다          |
| Metal    | Apple     | Apple 플랫폼  | 둘 다          |
| Direct3D | Microsoft | Windows, Xbox | 그래픽스       |
| CUDA     | NVIDIA    | NVIDIA GPU    | 컴퓨트         |

## 분석

### 사고방식의 전환을 앞세운다

글의 결론은 셰이더가 순차 프로그래밍과 다른 사고방식을 요구하고
파이프라인을 알면 전환이 쉬워진다는 것이다.
HN에서 GuB-42는 같은 지점을 짚었다.
펜으로 사각형을 그릴 때는 사각형이 있는 곳에 펜을 대고
윤곽을 그리지만, 프래그먼트 셰이더에서는 각 픽셀이 자기 위치를 보고
색을 계산해야 해서 거꾸로 생각해야 한다는 것이다.[^guB]

### 입문 글로서의 범위

내용은 정점, 프래그먼트 두 셰이더와 Phong 조명까지의 고전적 파이프라인이다.
광선 행진(ray marching)이나 부호 있는 거리 함수 같은
셰이더만으로 장면을 그리는 기법은 다루지 않는다.
HN에서 immibis는 이 점을 지적하며
Shadertoy와 Inigo Quilez의 글을 소개했다.[^immibis]

## 비평

### 플랫폼 서술의 오류

socalgal2는 글의 API 관계 도식이 틀렸다고 지적했다.
WebGL과 WebGPU는 Vulkan을 거치지 않고 곧바로 D3D와 Metal로 가고, Vulkan은
오픈 소스가 아니며, WebGPU가 브라우저에만 있다는 서술도 틀리다는 것이다.
Dawn(C++)과 wgpu(Rust) 같은 네이티브 구현이 있기 때문이다.[^socalgal2]
[wgpu](../rust/wgpu.md)와
[Firefox WebGPU](firefox-webgpu.md)가 같은 사실을 다룬다.
따라서 이 장의 API 비교표는 입문용 요약으로만 읽는 편이 안전하다.

### “x와 y만 안다”는 표현의 정밀도

LoganDark는 셰이더가 기본으로는 자기 x와 y도 모르고, 프래그먼트 좌표나 UV 같은
값을 입력(varying, 속성)이나 uniform으로 받아야 안다고 바로잡았다.[^logandark]
부제는 이해를 돕는 비유이고 엄밀한 서술이 아니다.

### 환경 구성에 대한 빈칸

CrimsonCape는 셰이더 영상은 많지만
GPU 코드에서 가장 어려운 부분은 구식이고 이해하기 어려운 설정이라고 했다.
어떤 데이터 형식을 GPU에 넘기는지, 텍셀, 배열,
버퍼의 차이가 무엇인지 설명하는 자료를 찾았다.[^crimson]
글은 파이프라인을 설명하지만 이 설정 단계는 다루지 않는다.

## 인사이트

### 입문 글에서 쓸 수 있는 부분

파이프라인 흐름, uniform과 varying의 구분,
Phong 조명의 계산은 다른 API로 옮겨도 그대로 쓰이는 개념이다.
API 비교표처럼 빠르게 낡는 부분은 별도 자료로 보완해야 한다.

### 함께 볼 자료

Scene_Cast2는 셰이더를 시험해 볼 도구로 Shadertoy(브라우저),
Shadron, SHADERed, KodeLife를 꼽았다.[^scene]
셰이더 수학 단계는 [셰이더 수학 단계](shader-math-levels.md)에서 다룬다.

---

[^guB]: <https://news.ycombinator.com/item?id=46024269>

[^immibis]: <https://news.ycombinator.com/item?id=46023705>

[^socalgal2]: <https://news.ycombinator.com/item?id=46024351>

[^logandark]: <https://news.ycombinator.com/item?id=46023950>

[^crimson]: <https://news.ycombinator.com/item?id=46026355>

[^scene]: <https://news.ycombinator.com/item?id=46024189>
