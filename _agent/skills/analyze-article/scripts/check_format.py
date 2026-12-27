#!/usr/bin/env python3
"""Format gate for analyze-article documents.

Usage:
    python3 _agent/skills/analyze-article/scripts/check_format.py <file.md> [...]

Exits non-zero when any document fails. Every rule here is stated in
_agent/skills/analyze-article/SKILL.md; this script only enforces them.
"""
import io
import os
import re
import sys
import unicodedata

ARTICLE_LABELS = (
    "원문", "트윗", "영상", "논문",
    "Ask GN", "Show GN", "Ask HN", "Show HN", "Tell HN", "Launch HN",
    "GeekNews Article",
)
DISCUSSION_ORDER = ("HN", "Lobste.rs", "GN")
# link text: any character but `]`, or a backslash-escaped one
LINK_TEXT = r"(?:[^\]\\]|\\.)+"


# Twitter must always be called Twitter in prose; X is forbidden. The pattern
# targets the ways a source's "X" gets copied into Korean prose.
TWITTER_AS_X = re.compile(
    r"(?<![A-Za-z0-9_/.\-])X(?:\s*\(\s*(?:옛|구|전|former|formerly|Twitter|트위터)"
    r"|(?:에서|에|의|로|를|가|와|과|는|은)?\s*(?:게시|포스트|계정|프로필|글)"
    r"|에\s*(?:올|썼|쓴|적|밝|공개|인용|남|답|게시|직접)"
    r"|\s*/\s*LinkedIn|와 LinkedIn|\s*플랫폼)"
    r"|엑스\s*\(|옛 트위터|구 트위터"
)


# Twitter is never glossed with a domain, a former name or a parenthetical:
# `Twitter(도메인 x.com)`, `Twitter(x.com)`, `Twitter(현 X)` are all forbidden.
TWITTER_GLOSS = re.compile(
    r"(?:Twitter|트위터)\s*\(\s*(?:도메인|x\.com|twitter\.com|현|구|옛|전|이전|"
    r"former|formerly|now|aka)"
)


def width(s):
    return sum(2 if unicodedata.east_asian_width(c) in "WF" else 1 for c in s)


def split_fences(lines):
    """Return (in_fence flags, fence language ok errors)."""
    flags = [False] * len(lines)
    errors = []
    open_at = None
    lang = None
    for i, line in enumerate(lines):
        if line.startswith("```"):
            if open_at is None:
                open_at = i
                lang = line[3:].strip()
                if not lang:
                    errors.append(f"{i + 1}: 코드펜스에 언어 식별자가 없음")
            else:
                open_at = None
            flags[i] = True
            continue
        if open_at is not None:
            flags[i] = True
    if open_at is not None:
        errors.append(f"{open_at + 1}: 닫히지 않은 코드펜스")
    return flags, errors


TITLE_DA_NOUNS = {"바다", "다", "소다", "비다"}


def check_header(lines, issues):
    if not lines or not lines[0].startswith("# "):
        issues.append("1: 첫 줄이 H1이 아님")
        return None
    title = lines[0][2:].strip()
    width = sum(2 if ord(c) > 0x2E80 else 1 for c in title)
    if re.search(r"(지만|면서|으며|이며|므로|도록|라며|다며|인데|는데|고 말|다고)\b|[,;:] .*[,;] ", title):
        issues.append("1: H1이 여러 절을 이어 붙임 (한 절로. 접속어와 쉼표 나열 금지)")
    if len(re.findall(r"\d[\d.,]*", title)) > 2:
        issues.append("1: H1에 숫자가 너무 많음 (숫자는 본문에)")
    # A title is a NAME (a noun phrase), never a sentence.
    last = re.split(r"[\s:]+", title.rstrip(" .?!"))[-1]
    if re.search(r"[가-힣]다$", last) and last not in TITLE_DA_NOUNS or re.search(r"(합니다|입니다|이에요|예요|까)$", last) or title.rstrip().endswith(("?", "!")):
        issues.append("1: H1이 문장으로 끝남 (서술어 금지. 제목은 이름이나 명사구로: '~ 공개', '~ 개발 로그', '~의 구조')")
    if re.search(r"[았었였겠했됐졌]고 [가-힣]|[가-힣]고 [가-힣]+(은|는|이|가|을|를) ", title):
        issues.append("1: H1이 '~고'로 절을 이어 붙임 (한 절로. 두 주장을 한 제목에 넣지 않는다)")
    if re.search(r"[가-힣](을|를|에게|에서|으로|로|에|와|과|도|만|보다|처럼)$", title.rstrip(" .")):
        issues.append("1: H1이 조사로 끝나 미완성 구임 (명사로 끝나게)")
    if re.search(r"(라고|다고|한다고|했다고) ?(말하지만|주장하지만|하지만|보고하지만|밝히지만)|근거는|자기 ?보고|자사 ?(보고|발표|측정)", title):
        issues.append("1: H1에 비평·단서가 들어 있음 (제목은 대상이나 주장만, 비평은 ## 비평에)")
    for n, ln in enumerate(lines[1:14], start=2):
        if re.fullmatch(r"<https?://[^/<>?#\s]+>", ln.strip()):
            issues.append(f"{n}: 도메인만 있는 주소는 끝에 / 를 붙임 (예: <https://www.google.com/>). 경로가 있으면 붙이지 않음")
    if len(lines) > 1 and lines[1].strip():
        issues.append("2: H1 다음에 빈 줄이 없음")

    # locate the source line: first non-blank line after the H1
    idx = None
    for i in range(1, len(lines)):
        if lines[i].strip():
            idx = i
            break
    if idx is None:
        issues.append("출처 줄이 없음")
        return None

    # established convention: a `> 제목` quote line may sit above a bare URL
    if lines[idx].startswith("> "):
        j = idx + 1
        while j < len(lines) and not lines[j].strip():
            j += 1
        if j < len(lines) and re.match(r"^<https?://[^>]+>$", lines[j].strip()):
            idx = j

    src = lines[idx].strip()
    labeled = re.match(r"^(%s): (.+)$" % "|".join(ARTICLE_LABELS), src)
    bare = re.match(r"^<https?://[^>]+>$", src)

    kind = None
    if labeled:
        kind = "article"
        body = labeled.group(2)
        if labeled.group(1) == "원문" and re.search(
            r"^\[(Ask|Show|Tell|Launch) (HN|GN):", body
        ):
            issues.append(
                f"{idx + 1}: 제목에 Ask/Show/Tell/Launch 접두어가 있는 토론 글은 `원문:`이 아니라"
                " 그 접두어를 레이블로 쓰고 링크 글자에서는 뺀다"
            )
        # established convention: `원문: <URL>` without a title
        if re.match(r"^<https?://[^>]+>$", body):
            pass
        elif re.match(r"^<https?://", body):
            issues.append(
                f"{idx + 1}: 레이블 있는 출처 줄이 맨 URL — [제목](URL) 형태여야 함"
            )
        elif not re.match(r"^\[%s\]\(https?://[^)]+\)$" % LINK_TEXT, body):
            issues.append(f"{idx + 1}: 출처 줄이 `레이블: [제목](URL)` 형태가 아님")
        # one document may cover several sources, one labeled line each
        while idx + 2 < len(lines) and re.match(
            r"^(%s): \[%s\]\(https?://[^)]+\)$"
            % ("|".join(ARTICLE_LABELS), LINK_TEXT),
            lines[idx + 2].strip(),
        ):
            if lines[idx + 1].strip():
                issues.append(f"{idx + 2}: 출처 줄 사이에 빈 줄이 없음")
            idx += 2
    elif bare:
        kind = "non-article"
        # a subject may carry both a homepage and a repo, one bare URL per line
        while idx + 2 < len(lines) and re.match(
            r"^<https?://[^>]+>$", lines[idx + 2].strip()
        ):
            if lines[idx + 1].strip():
                issues.append(f"{idx + 2}: 맨 URL 줄 사이에 빈 줄이 없음")
            idx += 2
    else:
        issues.append(
            f"{idx + 1}: 출처 줄이 `원문: [제목](URL)` 도 `<URL>` 도 아님"
        )
        return None

    # discussion lines
    seen = []
    i = idx + 1
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if line.startswith("## "):
            break
        # the user allows a `영문판: [제목](URL)` line for an English edition
        if re.match(r"^영문판: \[.+\]\(<?https?://[^)]+>?\)$", line):
            i += 1
            continue
        # a Show/Ask thread replaces that platform's `토론:` line
        forum = re.match(r"^(Show|Ask) (GN|HN): (.+)$", line)
        m = re.match(r"^(HN|Lobste\.rs|GN) 토론: (.+)$", line)
        # established convention: `GeekNews: <URL>` is the GN discussion line
        legacy_gn = re.match(r"^GeekNews: (<https?://[^>]+>)$", line)
        if legacy_gn:
            m = re.match(r"^(GN) 토론: (.+)$", "GN 토론: " + legacy_gn.group(1))
        if not m and not forum:
            issues.append(f"{i + 1}: 헤더 블록에 허용되지 않은 줄")
            break
        if not lines[i - 1].strip() == "":
            issues.append(f"{i + 1}: 토론 줄 앞에 빈 줄이 없음")
        if forum:
            plat, rest = forum.group(2), forum.group(3)
            if not re.match(
                r"^\[[^\]]+\]\(https?://[^)]+\)( \(\d+점, \d+개 댓글\))?$", rest
            ):
                issues.append(
                    f"{i + 1}: {forum.group(1)} {plat} 줄이 `[제목](URL)` 형태가 아님"
                )
            seen.append(plat)
            i += 1
            continue
        plat, rest = m.group(1), m.group(2)
        if plat == "GN":
            if not re.match(r"^<https?://[^>]+>$", rest):
                issues.append(f"{i + 1}: GN 토론 줄은 `<URL>` 만 와야 함")
        else:
            # counts are expected, but a bare `<URL>` is an established convention
            if not re.match(r"^<https?://[^>]+>( \(-?\d+점, \d+개 댓글\))?$", rest):
                issues.append(
                    f"{i + 1}: {plat} 토론 줄이 `<URL> (N점, N개 댓글)` 형태가 아님"
                )
        seen.append(plat)
        i += 1

    ranks = [DISCUSSION_ORDER.index(p) for p in seen]
    if ranks != sorted(ranks):
        issues.append("토론 줄 순서가 HN → Lobste.rs → GN 이 아님")

    return kind


def check_sections(lines, in_fence, kind, issues):
    sections = [
        (i, lines[i][3:].strip())
        for i in range(len(lines))
        if lines[i].startswith("## ") and not in_fence[i]
    ]
    if not sections:
        issues.append("## 섹션이 없음")
        return []
    names = [s[1] for s in sections]

    # The opening heading is chosen by document type (step 5); only the
    # non-article rule from writing-guidelines.md is mechanical.
    if kind == "non-article" and names[0] == "요약":
        issues.append("비문서(맨 URL) 문서의 첫 섹션이 `## 요약`")

    # The analytical body is all-or-nothing (step 5a). `## 분석` is the marker
    # that the document was built on that spine; a practical note may close
    # with a lone `## 비평` or `## 인사이트` without owing the other two.
    analytic = ("분석", "비평", "인사이트")
    present = [n for n in names if n in analytic]
    if "분석" in present:
        missing = [n for n in analytic if n not in present]
        if missing:
            issues.append(
                "분석 구조가 불완전함 — `## "
                + "`, `## ".join(missing)
                + "` 누락 (분석/비평/인사이트는 셋이 함께 간다)"
            )
        expected = [n for n in analytic if n in present]
        if present != expected:
            issues.append(
                f"분석 → 비평 → 인사이트 순서가 아님 (실제: {' → '.join(present)})"
            )

    banned = {"반응 현황", "반응", "커뮤니티 반응", "토론 반응"}
    for n in names:
        if n in banned:
            issues.append(
                f"`## {n}` 섹션 금지 — 반응 부재는 문서가 아니라 채팅으로 보고"
            )
    return names


def check_tables(lines, in_fence, issues):
    block, start = [], None
    for i, line in enumerate(lines + [""]):
        t = line.strip()
        if i < len(lines) and in_fence[i]:
            t = ""
        if t.startswith("|") and t.endswith("|") and len(t) > 1:
            if start is None:
                start = i + 1
            block.append(t.strip("|").split("|"))
            continue
        if block:
            if len(block) >= 2:
                widths = [[width(c) for c in row] for row in block]
                n = len(widths[0])
                if any(len(r) != n for r in widths) or any(
                    len({r[c] for r in widths}) > 1 for c in range(n)
                ):
                    issues.append(f"{start}행 표: 열 너비가 맞지 않음 (한글 2칸)")
            block, start = [], None


def check_footnotes(text, lines, in_fence, issues):
    defs = re.findall(r"^\[\^([^\]]+)\]:", text, re.M)
    refs = []
    for i, line in enumerate(lines):
        if in_fence[i] or re.match(r"^\[\^[^\]]+\]:", line):
            continue
        clean = re.sub(r"`[^`\n]*`", "", line)
        refs += re.findall(r"\[\^([^\]]+)\]", clean)

    dup = {d for d in defs if defs.count(d) > 1}
    if dup:
        issues.append(f"각주 정의 중복: {sorted(dup)}")

    orphan = sorted(set(defs) - set(refs))
    missing = sorted(set(refs) - set(defs))
    if orphan:
        issues.append(f"본문에서 참조되지 않는 각주 정의: {orphan}")
    if missing:
        issues.append(f"정의가 없는 각주 참조: {missing}")

    for i, line in enumerate(lines):
        if in_fence[i]:
            continue
        m = re.match(r"^\[\^([^\]]+)\]: (.+)$", line)
        if not m:
            continue
        target = m.group(2).strip()
        has_link = re.search(r"https?://", target) or re.search(r"\]\([^)]+\)", target)
        if not has_link:
            issues.append(f"{i + 1}: 각주 정의에 링크가 없음")
        elif re.match(r"^https?://", target):
            issues.append(f"{i + 1}: 각주 URL은 `<...>` 로 감싸야 함")


def check_prose(lines, in_fence, issues):
    list_open = False
    for i, line in enumerate(lines):
        if in_fence[i]:
            continue
        t = line.strip()
        if re.fullmatch(r"\*\*[^*]+\*\*", t):
            issues.append(f"{i + 1}: 굵은 글씨만 있는 줄 — 제목이어야 함")
        if re.match(r"^\s*([-*+]|\d+\.)\s", line):
            list_open = True
        elif not t:
            list_open = False
        elif re.match(r"^\s{4,}\S", line) and not list_open and not t.startswith("["):
            issues.append(f"{i + 1}: 들여쓴 이어짐 줄 — 코드블록으로 렌더링됨")
        if line.startswith("#"):
            prev_bad = i > 0 and lines[i - 1].strip() != ""
            next_bad = i + 1 < len(lines) and lines[i + 1].strip() != ""
            if prev_bad or next_bad:
                issues.append(f"{i + 1}: 제목 앞뒤에 빈 줄이 없음")


LAYOUT_EXEMPT = re.compile(
    r"^(\||\[\^|<|#|원문:|영문판:|트윗:|영상:|논문:|HN 토론:|Lobste\.rs 토론:|GN 토론:|"
    r"Show GN:|Show HN:|Ask GN:|Ask HN:|Tell HN:|Launch HN:|"
    r"GeekNews Article:|---|>|!\[|\s|([-*+]|\d+\.)\s)"
)
SENT_END = re.compile(r"[.?!:][”’)\]]*(?:\[\^[^\]]+\])*$")


LIST_ITEM = re.compile(r"^\s*([-*+]|\d+\.)\s+\S")


def check_list_width(lines, in_fence, issues):
    """List items and their continuation lines also stay within 80 columns."""
    for i, line in enumerate(lines):
        if in_fence[i] or not line.strip():
            continue
        if LIST_ITEM.match(line) or (line.startswith("  ") and not line.startswith("    ")):
            if re.search(r"\]\(#", line):
                continue
            w = width(line)
            if w > 80:
                issues.append(f"{i + 1}: 목록 줄이 80컬럼 초과 ({w}컬럼, 한글 2컬럼)")


def check_layout(lines, in_fence, issues):
    """Body text: at most 80 columns (Hangul = 2), one sentence per line,
    no orphan fragment lines. Columns, never bytes."""
    for i, line in enumerate(lines):
        if in_fence[i] or not line.strip() or LAYOUT_EXEMPT.match(line):
            continue
        w = width(line)
        if w > 80:
            issues.append(f"{i + 1}: 본문 줄이 80컬럼 초과 ({w}컬럼, 한글 2컬럼)")
        plain = re.sub(r"`[^`]*`|\[\^[^\]]*\]", "", line)
        if re.search(r"[다요까][.?!]\s+\S", plain) and not re.search(r"\d\.\s\d", plain):
            issues.append(f"{i + 1}: 한 줄에 문장이 둘 이상 — 문장마다 줄을 나눔")
        nxt = lines[i + 1] if i + 1 < len(lines) else ""
        if (
            nxt.strip()
            and not LAYOUT_EXEMPT.match(nxt)
            and not SENT_END.search(line.rstrip())
            and w + 1 + width(nxt) <= 80
        ):
            issues.append(f"{i + 1}: 한 줄로 합칠 수 있는 짧은 두 줄 — 80컬럼을 채워 다시 끊음")
        if (
            w < 20
            and not SENT_END.search(line.rstrip())
            and nxt.strip()
            and not LAYOUT_EXEMPT.match(nxt)
            and not nxt.startswith("[")  # an unbreakable link starts the next line
        ):
            issues.append(f"{i + 1}: 문장 중간의 짧은 조각 줄 — 절 경계에서 균형 있게 다시 끊음")


def check_vocab_and_quotes(lines, in_fence, issues):
    for i, line in enumerate(lines):
        if in_fence[i]:
            # inside fences quotes stay straight; only check nothing here
            continue
        if re.search(r"박(다|는|았|힌|혀|제|아)", line):
            issues.append(f"{i + 1}: `박-` 어간 금지어")
        outside = re.sub(r"`[^`\n]*`", "", line)
        no_urls = re.sub(r"\]\([^)]*\)|<https?://[^>]*>|https?://\S+", "", outside)
        if TWITTER_AS_X.search(no_urls):
            issues.append(f"{i + 1}: Twitter 를 X 로 부름 — 산문에서는 항상 Twitter (X 금지)")
        if TWITTER_GLOSS.search(no_urls) or re.search(
            r"(?:Twitter|트위터)\s*\(\s*(?:도메인\s*)?x\.com", outside
        ):
            issues.append(
                f"{i + 1}: Twitter 에 도메인·옛 이름 괄호 설명을 붙임 — Twitter 는 그냥 Twitter"
            )
        if '"' in outside:
            issues.append(f"{i + 1}: 곧은 큰따옴표 — quotes-curly 미적용")
        inside = re.findall(r"`[^`\n]*`", line)
        if any("“" in c or "”" in c for c in inside):
            issues.append(f"{i + 1}: 인라인 코드 안의 굽은 따옴표 — 곧은 따옴표여야 함")


PROCESS_VERB = r"(읽었|읽은|읽지|읽고|열어|열지|열었|확인(하지|한|했|하|된)|검증(하지|했|한)|재현|실행(하지|했|한|해)|설치(하지|했|한)|시험(하지|했)|대조|훑|내려받|보지 (않|못)|찾지|따라 해|직접)"
PLATFORM_ABSENCE = re.compile(
    r"(HN|Hacker News|Lobste\.rs|GeekNews|GN)[^\n]{0,40}(스레드|댓글|토론)[^\n]{0,25}(찾지 못|없었|없다|반영하지|확인하지)"
)


def check_process_disclaimers(lines, in_fence, issues):
    """The document never reports on its own reading, checking or running."""
    for i, line in enumerate(lines):
        if in_fence[i] or line.startswith("[^") or line.startswith("<"):
            continue
        if re.match(r"^#{1,6}\s+.*(확인할 것|확인하지 못|열어 보지|읽지 못)", line):
            issues.append(f"{i + 1}: 작성 과정 보고 제목 금지 (확인할 것 등)")
        if re.search(r"이 문서(는|가|도|를|에서|에는|에서는)", line) and re.search(PROCESS_VERB, line):
            issues.append(f"{i + 1}: 문서가 자기 읽기·확인·실행을 보고하는 문장 금지")
        elif PLATFORM_ABSENCE.search(line):
            issues.append(f"{i + 1}: 토론 스레드·댓글의 유무를 본문에 쓰지 말 것 (채팅으로만 보고)")


def check_filename(path, issues):
    base = os.path.basename(path)
    if not re.fullmatch(r"[a-z0-9]+(-[a-z0-9]+)*\.md", base):
        issues.append(f"파일명 `{base}` 이 소문자 kebab-case 가 아님")


def check(path):
    text = io.open(path, encoding="utf-8").read()
    lines = text.split("\n")
    in_fence, issues = split_fences(lines)

    check_filename(path, issues)
    kind = check_header(lines, issues)
    names = check_sections(lines, in_fence, kind, issues) if kind else []
    check_tables(lines, in_fence, issues)
    check_footnotes(text, lines, in_fence, issues)
    check_prose(lines, in_fence, issues)
    check_layout(lines, in_fence, issues)
    check_list_width(lines, in_fence, issues)
    check_vocab_and_quotes(lines, in_fence, issues)
    check_process_disclaimers(lines, in_fence, issues)

    print(f"{path} | {'OK' if not issues else 'FAIL'}")
    if kind:
        print(f"  종류: {'글' if kind == 'article' else '비문서'}")
    if names:
        print("  섹션: " + " → ".join(names))
    for m in issues:
        print(f"  - {m}")
    return not issues


def main(argv):
    if not argv:
        print(__doc__)
        return 2
    ok = True
    for p in argv:
        ok = check(p) and ok
    return 0 if ok else 1


if __name__ == "__main__":
    sys.exit(main(sys.argv[1:]))
