#!/usr/bin/env python3
"""위키독스 전자책 PDF 조판(xelatex) 안전화 스크립트.

1) 코드펜스/인라인코드 밖의 이모지(픽토그램) 제거
   - 헤딩/목차(.toc)에 들어가는 이모지가 조판 사고의 최대 위험 요소
   - 이모지만 있던 표 열은 열째로 제거, '아이콘 가이드' 표는 절 전체 삭제
2) 코드펜스 밖 수평선(`---` 등) 제거  (공식 문서: PDF에서 표로 오인되어 오류 위험)
3) 헤딩 안의 `_`, `$`, `^` 식별자를 인라인코드로 감싼다 (목차 원시 특수문자 제거)

코드블록 내용·인라인코드·문장 의미는 건드리지 않는다.
usage: python3 fix_pdf_tex.py <repo_dir> [--write]
"""
import re
import sys
import pathlib

# 체크 표시는 한글 문서 관례대로 O / X 로 바꿔 뜻을 살린다 (LaTeX 안전문자)
EMOJI_MAP = {"\u2705": "O", "\u2714": "O", "\u274C": "X", "\u2716": "X", "\u2717": "X"}
EMOJI = re.compile(
    "[\U0001F000-\U0001FAFF\u2600-\u27BF\u2B00-\u2BFF\uFE0F\u20E3]"
)
HR = re.compile(r"^\s{0,3}([-*_])(?:\s*\1){2,}\s*$")
TOKEN = re.compile(r"[A-Za-z0-9_.$^()\[\]{}\-]+")
TEMPLATE_VAR = re.compile(r"\$\{[^{}]{1,30}\}")


def wrap_tokens(text: str) -> str:
    parts = re.split(r"(`[^`]*`)", text)
    out = []
    for part in parts:
        if part.startswith("`") and part.endswith("`") and len(part) > 1:
            out.append(part)
            continue
        part = TEMPLATE_VAR.sub(lambda m: f"`{m.group(0)}`", part)

        def repl(m):
            tok = m.group(0)
            lead, trail = "", ""
            while tok and tok[0] in "([{":
                lead += tok[0]; tok = tok[1:]
            while tok and tok[-1] in ".;:!?·":
                trail = tok[-1] + trail; tok = tok[:-1]
            if not tok or not re.search(r"[_$^]", tok):
                return m.group(0)
            if tok.startswith("http") or "/" in tok or not re.search(r"[A-Za-z0-9]", tok):
                return m.group(0)
            return f"{lead}`{tok}`{trail}"
        out.append(TOKEN.sub(repl, part))
    return "".join(out)


def strip_emoji(line: str):
    if not EMOJI.search(line):
        return line, False

    trailing = line[len(line.rstrip()):]          # markdown 강제 줄바꿈(공백 2개) 보존
    body = line.rstrip()

    def repl(m):
        prefix = body[: m.start()]
        # 헤딩·목록·인용의 첫 글자로 쓰인 표시는 지우고, 문장·표 안의 표시만 O/X로 바꾼다
        if re.fullmatch(r"\s*(?:#{1,6}\s+|[-*+]\s+|\d+\.\s+|>\s*)*", prefix):
            return ""
        return EMOJI_MAP.get(m.group(0), "")

    new = EMOJI.sub(repl, body)
    if new.lstrip().startswith("|"):
        new = re.sub(r"\|\s{2,}", "| ", new)
        new = re.sub(r" {2,}\|", " |", new)
    else:
        new = re.sub(r"[ \t]{2,}", " ", new)
    return new + trailing, True


def split_cells(row: str):
    inner = row.strip()
    if inner.startswith("|"):
        inner = inner[1:]
    if inner.endswith("|"):
        inner = inner[:-1]
    return [c.strip() for c in inner.split("|")]


def join_cells(cells, template_row):
    lead = template_row[: len(template_row) - len(template_row.lstrip())]
    return lead + "| " + " | ".join(cells) + " |"


def fix_tables(lines):
    """이모지만 있던 열(모든 본문 행이 빈 칸)을 제거한다."""
    out = []
    i = 0
    dropped_tables = 0
    while i < len(lines):
        if lines[i].lstrip().startswith("|") and i + 1 < len(lines) and re.match(r"^\s*\|[\s:|-]+\|\s*$", lines[i + 1]):
            block = []
            j = i
            while j < len(lines) and lines[j].lstrip().startswith("|"):
                block.append(lines[j]); j += 1
            header = split_cells(block[0])
            body = [split_cells(r) for r in block[2:]]
            ncol = len(header)
            drop = []
            if body and all(len(r) == ncol for r in body):
                for c in range(ncol):
                    col = [r[c] for r in body]
                    if all(v == "" for v in col) and not any(v == "" for v in [x[c] for x in [header]]):
                        # 머리글 칸도 비었거나 '아이콘'일 때만
                        if header[c] == "" or "아이콘" in header[c]:
                            drop.append(c)
            if drop:
                dropped_tables += 1
                for k, row in enumerate(block):
                    cells = split_cells(row)
                    if len(cells) != ncol:
                        out.append(row); continue
                    seg = row.strip()
                    if k == 1:
                        keep = [c for idx, c in enumerate(cells) if idx not in drop]
                        out.append("|" + "|".join([":---" if c.startswith(":") else "---" for c in keep]) + "|")
                    else:
                        keep = [c for idx, c in enumerate(cells) if idx not in drop]
                        out.append(join_cells(keep, row))
                i = j
                continue
            out.extend(block)
            i = j
            continue
        out.append(lines[i]); i += 1
    return out, dropped_tables


def drop_icon_guides(lines):
    """'아이콘 가이드' 처럼 제목만 남은 절을 정리한다."""
    out = []
    i = 0
    removed = 0
    while i < len(lines):
        line = lines[i]
        if re.match(r"^#{2,6}\s", line) and "아이콘 가이드" in line:
            j = i + 1
            has_table = False
            while j < len(lines) and not re.match(r"^#{1,6}\s", lines[j]):
                if lines[j].lstrip().startswith("|"):
                    has_table = True
                j += 1
            if has_table:
                removed += 1
                i = j
                # 앞쪽 빈 줄 하나 제거
                while out and out[-1].strip() == "":
                    out.pop()
                out.append("")
                continue
        out.append(line); i += 1
    return out, removed


def normalize_heading_gaps(lines):
    """헤딩 위아래에 빈 줄을 보장한다.
    위키독스 공식 문서: '헤딩 태그의 위아래에는 반드시 빈 줄을 삽입하세요.
    빈 줄이 없으면 PDF 변환 시 오류가 발생합니다.'
    """
    out = []
    fence = None
    added = 0
    i = 0
    while i < len(lines):
        line = lines[i]
        st = line.lstrip()
        if fence is None and (st.startswith("```") or st.startswith("~~~")):
            fence = st[:3]
            out.append(line); i += 1; continue
        if fence is not None:
            if st.startswith(fence):
                fence = None
            out.append(line); i += 1; continue

        if re.match(r"^#{1,6}\s", line):
            if out and out[-1].strip() != "":
                out.append(""); added += 1
            out.append(line)
            nxt = lines[i + 1] if i + 1 < len(lines) else ""
            if nxt.strip() != "":
                out.append(""); added += 1
            i += 1
            continue
        out.append(line); i += 1
    return out, added


def process_file(path: pathlib.Path, write: bool):
    lines = path.read_text(encoding="utf-8").split("\n")
    log = {"emoji": 0, "hr": 0, "tok": 0, "col": 0, "guide": 0, "gap": 0}
    work = []
    fence = None
    prev_blank = True
    for line in lines:
        st = line.lstrip()
        if fence is None and (st.startswith("```") or st.startswith("~~~")):
            fence = st[:3]; work.append(line); prev_blank = False; continue
        if fence is not None:
            if st.startswith(fence):
                fence = None
            work.append(line); prev_blank = False; continue

        if HR.match(line) and prev_blank:
            log["hr"] += 1
            continue

        new, e = strip_emoji(line)
        if e:
            log["emoji"] += 1
            line = new

        m = re.match(r"^(#{1,6}\s+)(.*)$", line)
        if m:
            wrapped = wrap_tokens(m.group(2))
            if wrapped != m.group(2):
                log["tok"] += 1
                line = m.group(1) + wrapped

        work.append(line)
        prev_blank = line.strip() == ""

    work, dropped = fix_tables(work)
    log["col"] = dropped
    work, guides = drop_icon_guides(work)
    log["guide"] = guides
    work, gaps = normalize_heading_gaps(work)
    log["gap"] = gaps

    # 수평선 제거로 생긴 연속 빈 줄 정리
    tidy = []
    for line in work:
        if line.strip() == "" and tidy and tidy[-1].strip() == "":
            continue
        tidy.append(line)
    text = "\n".join(tidy)
    if not text.endswith("\n"):
        text += "\n"
    orig = path.read_text(encoding="utf-8")
    if write and text != orig:
        path.write_text(text, encoding="utf-8")
    return log


def main():
    root = pathlib.Path(sys.argv[1])
    write = "--write" in sys.argv
    total = {"emoji": 0, "hr": 0, "tok": 0, "col": 0, "guide": 0, "gap": 0}
    changed = []
    for f in sorted((root / "pages").glob("*.md")):
        log = process_file(f, write)
        if any(log.values()):
            changed.append((f.name, log))
            for k in total:
                total[k] += log[k]
    print(f"{root}: files changed={len(changed)}  " + " ".join(f"{k}={v}" for k, v in total.items()))
    for n, log in changed[:6]:
        print(f"   {n}: {log}")
    if len(changed) > 6:
        print(f"   ... +{len(changed)-6} files")


if __name__ == "__main__":
    main()
