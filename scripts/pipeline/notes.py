"""daily/<날짜>.md 의 `## 표현` 섹션을 notes/ (레지스터별 정본 + 인덱스)에 누적한다.

LLM 은 그날 파일 하나만 쓰고, 누적은 여기서 결정적으로 처리한다.
"""
import re
from pathlib import Path

from pipeline import review

REGISTERS = ("conversational", "professional", "technical")
_SECTION = re.compile(r"^## 표현[ \t]*\n(.*?)(?=^## |\Z)", re.M | re.S)
_FIELD = re.compile(r"^- (레지스터|한국어|예문|유사어|반의어):[ \t]*(.+)$", re.M)


def parse_expressions(md: str) -> list[dict]:
    """`### "표현"` 블록을 [{expr, 레지스터, 한국어, 예문, ...}] 로. 뜻·예문이 빠진 블록은 버린다."""
    section = _SECTION.search(md)
    if not section:
        return []
    out = []
    for block in re.split(r"^### ", section.group(1), flags=re.M)[1:]:
        head, _, body = block.partition("\n")
        expr = head.strip()
        if len(expr) > 2 and expr[0] in '"“' and expr[-1] in '"”':
            expr = expr[1:-1]
        fields = dict(_FIELD.findall(body))
        if expr and "한국어" in fields and "예문" in fields:
            out.append({"expr": expr, **fields})
    return out


def _sort_key(line: str) -> str:
    expr = review._LINE.match(line.strip()).group("expr")
    return re.sub(r"[\W_]", "", expr.lower())


def record(root: Path, today: str) -> list[str]:
    """오늘 파일의 새 표현을 notes/ 에 더하고 표현명을 반환한다. 이미 인덱스에 있으면 건너뛴다."""
    root = Path(root)
    day = root / "daily" / f"{today}.md"
    if not day.exists():
        return []
    known = {r["expr"].lower() for r in review.parse_index(root)}
    fresh = []
    for e in parse_expressions(day.read_text(encoding="utf-8")):
        if e["expr"].lower() not in known:
            known.add(e["expr"].lower())
            fresh.append(e)
    if not fresh:
        return []

    by_register: dict[str, list[str]] = {}
    for e in fresh:
        line = f"- **{e['expr']}** — {e['한국어'].rstrip('.')}."
        if "유사어" in e:
            line += f" ≈ {e['유사어']}"
        if "반의어" in e:
            line += f" ↔ {e['반의어']}"
        line += f" [→ daily](../../daily/{today}.md)\n  - 예: {e['예문']}\n"
        tags = {t.strip().replace("casual", "conversational")
                for t in e.get("레지스터", "").split(",")}
        for reg in tags.intersection(REGISTERS) or {"conversational"}:
            by_register.setdefault(reg, []).append(line)
    reg_dir = root / "notes" / "by-register"
    reg_dir.mkdir(parents=True, exist_ok=True)
    for reg, lines in by_register.items():
        with (reg_dir / f"{reg}.md").open("a", encoding="utf-8") as f:
            f.writelines(lines)

    index = root / "notes" / "index.md"
    old = index.read_text(encoding="utf-8").splitlines() if index.exists() else ["# 표현 인덱스", ""]
    head = [l for l in old if not review._LINE.match(l.strip())]
    rows = [l for l in old if review._LINE.match(l.strip())]
    rows += [f"- [{e['expr']}](daily/{today}.md) — {today}" for e in fresh]
    index.write_text("\n".join(head + sorted(rows, key=_sort_key)) + "\n", encoding="utf-8")
    return [e["expr"] for e in fresh]
