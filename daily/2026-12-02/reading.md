# 2026-12-02 — 정독

오늘 대화 본문은 한국어라 인용할 영어 단락은 Herdr 스킬 설명서에서 골랐습니다. 단락 1·2는 원문 그대로이고(사이에 낀 코드 블록만 뺐어요), 단락 3은 조사 지시문에서 뽑은 오늘 표현을 넣어 직접 쓴 모범 단락(작성)입니다.

## 단락 1
Default to a sibling pane in the current tab and current working directory. Do not create a workspace, tab, worktree, or different cwd unless the user explicitly requests that topology or location. Honor a direction requested by the user. Otherwise inspect the caller pane's current rectangle. Split a wide pane to the right and a narrow or tall pane down. Avoid repeated same-direction splits that would create unusably narrow columns or short rows. Keep the user's focus in the calling pane.

**문법·구조**: 일곱 문장이 모두 동사 원형으로 시작하는 명령문입니다. 주어도 조동사도 없어서 문장이 짧고, 읽는 사람은 동사만 따라가면 돼요. 흐름은 "기본값 → 금지 → 예외 → 그 밖의 경우" 순서입니다. 첫 문장 `Default to` 가 기본 동작을 정하고, 둘째 문장은 `Do not ... unless` 로 금지를 걸면서 예외 조건을 같은 문장 안에 답니다. `unless the user explicitly requests` 는 현재형인데, 규칙 문서는 언제든 성립하는 조건을 말하니 현재형이 기본이에요. 넷째 문장의 `Otherwise` 는 앞 문장(사용자가 방향을 정해 준 경우)의 반대 경우를 한 단어로 엽니다. `a direction requested by the user` 는 과거분사가 명사를 뒤에서 꾸미는 꼴로, `that is` 가 빠졌습니다. 여섯째 문장의 `that would create` 는 관계절 안에 `would` 를 써서 "그렇게 하면 생길" 가상의 결과를 말해요. 다섯째 문장은 `Split a wide pane to the right and a narrow or tall pane down` 으로 동사 하나에 목적어와 방향 짝을 두 번 걸었는데, 둘째 `split` 을 생략한 압축입니다.

**핵심 표현**:
- `Default to X` — "따로 말이 없으면 X로 한다". 명사 `by default` 의 동사 버전입니다.
- `unless the user explicitly requests ...` — 금지 규칙에 예외를 다는 가장 흔한 꼬리. `explicitly` 가 "짐작하지 말고 명시적으로 말했을 때만"을 뜻합니다.
- `Otherwise` — 문두에 한 단어로 "그렇지 않으면". 조건문을 두 번 쓰지 않게 해 줍니다.

**격식 짝**:
- refined (작성): Unless the user specifies otherwise, a new pane should be opened alongside the current one, and focus should remain with the calling pane.
- plain (작성): If they don't say where, just open it next to the one you're in and leave their cursor where it is.

<sub>출처: transcript:pm-notes (Herdr 스킬 설명서 "Start agents interactively", 코드 블록 생략·콜론을 마침표로 이음)</sub>

---

## 단락 2
For normal background work, wait for the agent to start working. If the pane remains in a background tab or workspace, wait for `done` before reading its transcript. If the user is watching that tab, completion reports `idle` instead, so wait for `idle`. Always treat either `idle` or `done` as completed when inspecting `pane get`; the difference is whether the result has been seen. If a wait times out, inspect `herdr pane get <returned-pane-id>` and `pane read` before deciding what to do. A `blocked` agent needs input; an `unknown` pane may not yet contain a detected or integrated agent.

**문법·구조**: 경우를 나눠 설명하는 단락이라 `If` 절이 세 번 나옵니다. 세 번 모두 `If + 현재형, 명령문` 꼴이에요. "이런 상황이면 이렇게 해라"를 말하는 영어 설명서의 기본형으로, `will` 을 쓰지 않습니다. 셋째 문장은 `, so wait for idle` 로 이유와 지시를 한 문장에 잇고, `instead` 가 앞 문장의 `done` 과 대비를 만듭니다. 넷째와 여섯째 문장은 세미콜론으로 두 절을 붙였는데 쓰임이 달라요. 넷째는 규칙 뒤에 그 이유를 덧붙였고, 여섯째는 `blocked` 와 `unknown` 두 경우를 나란히 놓았습니다. `whether the result has been seen` 은 현재완료 수동태입니다. 누가 봤는지는 중요하지 않고 "본 상태인가"만 따지니 수동이 맞아요. `before reading`, `when inspecting`, `before deciding` 처럼 접속사 뒤에 `-ing` 를 바로 붙여 주어를 생략한 꼴도 세 번 쓰였습니다. `may not yet contain` 은 `may` 로 단정을 피하고 `yet` 으로 "아직은"을 더했습니다.

**핵심 표현**:
- `If a wait times out` — `time out` 이 자동사로 "제한 시간을 넘기다". 명사는 `timeout` 으로 붙여 씁니다.
- `treat either A or B as completed` — `treat A as B` 는 "A를 B로 간주하다". 판정 기준을 정할 때 씁니다.
- `before deciding what to do` — 성급히 움직이지 말고 먼저 확인하라는 순서를 `before + -ing` 로 말합니다.

**격식 짝**:
- refined (작성): Should a wait time out, the pane's state and recent output ought to be examined before any further action is taken.
- plain (작성): If the wait times out, take a look at the pane first and then figure out what to do.

<sub>출처: transcript:pm-notes (Herdr 스킬 설명서 "Start agents interactively" 후반, 코드 블록 생략·콜론을 마침표로 이음)</sub>

---

## 단락 3
I asked a research agent to check which GitLab features our self-managed instance can actually use. The brief was short on purpose. Report only what the pages say, I wrote, and mark anything you couldn't confirm as unconfirmed. I also asked for a bullet list with the URL each fact came from, because a claim without a source is hard to trust a week later. Since the release notes cover every offering, I told it to focus on the ones available on Self-Managed. One question was still open when the report came back: is there any way for a regular user to see the license tier without admin rights? That item is now awaiting an answer from our admin, and the deck stays as it is until we hear back.

**문법·구조**: 과거에 한 일을 차례로 말하는 단락이라 뼈대는 과거형(`asked`, `wrote`, `told`)입니다. 그런데 `can actually use`, `is hard to trust` 는 현재형이에요. 지금도 참인 사실은 과거 이야기 안에서도 현재형으로 둡니다. 셋째 문장은 지시문을 따옴표 없이 옮기고 가운데 `I wrote` 를 끼워 넣었는데, 인용 부호가 여러 번 나오면 지저분해질 때 쓰는 방법이에요. `because` 와 `Since` 가 한 번씩 나옵니다. `because` 는 문장 뒤에서 새 정보로 이유를 대고, `Since` 는 문두에서 이미 아는 사실을 깔고 들어갑니다. 여섯째 문장은 콜론 뒤에 질문을 그대로 붙였습니다. 마지막 문장의 `until we hear back` 은 미래 일이지만 시간 부사절이라 현재형입니다.

**핵심 표현**:
- `short on purpose` — "일부러 짧게". `on purpose` 는 실수가 아니라 의도였다는 말입니다.
- `a claim without a source is hard to trust` — `hard to + 동사` 로 "~하기 어렵다". 주어가 trust 의 목적어 노릇을 합니다.
- `until we hear back` — `hear back` 은 "답을 받다". `Let me know` 의 반대편에서 쓰는 말이에요.

**격식 짝**:
- refined (작성): The agent was instructed to report solely what the documentation states and to label any unverified item as such.
- plain (작성): I told it to stick to what the docs say and flag anything it wasn't sure about.

<sub>출처: 모범 단락(작성) — GitLab 조사 지시문에서 뽑은 오늘 표현으로 구성</sub>
