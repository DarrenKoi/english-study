# 2026-12-09 — 정독

오늘 대화의 실제 영어는 짧은 지시와 답 한 번뿐입니다. 대신 skewnono 대화에 실려 온 `CLAUDE.md` 의 Git 작업 규칙과 상태 관리 메모가 단락 단위로 잘 쓰여 있어 세 단락을 골랐습니다.

## 단락 1

Never stage broadly — commit only the files you personally edited. Always pass explicit pathspecs: `git commit -- path/a path/b`, or `git add <exact paths>` followed by `git commit`. `git add -A`, `git add .`, `git commit -a`, and bare `git stash` are banned: I run several agent sessions against this one working tree, so a broad stage sweeps another session's half-finished edits into your commit under an unrelated subject line. Nothing errors — the log just gets corrupted. The same reason bans whole-tree `git checkout` / `git restore` / `git stash pop`.

**문법·구조**: 명령문 두 개(`Never stage ...`, `Always pass ...`)로 규칙을 먼저 박고, 셋째 문장에서 수동태 `are banned` 로 금지 목록을 세웁니다. 금지의 주체(누가 막는지)보다 "막혀 있다"는 사실이 중요해서 수동태가 맞습니다. 콜론 뒤는 이유인데 `I run ...` 으로 1인칭 현재 시제를 씁니다. 지금도 반복되는 작업 환경이라 현재형입니다. `so a broad stage sweeps ...` 에서 무생물 주어가 행위를 하고, `Nothing errors` 는 `error` 를 자동사로 써서 "오류가 안 난다"를 짧게 말합니다. 마지막 문장은 `The same reason` 이 주어가 되어 "같은 이유가 ~도 금한다"로 앞 논리를 재활용합니다.

**핵심 표현**:
- `stage broadly` — 넓게(가리지 않고) 스테이징하다. 부사 하나로 위험한 습관을 이름 붙였습니다.
- `under an unrelated subject line` — 엉뚱한 커밋 제목 아래로. `under` 가 "~라는 이름표를 달고"의 뜻입니다.
- `the log just gets corrupted` — 로그만 조용히 망가진다. `just` 가 "그냥 그렇게 될 뿐"이라는 체념 섞인 경고를 줍니다.

**격식 짝**:
- refined (작성): Broad staging is prohibited, as it may incorporate another session's uncommitted changes into your commit.
- plain (작성): Don't do `git add .` — you'll end up committing someone else's half-done work.

<sub>출처: transcript:skewnono-v3-nuxt (skewnono `CLAUDE.md` · Git Workflow)</sub>

---

## 단락 2

Always tear the worktree down once the work is on `main`. Merging and pushing is not the end of the task: run `git worktree remove` and `git branch -d` in the same session, immediately after the push succeeds. A task is only done when `git worktree list` shows the main tree alone. Leftover worktrees accumulate stale checkouts, hold onto merged branches, and mislead the next session about what work is still open.

**문법·구조**: 첫 문장의 `once` 는 접속사로 "일단 ~하면"입니다. `when` 보다 "조건이 충족된 시점부터"라는 뜻이 강합니다. 둘째 문장 주어 `Merging and pushing` 은 동명사 둘을 묶었지만 하나의 절차로 보고 단수 동사 `is` 를 썼습니다. `A task is only done when ...` 에서 `only` 가 완료 조건을 좁혀 "이 조건이 아니면 끝난 게 아니다"를 만듭니다. 마지막 문장은 동사 셋(`accumulate`, `hold onto`, `mislead`)을 병렬로 늘어놓아 남겨 둔 워크트리의 해악을 차례로 쌓습니다.

**핵심 표현**:
- `tear ... down` — 세운 것을 걷어내다. 대명사 목적어면 `tear it down` 순서만 됩니다.
- `is not the end of the task` — 일이 거기서 끝나지 않는다. 사람들이 흔히 멈추는 지점을 짚어 줍니다.
- `mislead ... about what work is still open` — 아직 열린 일이 무엇인지 오해하게 만든다. `about` 뒤에 의문사절이 옵니다.

**격식 짝**:
- refined (작성): A task is considered complete only once all temporary worktrees have been removed.
- plain (작성): You're not done until you've cleaned up the worktree.

<sub>출처: transcript:skewnono-v3-nuxt (skewnono `CLAUDE.md` · Git Workflow)</sub>

---

## 단락 3

Pinia is not used — prefer Nuxt built-ins. Client state shared across pages lives in `useState`-backed composables; anything that must survive a full reload goes through `composables/usePersistedState.ts` (one `useState` ref + a detached-scope `flush: 'sync'` watcher persisting to localStorage — sync so an acknowledged click is durable even if the tab closes immediately). Do not hand-roll new localStorage read/write/watch plumbing in a composable; call `usePersistedState` instead. Revisit Pinia only if a real need appears (e.g. devtools time-travel debugging or cross-store orchestration that composables can't express cleanly).

**문법·구조**: 첫 문장은 수동태 사실(`is not used`) 뒤에 대시로 명령(`prefer ...`)을 붙여 "안 쓴다 → 대신 이걸 써라"를 한 호흡에 전합니다. `Client state shared across pages` 는 과거분사구가 명사를 뒤에서 꾸미는 구조로 관계절 `that is shared` 를 줄인 것입니다. `anything that must survive a full reload` 는 관계절로 조건을 건 주어이고, 동사 `lives in` / `goes through` 가 상태를 장소처럼 그립니다. 괄호 속 `sync so an acknowledged click is durable even if ...` 는 `so (that)` 목적절과 `even if` 양보절이 겹친 설명입니다. 마지막 문장 `that composables can't express cleanly` 는 목적격 관계절로 Pinia 를 다시 볼 조건을 구체화합니다.

**핵심 표현**:
- `survive a full reload` — 새로고침을 거쳐도 살아남다. 상태·데이터의 지속성을 말하는 개발 구어입니다.
- `goes through` — ~를 거쳐 처리된다. 정해진 통로를 쓰라는 규칙을 담습니다.
- `can't express cleanly` — 깔끔하게 표현하지 못한다. 도구의 표현력 한계를 짚을 때 씁니다.

**격식 짝**:
- refined (작성): Adopting Pinia should be reconsidered only when a concrete requirement arises that composables cannot address cleanly.
- plain (작성): We'll look at Pinia again if we actually need it.

<sub>출처: transcript:skewnono-v3-nuxt (skewnono `CLAUDE.md` · State management note)</sub>
