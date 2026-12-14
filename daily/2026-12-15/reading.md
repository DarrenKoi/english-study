# 2026-12-15 — 정독

문서 12개가 한국어라 인용 단락은 대화에 실린 영어 지침에서 골랐습니다. 단락 1 은 병합 충돌 해결 스킬의 1~3단계로, 목록 번호와 굵은 표시만 빼고 문장은 그대로 이었습니다. 단락 2 는 Herdr 스킬이 ID 다루는 법을 설명한 대목입니다(원문은 두 문단). 단락 3 은 오늘 작업한 "동료 폴더 붙여넣기"를 영어로 설명해 보는 모범 단락입니다.

## 단락 1

See the current state of the merge/rebase. Check git history, and the conflicting files. Find the primary sources for each conflict. Understand deeply why each change was made, and what the original intent was. Read the commit messages, check the PRs, check original issues/tickets. Resolve each hunk. Preserve both intents where possible. Where incompatible, pick the one matching the merge's stated goal and note the trade-off. Do not invent new behaviour. Always resolve; never `--abort`.

**문법·구조**: 열 문장이 모두 명령문이고 주어가 한 번도 나오지 않습니다. 순서는 "본다 → 근거를 찾는다 → 푼다"이고, 단계마다 짧은 지시 하나가 먼저 나온 뒤 세부 지시가 따라옵니다(`Find the primary sources ...` 다음에 `Understand ...`, `Read ...`). `Check git history, and the conflicting files` 는 `and` 앞에 쉼표를 찍어 뒤 항목을 한 박자 늦게 덧붙였습니다. 넷째 문장은 `Understand` 의 목적어로 간접의문문 둘을 달았고, 둘 다 평서문 어순에 과거 시제입니다. 변경은 이미 일어난 일이기 때문입니다. `was made` 는 누가 했는지를 지운 수동태입니다. 다섯째 문장 `Read ..., check ..., check ...` 에는 `and` 가 없습니다. 접속사 없이 늘어놓으면 점검표를 읽는 리듬이 납니다. 일곱째와 여덟째는 짝입니다. `where possible` 과 `Where incompatible` 둘 다 `it is`/`they are` 를 뺀 축약이고, "되면 둘 다, 안 되면 이 기준으로"라는 갈림을 두 문장에 나눠 담았습니다. `the one matching the merge's stated goal` 은 현재분사가 `the one` 을 뒤에서 꾸미는 꼴입니다. `Do not` 을 `Don't` 로 줄이지 않은 것은 금지를 세게 말하려는 선택입니다. 마지막 문장은 세미콜론 양쪽에 `Always` 와 `never` 를 맞세웠고, `never` 뒤에는 동사 없이 명령어 옵션만 남겼습니다.

**핵심 표현**:
- `the primary sources` — 요약이나 전언이 아닌 원자료. 여기서는 커밋 메시지, PR, 이슈를 가리킵니다.
- `the merge's stated goal` — 짐작한 목적이 아니라 글로 밝힌 목적. 판단 기준을 바깥에 둡니다.
- `note the trade-off` — 고른 쪽만 적지 말고 버린 쪽도 남기라는 주문.

**격식 짝**:
- refined: *Where the two changes cannot be reconciled, adopt the one consistent with the stated objective and record what was given up.* (작성)
- plain: *If you can't keep both, go with the one that fits what the merge is for, and write down what you lost.* (작성)
- refined: *Establish the rationale behind each change before resolving it.* (작성)
- plain: *Find out why each change was made before you touch it.* (작성)

<sub>출처: transcript:skewnono-v3-nuxt [skill:resolving-merge-conflicts]</sub>

---

## 단락 2

The encoded suffix can contain letters and can grow beyond one character. Treat every ID as an opaque string. Closed tab and pane IDs are not reused and do not retarget later resources. A pane moved into another workspace receives a new public pane ID. Re-read create, split, move, list, or get responses after mutations; never construct an ID from a workspace or display number.

**문법·구조**: "사실 → 그러니 이렇게 다뤄라"가 두 번 되풀이됩니다. 첫 문장의 `can` 두 개는 능력이 아니라 가능성("그럴 때가 있다")이고, 곧바로 명령문 `Treat ... as ...` 가 결론을 냅니다. 셋째 문장은 주어 하나에 수동태 `are not reused` 와 능동태 `do not retarget` 를 `and` 로 묶었습니다. ID 는 재사용 "당하지" 않고, 스스로 다른 대상을 "가리키지" 않는다는 두 관점입니다. 넷째 문장에서 `moved` 는 동사가 아닙니다. `A pane (that is) moved into another workspace` 처럼 과거분사가 `pane` 을 뒤에서 꾸미고, 진짜 동사는 `receives` 입니다. 현재 시제를 쓴 것은 언제나 그렇게 동작하는 규칙이라서입니다. 마지막 문장이 가장 걸립니다. `create, split, move, list, or get` 은 동사가 아니라 명령 이름이고 다섯이 함께 `responses` 를 꾸밉니다. 동사는 맨 앞 `Re-read` 하나입니다. 세미콜론 뒤는 `never + 동사원형` 부정 명령이고, `a workspace or display number` 에서 `number` 는 `workspace` 와 `display` 양쪽에 걸립니다.

**핵심 표현**:
- `Treat every ID as an opaque string` — 속의 규칙을 짐작하지 말고 통째로 다루라는 말. `opaque` 는 "불투명한".
- `do not retarget later resources` — 닫힌 ID 가 나중에 생긴 다른 대상을 가리키게 되는 일은 없다.
- `never construct an ID from ...` — 조합해서 만들지 말고 응답에서 읽으라는 금지.

**격식 짝**:
- refined: *Identifiers must be treated as opaque; do not derive them from display order.* (작성)
- plain: *Don't guess the ID — read it from the response every time.* (작성)

<sub>출처: transcript:skewnono-v3-nuxt [skill:herdr]</sub>

---

## 단락 3

Teammates' code does not come into this repository through Git history. Instead, each teammate builds two folders in an agreed layout, and the owner pastes them into the same paths at the office. Both folders are intentionally outside version control here, so a home update never conflicts with them and the working tree stays in step with the remote. If a teammate's package is broken, it fails to load and is skipped, while every existing page keeps working. Pasting the folders is not the end of the task, though: the owner still has to rebuild the frontend and check the landing card. What we verified at home was a throwaway app on macOS, which never exercises Windows or the internal npm registry. That is why the checklist exists: its one-letter answers are what separate a guess from a confirmed fact.

**문법·구조**: 첫 문장이 "하지 않는 것"을 먼저 말하고 둘째 문장이 `Instead` 로 대안을 냅니다. 절차와 규칙을 설명하는 글이라 전체가 현재 시제입니다. 셋째 문장은 `so` 뒤에 결과 둘(`never conflicts`, `stays in step`)을 `and` 로 이었습니다. 넷째 문장은 한 주어 `it` 에 능동 `fails to load` 와 수동 `is skipped` 가 나란히 붙고, `while` 이 "그동안에도 나머지는"이라는 대조를 답니다. 다섯째 문장의 `though` 는 문장 끝에 놓여 "그렇긴 해도"를 구어 말투로 얹습니다. 콜론 뒤에 남은 일이 옵니다. 여섯째 문장은 `What we verified at home` 이라는 명사절을 주어로 세워 "확인한 범위는 여기까지"를 강조하고, 쉼표 뒤 `which` 는 앞의 확인 환경 전체를 받아 한계를 덧붙입니다. 마지막 문장은 `That is why` 로 이유를 정리하고 콜론 뒤에서 `are what separate` 구문으로 확인표의 쓸모를 말합니다. 주어 `answers` 가 복수라 `separate` 입니다.

**핵심 표현**:
- `intentionally outside version control` — 빠진 것이 설계임을 알리는 말.
- `fails to load and is skipped` — 실패와 시스템의 조치를 한 호흡에.
- `never exercises Windows` — 그 환경을 실제로 돌려 본 적이 없다는 뜻. `test` 보다 범위가 또렷합니다.

**격식 짝**:
- refined: *Contributed code is integrated by replacing the two folders wholesale rather than by merging Git history.* (작성)
- plain: *We don't merge their Git history — we just drop their two folders in.* (작성)
- refined: *The home verification did not exercise Windows or the internal registry.* (작성)
- plain: *We only tried it on a Mac, so Windows and the company npm are still untested.* (작성)

<sub>출처: 모범 단락(작성)</sub>
