# 2026-12-04 — 정독

## 단락 1

Some chores only matter when something is true: a PR is waiting, a queue is not empty. Today the automation starts, provisions a workspace and a worktree, spends agent quota, and the agent finds nothing to do. Users asked for a cheap check that runs first and can say "not now". An argv list needs no shell, which Windows lacks; whoever wants one writes `["sh", "-c", "…"]` and owns its quoting. Exit 75 is the existing convention for "try again later", so ordinary tools can say "skip" without being confused with a crash. A gate that breaks is a failure, never a skip: a silent skip would hide a broken check forever. Running before provisioning is the point: a skipped run costs one process.

**문법·구조**: ADR 의 Context 와 Why 를 이어 붙인 단락입니다. 첫 문장은 콜론(`:`) 뒤에 예시 두 개를 붙여 추상(something is true)을 바로 구체로 풉니다. 둘째 문장은 현재시제 동사 넷(starts, provisions, spends, finds)을 나열해 "지금 매번 벌어지는 일"을 보여 주고, 마지막 절에서 허탈한 결과로 떨어뜨립니다. `which Windows lacks` 는 앞 명사 shell 을 받는 비제한 관계절이라 쉼표가 붙습니다. 세미콜론(`;`)은 "셸이 필요 없다"와 "필요한 사람은 직접 쓴다"를 대등하게 잇습니다. `whoever wants one` 의 one 은 a shell 을 받는 대명사입니다. `would hide` 는 가정법으로 "그렇게 했다면" 생길 결과를 보여 거절 이유를 댑니다. 마지막 문장은 동명사 주어(Running before provisioning) + `is the point` 로 설계 의도를 한 줄로 요약합니다.

**핵심 표현**:
- `owns its quoting` — 선택한 쪽이 뒷감당까지 책임진다.
- `without being confused with` — 수동 동명사. 주어가 "오인당하는" 쪽입니다.
- `X is the point` — 이게 바로 핵심이다(설계 의도 강조).

**격식 짝**:
- refined (작성): A failing gate is treated as an error rather than a skip, since silently skipping would conceal a defective check indefinitely.
- plain (작성): If the check itself breaks, we call it a failure, not a skip — otherwise you'd never notice it's broken.

<sub>출처: transcript:pm_notes — herdr-automations docs/adr/0014 (ADR 0014 — a gate can skip a run)</sub>

---

## 단락 2

`scheduled` → `running` → one of `done`, `failed`, `cancelled`. **Cancelled** is not a failure. Closing a run's workspace is how you call one off: nothing broke, somebody decided. **Skipped** is an occurrence dropped because the previous run of the same automation was still working. Occurrences are dropped, never queued. **Missed** is an occurrence the scheduler could not run at all — the machine was asleep past the catch-up window. **Invalid** is an automation the scheduler could not read. Not a run that failed; a run that was never possible.

**문법·구조**: 용어 정의를 "X is ~" 한 틀로 반복해 독자가 상태 넷을 같은 자리에서 비교하게 만듭니다. `an occurrence dropped because …` 는 과거분사가 명사를 뒤에서 꾸미는 축약 관계절(= which was dropped)입니다. `an occurrence the scheduler could not run` 은 목적격 관계사 that 이 생략됐습니다. `was still working` 과거진행은 "다음 회차가 올 때 아직 돌고 있던" 배경을 깔아 줍니다. 대시(—) 뒤는 missed 의 원인을 덧붙이는 설명입니다. 마지막 두 조각은 주어·동사를 뺀 명사구 대구(Not a run that failed; a run that was never possible)로 정의 글에 리듬을 줍니다. 문법적으로는 불완전문이지만 문서체에서 강조용으로 흔히 씁니다.

**핵심 표현**:
- `call (one) off` — 사람이 판단해서 취소하다.
- `dropped, never queued` — 버릴 뿐 쌓지 않는다는 정책 선언.
- `past the catch-up window` — 따라잡을 수 있는 허용 시간을 넘겨서.

**격식 짝**:
- refined (작성): A cancellation reflects a deliberate decision by the operator rather than a malfunction.
- plain (작성): Cancelled doesn't mean it broke — someone just stopped it.

<sub>출처: transcript:pm_notes — herdr-automations CONTEXT.md (Domain language)</sub>
