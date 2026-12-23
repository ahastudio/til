# Tripo Studio MCP와 3D 생성 서비스

<https://www.tripo3d.ai/>

<https://studio.tripo3d.ai/>

<https://studio.tripo3d.ai/mcp>

<https://github.com/Tripo-Developer/Tripo-Studio-MCP>

HN 토론: <https://news.ycombinator.com/item?id=43567742> (2점, 1개 댓글)

## 소개

Tripo는 텍스트나 이미지를 3D 모델로 바꾸는 AI 3D 생성 서비스다.
**이 서비스에서 가장 눈여겨볼 것은 Tripo Studio MCP다.** Studio MCP는
Claude Code, Codex, Cursor 같은 에이전트가 Studio의
3D 도구를 직접 부르게 하는 공식 MCP 서버다.[^guide]
대화창에서 모델 생성, 텍스처, rigging,
애니메이션, export까지 이어서 시킬 수 있다.

> **서버 주소 `https://msapi.tripo3d.ai/mcp` 하나면 연결된다.**
> API 키를 만들 필요가 없고, 이미 가진 Studio 크레딧을 그대로 쓴다.

## Studio MCP

### 핵심 특징

| 항목        | 내용                                                   |
| ----------- | ------------------------------------------------------ |
| 제공 방식   | Tripo가 운영하는 원격 서버라서 로컬에 띄울 서버가 없다 |
| 전송과 인증 | Streamable HTTP, OAuth(브라우저 로그인)                |
| API 키      | 필요 없다                                              |
| 크레딧      | 웹 Studio와 같은 잔액, 같은 작업별 단가                |
| 대상 계정   | 개인 계정(Free 포함), Team 계정은 아직 지원하지 않는다 |
| 공개 범위   | MCP로 만든 모델은 플랜과 상관없이 기본 비공개다        |
| 상업 이용   | 비공개와 별개로, 생성 당시의 플랜 조건을 따른다        |

공개 범위와 상업 이용 조건은 MCP 안내서를 따른다.[^guide]

### 연결하기

연결 안내는 Studio의 상단 메뉴 Tools > MCP, 계정 메뉴의 MCP,
또는 `studio.tripo3d.ai/mcp`에서 연다.[^help]

Claude Code는 두 줄이면 된다.

```sh
claude mcp add --transport http --scope user tripo https://msapi.tripo3d.ai/mcp
claude mcp login tripo
```

Codex도 두 줄이다.

```sh
codex mcp add tripo --url https://msapi.tripo3d.ai/mcp
codex mcp login tripo
```

Cursor는 `mcp.json`에 다음을 넣고 인증 버튼을 누른다.

```json
{
  "mcpServers": {
    "tripo": {
      "url": "https://msapi.tripo3d.ai/mcp"
    }
  }
}
```

클라이언트마다 설정 키가 다르다.[^help]

| 클라이언트              | 연결 방법                                                |
| ----------------------- | -------------------------------------------------------- |
| Claude Code, Codex      | 위의 명령                                                |
| Cursor                  | `mcpServers`의 `url`                                     |
| Antigravity             | `mcpServers`의 `serverUrl`                               |
| Gemini CLI              | `mcpServers`의 `httpUrl`과 `oauth.enabled`               |
| VS Code(GitHub Copilot) | `.vscode/mcp.json`의 `servers`, `type`은 `http`          |
| Claude 웹               | custom connector에 서버 주소를 넣고 OAuth 선택           |
| ChatGPT, Manus          | 각 앱의 plugin 목록에서 Tripo AI 설치                    |
| MiniMax Code            | plugin 목록에서 Tripo Studio 설치                        |
| 그 밖의 MCP 클라이언트  | Streamable HTTP와 OAuth dynamic client registration 지원 |

권한은 30일간 유효하고, 계속 쓰면 자동으로 갱신된다.[^help]

### 함께 설치하는 스킬

Tripo는 서버와 별도로 `tripo-studio-mcp` 스킬을 GitHub에 공개했다.
에이전트에게 도구를 어떤 순서로 쓰고, 작업 결과를 어떻게 기다리고,
비용을 어떻게 답할지 알려 주는 지침이다.

```sh
npx skills add Tripo-Developer/Tripo-Studio-MCP --skill tripo-studio-mcp
```

Claude Code에서는 plugin으로도 설치한다.

```text
/plugin marketplace add Tripo-Developer/Tripo-Studio-MCP
/plugin install tripo-studio-mcp@tripo-studio
```

에이전트에게 설치를 통째로 맡기는 방법도 있다.
저장소의 스킬을 설치하고 서버 주소에 OAuth로
연결한 뒤 도구를 확인하라고 지시하면 된다.

### 첫 작업

크레딧을 쓰기 전에 읽기 전용 요청으로 연결을 확인한다.[^guide]

```text
List my first 5 Tripo models.
```

빈 목록이 나와도 정상이며, 계정에 아직 모델이 없다는 뜻이다.

그다음에는 원하는 결과를 말로 적는다.

| 목적                     | 요청 예                                             |
| ------------------------ | --------------------------------------------------- |
| 게임 소품                | 나무 상자와 통을 low-poly로 만들고 FBX로 내보내기   |
| 캐릭터                   | 콘셉트 이미지를 모델로 만들고 rigging과 걷기 동작   |
| Blender 장면의 배경 소품 | 가판대와 수레를 만들고 UV와 PBR 재질 적용           |
| 웹의 제품 뷰어           | 소파를 만들고 미리보기가 있는 HTML 한 파일로 만들기 |
| 3D 프린트                | 참조 이미지로 만든 뒤 파트로 나누고 절단면 메우기   |

각 단계는 별도 작업이고 따로 과금된다.
비싼 작업은 한 단계씩 결과를 보고 다음을 시키는 편이 낫다.[^guide]

### 도구 목록

도구 이름을 몰라도 말로 시키면 되지만, 문제를 좁힐 때는 이름이 유용하다.[^guide]

| 분류           | 도구                                                                               |
| -------------- | ---------------------------------------------------------------------------------- |
| 3D 생성        | `tripo_text_to_model`, `tripo_image_to_model`, `tripo_multiview_to_model`          |
| 형상           | `tripo_smart_low_poly_model`, `tripo_segment_model`, `tripo_complete_model`        |
| UV             | `tripo_uv_unwrap`                                                                  |
| 텍스처와 재질  | `tripo_texture_model`, `tripo_texture_upscale`, `tripo_generate_pbr`               |
| 애니메이션     | `tripo_rig_model`, `tripo_text_to_motion`, `tripo_retarget_model`                  |
| 이미지         | `tripo_generate_multiview_images`, `tripo_upscale_image`, `tripo_split_image`      |
| 가져오기, 내기 | `tripo_import_model`, `tripo_export_model`, `tripo_copy_model`                     |
| 업로드 권한    | `tripo_create_image_upload_grant`, `tripo_create_model_upload_grant`               |
| 자산 조회      | `tripo_list_model_assets`, `tripo_get_model_asset` 등 image, motion, export 조회   |
| 작업 관리      | `tripo_get_model_task`, `tripo_list_active_model_tasks`, `tripo_cancel_model_task` |
| 작업 복구      | `tripo_get_model_task_by_idempotency_key`                                          |

export 형식은 GLB, FBX, USDZ, OBJ, STL, 3MF다.
FBX에는 Blender, 3ds Max, Mixamo용 preset이 있다.

### 에이전트 작업 흐름

스킬의 workflow 문서는 여러 도구를 잇는 순서를 정해 둔다.[^workflows]

- 이미지 한 장에서 네 방향 view를 만들어 multiview 생성에 넘긴다.
- 모델을 파트로 나눈 뒤 파트 이름으로 골라 편집한다.
- rigging한 모델에 motion preset을 적용해 export한다.

공식 튜토리얼은 참조 이미지 한 장으로 Blender 장면을 만든다.[^tutorial]
Codex가 `tripo_split_image`로 물체를 분리하고,
물체마다 HD 모델을 만든 뒤, Blender MCP로 배치한다.
여덟 개짜리 장면은 약 2시간과 약 360크레딧이 든다고 한다.
생성 자체는 30분 미만이고 나머지는 에이전트의 계획과 조립 시간이다.

프롬프트에는 다음 제약이 들어 있다.

- 모델이 모두 준비되기 전에는 Blender 도구를 쓰지 않는다.
- 빈자리를 채우는 placeholder를 만들지 않는다.
- 배치에는 이동, 회전, 균등 크기 조절만 쓴다.
- 승인 없이 `tripo_text_to_model`을 쓰지 않는다.
- 정면, 우측, 3/4, 상단 view를 확인한다.

Blender MCP 말고도 Unreal MCP, Roblox MCP와 함께 쓰는 사례가 소개된다.[^blog]

### 크레딧

작업 단가는 웹 Studio와 같지만,
무료 체험과 무료 재시도는 MCP에서 쓸 수 없다.[^guide]
다음은 스킬이 싣는 참고 추정값이며,
실제 요금은 Studio에서 확인하라고 적혀 있다.[^credits]

| 작업                            | 크레딧 | 조건                               |
| ------------------------------- | ------ | ---------------------------------- |
| HD v3.5 생성(텍스트, 이미지)    | 30     | Free 가능, multiview는 유료 플랜   |
| HD v2.5, v3.0, v3.1 생성        | 15     | Free 가능, multiview는 유료 플랜   |
| Smart Mesh P1                   | 35     | Free 가능, multiview는 유료 플랜   |
| Smart Mesh P2                   | 100    | 유료 플랜                          |
| 2K 텍스처                       | 10     | 4K는 합계 20, 8K는 합계 30         |
| 파트 분할                       | 40     | 유료 플랜                          |
| 파트별 생성                     | 30     | 유료 플랜                          |
| Smart low-poly                  | 35~40  | 삼각형 35, quad 40, Smart UV는 +20 |
| rigging                         | 20     |                                    |
| motion retarget                 | 10     |                                    |
| 자신의 모델 export, 모델 import | 0      | 플랜별 export 한도 적용            |

한 번의 요청이 사용 내역에 여러 줄로 남을 수 있다.
텍스처를 넣은 Ultra 모델은 웹에서는 40크레딧 한 줄이지만,
MCP에서는 15, 15, 10의 세 줄이다.[^guide]

### 제한과 주의

| 제한                  | 대응                                     |
| --------------------- | ---------------------------------------- |
| 웹 라이브러리 미표시  | 에이전트에서 조회해 내려받는다[^help]    |
| 짧은 수명의 서명 URL  | 바로 저장한다[^guide]                    |
| 제출 결과 불분명      | 재시도 말고 원래 작업을 조회한다[^guide] |
| 일부 웹 client의 첨부 | 이미지가 Tripo로 전달되지 않는다[^guide] |
| 파트 이름 지정 분할   | 웹의 Segmentation 도구를 쓴다[^help]     |
| 표준 remesh           | 지원하지 않고 low-poly만 된다[^help]     |
| canvas workflow       | 이번 release에 없다[^help]               |
| 도구 이름과 동작      | 정식 출시 전까지 바뀔 수 있다[^guide]    |

Claude 웹을 custom connector로 연결한 경우가 첨부 문제의 예다.[^guide]
이때는 Studio에 직접 올리거나, 이미지를 설명하게 해 text-to-3D를 쓴다.

### Tripo CLI와의 차이

CLI는 developer platform 계정의 별도 API 크레딧을 쓰고,
Studio MCP는 Studio 구독 크레딧을 쓴다.[^blog]
MCP 안내서는 Studio 메뉴에서 CLI 진입점을 없앴으며
새 작업은 MCP로 시작하라고 안내한다.[^guide]
코드로 직접 붙이는 경로는 [Tripo API 개발자 사이트](tripo-api.md)가 다룬다.

## Studio 서비스

### 모델

High Detail Model은 최대 200만 폴리곤의 고정밀 모델로,
렌더링, VFX, 3D 프린트, 제품 시각화를 겨냥한다.
Smart Mesh는 네이티브 quad 메시를
내서 게임 엔진에 바로 쓰기 좋은 형태를 겨냥한다.
웹 Studio에는 분할, retopology, 텍스처, rigging, 애니메이션과 Blender,
Maya, Unity, Unreal 등으로 잇는 DCC Bridge(유료)가 있다.[^pricing]

### 요금

USD 기준, 연간 결제의 값이다.[^pricing]

| 플랜 | 연간 결제 금액 | 월 크레딧 | 동시 작업 | 공개와 상업 이용                |
| ---- | -------------- | --------- | --------- | ------------------------------- |
| Free | $0             | 200       | 1         | 웹 생성물은 공개, 비상업        |
| Pro  | $240           | 3,000     | 10        | 비공개, 상업 이용               |
| Max  | $1,080         | 25,000    | 100       | 비공개, 상업 이용               |
| Team | 좌석당 $1,782  | 90,000    | 200       | 비공개, 상업 이용(MCP는 미지원) |

추가 크레딧은 $10에 1,000, $100에 12,000, $500에 62,000, $1,000에 130,000이다.
할인 행사에 따라 값이 자주 바뀐다.

TripoSR은 Tripo AI와 Stability AI가 공개한 오픈 모델이며
[TripoSR](triposr.md)에 정리했다.
에이전트에서 Tripo를 부르는 중개 서비스는 [Genex](../game/genex.md)가 다룬다.

## 분석

### 에이전트를 새 작업 화면으로 만든다

Studio MCP는 API를 하나 더 낸 것이 아니라,
기존 구독자가 에이전트를 Studio의 화면처럼 쓰게 한 것이다.
API 키 발급과 별도 충전이 사라지면서
연결의 장벽이 브라우저 로그인 한 번으로 줄었다.
ChatGPT와 Manus의 plugin까지 더하면 개발자가 아닌 사용자도 대상에 든다.

### 진짜 가치는 다른 MCP와의 조합에 있다

3D 생성만 놓고 보면 웹 Studio와 결과가 같고 단가도 같다.
달라지는 것은 생성 앞뒤의 일이다.
에이전트는 참조 이미지를 읽어 물체를 나누고, 여러 작업을 지켜보고,
Blender나 Unreal MCP로 결과를 배치한다.
튜토리얼의 2시간 가운데 대부분이 조립에 쓰인다는 점이 이를 보여 준다.

## 비평

### 무료 모델 수 환산은 최신 모델 기준이 아니다

요금 페이지는 200크레딧을 약 13개 모델로 설명하는데, 이는 모델당 15크레딧이다.
스킬의 참고표에서 HD v3.5는 30크레딧이고 텍스처는 따로 10크레딧이다.
최신 모델에 텍스처까지 넣으면 무료로 만들 수 있는 수는 크게 줄어든다.

### 결과가 Studio에 남지 않는 것은 큰 빈틈이다

같은 계정과 같은 크레딧을 쓰면서 결과는 웹 라이브러리에 보이지 않는다.
에이전트 대화를 잃거나 파일을 내려받지 않으면
돈을 낸 결과를 다시 찾기가 번거로워진다.

### 여러 단계 요청의 비용을 막는 장치가 약하다

한 문장이 여러 작업으로 번지고 각 작업이 따로 과금된다.
MCP로 만든 결과에는 무료 재시도도 없다.
안내서는 한 단계씩 시키라고 권하지만, 이는 사용자의 습관에 맡기는 방법이다.

## 인사이트

### 요청에 비용 한도와 멈출 지점을 함께 적는다

에이전트에게 모델 생성 방식(HD 또는 Smart Mesh), 만들 개수,
쓸 수 있는 크레딧, 승인받을 단계를 처음에 적어 주는 편이 안전하다.
스킬도 정적인 참고표만으로는 계정의 지출 상한을
보장할 수 없다고 적는다.[^credits]

### 저장 위치를 작업의 일부로 시킨다

링크는 만료되고 웹 라이브러리에는 남지 않으므로,
생성 요청에 내려받을 폴더와 형식을 함께 적는다.

### 승인하는 권한 범위를 읽는다

서버의 보호 자원 metadata에는 자산과 작업 권한 말고도
canvas 편집과 삭제, 결제 정보 읽기 scope가 올라 있다.[^scopes]
canvas workflow는 아직 제공되지 않는다고 하므로, 승인 화면에 나온 범위를
확인하고 쓰지 않는 연결은 Authorized apps에서 해제한다.

---

[^guide]: Tripo, [Tripo Studio MCP](https://www.tripo3d.ai/product-doc/studio/mcp/mcp-guide), 2026-11-25

[^help]: Tripo, [Getting Started with Tripo Studio MCP](https://www.tripo3d.ai/help/mcp/getting-started-with-tripo-studio-mcp), 2026-12-22

[^blog]: Tripo, [Tripo Studio MCP: Create 3D in Your AI Agent](https://www.tripo3d.ai/blog/tripo-studio-mcp), 2026-12-17

[^tutorial]: Tripo, [From Reference Image to Blender Scene: Codex + Tripo Studio MCP](https://www.tripo3d.ai/tutorials/codex-tripo-studio-mcp), 2026-11-26

[^workflows]: Tripo, [Tripo Studio workflows](https://github.com/Tripo-Developer/Tripo-Studio-MCP/blob/main/skills/tripo-studio-mcp/references/workflows.md), 2026-12-22

[^credits]: Tripo, [Feature entitlements and credit rules](https://github.com/Tripo-Developer/Tripo-Studio-MCP/blob/main/skills/tripo-studio-mcp/references/credit-rules.md), 2026-12-22

[^pricing]: Tripo, [Pricing - Tripo AI](https://www.tripo3d.ai/pricing), 2026-12-22

[^scopes]: Tripo, [OAuth Protected Resource Metadata](https://msapi.tripo3d.ai/.well-known/oauth-protected-resource/mcp), 2026-12-22
