# OpenMono: 오픈소스 모노스페이스 글꼴

<https://openmono.com/>

<https://github.com/anomalyco/openmono>

HN 토론: <https://news.ycombinator.com/item?id=50724381> (365점, 112개 댓글)

GN 토론: <https://news.hada.io/topic?id=38249>

## 소개

OpenMono는 누구나 무료로 쓸 수 있는 오픈소스 고정폭(mono) 글꼴이다.
터미널, 편집기, 앱, 웹, 그래픽에서
고정폭 글자를 쓰는 사람을 위한 글꼴이라고 소개한다.
OpenCode를 만든 Anomaly 팀이 OpenCode용으로 만들었고, Iosevka를 바탕으로 한다.
OpenCode는 터미널, 데스크톱, 모바일, 웹에서 쓰는 오픈소스 coding agent다.

사이트가 내세우는 규모는 90개 스타일, 9개 굵기, 5개 너비,
55개 코드 ligature, 4개 대체 글자, 3,527개 문자다.
글꼴 높이 지표는 대문자 높이 690, x 높이 520, 기준선 0, 내림 −220이다.
저장소는 2026년 11월 17일에 만들어졌고, 2026년 12월 4일 기준 별 790개,
포크 13개, 열린 이슈 3개이며 홈페이지로 openmono.com을 등록해 두었다.
마지막 푸시는 2026년 12월 1일이다.

## 구성

### 굵기, 너비, 스타일

굵기는 Thin 100부터 Black 900까지 아홉 단계이고 각각 따로 그렸다고 한다.
너비는 Normal, SemiCondensed, Condensed, ExtraCondensed,
UltraCondensed 다섯 가지이며 글자 칸이 600에서 450 단위까지 좁아진다.
정체와 이탤릭을 합쳐 모두 90개 스타일이 각각 독립된 파일이다.
가변 글꼴(variable font)은 제공하지 않는다.

### ligature와 대체 글자

ligature는 55개가 기본으로 켜져 있다.
`->`, `=>`, `!=`, `<=`, `===`, `</>` 같은 코드 기호가 대상이며,
ligature가 되어도 입력한 글자의 칸 수를 그대로 유지한다.
엄격한 `===`는 선이 세 개이고, `<<`와 `>>` 같은 시프트 연산자는 합쳐지지 않는다.
끄려면 `calt` 기능을 0으로 설정한다.
대체 글자는 네 가지이고 기본은 꺼져 있다.

| 기능 | 글자 모양          |
| ---- | ------------------ |
| cv01 | 큰 사선이 들어간 0 |
| cv02 | 단층 a             |
| cv03 | 꼬리 있는 f        |
| cv04 | 2층 g              |

### 문자 범위

3,527개 문자가 라틴, 베트남어, IPA, 그리스, 키릴,
아르메니아 여섯 문자 체계와 기호를 포함한다.
두 개의 악센트가 붙는 베트남어 글자는 두 표시가 모두 들어가도록
다시 그렸고, 굵은 스타일에서는 악센트를 가볍게,
가는 스타일에서는 점을 무겁게 해서 작은 크기에서도 구분되게 했다고 한다.

### 세 가지 패밀리

OpenMono는 기본 패밀리이고, OpenMono Nerd는 터미널용이다.
Nerd 패밀리는 Nerd Fonts 16개 세트의 아이콘 10,876개를 더하고
모든 문자를 한 칸 폭으로 맞추며, 스타일은 4개다.
OpenMono Kinky는 열한 개 글자의 기본 모양을 곡선,
꼬리, 고리가 있는 형태로 바꾼 변형이다.
권장 사용처는 편집기에 OpenMono, 터미널에 OpenMono Nerd다.
다운로드 버튼은 세 패밀리를 한 zip으로 준다.

## 설치와 사용

macOS는 ttf 폴더의 파일을 모두 골라 Font Book에서
설치하거나 다음 명령으로 복사한다.

```bash
cp ttf/*.ttf ~/Library/Fonts/
```

Linux는 글꼴 폴더에 복사한 뒤 캐시를 갱신한다.

```bash
mkdir -p ~/.local/share/fonts/OpenMono
cp ttf/*.ttf ~/.local/share/fonts/OpenMono/
fc-cache -f
```

웹에서는 필요한 woff2 파일마다 `@font-face` 규칙을 하나씩 쓴다.
가변 글꼴이 없으므로 쓰는 파일만 불러오라고 안내한다.
VS Code에서는 ligature가 기본으로 꺼져 있어서 설정에서 켠다.

```json
{
  "editor.fontFamily": "OpenMono",
  "editor.fontLigatures": true
}
```

터미널은 OpenMono Nerd를 쓰라고 하며,
Ghostty에서는 `font-family = OpenMono Nerd`로 지정한다.
좁은 너비는 편집기와 터미널에서 패밀리 이름에 너비를
붙이고(`OpenMono Condensed`), 웹에서는 `font-stretch`를 100%,
87.5%, 75%, 62.5%, 50%로 지정한다.

## Iosevka와의 관계

사이트는 OpenMono를 새로 그린 글꼴이 아니라 Iosevka의 맞춤 빌드라고 밝힌다.
글자의 모양은 Iosevka의 것이고, 바뀐 것은 어떤 모양을 고르는지,
간격, 함께 배포하는 구성이다.

| 항목      | OpenMono의 선택                                                                    |
| --------- | ---------------------------------------------------------------------------------- |
| 글자 모양 | Iosevka의 여러 형태 중 92개 선택을 고정 (점 있는 0, 세리프 i와 l, 평평한 갈고리 f) |
| 비율      | 보통 너비의 칸이 600 단위로, Iosevka 기본 500보다 넓고 이탤릭 기울기는 11.8도      |
| ligature  | Iosevka의 것 대신 자체 55개                                                        |
| 대체 글자 | Iosevka의 많은 문자 변형과 스타일 세트 대신 cv01에서 cv04                          |
| 파일      | 90개 스타일을 TTF와 WOFF2로 바로 제공                                              |

사이트는 Iosevka를 그대로 좋아한다면 Iosevka를 쓰라고 권하며,
OpenMono는 같은 라이선스 아래의 의견이 뚜렷한 설정 하나라고 설명한다.
제작에는 Anomaly가 만든 모노스페이스 글꼴 편집기 Punch를 썼다고 한다.

## 라이선스와 사용처

SIL Open Font License 1.1로 개인, 오픈소스, 상업 작업에 모두 무료다.
앱에 넣어 배포하거나 웹사이트에 올리거나 인쇄물에 써도 되고
묶어서 배포하거나 수정할 수 있다.
글꼴 자체를 따로 파는 것만 안 된다.
OpenCode는 데스크톱과 모바일 앱, 웹사이트, 문서,
콘솔에 OpenMono를 쓰고 터미널 앱에는 OpenMono Nerd를 권한다고 한다.
OpenTUI도 자기 사이트에 쓴다.

## 비평

OpenMono의 특징은 대부분 Iosevka의 설정 선택이므로,
글꼴 자체의 새로움보다 선택된 조합이 취향에 맞는지가 쓸 이유가 된다.
사이트는 이를 숨기지 않고 밝히지만, 같은 결과를
Iosevka 빌드 계획으로 직접 얻을 수 있다는 설명과 함께,
미리 만든 파일이 주는 편의 외에 어떤 점에서 낫다는 비교는 제시하지 않는다.
Hacker News에서 emaro는 Iosevka 설정에 새 이름과
“the open-source mono font”라는 문구를 붙이는 것이 과하다고
적었고,[^emaro] nixosbestos는 Iosevka를 늘리고 넓힌 모양이며
Iosevka는 NixOS에서 설정해 계속 갱신해 쓸 수 있다고 말했다.[^nixosbestos]
randkyp는 상용 글꼴 Berkeley Mono와 글자 모양을 견준 비교 이미지를 링크하며,
이미 비슷한 Ioskeley 설정이 있는데 이쪽은 더 가깝다고 썼다.[^randkyp]

가독성과 코딩 용도의 적합성에 관한 주장,
예컨대 작은 크기에서 악센트와 점이 구분된다는 설명은
제작자 쪽의 설계 의도이며, 사용 평가나 비교 자료는 사이트에 없다.
칸 폭을 600 단위로 넓혔기 때문에 같은 글꼴 크기에서 한 줄에 들어가는 글자 수가
Iosevka 기본보다 줄어든다는 점도 선택 기준에서 고려할 사항이다.
한글 지원은 문자 범위 목록에 나오지 않는다.

codedokode는 사이트의 견본이 큰 글자 크기로 나와 실제 작은 크기에서의
모습을 알기 어렵다고 지적했고, ligature가 읽는 사람을 돕기보다 헷갈리게 한다며
`</`와 `===` ligature를 예로 들었다.[^codedokode]
LiamPowell도 ligature의 상태가 지나치다며
`!===`가 무엇인지 복사해 붙여 넣기 전에는 알 수 없었다고 했다.[^liampowell]
점이 찍힌 0은 취향이 갈리는 모양으로, codedokode는 어색하다고 했고
jonizzle은 슬래시 0을 더 좋아한다고 했다.[^jonizzle]

가변 글꼴이 없고 90개 스타일이 각자 파일이라 전체를
쓰면 TTF 폴더만 약 9.8MB, 전체 배포물이 31MB에 이른다.
웹에서는 쓰는 파일만 골라 불러야 하고 너비와 굵기를 연속적으로 조절할 수 없다.

---

[^emaro]: <https://news.ycombinator.com/item?id=50725463>

[^nixosbestos]: <https://news.ycombinator.com/item?id=50724972>

[^randkyp]: <https://news.ycombinator.com/item?id=50725948>

[^codedokode]: <https://news.ycombinator.com/item?id=50726524>

[^liampowell]: <https://news.ycombinator.com/item?id=50724965>

[^jonizzle]: <https://news.ycombinator.com/item?id=50726035>
