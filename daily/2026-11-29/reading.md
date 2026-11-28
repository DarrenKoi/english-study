# 2026-11-29 — 정독

오늘 배치의 문서는 본문이 한국어라 그대로 인용할 영어 단락이 없었습니다. 그래서 문서 내용과 오늘의 표현을 녹여 모범 단락 세 개를 직접 썼습니다. 셋 다 "(작성)"입니다.

## 단락 1
Most GUI agents do not fail because they cannot click the right button. They fail because they declare success without evidence, or because they repeat the same failing action until the budget runs out. VLAA-GUI attacks both problems directly. Before choosing any action, the agent checks a short list of success criteria that must be visible on the screen, such as a toggle label or a file name in a list. If every criterion appears to be met, a separate judge rereads the original instruction and decides whether the task is really done. When the evidence is ambiguous, the judge is told to prefer a false negative over a false positive. Even so, more than 86 percent of the remaining failures still end with a wrong claim of completion, which suggests that knowing when to stop is harder than it sounds.

**문법·구조**: 첫 두 문장은 `do not fail because ... / They fail because ...` 로 부정과 긍정을 맞세워 "흔한 오해 → 실제 원인"을 보여 주는 도입입니다. 일반적인 사실을 말하니 처음부터 끝까지 현재 시제예요. 셋째 문장 `attacks both problems directly` 가 주제문이고, 이어지는 문장들은 `Before choosing ...`, `If ...`, `When ...` 처럼 시간·조건 부사절을 문두에 둬서 절차를 순서대로 따라가게 합니다. `that must be visible on the screen` 은 제한적 관계절로 어떤 기준인지 좁히고, `such as` 로 예를 붙였습니다. `is told to prefer` 는 수동태인데, 누가 지시했는지(설계자)는 중요하지 않고 judge 가 받는 규칙이 중요해서입니다. 마지막 문장은 `Even so` 로 앞의 장치를 인정한 뒤 한계를 꺼내고, 계속적 용법 `, which suggests` 로 해석을 덧붙여 단락을 닫습니다.

**핵심 표현**:
- `declare success without evidence` — 근거 없이 성공을 선언하다. agent 평가 글에서 자주 쓰는 비판 문구입니다.
- `until the budget runs out` — 예산(스텝·토큰)이 바닥날 때까지. `run out` 은 자동사라 주어가 자원입니다.
- `harder than it sounds` — 말처럼 쉽지 않다. 단락 끝에 붙이면 겸손하면서도 요점이 분명해집니다.

**격식 짝** (작성):
- refined: The agent frequently asserts that the task is complete in the absence of supporting evidence.
- plain: The agent often says it's done when it can't actually show that it is.

<sub>출처: 모범 단락(작성) — repo:arc-engine docs/reference/vlaa-gui.md 내용 기반</sub>

---

## 단락 2
When a computer-use agent finishes a task, someone still has to check the result. The researchers asked whether a better summary of the agent's trace would help people catch its mistakes. In the final study, participants saw a checklist of requirements and a list of assumptions, each linked to the relevant part of the trace. With this view, they found errors faster than they did with the plain trace. Their accuracy, however, did not improve in any meaningful way. More worrying was what happened when they missed an error: they became more confident in their wrong judgment. A checkmark that simply repeats the agent's own story can look like independent evidence, and that is exactly the kind of signal an overseer should not trust.

**문법·구조**: 연구를 소개하는 글이라 배경(첫 문장)은 현재, 연구가 실제로 한 일은 과거(`asked`, `saw`, `found`)로 나눴습니다. 마지막 문장은 다시 현재 시제로 돌아와 일반적인 교훈을 말합니다. 시제만 봐도 "배경 → 실험 → 교훈"이 갈려요. `whether a better summary ... would help` 는 간접의문문이고, 과거 시점에서 본 가정이라 `will` 대신 `would` 를 씁니다. `each linked to ...` 는 앞 명사들을 받는 독립분사구문으로 `and each of them was linked` 를 줄인 형태입니다. `Their accuracy, however, did not improve` 는 `however` 를 문장 가운데 끼워 대조를 부드럽게 넣었어요. `More worrying was what happened ...` 는 보어를 앞으로 뺀 도치 구문으로, "더 걱정스러운 점"을 먼저 내세웁니다.

**핵심 표현**:
- `catch its mistakes` — 실수를 잡아내다. `find` 보다 "놓치기 전에 붙잡는다"는 느낌이 강합니다.
- `in any meaningful way` — 의미 있는 수준으로는 (전혀). 통계적 유의성 대신 효과 크기로 보고한 연구를 정확하게 옮기는 말입니다.
- `the agent's own story` — agent 가 스스로 한 서술. `story` 를 쓰면 "검증되지 않은 자기 주장"이라는 뉘앙스가 실립니다.

**격식 짝** (작성):
- refined: The intervention reduced time to detection but yielded no meaningful gain in accuracy.
- plain: People spotted errors quicker, but they weren't any more accurate.

<sub>출처: 모범 단락(작성) — repo:arc-engine docs/reference/overseeing-agents.md 내용 기반</sub>

---

## 단락 3
Agent Q and ExACT both use tree search, but it is easy to misread what they are searching for. They search over sequences of actions, where each branch is a different click on a different screen. Two branches are not "close" to each other in any useful sense, so the search relies on visit counts and on a model's estimate of success. Tuning a machine setting is a different problem. There, nearby values usually give similar results, and a deterministic measurement can score each attempt. Going back simply means entering the previous value again, whereas in tree search it means restoring an earlier screen. Because arc-engine already gets its path from a recording, it rarely needs the first kind of search and far more often needs the second.

**문법·구조**: 첫 문장 `both ..., but it is easy to misread` 로 공통점을 인정하고 바로 오해를 경고합니다. `it is easy to + 동사` 는 가주어 구문이에요. 둘째 문장의 `, where each branch is ...` 는 계속적 용법 관계부사로 `sequences of actions` 를 풀어 설명합니다. `There,` 는 앞 문장의 "설정값 튜닝이라는 경우에는"을 받는 부사로, 대비 단락에서 쓰기 좋은 짧은 연결어예요. `whereas` 는 두 절을 정면으로 맞세우는 접속사로 `while` 보다 대조가 분명하고 격식이 있습니다. 마지막 문장은 `Because ...` 원인절을 앞에 두고 `the first kind / the second` 로 앞서 말한 두 문제를 다시 불러서 결론을 냅니다.

**핵심 표현**:
- `misread what they are searching for` — 무엇을 찾는지 잘못 읽다. 인용된 논문의 쓰임을 바로잡을 때 쓰는 공손한 문구입니다.
- `in any useful sense` — 쓸모 있는 의미로는. 개념을 엄밀히 제한할 때 붙입니다.
- `far more often` — 훨씬 더 자주. 비교급 강조는 `far`/`much` 를 씁니다(`very more` 는 틀림).

**격식 짝** (작성):
- refined: These methods address action-sequence search, which is distinct from continuous parameter optimization.
- plain: They're looking for the right steps, not the right numbers. Those are two different jobs.

<sub>출처: 모범 단락(작성) — repo:arc-engine docs/reference/agent-q.md, exact.md 내용 기반</sub>
