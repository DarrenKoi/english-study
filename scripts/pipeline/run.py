import subprocess
from pathlib import Path

from pipeline import config, tokenlog
from pipeline.collect import collect
from pipeline.finalize import finalize

def _invoke_claude(prompt: str, root: Path) -> str:
    # 무인 실행: 도구를 파일 계열로만 제한한다. 배치에 섞일 수 있는
    # 프롬프트 인젝션이 Bash·네트워크로 번지지 못하게 막는 방어선.
    # --allowedTools 는 "묻지 않고 허용"일 뿐이라 이것만으로는 사용자 설정(auto 모드)에서
    # Bash 가 열린다. 실제 제한은 --tools(내장 도구)와 --strict-mcp-config(MCP)가 한다.
    # --safe-mode 는 대화용 플러그인·훅·전역 CLAUDE.md 가 야간 작업에 끼어들지 않게 한다.
    # 세션을 저장하지 않는 것은 다음 날 collect 가 이 실행 기록을 학습 재료로 되먹지 않게 하려는 것.
    # (git push 는 LLM 이 아니라 finalize 의 Python 이 수행)
    tools = "Read,Edit,Write,Glob,Grep"
    res = subprocess.run(
        ["claude", "-p", prompt, "--output-format", "json",
         "--tools", tools, "--allowedTools", tools,
         "--strict-mcp-config", "--safe-mode", "--no-session-persistence"],
        cwd=str(root), capture_output=True, text=True)
    if res.returncode != 0:
        return ""
    return res.stdout

def run(root: Path | None = None) -> dict:
    root = Path(root) if root else config.root()
    info = collect(root=root)
    today = info["today"]
    if info.get("mode") == "empty" or info["item_count"] == 0:
        print(f"[{today}] 처리할 새 항목 없음. 종료.")
        return {"status": "empty", "today": today}

    prompt = _build_prompt(root, info)
    out = _invoke_claude(prompt, root)
    if not out.strip():
        print(f"[{today}] LLM 호출 실패 — 상태를 전진시키지 않고 종료(다음 실행에서 재시도).")
        return {"status": "llm_failed", "today": today}
    usage = tokenlog.parse_usage(out)
    tokenlog.append_token_log(root, today, usage, info["item_count"])
    # 결과 파일이 없으면 소비 처리하지 않는다 — 답하지 않은 spool 노트가 아카이브되는 것을 막는다.
    if not (root / "daily" / f"{today}.md").exists():
        print(f"[{today}] daily/{today}.md 가 생성되지 않음 — 상태를 전진시키지 않고 종료.")
        return {"status": "no_output", "today": today}

    finalize(root=root, today=today)
    print(f"[{today}] 완료. 항목 {info['item_count']}개, 미뤄짐 {info['deferred']}개, "
          f"토큰 out={usage['output_tokens']}, 비용 ${usage['cost_usd']}")
    return {"status": "done", "today": today, **usage}

def _build_prompt(root: Path, info: dict) -> str:
    fname = "review.md" if info.get("mode") == "review" else "process.md"
    prompt_md = root / "prompts" / fname
    base = prompt_md.read_text(encoding="utf-8") if prompt_md.exists() else ""
    today = info["today"]
    return (f"{base}\n\n---\n"
            f"처리할 배치 파일: {info['batch_path']}\n"
            f"오늘 날짜: {today}\n"
            f"출력 파일: daily/{today}.md\n"
            f"처리 항목 {info['item_count']}개 / 미뤄진 항목 {info.get('deferred', 0)}개\n")

if __name__ == "__main__":
    run()
