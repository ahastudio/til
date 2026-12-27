# Claude Code에 더 큰 작업을 맡기는 방법

트윗: [How to hand Claude Code bigger work](https://twitter.com/addyosmani/status/2136723307953262903)

## 요약

Addy Osmani가 2026년 12월 26일에 쓴 Twitter 장문 글이다.
Claude Code가 스스로 검증할 수 있게 만들고,
사람은 통제권을 가진 채 더 큰 작업을 맡기는 팁 12가지를 다룬다.
팁은 데스크톱 앱과 클라우드를 기준으로 하고, 터미널 명령이 다르면 따로 적는다.

| 번호 | 팁                                         | 쓰는 도구              |
| ---- | ------------------------------------------ | ---------------------- |
| 1    | 앱을 실행하고 시험하는 법을 가르친다       | `/run-skill-generator` |
| 2    | 야심 있는 문제 전체를 준다                 | 프롬프트               |
| 3    | 결과를 말하고 절차는 맡긴다                | `/goal`                |
| 4    | 큰 작업 전에 Claude가 나를 인터뷰하게 한다 | 프롬프트               |
| 5    | 결론을 다른 Claude가 반박하게 한다         | 서브에이전트           |
| 6    | 끝내기 전에 시험을 돌린다                  | `Stop` hook            |
| 7    | 두 번 고쳐 주었으면 규칙으로 만든다        | `CLAUDE.md`            |
| 8    | auto mode가 해도 되는 일을 평문으로 알린다 | `autoMode` 설정        |
| 9    | 긴 작업은 클라우드로 옮긴다                | cloud session          |
| 10   | 반복되는 잡일은 예약한다                   | Scheduled tasks        |
| 11   | pull request를 병합 직전까지 맡긴다        | `/ship`, Auto-fix      |
| 12   | 끝나기 전에 무엇을 검토할지 정한다         | diff 화면, `/btw`      |

## 검증 수단 만들기

### 실행 방법 알려 주기

시험 통과가 앱이 뜬다는 뜻은 아니다.
`/run-skill-generator`로 한 번 배우게 하면,
시작 명령과 필요한 토큰, 기본 시험을 스킬로 남긴다.
저자의 작은 데모 서버에서는 30초쯤 걸렸고,
알 수 없는 포트를 요청하면 서버 전체가 죽는 문제까지 찾았다.
팀과 다른 Claude도 쓰게 되므로 커밋하기 전에 스킬을 읽는다.
그 뒤에는 `/verify`로 실행 중인 앱에서도 확인한다.

### Stop hook

Claude가 끝내려 할 때 시험을 돌리고, 실패하면 고치러 돌아가게 한다.

```json
{
  "hooks": {
    "Stop": [
      {
        "hooks": [
          { "type": "command", "command": "npm test >&2 || { echo 'Tests failed'; exit 2; }" }
        ]
      }
    ]
  }
}
```

프롬프트의 제약과 hook이 부딪칠 수 있다.
파일 하나만 고치라고 했는데 통과에 두 번째 파일이 필요하면 되풀이가 생긴다.
연속 8번 막으면 Claude Code가 다음 차단을 무시하고
턴을 끝내며, 이 횟수는 Claude가 도구를 쓸 때마다 다시 0이 된다.
`.claude/settings.json`에 커밋하면 데스크톱과 저장소 하나짜리 cloud session에
적용되지만, Project의 스레드에는 적용되지 않으므로 CI에 기대야 한다.
시험이 느리면 일부만 건다.

## 큰 작업 요청하기

### 문제 전체와 결과

“이 충돌을 고쳐”라고 하면 충돌 하나가 고쳐진다.
원하는 것이 충돌 없는 앱이면 그것을 요청하고,
충돌 보고서와 버전·커밋 대응, 재현 절차를 볼 수 있게 한다.
데모에서는 보고서 12건 중 11건을 원인 두 가지로 좁혀 고치고
시험을 만들었고, 남은 한 건은 설명하지 못했다며 필요한 접근 권한을 적었다.

```text
Look at the crash reports in crash-reports/ and find the causes behind most of
them. Reproduce each one, fix it, and show me it no longer happens. Then tell me
what access you were missing, so that you could do this every week without me.
```

절차를 정해 주면 더 나은 길이 있어도 그 절차를 따른다.
원하는 결과, 제약, 달성 판정 방법만 주고 나머지는 열어 둔다.
데모의 CSV 내보내기는 약 3.2초에서 40ms가 되었고,
프롬프트는 병목이 무엇인지 말하지 않았다.
측정할 수 있는 수치가 가장 큰 몫을 하며, 수치가 없으면
실패하는 시험이나 화면 캡처, 이전 판과 비교한다.
긴 실행에는 `/goal`을 써서 다른 모델이 도달 여부를 판정하게 한다.

### 인터뷰

몇 시간 걸리는 작업에서는 처음의 추측이 틀린 것을 끝에야 알게 된다.
계획 전에 코드를 보고, 한 번에 하나씩,
답에 따라 설계가 바뀌는 질문부터 최선의 추측을 붙여 묻게 한다.
책상 앞에 있을 때 마치고 요약을 cloud session에 넘긴다.
실행 중에 생기는 결정에는 다음 문장을 덧붙인다.

```text
Keep an implementation-notes.md as you go. If you have to depart from what we
agreed, take the safer option, write down what you did and why, and carry on.
Read that file first when you come back.
```

## 결론 반박시키기

분석을 스스로 확인하라고 하면 자기 가정을 확인하게 된다.
새 서브에이전트(subagent)에게 결론을 반증하라고 맡긴다.

```text
Have one subagent list everything wrong with server.js. Then have a second,
fresh subagent try to prove each finding wrong by running the code. Show me only
the ones that survive, with what you ran.
```

비용이 더 들므로 중요한 코드에 쓴다.
경쟁 상태라면 TLA+로 모의해 문제를 일으키는 순서를 찾고,
실제 코드에서 재현한 뒤에 고치게 한다.

## 규칙과 권한

같은 교정을 두 번 했으면 `CLAUDE.md`의 규칙으로 만들되,
저장하기 전에 줄을 보여 달라고 한다.
규칙이 아니라 볼 수 없는 자료가 문제일 때도 있으므로,
“처음에 맞히려면 무엇을 보았어야 하는가”도 묻는다.
`CLAUDE.md`는 약 200줄 아래로 두고, 긴 절차는 스킬로 옮긴다.
`/doctor prompt-audit CLAUDE.md`는 지우거나 고칠 줄과
이유를 보여 주며, 승인하기 전에는 바꾸지 않는다.

auto mode에는 할 일과 하지 말 일을 새 동료에게 하듯 알려 준다.

```json
{
  "autoMode": {
    "soft_deny": [
      "$defaults",
      "Deleting or rewriting anything under data/tide-archive/"
    ],
    "allow": [
      "$defaults",
      "Restarting the harbor-log dev server on port 4000"
    ]
  }
}
```

`soft_deny`는 그 행동을 직접 요청하면 넘을 수 있고 `hard_deny`는 넘을 수 없다.
`"$defaults"`를 넣지 않으면 기본 동작을 덮어쓴다.
이 설정은 `~/.claude/settings.json`에 둔다.
프로젝트의 `settings.json`에 적은 것은 무시되고,
cloud session에는 저장소의 `CLAUDE.md`에 문장으로 적어야 한다.
절대 고치면 안 되는 폴더는 프로젝트 안 파일 편집이 대개 규칙 확인 없이
승인되므로, `Edit(data/tide-archive/**)` 거부 권한도 함께 건다.

## 클라우드와 반복 작업

긴 작업은 cloud session으로 옮기면 노트북을 닫아도 돌고,
claude.ai나 휴대전화에서 확인한다.
세션마다 저장소 사본이 따로라서 여러 개를 동시에 돌릴 수 있다.
터미널에서는 `claude --cloud`로 시작하고 `claude --teleport`로 가져오며,
가져오기 전에 로컬 변경을 커밋하거나 stash한다.
내 컴퓨터에서 돌아야 하는 작업은 `/rc`로 Remote Control을 켜 지켜본다.

같은 잡일을 두 번 부탁했으면 주간 예약 작업으로 만든다.

```text
Go through our recent CI runs and pick the flakiest test that doesn't have an
open pull request yet. Fix its root cause. Then open a draft pull request showing
that it failed before, and passes 20 times in a row now. If you can't find one,
or can't reproduce it, skip the pull request and tell me what you checked.
```

지루하고 검토하기 쉬우며 끝나지 않는 일 하나에서 시작한다.
GitHub에서 하는 일은 내 이름으로 남고,
연결한 커넥터가 기본으로 모두 포함되므로 필요 없는 것은 뺀다.
예약 작업은 아직 연구 미리보기이다.
Boris Cherny의 일일 잡일은 몇 주 동안 pull request 388개를
만들었고, 그중 180개가 병합되었다.

## 병합과 검토

`/ship`은 pull request를 만들고 시험과 리뷰 대응을 거쳐 병합 직전까지 간다.
병합은 사람이 한다.

| 주의                                                    | 대응                     |
| ------------------------------------------------------- | ------------------------ |
| 커밋하지 않은 변경을 모두 커밋할 수 있다                | 먼저 `git status`를 본다 |
| 비밀 값은 파일 이름만 보고 내용은 확인하지 않는다       | 내용을 직접 확인한다     |
| 자동 병합이 켜져 있으면 검사 통과와 함께 병합될 수 있다 | 끄고, 브랜치를 보호한다  |

cloud session에는 `/ship`이 없고,
pull request를 만든 뒤 Auto-fix를 켜면 실패한 검사와 리뷰에 대응한다.

검토할 것은 작업이 끝나기 전에 정한다.

```text
Before I read the code: which of these changes would be hardest to undo if it's
wrong? For each change, show me what you ran to check it. Then list what you
didn't check, and any decision you made that I should know about.
```

인증, 결제, 데이터 삭제, 마이그레이션처럼 되돌리기 어려운 변경을 읽고,
나머지는 1, 5, 6번의 검사에 맡긴다.
Claude의 설명은 Claude 자신의 보고이므로 검사 하나는 직접 다시 해 본다.

## 비평

성과 수치는 작은 데모 프로젝트에서 나온 것이다.
3.2초가 40ms가 된 사례나 충돌 11건 해결은 한 번의 실행을 보여 주며,
큰 코드베이스에서도 같은 비율이 나온다는 근거는 아니다.
실행에 든 시간과 사용량이 팁마다 제시되지 않아,
서브에이전트 반박이나 여러 cloud session의 비용을 견주기 어렵다.

388개 중 180개 병합이라는 수치는 절반 이상이 병합되지 않았다는 뜻이기도 하다.
반복 작업을 늘리면 만드는 비용보다 검토하는 비용이 먼저 문제가 될 수 있다.

여러 장치가 Claude의 판단이나 시험의 범위에 기댄다.
`Stop` hook은 이미 생각해 둔 것만 시험하고,
서브에이전트의 반박도 같은 계열의 모델이 한다.
권한 규칙은 설정 위치와 실행 환경에 따라 적용 여부가 달라지므로, 되돌릴 수 없는
작업은 거부 권한과 브랜치 보호처럼 모델 바깥의 장치로 막아야 한다.

## 기억할 원칙

맡기는 작업의 크기는 확인할 수 있는 수단만큼 키운다.
실행 방법과 시험, 측정할 수치를 먼저 주고 그 뒤에 목표를 넓힌다.

큰 작업이 끝나면 사람이 끼어들어야 했던 지점을 하나 골라 없앤다.
로그를 붙여 넣었는지, 적어 둘 수 있었던 결정을 그때 내렸는지를 본다.
