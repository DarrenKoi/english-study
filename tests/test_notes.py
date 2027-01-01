from pipeline import notes, review

DAY = """# 2026-06-21 — 오늘의 영어

## 정독
### 단락 1
- 한국어: 표현 섹션 밖이라 무시

## 표현
### "back off"

- 한국어: 물러서다.
- 예문: Please back off for a minute.

**언제 쓰나?** 잠깐 거리를 두자고 할 때 씁니다.

- 레지스터: conversational, technical
- 유사어: step back (중립)
- 반의어: push ahead

<sub>출처: repo:x docs/a.md</sub>

### "Alpha"
- 레지스터: casual
- 한국어: 이미 있는 표현
- 예문: Alpha again.

### "no example"
- 한국어: 예문이 없어 버린다

## 한글→영어
### 카드 1
- 한국어: 무시
- 예문: ignored
"""


def _seed(root):
    (root / "daily").mkdir()
    (root / "daily" / "2026-06-21.md").write_text(DAY, encoding="utf-8")
    (root / "notes").mkdir()
    (root / "notes" / "index.md").write_text(
        "# 표현 인덱스\n\n- [alpha](daily/2026-06-01.md) — 2026-06-01\n"
        "- [(the) zebra](daily/2026-06-01.md) — 2026-06-01\n", encoding="utf-8")


def test_record_appends_new_expressions_once(tmp_path):
    _seed(tmp_path)
    assert notes.record(tmp_path, "2026-06-21") == ["back off"]   # alpha 는 중복, 나머지는 불완전
    assert notes.record(tmp_path, "2026-06-21") == []             # 재실행해도 안 늘어난다

    assert [r["expr"] for r in review.parse_index(tmp_path)] == ["alpha", "back off", "(the) zebra"]
    for reg in ("conversational", "technical"):
        assert (tmp_path / "notes" / "by-register" / f"{reg}.md").read_text(encoding="utf-8") == (
            "- **back off** — 물러서다. ≈ step back (중립) ↔ push ahead "
            "[→ daily](../../daily/2026-06-21.md)\n  - 예: Please back off for a minute.\n")


def test_record_noop_without_expression_section(tmp_path):
    _seed(tmp_path)
    (tmp_path / "daily" / "2026-06-21.md").write_text("# 복습\n\n## 복습\n### \"x\"\n", encoding="utf-8")
    assert notes.record(tmp_path, "2026-06-21") == []
